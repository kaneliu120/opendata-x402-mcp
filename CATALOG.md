# OpenData Shop x402 & MCP Public Data Catalog

Verified snapshot of **99 public data sources** (475+ endpoints) across **15 categories** on `https://x402.opendata.best`.

> This is an older snapshot. The live server now has 240+ sources and 475+ paid endpoints; the current list is in [opendata-best-web-data-mcp](https://github.com/kaneliu120/opendata-best-web-data-mcp#catalog).

- **Payment**: x402 v2 on Base (`eip155:8453`, USDC) — supports `upto` (Permit2, billed per delivered row) and `exact` (EIP-3009).
- **Zero-risk billing**: `404 no_results` (0 rows), `422 invalid_input`, `502 upstream_failed`, and `504 upstream_timeout` are never charged (`"charged": false`).
- **Live machine-readable specs**: [`/llms.txt`](https://x402.opendata.best/llms.txt) · [`/.well-known/x402`](https://x402.opendata.best/.well-known/x402) · [`/openapi.json`](https://x402.opendata.best/openapi.json)
- **Site-scoped MCP**: Replace `{slug}` with any slug below to connect only that source's tools at `https://x402.opendata.best/s/{slug}/mcp`.

## Category Summary

| Category | Sources | Endpoints | Price / Row (USDC) |
|---|---:|---:|---|
| [Tools](#tools) | 1 | 1 | $0.0020 |
| [Artificial Intelligence/Machine Learning](#artificial-intelligencemachine-learning) | 1 | 1 | $0.0020 |
| [News, Media](#news-media) | 1 | 3 | $0.0020 |
| [Finance](#finance) | 1 | 3 | $0.0020 |
| [Mapping](#mapping) | 1 | 1 | $0.0030 |
| [Jobs](#jobs) | 6 | 15 | $0.0030 |
| [Business](#business) | 12 | 18 | $0.0030 |
| [eCommerce](#ecommerce) | 21 | 56 | $0.0030 |
| [Travel](#travel) | 8 | 8 | $0.0050 |
| [Food](#food) | 9 | 22 | $0.0030 |
| [Events](#events) | 4 | 6 | $0.0030 |
| [Data](#data) | 29 | 33 | $0.0020–$0.0030 |
| [Movies](#movies) | 1 | 1 | $0.0030 |
| [Entertainment](#entertainment) | 1 | 1 | $0.0030 |
| [Social](#social) | 3 | 3 | $0.0030 |

## Tools

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| GitHub Repositories Issues and Profiles Data | `github-com` | $0.0020 | `POST /s/github-com/v1/search` | `github_com__search` | [spec](https://x402.opendata.best/s/github-com/openapi.json) |

## Artificial Intelligence/Machine Learning

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| Hugging Face Models Datasets and Spaces Data | `huggingface-co` | $0.0020 | `POST /s/huggingface-co/v1/search` | `huggingface_co__search` | [spec](https://x402.opendata.best/s/huggingface-co/openapi.json) |

## News, Media

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| Hacker News Stories Jobs and Comments | `hackernews-com` | $0.0020 | `POST /s/hackernews-com/v1/feeds`, `POST /s/hackernews-com/v1/items`, `POST /s/hackernews-com/v1/search` | `hackernews_com__feeds`, `hackernews_com__items`, `hackernews_com__search` | [spec](https://x402.opendata.best/s/hackernews-com/openapi.json) |

## Finance

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| Polymarket Events and Markets | `polymarket-com` | $0.0020 | `POST /s/polymarket-com/v1/events`, `POST /s/polymarket-com/v1/markets`, `POST /s/polymarket-com/v1/search` | `polymarket_com__events`, `polymarket_com__markets`, `polymarket_com__search` | [spec](https://x402.opendata.best/s/polymarket-com/openapi.json) |

## Mapping

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| Google Maps US Places and Reviews Data | `google-maps-scraper` | $0.0030 | `POST /s/google-maps-scraper/v1/search` | `google_maps_scraper__search` | [spec](https://x402.opendata.best/s/google-maps-scraper/openapi.json) |

## Jobs

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| Bayt Middle East Jobs and Companies | `bayt-com` | $0.0030 | `POST /s/bayt-com/v1/companies`, `POST /s/bayt-com/v1/job-details`, `POST /s/bayt-com/v1/search` | `bayt_com__companies`, `bayt_com__job_details`, `bayt_com__search` | [spec](https://x402.opendata.best/s/bayt-com/openapi.json) |
| Freelancer Jobs Profiles and Contests | `freelancer-com` | $0.0030 | `POST /s/freelancer-com/v1/contests`, `POST /s/freelancer-com/v1/freelancers`, `POST /s/freelancer-com/v1/search` | `freelancer_com__contests`, `freelancer_com__freelancers`, `freelancer_com__search` | [spec](https://x402.opendata.best/s/freelancer-com/openapi.json) |
| Glassdoor Jobs Reviews and Salaries | `glassdoor-com` | $0.0030 | `POST /s/glassdoor-com/v1/employers`, `POST /s/glassdoor-com/v1/search` | `glassdoor_com__employers`, `glassdoor_com__search` | [spec](https://x402.opendata.best/s/glassdoor-com/openapi.json) |
| Indeed Global Job Search | `indeed-com` | $0.0030 | `POST /s/indeed-com/v1/browse`, `POST /s/indeed-com/v1/search` | `indeed_com__browse`, `indeed_com__search` | [spec](https://x402.opendata.best/s/indeed-com/openapi.json) |
| SEEK Jobs Reviews and Salaries | `seek-com` | $0.0030 | `POST /s/seek-com/v1/employers`, `POST /s/seek-com/v1/search` | `seek_com__employers`, `seek_com__search` | [spec](https://x402.opendata.best/s/seek-com/openapi.json) |
| Upwork Jobs Freelancers and Services | `upwork-com` | $0.0030 | `POST /s/upwork-com/v1/freelancers`, `POST /s/upwork-com/v1/search`, `POST /s/upwork-com/v1/services` | `upwork_com__freelancers`, `upwork_com__search`, `upwork_com__services` | [spec](https://x402.opendata.best/s/upwork-com/openapi.json) |

## Business

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| AlloVoisins France Local Services Data | `allovoisins-com` | $0.0030 | `POST /s/allovoisins-com/v1/search` | `allovoisins_com__search` | [spec](https://x402.opendata.best/s/allovoisins-com/openapi.json) |
| Angi US Contractors and Cost Guides | `angi-com` | $0.0030 | `POST /s/angi-com/v1/search` | `angi_com__search` | [spec](https://x402.opendata.best/s/angi-com/openapi.json) |
| Care.com Caregivers Day Care and Jobs | `care-com` | $0.0030 | `POST /s/care-com/v1/search` | `care_com__search` | [spec](https://x402.opendata.best/s/care-com/openapi.json) |
| Europages B2B Companies and Products | `europages-com` | $0.0030 | `POST /s/europages-com/v1/companies`, `POST /s/europages-com/v1/products`, `POST /s/europages-com/v1/search` | `europages_com__companies`, `europages_com__products`, `europages_com__search` | [spec](https://x402.opendata.best/s/europages-com/openapi.json) |
| Fiverr Gigs Reviews and Sellers | `fiverr-com` | $0.0030 | `POST /s/fiverr-com/v1/gigs`, `POST /s/fiverr-com/v1/search` | `fiverr_com__gigs`, `fiverr_com__search` | [spec](https://x402.opendata.best/s/fiverr-com/openapi.json) |
| HomeStars Canada Contractors Directory | `homestars-com` | $0.0030 | `POST /s/homestars-com/v1/search` | `homestars_com__search` | [spec](https://x402.opendata.best/s/homestars-com/openapi.json) |
| Jiffy On Demand Home Services Data | `jiffyondemand-com` | $0.0030 | `POST /s/jiffyondemand-com/v1/search` | `jiffyondemand_com__search` | [spec](https://x402.opendata.best/s/jiffyondemand-com/openapi.json) |
| Realtor.com Real Estate Agents Directory | `realtor-com-agents` | $0.0030 | `POST /s/realtor-com-agents/v1/search` | `realtor_com_agents__search` | [spec](https://x402.opendata.best/s/realtor-com-agents/openapi.json) |
| TaskRabbit Taskers and Services Data | `taskrabbit-com` | $0.0030 | `POST /s/taskrabbit-com/v1/search` | `taskrabbit_com__search` | [spec](https://x402.opendata.best/s/taskrabbit-com/openapi.json) |
| Thomasnet US Industrial Suppliers | `thomasnet-com` | $0.0030 | `POST /s/thomasnet-com/v1/companies`, `POST /s/thomasnet-com/v1/search` | `thomasnet_com__companies`, `thomasnet_com__search` | [spec](https://x402.opendata.best/s/thomasnet-com/openapi.json) |
| Xometry Manufacturing Capabilities and Materials | `xometry-com` | $0.0030 | `POST /s/xometry-com/v1/capabilities`, `POST /s/xometry-com/v1/case-studies`, `POST /s/xometry-com/v1/materials` | `xometry_com__capabilities`, `xometry_com__case_studies`, `xometry_com__materials` | [spec](https://x402.opendata.best/s/xometry-com/openapi.json) |
| Yelp Local Businesses and Reviews Data | `yelp-com` | $0.0030 | `POST /s/yelp-com/v1/search` | `yelp_com__search` | [spec](https://x402.opendata.best/s/yelp-com/openapi.json) |

## eCommerce

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| 1688 Global Wholesale and Suppliers | `alibaba-1688-com` | $0.0030 | `POST /s/alibaba-1688-com/v1/products`, `POST /s/alibaba-1688-com/v1/search`, `POST /s/alibaba-1688-com/v1/suppliers` | `alibaba_1688_com__products`, `alibaba_1688_com__search`, `alibaba_1688_com__suppliers` | [spec](https://x402.opendata.best/s/alibaba-1688-com/openapi.json) |
| Amazon Products Search and Best Sellers | `amazon-com` | $0.0030 | `POST /s/amazon-com/v1/products`, `POST /s/amazon-com/v1/search` | `amazon_com__products`, `amazon_com__search` | [spec](https://x402.opendata.best/s/amazon-com/openapi.json) |
| ASOS Fashion Products Prices and Stock | `asos-com` | $0.0030 | `POST /s/asos-com/v1/products`, `POST /s/asos-com/v1/search` | `asos_com__products`, `asos_com__search` | [spec](https://x402.opendata.best/s/asos-com/openapi.json) |
| Cdiscount France Products and Offers | `cdiscount-com` | $0.0030 | `POST /s/cdiscount-com/v1/products`, `POST /s/cdiscount-com/v1/search`, `POST /s/cdiscount-com/v1/sellers` | `cdiscount_com__products`, `cdiscount_com__search`, `cdiscount_com__sellers` | [spec](https://x402.opendata.best/s/cdiscount-com/openapi.json) |
| Costco Products Prices and Warehouses | `costco-com` | $0.0030 | `POST /s/costco-com/v1/products`, `POST /s/costco-com/v1/search`, `POST /s/costco-com/v1/warehouses` | `costco_com__products`, `costco_com__search`, `costco_com__warehouses` | [spec](https://x402.opendata.best/s/costco-com/openapi.json) |
| Coupang Korea Products and Sellers | `coupang-com` | $0.0030 | `POST /s/coupang-com/v1/products`, `POST /s/coupang-com/v1/search`, `POST /s/coupang-com/v1/sellers` | `coupang_com__products`, `coupang_com__search`, `coupang_com__sellers` | [spec](https://x402.opendata.best/s/coupang-com/openapi.json) |
| DHgate Wholesale Products and Sellers | `dhgate-com` | $0.0030 | `POST /s/dhgate-com/v1/products`, `POST /s/dhgate-com/v1/search`, `POST /s/dhgate-com/v1/stores` | `dhgate_com__products`, `dhgate_com__search`, `dhgate_com__stores` | [spec](https://x402.opendata.best/s/dhgate-com/openapi.json) |
| eBay Global Listings Prices and Sellers | `ebay-com` | $0.0030 | `POST /s/ebay-com/v1/search`, `POST /s/ebay-com/v1/sellers` | `ebay_com__search`, `ebay_com__sellers` | [spec](https://x402.opendata.best/s/ebay-com/openapi.json) |
| Etsy Listings Shops and Reviews | `etsy-com` | $0.0030 | `POST /s/etsy-com/v1/listings`, `POST /s/etsy-com/v1/search`, `POST /s/etsy-com/v1/shops` | `etsy_com__listings`, `etsy_com__search`, `etsy_com__shops` | [spec](https://x402.opendata.best/s/etsy-com/openapi.json) |
| Faire Wholesale Brands and Products | `faire-com` | $0.0030 | `POST /s/faire-com/v1/brands`, `POST /s/faire-com/v1/products`, `POST /s/faire-com/v1/search` | `faire_com__brands`, `faire_com__products`, `faire_com__search` | [spec](https://x402.opendata.best/s/faire-com/openapi.json) |
| Global Sources B2B Products and Suppliers | `globalsources-com` | $0.0030 | `POST /s/globalsources-com/v1/products`, `POST /s/globalsources-com/v1/search`, `POST /s/globalsources-com/v1/suppliers` | `globalsources_com__products`, `globalsources_com__search`, `globalsources_com__suppliers` | [spec](https://x402.opendata.best/s/globalsources-com/openapi.json) |
| Lazada Southeast Asia Products and Shops | `lazada-com` | $0.0030 | `POST /s/lazada-com/v1/search`, `POST /s/lazada-com/v1/shops` | `lazada_com__search`, `lazada_com__shops` | [spec](https://x402.opendata.best/s/lazada-com/openapi.json) |
| Mercado Libre Latin America Stores and Catalog | `mercadolibre-com` | $0.0030 | `POST /s/mercadolibre-com/v1/catalog`, `POST /s/mercadolibre-com/v1/stores` | `mercadolibre_com__catalog`, `mercadolibre_com__stores` | [spec](https://x402.opendata.best/s/mercadolibre-com/openapi.json) |
| Mercari Japan Listings and Sellers | `mercari-com` | $0.0030 | `POST /s/mercari-com/v1/items`, `POST /s/mercari-com/v1/search`, `POST /s/mercari-com/v1/sellers` | `mercari_com__items`, `mercari_com__search`, `mercari_com__sellers` | [spec](https://x402.opendata.best/s/mercari-com/openapi.json) |
| MonotaRO Japan Industrial MRO Catalog | `monotaro-com` | $0.0030 | `POST /s/monotaro-com/v1/products`, `POST /s/monotaro-com/v1/reviews`, `POST /s/monotaro-com/v1/search` | `monotaro_com__products`, `monotaro_com__reviews`, `monotaro_com__search` | [spec](https://x402.opendata.best/s/monotaro-com/openapi.json) |
| OLX Brazil Classifieds Vehicles and Real Estate | `olx-com-br` | $0.0030 | `POST /s/olx-com-br/v1/details`, `POST /s/olx-com-br/v1/search`, `POST /s/olx-com-br/v1/sellers` | `olx_com_br__details`, `olx_com_br__search`, `olx_com_br__sellers` | [spec](https://x402.opendata.best/s/olx-com-br/openapi.json) |
| Rakuten Japan Products Shops and Rankings | `rakuten-com` | $0.0030 | `POST /s/rakuten-com/v1/items`, `POST /s/rakuten-com/v1/search`, `POST /s/rakuten-com/v1/shops` | `rakuten_com__items`, `rakuten_com__search`, `rakuten_com__shops` | [spec](https://x402.opendata.best/s/rakuten-com/openapi.json) |
| SHEIN Fashion Products Prices and Categories | `shein-com` | $0.0030 | `POST /s/shein-com/v1/products`, `POST /s/shein-com/v1/search` | `shein_com__products`, `shein_com__search` | [spec](https://x402.opendata.best/s/shein-com/openapi.json) |
| Shopee Regional Products Suggestions and Shops | `shopee-com` | $0.0030 | `POST /s/shopee-com/v1/search`, `POST /s/shopee-com/v1/shops` | `shopee_com__search`, `shopee_com__shops` | [spec](https://x402.opendata.best/s/shopee-com/openapi.json) |
| Walmart Products and Reviews | `walmart-com` | $0.0030 | `POST /s/walmart-com/v1/products`, `POST /s/walmart-com/v1/reviews`, `POST /s/walmart-com/v1/search` | `walmart_com__products`, `walmart_com__reviews`, `walmart_com__search` | [spec](https://x402.opendata.best/s/walmart-com/openapi.json) |
| Watsons Asia Pacific Products and Reviews | `watsons-com` | $0.0030 | `POST /s/watsons-com/v1/products`, `POST /s/watsons-com/v1/search`, `POST /s/watsons-com/v1/stores` | `watsons_com__products`, `watsons_com__search`, `watsons_com__stores` | [spec](https://x402.opendata.best/s/watsons-com/openapi.json) |

## Travel

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| Agoda Hotels Prices Rooms and Reviews Data | `agoda-com` | $0.0050 | `POST /s/agoda-com/v1/search` | `agoda_com__search` | [spec](https://x402.opendata.best/s/agoda-com/openapi.json) |
| Airbnb Stays Listings Prices and Reviews Data | `airbnb-com` | $0.0050 | `POST /s/airbnb-com/v1/search` | `airbnb_com__search` | [spec](https://x402.opendata.best/s/airbnb-com/openapi.json) |
| Booking.com Hotels Prices and Availability Data | `booking-com` | $0.0050 | `POST /s/booking-com/v1/search` | `booking_com__search` | [spec](https://x402.opendata.best/s/booking-com/openapi.json) |
| Despegar Latin America Hotels and Flights Data | `despegar-com` | $0.0050 | `POST /s/despegar-com/v1/search` | `despegar_com__search` | [spec](https://x402.opendata.best/s/despegar-com/openapi.json) |
| Expedia Hotels Flights Cars and Activities Data | `expedia-com` | $0.0050 | `POST /s/expedia-com/v1/search` | `expedia_com__search` | [spec](https://x402.opendata.best/s/expedia-com/openapi.json) |
| Skyscanner Flights Hotels and Travel Deals Data | `skyscanner-net` | $0.0050 | `POST /s/skyscanner-net/v1/search` | `skyscanner_net__search` | [spec](https://x402.opendata.best/s/skyscanner-net/openapi.json) |
| Trip.com Hotels Trains and Attractions Data | `trip-com` | $0.0050 | `POST /s/trip-com/v1/search` | `trip_com__search` | [spec](https://x402.opendata.best/s/trip-com/openapi.json) |
| Tripadvisor Hotels Restaurants and Attractions Data | `tripadvisor-com` | $0.0050 | `POST /s/tripadvisor-com/v1/search` | `tripadvisor_com__search` | [spec](https://x402.opendata.best/s/tripadvisor-com/openapi.json) |

## Food

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| Deliveroo Restaurants and Menu Prices | `deliveroo-com` | $0.0030 | `POST /s/deliveroo-com/v1/menu`, `POST /s/deliveroo-com/v1/restaurants` | `deliveroo_com__menu`, `deliveroo_com__restaurants` | [spec](https://x402.opendata.best/s/deliveroo-com/openapi.json) |
| DoorDash Restaurants Menus and Stores | `doordash-com` | $0.0030 | `POST /s/doordash-com/v1/reviews`, `POST /s/doordash-com/v1/search`, `POST /s/doordash-com/v1/stores` | `doordash_com__reviews`, `doordash_com__search`, `doordash_com__stores` | [spec](https://x402.opendata.best/s/doordash-com/openapi.json) |
| Foodora Restaurants Menus and Offers | `foodora-com` | $0.0030 | `POST /s/foodora-com/v1/restaurants`, `POST /s/foodora-com/v1/search` | `foodora_com__restaurants`, `foodora_com__search` | [spec](https://x402.opendata.best/s/foodora-com/openapi.json) |
| Foodpanda Asia Restaurants and Menus | `foodpanda-com` | $0.0030 | `POST /s/foodpanda-com/v1/restaurants`, `POST /s/foodpanda-com/v1/reviews`, `POST /s/foodpanda-com/v1/search` | `foodpanda_com__restaurants`, `foodpanda_com__reviews`, `foodpanda_com__search` | [spec](https://x402.opendata.best/s/foodpanda-com/openapi.json) |
| GrabFood Menus and GrabMart Catalog | `grab-com` | $0.0030 | `POST /s/grab-com/v1/mart`, `POST /s/grab-com/v1/restaurants`, `POST /s/grab-com/v1/search` | `grab_com__mart`, `grab_com__restaurants`, `grab_com__search` | [spec](https://x402.opendata.best/s/grab-com/openapi.json) |
| iFood Brazil Restaurants and Menus | `ifood-com-br` | $0.0030 | `POST /s/ifood-com-br/v1/reviews`, `POST /s/ifood-com-br/v1/search`, `POST /s/ifood-com-br/v1/stores` | `ifood_com_br__reviews`, `ifood_com_br__search`, `ifood_com_br__stores` | [spec](https://x402.opendata.best/s/ifood-com-br/openapi.json) |
| Instacart Grocery Products and Retailers | `instacart-com` | $0.0030 | `POST /s/instacart-com/v1/products`, `POST /s/instacart-com/v1/search` | `instacart_com__products`, `instacart_com__search` | [spec](https://x402.opendata.best/s/instacart-com/openapi.json) |
| Uber Eats Restaurants Menus and Search | `ubereats-com` | $0.0030 | `POST /s/ubereats-com/v1/search`, `POST /s/ubereats-com/v1/stores` | `ubereats_com__search`, `ubereats_com__stores` | [spec](https://x402.opendata.best/s/ubereats-com/openapi.json) |
| Wolt Restaurants Stores and Menus | `wolt-com` | $0.0030 | `POST /s/wolt-com/v1/search`, `POST /s/wolt-com/v1/venues` | `wolt_com__search`, `wolt_com__venues` | [spec](https://x402.opendata.best/s/wolt-com/openapi.json) |

## Events

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| AXS Live Events Venues and Tickets Data | `axs-com` | $0.0030 | `POST /s/axs-com/v1/search` | `axs_com__search` | [spec](https://x402.opendata.best/s/axs-com/openapi.json) |
| SeatGeek Events and Tickets | `seatgeek-com` | $0.0030 | `POST /s/seatgeek-com/v1/discover`, `POST /s/seatgeek-com/v1/events`, `POST /s/seatgeek-com/v1/listings` | `seatgeek_com__discover`, `seatgeek_com__events`, `seatgeek_com__listings` | [spec](https://x402.opendata.best/s/seatgeek-com/openapi.json) |
| StubHub Events Performers and Tickets Data | `stubhub-com` | $0.0030 | `POST /s/stubhub-com/v1/search` | `stubhub_com__search` | [spec](https://x402.opendata.best/s/stubhub-com/openapi.json) |
| Ticketmaster Events Venues and Pricing Data | `ticketmaster-com` | $0.0030 | `POST /s/ticketmaster-com/v1/search` | `ticketmaster_com__search` | [spec](https://x402.opendata.best/s/ticketmaster-com/openapi.json) |

## Data

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| Apartments.com US Rentals Units and Fees | `apartments-com` | $0.0030 | `POST /s/apartments-com/v1/search` | `apartments_com__search` | [spec](https://x402.opendata.best/s/apartments-com/openapi.json) |
| Apple App Store Apps and Reviews | `apps-apple-com` | $0.0030 | `POST /s/apps-apple-com/v1/apps`, `POST /s/apps-apple-com/v1/reviews`, `POST /s/apps-apple-com/v1/search` | `apps_apple_com__apps`, `apps_apple_com__reviews`, `apps_apple_com__search` | [spec](https://x402.opendata.best/s/apps-apple-com/openapi.json) |
| Bayut MENA Property Sale and Rent | `bayut-com` | $0.0030 | `POST /s/bayut-com/v1/search` | `bayut_com__search` | [spec](https://x402.opendata.best/s/bayut-com/openapi.json) |
| Booli Sweden Listings Sold Prices and Agents | `booli-se` | $0.0030 | `POST /s/booli-se/v1/search` | `booli_se__search` | [spec](https://x402.opendata.best/s/booli-se/openapi.json) |
| Daft.ie Ireland Property Sale and Rent | `daft-ie` | $0.0030 | `POST /s/daft-ie/v1/search` | `daft_ie__search` | [spec](https://x402.opendata.best/s/daft-ie/openapi.json) |
| Dot Property Southeast Asia Real Estate | `dotproperty-com` | $0.0030 | `POST /s/dotproperty-com/v1/search` | `dotproperty_com__search` | [spec](https://x402.opendata.best/s/dotproperty-com/openapi.json) |
| Realestate.com.au Australia Property Data | `ealestate-com-au` | $0.0030 | `POST /s/ealestate-com-au/v1/search` | `ealestate_com_au__search` | [spec](https://x402.opendata.best/s/ealestate-com-au/openapi.json) |
| FINN.no Norway Real Estate Listings | `finn-no` | $0.0030 | `POST /s/finn-no/v1/search` | `finn_no__search` | [spec](https://x402.opendata.best/s/finn-no/openapi.json) |
| Funda Netherlands Property Listings | `funda-nl` | $0.0030 | `POST /s/funda-nl/v1/search` | `funda_nl__search` | [spec](https://x402.opendata.best/s/funda-nl/openapi.json) |
| Idealista Spain Italy and Portugal Homes | `idealista-com` | $0.0030 | `POST /s/idealista-com/v1/search` | `idealista_com__search` | [spec](https://x402.opendata.best/s/idealista-com/openapi.json) |
| Immobiliare.it Italy Property Listings | `immobiliare-it` | $0.0030 | `POST /s/immobiliare-it/v1/search` | `immobiliare_it__search` | [spec](https://x402.opendata.best/s/immobiliare-it/openapi.json) |
| ImmoScout24 Germany Austria and Spain | `immobilienscout24-com` | $0.0030 | `POST /s/immobilienscout24-com/v1/search` | `immobilienscout24_com__search` | [spec](https://x402.opendata.best/s/immobilienscout24-com/openapi.json) |
| Metrocuadrado Colombia Real Estate Data | `metrocuadrado-com` | $0.0030 | `POST /s/metrocuadrado-com/v1/search` | `metrocuadrado_com__search` | [spec](https://x402.opendata.best/s/metrocuadrado-com/openapi.json) |
| Naver Land Korea Property Listings | `naver-com` | $0.0030 | `POST /s/naver-com/v1/search` | `naver_com__search` | [spec](https://x402.opendata.best/s/naver-com/openapi.json) |
| 99.co Singapore and Indonesia Property | `ninetynine-co-sg` | $0.0030 | `POST /s/ninetynine-co-sg/v1/search` | `ninetynine_co_sg__search` | [spec](https://x402.opendata.best/s/ninetynine-co-sg/openapi.json) |
| OpenSooq MENA Real Estate Listings | `opensooq-com` | $0.0030 | `POST /s/opensooq-com/v1/search` | `opensooq_com__search` | [spec](https://x402.opendata.best/s/opensooq-com/openapi.json) |
| Otodom Poland Property Listings Data | `otodom-pl` | $0.0030 | `POST /s/otodom-pl/v1/search` | `otodom_pl__search` | [spec](https://x402.opendata.best/s/otodom-pl/openapi.json) |
| Google Play Apps and Reviews | `play-google-com` | $0.0030 | `POST /s/play-google-com/v1/apps`, `POST /s/play-google-com/v1/datasafety`, `POST /s/play-google-com/v1/search` | `play_google_com__apps`, `play_google_com__datasafety`, `play_google_com__search` | [spec](https://x402.opendata.best/s/play-google-com/openapi.json) |
| Properati Colombia Property Listings Data | `properati-com-co` | $0.0030 | `POST /s/properati-com-co/v1/search` | `properati_com_co__search` | [spec](https://x402.opendata.best/s/properati-com-co/openapi.json) |
| Property Finder MENA Listings and Insights | `propertyfinder-ae` | $0.0030 | `POST /s/propertyfinder-ae/v1/search` | `propertyfinder_ae__search` | [spec](https://x402.opendata.best/s/propertyfinder-ae/openapi.json) |
| PropertyGuru Singapore and Malaysia Homes | `propertyguru-com` | $0.0030 | `POST /s/propertyguru-com/v1/search` | `propertyguru_com__search` | [spec](https://x402.opendata.best/s/propertyguru-com/openapi.json) |
| Realtor.com US Homes Sale and Rent | `realtor-com` | $0.0030 | `POST /s/realtor-com/v1/search` | `realtor_com__search` | [spec](https://x402.opendata.best/s/realtor-com/openapi.json) |
| Rightmove UK Property Sale and Rent | `rightmove-com` | $0.0030 | `POST /s/rightmove-com/v1/search` | `rightmove_com__search` | [spec](https://x402.opendata.best/s/rightmove-com/openapi.json) |
| SeLoger France Property Listings Data | `seloger-com` | $0.0030 | `POST /s/seloger-com/v1/search` | `seloger_com__search` | [spec](https://x402.opendata.best/s/seloger-com/openapi.json) |
| SUUMO Japan Property Listings Data | `suumo-com` | $0.0030 | `POST /s/suumo-com/v1/search` | `suumo_com__search` | [spec](https://x402.opendata.best/s/suumo-com/openapi.json) |
| US Building Permits and Licenses Data | `us-permits-licenses` | $0.0020 | `POST /s/us-permits-licenses/v1/search` | `us_permits_licenses__search` | [spec](https://x402.opendata.best/s/us-permits-licenses/openapi.json) |
| Zillow Trulia and HotPads Real Estate | `zillow-com` | $0.0030 | `POST /s/zillow-com/v1/search` | `zillow_com__search` | [spec](https://x402.opendata.best/s/zillow-com/openapi.json) |
| Zoopla UK Listings Sold Prices and Agents | `zoopla-co-uk` | $0.0030 | `POST /s/zoopla-co-uk/v1/search` | `zoopla_co_uk__search` | [spec](https://x402.opendata.best/s/zoopla-co-uk/openapi.json) |
| Zumper US Rentals and Property Listings | `zumper-com` | $0.0030 | `POST /s/zumper-com/v1/search` | `zumper_com__search` | [spec](https://x402.opendata.best/s/zumper-com/openapi.json) |

## Movies

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| IMDb Movies Series and People Data | `imdb-com` | $0.0030 | `POST /s/imdb-com/v1/search` | `imdb_com__search` | [spec](https://x402.opendata.best/s/imdb-com/openapi.json) |

## Entertainment

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| Douban Movies Books and Community Data | `douban-com` | $0.0030 | `POST /s/douban-com/v1/search` | `douban_com__search` | [spec](https://x402.opendata.best/s/douban-com/openapi.json) |

## Social

| Source | Slug | Price / Row | REST Endpoints | MCP Tools | OpenAPI |
|---|---|---:|---|---|---|
| Nextdoor Neighborhoods and Businesses Data | `nextdoor-com` | $0.0030 | `POST /s/nextdoor-com/v1/search` | `nextdoor_com__search` | [spec](https://x402.opendata.best/s/nextdoor-com/openapi.json) |
| Reddit Posts Comments and Subreddits Data | `reddit-com` | $0.0030 | `POST /s/reddit-com/v1/search` | `reddit_com__search` | [spec](https://x402.opendata.best/s/reddit-com/openapi.json) |
| Telegram Public Channels and Posts Data | `telegram-com` | $0.0030 | `POST /s/telegram-com/v1/search` | `telegram_com__search` | [spec](https://x402.opendata.best/s/telegram-com/openapi.json) |
