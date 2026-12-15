require_relative "lib/crawlora/mapgenie/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-mapgenie"
  spec.version = Crawlora::Mapgenie::VERSION
  spec.summary = "Map Genie API client for Crawlora (10 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Map Genie API. Access game and map discovery, map data and heatmaps, location search, and checklists. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mapgenie-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-mapgenie", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-mapgenie/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
