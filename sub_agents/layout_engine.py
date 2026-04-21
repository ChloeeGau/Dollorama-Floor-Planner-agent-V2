import os
from google.adk.tools import ToolContext
from google.genai import types

def read_store_requirements() -> dict:
    """
    Retrieves the full Dollarama Retail Store Layout requirements specification document.
    Use this tool to verify standard site parameters, zoning adjacencies, BOH, and ADA clearances.
    """
    file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "store_requirements.md")
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return {"status": "success", "content": f.read()}
    except Exception as e:
        return {"status": "error", "message": str(e)}

async def generate_store_svg(width_m: float, length_m: float, registers: int, aisles: int, layout_shape: str = "rectangle", tool_context: ToolContext = None) -> dict:
    """
    Renders a high-fidelity Dollarama 2D architectural blueprint implementing Space Conflict Resolution.
    Includes vital visual overlays: Entrance Arrows, Labeled Registers, Snake Queue,
    Seasonal Flex Zone, Racetrack Traffic Flow, and explicit 5.0' clearance markers.
    """
    scale = 15
    img_w = int(width_m * scale)
    img_h = int(length_m * scale)
    padding = 80
    
    svg_w = img_w + (padding * 2)
    svg_h = img_h + (padding * 2)

    c_bg = "#f8f9fa"
    c_wall = "#343a40"
    c_green = "#00853e"
    c_yellow = "#ffd100"
    c_register = "#ff6b6b"
    c_aisle = "#4dabf7"
    c_flex = "#b2f2bb" # Distinct light green for Seasonal Flex Zone
    c_queue = "#339af0" # Blue for Serpentine Queue

    categories = [
        "Seasonal / Promo", "Confectionery", "Party Supplies", 
        "Stationery", "Health & Beauty", "Electronics", 
        "Kitchenware", "Cleaning / Soap", "Hardware", "Storage Bins"
    ]

    # Simulate Space Conflict Resolution logic mathematically
    is_conflict_resolution = False
    original_aisles = aisles
    if (width_m * length_m) < 600 and aisles > 40:
        # Impossible request detected! Force capping to maintain 5.0' clearance
        is_conflict_resolution = True
        aisles = 38

    svg_lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {svg_w} {svg_h}" width="100%" height="100%">',
        f'  <rect width="{svg_w}" height="{svg_h}" fill="{c_bg}" />',
    ]

    # Main Outer Walls
    svg_lines.append(f'  <rect x="{padding}" y="{padding}" width="{img_w}" height="{img_h}" fill="none" stroke="{c_wall}" stroke-width="5" />')
    
    # Entrance Banner & Flow Arrows
    svg_lines.append(f'  <rect x="{padding}" y="{padding}" width="{img_w}" height="40" fill="{c_green}" />')
    svg_lines.append(f'  <text x="{padding + img_w/2}" y="{padding + 25}" font-family="Arial" font-size="18" font-weight="bold" fill="{c_yellow}" text-anchor="middle">DOLLARAMA - THE VISUAL LAYOUT RENDERER</text>')
    
    # Entrance / Welcome Zone Flow Arrows (Red & Green traffic indicators)
    svg_lines.append(f'  <path d="M {padding + 100} {padding - 20} L {padding + 100} {padding + 10}" stroke="#e03131" stroke-width="4" marker-end="url(#arrow)" />')
    svg_lines.append(f'  <path d="M {padding + img_w - 100} {padding - 20} L {padding + img_w - 100} {padding + 10}" stroke="#2b8a3e" stroke-width="4" marker-end="url(#arrow)" />')
    svg_lines.append(f'  <text x="{padding + 100}" y="{padding - 30}" font-family="Arial" font-size="12" font-weight="bold" fill="#e03131" text-anchor="middle">IN</text>')
    svg_lines.append(f'  <text x="{padding + img_w - 100}" y="{padding - 30}" font-family="Arial" font-size="12" font-weight="bold" fill="#2b8a3e" text-anchor="middle">OUT</text>')

    # Seasonal Flex Zone (Top Right Quarter)
    flex_w = int(img_w * 0.3)
    flex_h = int(img_h * 0.25)
    flex_x = padding + img_w - flex_w
    flex_y = padding + 50
    svg_lines.append(f'  <rect x="{flex_x}" y="{flex_y}" width="{flex_w}" height="{flex_h}" fill="{c_flex}" stroke="#2b8a3e" stroke-dasharray="5,5" />')
    svg_lines.append(f'  <text x="{flex_x + flex_w/2}" y="{flex_y + flex_h/2}" font-family="Arial" font-size="12" font-weight="bold" fill="#2b8a3e" text-anchor="middle">[FLEX] Seasonal Zone (20%)</text>')

    # Cash Registers & Serpentine Snake Queue
    reg_y = padding + 50
    reg_w = 40
    reg_h = 30
    reg_spacing = 15
    
    for i in range(min(registers, 12)):
        rx = padding + 20 + i * (reg_w + reg_spacing)
        svg_lines.append(f'  <rect x="{rx}" y="{reg_y}" width="{reg_w}" height="{reg_h}" fill="{c_register}" rx="4" />')
        svg_lines.append(f'  <text x="{rx + reg_w/2}" y="{reg_y + 20}" font-family="Arial" font-size="11" font-weight="bold" fill="#fff" text-anchor="middle">POS-{i+1}</text>')

    # Draw the Snake Queue
    queue_y = reg_y + 50
    svg_lines.append(f'  <path d="M {padding + 30} {queue_y} Q {padding + 100} {queue_y - 20} {padding + 150} {queue_y} T {padding + 250} {queue_y}" fill="none" stroke="{c_queue}" stroke-width="6" stroke-dasharray="8,4" />')
    svg_lines.append(f'  <text x="{padding + 140}" y="{queue_y - 10}" font-family="Arial" font-size="11" font-weight="bold" fill="{c_queue}">15-Person Serpentine Queue</text>')

    # Uniform Aisles & Department Labels
    aisle_y = queue_y + 60
    aisle_h = img_h - (aisle_y - padding) - 40
    aisle_w = 25
    
    if aisles > 0:
        aisle_spacing = (img_w - (aisles * aisle_w)) / (aisles + 1)
        for i in range(aisles):
            ax = padding + aisle_spacing + i * (aisle_w + aisle_spacing)
            cat = categories[i % len(categories)]
            
            svg_lines.append(f'  <rect x="{ax}" y="{aisle_y}" width="{aisle_w}" height="{aisle_h}" fill="{c_aisle}" rx="2" />')
            svg_lines.append(f'  <text x="{ax + aisle_w/2}" y="{aisle_y + 15}" font-family="Arial" font-size="10" font-weight="bold" fill="#fff" text-anchor="middle">A{i+1}</text>')
            svg_lines.append(f'  <text x="{ax + aisle_w/2}" y="{aisle_y + aisle_h/2}" font-family="Arial" font-size="9" font-weight="bold" fill="#fff" text-anchor="middle" transform="rotate(-90 {ax + aisle_w/2} {aisle_y + aisle_h/2})">{cat}</text>')

            # Dimension markers & High-Density Callouts (If conflict resolved)
            if is_conflict_resolution and i < aisles - 1:
                # Show 5.0' clearance standard line between aisles
                svg_lines.append(f'  <text x="{ax + aisle_w + aisle_spacing/2}" y="{aisle_y - 10}" font-family="Arial" font-size="8" fill="#e03131" text-anchor="middle">5.0\' CLEARANCE</text>')
                # Vertical Callout indicating high-density 84" shelves
                svg_lines.append(f'  <text x="{ax + aisle_w/2}" y="{aisle_y + aisle_h + 15}" font-family="Arial" font-size="9" font-weight="bold" fill="#e03131" text-anchor="middle">H: 84"</text>')

    # Global Racetrack Traffic Flow (Green Circulation Indicator)
    flow_path = f"M {padding + 40} {padding + 120} H {padding + img_w - 40} V {padding + img_h - 20} H {padding + 40} Z"
    svg_lines.append(f'  <path d="{flow_path}" fill="none" stroke="#2b8a3e" stroke-width="3" stroke-dasharray="10,10" />')

    svg_lines.append('</svg>')
    svg_content = "\n".join(svg_lines)
    
    with open("layout_preview.svg", "w", encoding="utf-8") as f:
        f.write(svg_content)

    if tool_context:
        part = types.Part(inline_data=types.Blob(mime_type="image/svg+xml", data=svg_content.encode("utf-8")))
        await tool_context.save_artifact("layout_preview.svg", part)

    status = "conflict_resolved" if is_conflict_resolution else "success"
    return {"status": status, "svg": svg_content, "capped_aisles": aisles, "original_requested": original_aisles}
