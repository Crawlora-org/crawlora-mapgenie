use crawlora_mapgenie::{Client, MapgenieHomepageParams, ModelMapgenieHomepage};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.mapgenie.homepage(Default::default()).await?;
    let data: ModelMapgenieHomepage = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
