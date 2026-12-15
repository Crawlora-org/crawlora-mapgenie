require "json"
require "net/http"
require "uri"

module Crawlora
  module Mapgenie
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"mapgenie-checklist": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-checklist", "method": "GET", "params": [{"description": "Game slug from mapgenie_games", "in": "path", "name": "game_slug", "required": true, "type": "string", "x-example": "cyberpunk-2077"}, {"description": "Map Genie checklist route", "enum": ["checklist"], "in": "path", "name": "content_type", "required": true, "type": "string"}], "path": "/mapgenie/pages/{game_slug}/{content_type}", "pathParams": ["game_slug", "content_type"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-game": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-game", "method": "GET", "params": [{"description": "Game slug from mapgenie_games", "in": "path", "name": "game_slug", "required": true, "type": "string", "x-example": "cyberpunk-2077"}], "path": "/mapgenie/games/{game_slug}", "pathParams": ["game_slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-games": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-games", "method": "GET", "params": [], "path": "/mapgenie/games", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-homepage": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-homepage", "method": "GET", "params": [], "path": "/mapgenie/homepage", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-map-data": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-map-data", "method": "GET", "params": [{"description": "Map ID from mapgenie_games", "in": "path", "name": "map_id", "required": true, "type": "integer", "x-example": 115}], "path": "/mapgenie/maps/{map_id}/data", "pathParams": ["map_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-map-heatmaps": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-map-heatmaps", "method": "GET", "params": [{"description": "Map ID from mapgenie_games", "in": "path", "name": "map_id", "required": true, "type": "integer", "x-example": 1}], "path": "/mapgenie/maps/{map_id}/heatmaps", "pathParams": ["map_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-map-page": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-map-page", "method": "GET", "params": [{"description": "Game slug from mapgenie_games", "in": "path", "name": "game_slug", "required": true, "type": "string", "x-example": "cyberpunk-2077"}, {"description": "Map slug from the selected game's maps", "in": "path", "name": "map_slug", "required": true, "type": "string", "x-example": "night-city"}], "path": "/mapgenie/games/{game_slug}/maps/{map_slug}", "pathParams": ["game_slug", "map_slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-map-search": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-map-search", "method": "GET", "params": [{"description": "Map ID from mapgenie_games", "in": "path", "name": "map_id", "required": true, "type": "integer", "x-example": 115}, {"description": "Map Genie free-text search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "fast%20travel"}], "path": "/mapgenie/maps/{map_id}/search", "pathParams": ["map_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mapgenie-page": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-page", "method": "GET", "params": [{"description": "Game slug from mapgenie_games", "in": "path", "name": "game_slug", "required": true, "type": "string", "x-example": "cyberpunk-2077"}, {"description": "Map Genie page type", "enum": ["guides", "intels", "side-quests", "main-quests", "intel-chains", "companion-quests", "expert-intels", "key-part-intels", "faction-quests", "checklists", "tools"], "in": "path", "name": "content_type", "required": true, "type": "string"}, {"description": "Page slug from the Map Genie sitemap or game page links", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "iconic-weapons"}], "path": "/mapgenie/pages/{game_slug}/{content_type}/{slug}", "pathParams": ["game_slug", "content_type", "slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mapgenie-sitemap": {"bodyParam": null, "bodyRequired": false, "id": "mapgenie-sitemap", "method": "GET", "params": [], "path": "/mapgenie/sitemap", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["mapgenie-checklist", "mapgenie-game", "mapgenie-games", "mapgenie-homepage", "mapgenie-map-data", "mapgenie-map-heatmaps", "mapgenie-map-page", "mapgenie-map-search", "mapgenie-page", "mapgenie-sitemap"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-mapgenie-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('games') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mapgenie-games', params, response_type: response_type)
      end
      define_method('game') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mapgenie-game', params, response_type: response_type)
      end
      define_method('map_page') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mapgenie-map-page', params, response_type: response_type)
      end
      define_method('homepage') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mapgenie-homepage', params, response_type: response_type)
      end
      define_method('map_data') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mapgenie-map-data', params, response_type: response_type)
      end
      define_method('map_heatmaps') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mapgenie-map-heatmaps', params, response_type: response_type)
      end
      define_method('map_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mapgenie-map-search', params, response_type: response_type)
      end
      define_method('checklist') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mapgenie-checklist', params, response_type: response_type)
      end
      define_method('page') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mapgenie-page', params, response_type: response_type)
      end
      define_method('sitemap') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mapgenie-sitemap', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
