# Requirements Specification: Dollarama Retail Store Layout

## 1. Project Overview
This document defines the functional and spatial requirements for a standard "New Build" Dollarama retail location. These requirements serve as the logic base for the Floor Plan Generator Agent.

## 2. Site Parameters (Standard Model)
- Total Gross Floor Area (GFA): 10,000 – 12,000 sq. ft.
- Target Sales Floor Area: 80% of GFA.
- Target Back-of-House (BOH): 20% of GFA.
- Ceiling Height (Minimum): 12 ft (Clear to underside of joists).

## 3. Zoning & Adjacencies
### Zone A: Entry/Exit (The Transition)
- Vestibule: Dual automatic sliding doors.
- Cart Corrals: Minimum 20 sq. ft. per 1,000 sq. ft. of sales floor. Must be immediately accessible from the entrance.
- Checkout (FE): Primary "Power Alley" leading to checkouts. High visibility from the entrance for security.

### Zone B: Seasonal (The Flex Space)
- Location: Immediate front-of-store, typically right-hand side upon entry.
- Requirement: High-density gondolas that can be reconfigured or moved for heavy seasonal transitions (Halloween, Christmas, Back to School).

### Zone C: Grocery & Impulse (The Core)
- Food & Snacks: Central to back-center location.
- Drinks/Coolers: Rear perimeter near the stockroom door for easy replenishment.
- Impulse Strips: Checkout lanes must accommodate "last-minute" small-item shelving.

### Zone D: Hardlines & Softlines
- Categories: Party supplies, hardware, kitchenware, toys, stationery, and cleaning supplies.
- Layout: Standard grid pattern (H-Layout) for maximum efficiency and "dwell time."

### Zone E: Back-of-House (BOH)
- Receiving/Stockroom: Rear of the building. Must include a 8'x10' dock door.
- Manager’s Office: Small (approx. 80 sq. ft.) with clear line-of-sight window to the sales floor if possible.
- Staff Breakroom & Washrooms: Located away from the main sales floor entrance.

## 4. Technical Constraints & Standards
### Aisle Dimensions
- Main Arteries (Primary Aisles): 6'0" – 7'0" width.
- Secondary Aisles (Gondola Aisles): 4'6" – 5'0" width.
- ADA Compliance: Minimum 36" clear path throughout, though Dollarama standard is 48" to allow carts to pass.

### Fixture Standards
- Standard Gondola Height: 72" or 84".
- End Caps: Must face primary aisles. 36" or 48" width.
- Checkout Counters: 4 to 6 lanes depending on GFA.

### Adjacency Logic Table
| Department | Must be Near | Must NOT be Near |
|---|---|---|
| Seasonal | Entrance | Stockroom (usually) |
| Grocery | Drinks/Coolers | Cleaning Chemicals |
| Cleaning Supplies | Stockroom Door | Food/Snacks |
| Party/Cards | Stationery | Entrance (high theft risk) |
| Checkouts | Cart Corral | Loading Dock |

## 5. Environmental Requirements
- Lighting: Uniform LED grid (approx. 70-80 foot-candles at floor level).
- Flooring: Polished concrete or vinyl composition tile (VCT) in signature Dollarama Green/Beige pattern.
- Signage: Hanging category signs aligned with aisle centers.

## 6. Target Output for Agent
The Floor Plan Generator Agent should produce:
- A 2D CAD/SVG Layout: Showing all gondolas, walls, and BOH partitions.
- Heatmap Analysis: Predicted traffic flow based on "Power Alley" and "Destination" (e.g., milk/drinks) placement.
- Fixture Count: Total number of 4ft gondola sections and end-caps.
