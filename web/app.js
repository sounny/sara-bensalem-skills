// Sara Bensalem Skills — Minimalist Studio Monochrome Engine & Interactive Canvas

const MCP_SNIPPETS = {
  claude: `{
  "mcpServers": {
    "sara-bensalem-skills": {
      "command": "python",
      "args": ["path/to/sara-bensalem-skills/mcp-server/server.py"]
    }
  }
}`,
  cursor: `{
  "mcpServers": {
    "sara-bensalem-skills": {
      "command": "python",
      "args": ["path/to/sara-bensalem-skills/mcp-server/server.py"]
    }
  }
}`,
  antigravity: `# Native Antigravity / Cursor Skills:
# 1. 1:20 Wall Section & Glaser Hygrothermal Dew Point:
python skills/constructive-detail/scripts/wall_section_builder.py --assembly granite_hemp

# 2. 1:100 Spatial Anatomy & PMR Accessibility Plan:
python skills/spatial-anatomy/scripts/plan_compliance_engine.py --door 900 --vestibule 1500

# 3. Bioclimatic Flows & Solar Overhang Vectors:
python skills/bioclimatic-flows/scripts/bioclimatic_calculator.py --zone temperate_strasbourg

# 4. Socratic Crit & 100-Point Design Grilling:
python skills/grill-my-design/engine/cli.py --text "project description" --interactive

# 5. Spatial Stitch 16:9 Vector Monograph Spreads:
python skills/spatial-stitch/scripts/spatial_stitch.py generate --archetype THE_CONSTRUCTIVE_PROOF`,
  cli: `# Quick CLI Execution Across the Suite:
git clone https://github.com/sounny/sara-bensalem-skills.git
cd sara-bensalem-skills

# 1:20 Wall Section with Glaser Condensation Analysis:
python skills/constructive-detail/scripts/wall_section_builder.py --assembly alpine_monocoque --output wall.svg

# Socratic Jury Grilling:
python skills/grill-my-design/engine/cli.py --text "My project details..."`
};

// Specifications for Tectonic Assemblies
const TECTONIC_SPECS = {
  all: {
    title: "Complete 1:20 Wall Envelope Assembly",
    thickness: "Total Envelope: 340 mm",
    lambda: "Composite Assembly",
    uvalue: "0.18 W/m²K (Passivhaus Standard)",
    acoustic: "54 dB (Flanking Protected)",
    carbon: "-32 kgCO₂e/m² (Net Carbon Sink)",
    vapor: "Vapor Open (Breathable μ = 5-10)"
  },
  granite: {
    title: "01 Breton Granite Ashlar",
    thickness: "Thickness: 180 mm",
    lambda: "2.10 W/m·K (High Thermal Mass)",
    uvalue: "Exterior Rainscreen & Weather Barrier",
    acoustic: "48 dB Airborne Attenuation",
    carbon: "12 kgCO₂e/m² (Local Quarry Provenance)",
    vapor: "Vapor Open Mortar Joints (Lime NHL 3.5)"
  },
  hemp: {
    title: "02 Lime-Hemp Biotamping",
    thickness: "Thickness: 140 mm",
    lambda: "0.076 W/m·K (Hygrothermal Monolith)",
    uvalue: "0.22 W/m²K (Core Insulation)",
    acoustic: "44 dB Absorption Coefficient",
    carbon: "-45 kgCO₂e/m² (Carbon Negative)",
    vapor: "Breathable Capillary Active (μ = 5.0)"
  },
  break: {
    title: "03 Thermal Break & EPDM Flashing",
    thickness: "Thickness: 20 mm Continuous Barrier",
    lambda: "0.031 W/m·K (Structural Thermal Decoupler)",
    uvalue: "Eliminates Cantilever Thermal Bridging",
    acoustic: "Vibration Isolating Decoupler",
    carbon: "4 kgCO₂e/m² (Recycled EPDM Polymer)",
    vapor: "Airtight Capillary Barrier (Sd >= 1500m)"
  },
  timber: {
    title: "04 Oak Glulam Post & Beam",
    thickness: "Dimensions: 160 mm x 280 mm",
    lambda: "0.13 W/m·K (Mass Timber Structure)",
    uvalue: "Structural Frame & Lintels",
    acoustic: "Low Resonant Flanking Transfer",
    carbon: "-68 kgCO₂e/m³ (PEFC Certified French Oak)",
    vapor: "Hygroscopic Moisture Buffering"
  },
  glazing: {
    title: "05 Triple Glazed Timber-Alu Envelope",
    thickness: "Thickness: 48 mm (4-18-4-18-4 Argon)",
    lambda: "Uw = 0.78 W/m²K (Triple Low-E)",
    uvalue: "g = 0.52 (Optimal Passive Solar Gain)",
    acoustic: "Rw = 42 dB Acoustic Laminated",
    carbon: "18 kgCO₂e/m²",
    vapor: "Continuous Warm-Edge Perimeter Seal"
  }
};

// Generates SVG Monograph Spreads with Dynamic Swiss Columns
function generateSpreadSVG(cols = 12) {
  let gridRects = '';
  const totalWidth = 1792;
  const startX = 64;
  const colWidth = (totalWidth - (cols - 1) * 16) / cols;

  for (let i = 0; i < cols; i++) {
    const x = startX + i * (colWidth + 16);
    gridRects += `<rect x="${x.toFixed(1)}" y="64" width="${colWidth.toFixed(1)}" height="952" fill="#F8F8F5" stroke="#E8E5DC" stroke-dasharray="2 4" />
`;
  }

  return `<svg viewBox="0 0 1920 1080" width="100%" height="100%" style="background:#FFFFFF; font-family:Inter, sans-serif;">
  <!-- Grid Layer (Architectural Drafting Hairlines) -->
  <g id="preview-grid-cols" opacity="0.45">
    ${gridRects}
  </g>
  <g id="preview-grid-margins">
    <rect x="64" y="64" width="1792" height="952" fill="none" stroke="#111110" stroke-width="1" stroke-opacity="0.25" />
    <circle cx="64" cy="64" r="2.5" fill="#111110" />
    <circle cx="1856" cy="64" r="2.5" fill="#111110" />
    <circle cx="64" cy="1016" r="2.5" fill="#111110" />
    <circle cx="1856" cy="1016" r="2.5" fill="#111110" />
  </g>

  <!-- Folio Header -->
  <text x="64" y="48" font-family="'JetBrains Mono', monospace" font-size="11" fill="#55544E" letter-spacing="1">PROJECT MONOGRAPH: MAISON BRETONNE ADAPTIVE REUSE</text>
  <text x="1856" y="48" font-family="'JetBrains Mono', monospace" font-size="11" fill="#111110" font-weight="700" text-anchor="end">ACT 4 // CONSTRUCTIVE PROOF (1:20)</text>
  <line x1="64" y1="64" x2="1856" y2="64" stroke="#E8E5DC" stroke-width="1" />

  <!-- Left Technical Column: Material Callouts -->
  <g transform="translate(64, 120)">
    <text x="0" y="28" font-size="24" font-weight="800" fill="#111110">1:20 Wall Section Detail</text>
    <text x="0" y="52" font-family="'JetBrains Mono', monospace" font-size="11" fill="#55544E">SCALE 1:20 @ A3 // DIMENSIONS IN MM // STRASBOURG ATELIER</text>

    <!-- Callout 01 -->
    <g class="tectonic-callout" data-layer="granite" transform="translate(0, 84)" cursor="pointer">
      <rect x="0" y="0" width="24" height="24" fill="#111110" />
      <text x="12" y="16" font-family="'JetBrains Mono', monospace" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">01</text>
      <text x="36" y="12" font-size="13" font-weight="700" fill="#111110">Breton Granite Ashlar (180mm)</text>
      <text x="36" y="28" font-size="11" fill="#55544E">Consolidated lime mortar joints, exterior breathability</text>
    </g>

    <!-- Callout 02 -->
    <g class="tectonic-callout" data-layer="hemp" transform="translate(0, 144)" cursor="pointer">
      <rect x="0" y="0" width="24" height="24" fill="#55544E" />
      <text x="12" y="16" font-family="'JetBrains Mono', monospace" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">02</text>
      <text x="36" y="12" font-size="13" font-weight="700" fill="#111110">Lime-Hemp Biotamping (140mm)</text>
      <text x="36" y="28" font-size="11" fill="#55544E">Hygrothermal monolithic insulation, λ = 0.076 W/m·K</text>
    </g>

    <!-- Callout 03 -->
    <g class="tectonic-callout" data-layer="break" transform="translate(0, 204)" cursor="pointer">
      <rect x="0" y="0" width="24" height="24" fill="#111110" />
      <text x="12" y="16" font-family="'JetBrains Mono', monospace" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">03</text>
      <text x="36" y="12" font-size="13" font-weight="700" fill="#111110">Thermal Break & EPDM Flashing</text>
      <text x="36" y="28" font-size="11" fill="#55544E">Continuous capillary moisture seal at plinth threshold</text>
    </g>

    <!-- Callout 04 -->
    <g class="tectonic-callout" data-layer="timber" transform="translate(0, 264)" cursor="pointer">
      <rect x="0" y="0" width="24" height="24" fill="#55544E" />
      <text x="12" y="16" font-family="'JetBrains Mono', monospace" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">04</text>
      <text x="36" y="12" font-size="13" font-weight="700" fill="#111110">Oak Glulam Post & Beam (160x280)</text>
      <text x="36" y="28" font-size="11" fill="#55544E">Concealed steel plate flitch connector w/ dowels</text>
    </g>

    <g transform="translate(0, 680)">
      <rect x="0" y="0" width="560" height="120" fill="#F8F8F5" stroke="#E8E5DC" />
      <text x="16" y="28" font-family="'JetBrains Mono', monospace" font-size="11" font-weight="bold" fill="#111110">CONSTRUCTIVE PROOF GUARANTEE</text>
      <text x="16" y="48" font-size="12" fill="#111110">Individual Line-Item Work: Envelope detailing &</text>
      <text x="16" y="66" font-size="12" fill="#111110">construction administration documentation.</text>
      <text x="16" y="94" font-family="'JetBrains Mono', monospace" font-size="10" fill="#55544E">ANTI-RENDER-TRAP COMPLIANT • 100% BUILDABLE</text>
    </g>
  </g>

  <!-- Right Technical Canvas: 1:20 Detailing -->
  <g transform="translate(680, 120)">
    <rect x="0" y="0" width="1176" height="820" fill="#FFFFFF" stroke="#E8E5DC" stroke-width="1" />
    
    <!-- Floor Slab & Foundation Plinth -->
    <rect id="layer-slab" class="tectonic-layer" x="180" y="520" width="860" height="130" fill="#F4F4F0" stroke="#111110" stroke-width="2" />
    <line x1="190" y1="560" x2="1030" y2="560" stroke="#84827A" stroke-width="1" stroke-dasharray="8 6" />
    <line x1="190" y1="620" x2="1030" y2="620" stroke="#84827A" stroke-width="1" stroke-dasharray="8 6" />

    <!-- 01 Breton Granite Ashlar -->
    <g id="layer-granite" class="tectonic-layer">
      <rect x="180" y="40" width="180" height="480" fill="#EAEAE5" stroke="#111110" stroke-width="2" />
      <line x1="180" y1="120" x2="360" y2="120" stroke="#111110" stroke-width="1" />
      <line x1="180" y1="200" x2="360" y2="200" stroke="#111110" stroke-width="1" />
      <line x1="180" y1="280" x2="360" y2="280" stroke="#111110" stroke-width="1" />
      <line x1="180" y1="360" x2="360" y2="360" stroke="#111110" stroke-width="1" />
      <line x1="180" y1="440" x2="360" y2="440" stroke="#111110" stroke-width="1" />
    </g>

    <!-- 02 Lime-Hemp Biotamping -->
    <g id="layer-hemp" class="tectonic-layer">
      <rect x="360" y="40" width="120" height="480" fill="#F8F8F5" stroke="#111110" stroke-width="1.5" stroke-dasharray="4 2" />
    </g>

    <!-- 03 Thermal Break & EPDM -->
    <g id="layer-break" class="tectonic-layer">
      <rect x="480" y="40" width="20" height="480" fill="#DDD9D0" stroke="#111110" stroke-width="1.5" />
      <line x1="480" y1="520" x2="500" y2="520" stroke="#111110" stroke-width="3" />
    </g>

    <!-- 04 Oak Glulam Framing -->
    <g id="layer-timber" class="tectonic-layer">
      <rect x="500" y="40" width="140" height="480" fill="#F3F0E8" stroke="#111110" stroke-width="2" />
      <line x1="500" y1="40" x2="640" y2="520" stroke="#DDD9D0" stroke-width="1" />
      <line x1="640" y1="40" x2="500" y2="520" stroke="#DDD9D0" stroke-width="1" />
    </g>

    <!-- 05 Triple Glazed Timber-Alu Envelope -->
    <g id="layer-glazing" class="tectonic-layer">
      <rect x="640" y="160" width="400" height="260" fill="#F8F8F5" stroke="#111110" stroke-width="2" />
      <line x1="640" y1="290" x2="1040" y2="290" stroke="#111110" stroke-width="1.5" />
      <text x="840" y="278" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="bold" fill="#111110" text-anchor="middle">TRIPLE GLAZED TIMBER-ALU // Uw = 0.78 W/m²K</text>
    </g>

    <!-- Dimension Strings -->
    <g stroke="#111110" stroke-width="1.25">
      <line x1="120" y1="40" x2="120" y2="520" />
      <line x1="108" y1="40" x2="132" y2="40" />
      <line x1="108" y1="520" x2="132" y2="520" />
      <line x1="112" y1="44" x2="128" y2="36" stroke-width="2" />
      <line x1="112" y1="524" x2="128" y2="516" stroke-width="2" />
    </g>
    <text x="100" y="290" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="bold" fill="#111110" text-anchor="middle" transform="rotate(-90 100 290)">4800 MM CLEARANCE</text>

    <g stroke="#111110" stroke-width="1.25">
      <line x1="180" y1="18" x2="500" y2="18" />
      <line x1="180" y1="8" x2="180" y2="28" />
      <line x1="500" y1="8" x2="500" y2="28" />
      <line x1="176" y1="22" x2="184" y2="14" stroke-width="2" />
      <line x1="496" y1="22" x2="504" y2="14" stroke-width="2" />
    </g>
    <text x="340" y="12" font-family="'JetBrains Mono', monospace" font-size="11" font-weight="bold" fill="#111110" text-anchor="middle">320 MM COMPOSITE ENVELOPE</text>
  </g>

  <!-- Folio Footer -->
  <line x1="64" y1="1008" x2="1856" y2="1008" stroke="#E8E5DC" stroke-width="1" />
  <text x="64" y="1034" font-family="'JetBrains Mono', monospace" font-size="11" fill="#55544E">LEAD ARCHITECT: SARA BENSALEM • 48°35'05"N 07°45'02"E</text>
  <text x="960" y="1034" font-family="'JetBrains Mono', monospace" font-size="11" fill="#55544E" text-anchor="middle">WORK RIGHTS: EU CITIZEN // ZERO VISA SPONSORSHIP REQUIRED</text>
  <text x="1856" y="1034" font-family="'JetBrains Mono', monospace" font-size="12" font-weight="bold" fill="#111110" text-anchor="end">SPREAD 04</text>
</svg>`;
}

// Preset submissions for Grill My Design
const GRILL_PRESETS = {
  artdeco: "A 36-story Art Deco commercial tower featuring stepped ziggurat setbacks, vertical limestone piers, stylized satin brass chevron spandrels, and a 1:20 wall section detailing terrace waterproofing and structural thermal breaks.",
  beauxarts: "A grand Beaux-Arts municipal library with a clear axial parti pris, an experiential marche leading to a monumental coffered rotunda, and symmetrical egress corridors flanking the main reading room.",
  artnouveau: "An Art Nouveau artist atelier featuring organic whiplash curves (coup de fouet), structural wrought-iron columns with R60 intumescent fireproofing, biomorphic stained glass skylights, and custom cast brass ironmongery.",
  neoclassic: "A Neoclassical justice hall defined by a monumental octastyle Corinthian portico, tripartite elevation hierarchy, rusticated granite plinth, and flush-grade PMR accessibility discreetly integrated into the base.",

  alula: "The Memory of Air: A conceptual fragrance dinner experience within the desert canyons of Al-’Ula. A dialectic of contrasts: raw prehistoric rock vs deep petrol-blue draped chambers, mirror-polished stainless steel reflection banquet dissolving into the desert, atomized scent mist, and French crystal chandeliers in open night air.",
  indic: "Aayojan 2047 Master of Education & Cognitive Space: A 100-year institutional knowledge ecosystem rooted in Indic spatial systems and the Vāstu-Purusha mandala. Featuring stereotomic Jaipur sandstone massing, deep shaded colonnades, passive courtyard microclimates, porous jali ventilation screens, and a multi-level perception continuum linking mind, space, and form.",
  deconstruct: "A contemporary performing arts pavilion featuring non-rectilinear fractured titanium roof planes, an expressive 18-meter cantilevered observation deck with structural steel moment frames, non-Euclidean glazed fissures, and zero visible intermediate columns.",
  wabisabi: "A minimalist meditation tea pavilion set in a moss courtyard, featuring charred shou sugi ban cedar cladding, hand-troweled acoustic washi lime plaster walls, 5mm negative shadow reveals (joint creux) at the plinth, and concealed mortise-and-tenon oak framing.", 
  brutalist: "A monumental Brutalist civic archive featuring in-situ board-marked concrete (béton brut), exposed tie-rod holes, stereotomic massing, deep shadow brise-soleil, and a 1:20 constructive wall section with structural thermal breaks.",
  phenomenological: "A thermal bathhouse carved into alpine granite, featuring 1:5 shadow reveals (joint creux) between cleft stone and cedar, raking clerestory daylight, multi-sensory acoustic damping, and verified 1500mm PMR accessibility.",
  timber: "A contemporary timber cultural pavilion governed by a 12-column Swiss grid, featuring cantilevered oak glulam rafters, lime-hemp biotamping walls, and RE2020 net-negative embodied carbon.",
  render: "A luxury private villa in the hills documented through photorealistic Lumion and Midjourney renders, highlighting atmospheric sunset lighting, mood boards, and textured materiality."
};

// Reliable clipboard copy: prefers the async Clipboard API and falls back to a
// temporary off-screen <textarea> + execCommand('copy') when it is unavailable
// or denied (e.g. insecure HTTP preview, sandboxed iframe, strict permissions).
function copyTextToClipboard(text) {
  const value = text == null ? '' : String(text);
  const fallbackCopy = () => new Promise((resolve, reject) => {
    let textarea = null;
    try {
      textarea = document.createElement('textarea');
      textarea.value = value;
      textarea.setAttribute('readonly', '');
      textarea.setAttribute('aria-hidden', 'true');
      textarea.style.position = 'fixed';
      textarea.style.top = '0';
      textarea.style.left = '-9999px';
      textarea.style.opacity = '0';
      document.body.appendChild(textarea);
      textarea.select();
      textarea.setSelectionRange(0, value.length);
      const ok = document.execCommand('copy');
      document.body.removeChild(textarea);
      textarea = null;
      if (ok) resolve();
      else reject(new Error('Clipboard copy failed'));
    } catch (err) {
      if (textarea && textarea.parentNode) textarea.parentNode.removeChild(textarea);
      reject(err);
    }
  });
  if (navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
    return navigator.clipboard.writeText(value).catch(() => fallbackCopy());
  }
  return fallbackCopy();
}

document.addEventListener('DOMContentLoaded', () => {

  // 1. MISTRAL / ANTIGRAVITY ANIMATED DRAFTING CANVAS & CLICK-TO-DRAFT
  const canvas = document.getElementById('drafting-canvas');

  if (canvas) {
    const ctx = canvas.getContext('2d');
    let width = canvas.width = canvas.parentElement.clientWidth;
    let height = canvas.height = canvas.parentElement.clientHeight;

    window.addEventListener('resize', () => {
      width = canvas.width = canvas.parentElement.clientWidth;
      height = canvas.height = canvas.parentElement.clientHeight;
    });

    // Particle nodes simulating architectural drafting vertices
    const particleCount = Math.min(50, Math.floor(width / 24));
    const particles = [];
    for (let i = 0; i < particleCount; i++) {
      particles.push({
        x: Math.random() * width,
        y: Math.random() * height,
        vx: (Math.random() - 0.5) * 0.4,
        vy: (Math.random() - 0.5) * 0.4,
        size: Math.random() > 0.8 ? 2.5 : 1.5,
        type: Math.random() > 0.7 ? 'cross' : 'dot'
      });
    }

    // User-placed drafting nodes (Click-to-Draft feature)
    const userAnchors = [];
    canvas.parentElement.addEventListener('click', (e) => {
      if (e.target !== canvas) return;
      const rect = canvas.getBoundingClientRect();
      const clickX = e.clientX - rect.left;
      const clickY = e.clientY - rect.top;
      userAnchors.push({ x: clickX, y: clickY, time: Date.now() });
      if (userAnchors.length > 8) userAnchors.shift();
    });

    let mouseX = -1000;
    let mouseY = -1000;

    canvas.parentElement.addEventListener('mousemove', (e) => {
      const rect = canvas.getBoundingClientRect();
      mouseX = e.clientX - rect.left;
      mouseY = e.clientY - rect.top;
    });

    canvas.parentElement.addEventListener('mouseleave', () => {
      mouseX = -1000;
      mouseY = -1000;
    });

    // 60FPS animation loop
    function renderCanvas() {
      ctx.clearRect(0, 0, width, height);

      // Subtle architectural drafting grid dots
      ctx.fillStyle = 'rgba(20, 20, 18, 0.035)';
      const step = 48;
      for (let x = 0; x < width; x += step) {
        for (let y = 0; y < height; y += step) {
          ctx.fillRect(x, y, 1, 1);
        }
      }

      // Draw user placed anchors
      for (let k = 0; k < userAnchors.length; k++) {
        const a1 = userAnchors[k];
        ctx.strokeStyle = 'rgba(22, 22, 21, 0.7)';
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.arc(a1.x, a1.y, 4, 0, Math.PI * 2);
        ctx.stroke();

        if (k > 0) {
          const a0 = userAnchors[k - 1];
          ctx.beginPath();
          ctx.moveTo(a0.x, a0.y);
          ctx.lineTo(a1.x, a1.y);
          ctx.strokeStyle = 'rgba(22, 22, 21, 0.35)';
          ctx.setLineDash([4, 4]);
          ctx.stroke();
          ctx.setLineDash([]);
        }
      }

      // Draw floating drafting vertices
      for (let i = 0; i < particles.length; i++) {
        const p1 = particles[i];

        p1.x += p1.vx;
        p1.y += p1.vy;
        if (p1.x < 0 || p1.x > width) p1.vx *= -1;
        if (p1.y < 0 || p1.y > height) p1.vy *= -1;

        // Interactive mouse repulsion & drafting snap hairlines
        const dxMouse = mouseX - p1.x;
        const dyMouse = mouseY - p1.y;
        const distMouse = Math.sqrt(dxMouse * dxMouse + dyMouse * dyMouse);
        if (distMouse < 150) {
          ctx.beginPath();
          ctx.moveTo(p1.x, p1.y);
          ctx.lineTo(mouseX, mouseY);
          ctx.strokeStyle = `rgba(22, 22, 21, ${0.18 * (1 - distMouse / 150)})`;
          ctx.lineWidth = 0.75;
          ctx.setLineDash([2, 2]);
          ctx.stroke();
          ctx.setLineDash([]);
        }

        // Draw node
        ctx.fillStyle = 'rgba(22, 22, 21, 0.35)';
        if (p1.type === 'cross') {
          ctx.strokeStyle = 'rgba(22, 22, 21, 0.4)';
          ctx.lineWidth = 0.8;
          ctx.beginPath();
          ctx.moveTo(p1.x - 3, p1.y);
          ctx.lineTo(p1.x + 3, p1.y);
          ctx.moveTo(p1.x, p1.y - 3);
          ctx.lineTo(p1.x, p1.y + 3);
          ctx.stroke();
        } else {
          ctx.beginPath();
          ctx.arc(p1.x, p1.y, p1.size, 0, Math.PI * 2);
          ctx.fill();
        }

        // Connect nearby particles
        for (let j = i + 1; j < particles.length; j++) {
          const p2 = particles[j];
          const dx = p1.x - p2.x;
          const dy = p1.y - p2.y;
          const dist = Math.sqrt(dx * dx + dy * dy);
          if (dist < 90) {
            ctx.beginPath();
            ctx.moveTo(p1.x, p1.y);
            ctx.lineTo(p2.x, p2.y);
            ctx.strokeStyle = `rgba(22, 22, 21, ${0.08 * (1 - dist / 90)})`;
            ctx.lineWidth = 0.5;
            ctx.stroke();
          }
        }
      }

      requestAnimationFrame(renderCanvas);
    }
    renderCanvas();
  }

  // 2. INSTALL SNIPPETS TABS
  const codeEl = document.getElementById('code-display');
  const copyBtn = document.getElementById('copy-snippet-btn');
  const copyLabel = document.getElementById('copy-label');
  const tabs = document.querySelectorAll('.install-tab');

  function setSnippet(key) {
    if (!codeEl) return;
    codeEl.textContent = MCP_SNIPPETS[key] || MCP_SNIPPETS.claude;
  }
  setSnippet('claude');

  tabs.forEach(tab => {
    tab.addEventListener('click', () => {
      tabs.forEach(t => {
        t.className = "install-tab px-3.5 py-1.5 rounded-lg bg-studio-subtle text-studio-textSecondary hover:text-studio-textPrimary hover:bg-studio-borderLight transition";
      });
      tab.className = "install-tab active px-3.5 py-1.5 rounded-lg bg-studio-graphite text-white font-bold transition shadow-xs";
      setSnippet(tab.getAttribute('data-target'));
    });
  });

  if (copyBtn) {
    copyBtn.addEventListener('click', () => {
      if (!codeEl) return;
      copyTextToClipboard(codeEl.textContent).then(() => {
        copyLabel.textContent = "Copied!";
        copyBtn.className = "px-4 py-2 rounded-lg bg-stone-700 text-white font-mono font-bold text-xs transition flex items-center gap-2 self-start sm:self-auto";
        setTimeout(() => {
          copyLabel.textContent = "Copy Snippet";
          copyBtn.className = "px-4 py-2 rounded-lg bg-studio-graphite hover:bg-black text-white font-mono font-bold text-xs transition flex items-center gap-2 self-start sm:self-auto shadow-xs";
        }, 2000);
      }).catch(() => {});
    });
  }

  // 3. INTERACTIVE 1:20 EXPLORER & SWISS GRID CONTROLS
  const previewCanvas = document.getElementById('preview-canvas');
  const toggleGridBtn = document.getElementById('toggle-grid-btn');
  const downloadSvgBtn = document.getElementById('download-svg-btn');
  const gridModeBtns = document.querySelectorAll('.grid-mode-btn');
  const layerChips = document.querySelectorAll('.layer-chip');

  let currentCols = 12;
  let gridVisible = true;

  function renderSpread(cols = 12) {
    if (!previewCanvas) return;
    previewCanvas.innerHTML = generateSpreadSVG(cols);
    attachLayerEventListeners();
  }
  renderSpread(12);

  gridModeBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      gridModeBtns.forEach(b => {
        b.className = "grid-mode-btn px-2.5 py-1 rounded text-studio-textSecondary hover:text-studio-textPrimary font-medium transition";
      });
      btn.className = "grid-mode-btn active px-2.5 py-1 rounded bg-studio-graphite text-white font-bold transition shadow-2xs";
      currentCols = parseInt(btn.getAttribute('data-cols'), 10) || 12;
      renderSpread(currentCols);
    });
  });

  if (toggleGridBtn) {
    toggleGridBtn.addEventListener('click', () => {
      gridVisible = !gridVisible;
      const cols = previewCanvas.querySelector('#preview-grid-cols');
      const margins = previewCanvas.querySelector('#preview-grid-margins');
      if (cols) cols.style.display = gridVisible ? 'block' : 'none';
      if (margins) margins.style.display = gridVisible ? 'block' : 'none';
      const label = document.getElementById('grid-btn-label');
      if (label) label.textContent = gridVisible ? "Hide Swiss Grid" : "Show Swiss Grid";
    });
  }

  if (downloadSvgBtn) {
    downloadSvgBtn.addEventListener('click', () => {
      const svgData = generateSpreadSVG(currentCols);
      const blob = new Blob([svgData], { type: "image/svg+xml;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `sara_bensalem_1_20_wall_section_${currentCols}col.svg`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    });
  }

  // Spec card elements
  const specTitle = document.getElementById('spec-title');
  const specThick = document.getElementById('spec-thickness');
  const specLambda = document.getElementById('spec-lambda');
  const specU = document.getElementById('spec-uvalue');
  const specAcoustic = document.getElementById('spec-acoustic');
  const specCarbon = document.getElementById('spec-carbon');
  const specVapor = document.getElementById('spec-vapor');

  function updateSpec(key) {
    const s = TECTONIC_SPECS[key] || TECTONIC_SPECS.all;
    if (specTitle) specTitle.textContent = s.title;
    if (specThick) specThick.textContent = s.thickness;
    if (specLambda) specLambda.textContent = s.lambda;
    if (specU) specU.textContent = s.uvalue;
    if (specAcoustic) specAcoustic.textContent = s.acoustic;
    if (specCarbon) specCarbon.textContent = s.carbon;
    if (specVapor) specVapor.textContent = s.vapor;
  }

  function highlightLayer(layerKey) {
    if (!previewCanvas) return;
    const layers = previewCanvas.querySelectorAll('.tectonic-layer');
    layers.forEach(l => {
      l.classList.remove('active');
      if (layerKey === 'all') {
        l.style.opacity = '1';
      } else if (l.id === `layer-${layerKey}`) {
        l.classList.add('active');
        l.style.opacity = '1';
      } else {
        l.style.opacity = '0.35';
      }
    });
    updateSpec(layerKey);
  }

  function attachLayerEventListeners() {
    if (!previewCanvas) return;
    const callouts = previewCanvas.querySelectorAll('.tectonic-callout');
    callouts.forEach(c => {
      c.addEventListener('mouseenter', () => {
        const lk = c.getAttribute('data-layer');
        highlightLayer(lk);
        layerChips.forEach(chip => {
          chip.className = chip.getAttribute('data-layer') === lk ?
            "layer-chip active px-3 py-1.5 rounded-lg bg-studio-graphite text-white font-bold transition shadow-2xs whitespace-nowrap" :
            "layer-chip px-3 py-1.5 rounded-lg bg-studio-subtle text-studio-textSecondary hover:text-studio-textPrimary hover:bg-studio-borderLight transition whitespace-nowrap";
        });
      });
      c.addEventListener('mouseleave', () => {
        highlightLayer('all');
      });
    });
  }

  layerChips.forEach(chip => {
    chip.addEventListener('click', () => {
      layerChips.forEach(c => {
        c.className = "layer-chip px-3 py-1.5 rounded-lg bg-studio-subtle text-studio-textSecondary hover:text-studio-textPrimary hover:bg-studio-borderLight transition whitespace-nowrap";
      });
      chip.className = "layer-chip active px-3 py-1.5 rounded-lg bg-studio-graphite text-white font-bold transition shadow-2xs whitespace-nowrap";
      const layerKey = chip.getAttribute('data-layer');
      highlightLayer(layerKey);
    });
  });

  // 4. GRILL MY DESIGN INTERACTIVE JURY SANDBOX & 5-AXIS AUDIT
  const grillInput = document.getElementById('grill-input');
  const runGrillBtn = document.getElementById('run-grill-btn');
  const grillResult = document.getElementById('grill-result');
  const grillVerdict = document.getElementById('grill-verdict-badge');
  const grillScore = document.getElementById('grill-score-badge');
  const grillQuestion = document.getElementById('grill-question');
  const grillVuln = document.getElementById('grill-vulnerability');
  const grillRemedy = document.getElementById('grill-remedy');
  const presetBtns = document.querySelectorAll('.preset-btn');

  // Metric bars
  const metricConstructiveVal = document.getElementById('metric-constructive-val');
  const metricConstructiveBar = document.getElementById('metric-constructive-bar');
  const metricPmrVal = document.getElementById('metric-pmr-val');
  const metricPmrBar = document.getElementById('metric-pmr-bar');
  const metricBioVal = document.getElementById('metric-bio-val');
  const metricBioBar = document.getElementById('metric-bio-bar');
  const metricRecruiterVal = document.getElementById('metric-recruiter-val');
  const metricRecruiterBar = document.getElementById('metric-recruiter-bar');
  const metricSwissVal = document.getElementById('metric-swiss-val');
  const metricSwissBar = document.getElementById('metric-swiss-bar');

  presetBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const p = btn.getAttribute('data-preset');
      if (grillInput && GRILL_PRESETS[p]) {
        grillInput.value = GRILL_PRESETS[p];
        if (runGrillBtn) runGrillBtn.click();
      }
    });
  });

  if (runGrillBtn && grillInput) {
    runGrillBtn.addEventListener('click', () => {
      const text = (grillInput.value || "").trim().toLowerCase();
      if (!text) {
        grillInput.focus();
        return;
      }

      runGrillBtn.innerHTML = `<i data-lucide="loader-2" class="w-4 h-4 animate-spin"></i><span>Grilling Design...</span>`;
      if (window.lucide) lucide.createIcons();

      setTimeout(() => {
        grillResult.classList.remove('hidden');

        let verdict = "CONDITIONAL PASS";
        let score = 74;
        let q = "Where is the continuous thermal break at your cantilevered glulam-to-slab junction? How do you prevent interstitial condensation during winter freeze-thaw cycles?";
        let vuln = "Uninsulated envelope penetration risking thermal bridging and structural degradation.";
        let remedy = "Detail a modular structural thermal break connector (e.g. Isokorb) with 120mm continuous exterior stone-wool wrapping.";
        let metrics = { constructive: 72, pmr: 88, bio: 68, recruiter: 80, swiss: 85 };

        if (text.includes('art deco') || text.includes('artdeco') || text.includes('ziggurat') || text.includes('chevron')) {
          verdict = "STREAMLINED GEOMETRIC CRAFT";
          score = 92;
          q = "Your stepped ziggurat setbacks and satin brass chevrons capture the 1925 Paris Moderne elegance. Detail your horizontal terrace tanking: how do you prevent water ingress at the setback transitions?";
          vuln = "Horizontal setbacks create high-risk ponding water traps if flashing and slope falloffs (< 2%) are inadequately detailed.";
          remedy = "Specify dual-layer elastomeric EPDM tanking with stainless steel clamping reglets and continuous insulated parapet caps.";
          metrics = { constructive: 90, pmr: 88, bio: 86, recruiter: 95, swiss: 94 };
        } else if (text.includes('beaux') || text.includes('rotunda') || text.includes('parti')) {
          verdict = "MONUMENTAL HIERARCHY (BEAUX-ARTS)";
          score = 94;
          q = "Your Beaux-Arts parti pris and spatial marche from entrance vestibule to grand rotunda is compelling. Where are your secondary emergency egress paths, and do travel distances comply with IBC Chapter 10?";
          vuln = "Grand ceremonial volumes frequently conceal long dead-end service corridors exceeding statutory 12m limits.";
          remedy = "Incorporate direct-to-exterior pressurized egress stairs within the symmetrical secondary corner pavilions.";
          metrics = { constructive: 92, pmr: 95, bio: 82, recruiter: 96, swiss: 95 };
        } else if (text.includes('art nouveau') || text.includes('whiplash') || text.includes('biomorphic')) {
          verdict = "BIOMORPHIC TECTONIC ELEGANCE";
          score = 90;
          q = "Your organic whiplash ironwork echoes Victor Horta. What is your fire-resistance rating (R60/R120) on the exposed slender biomorphic iron columns, and how are differential movements accommodated?";
          vuln = "Exposed decorative iron columns without certified intumescent protection fail contemporary life-safety fire resistance.";
          remedy = "Specify R60 certified thin-film intumescent coating with concealed Teflon expansion slip joints at floor slab anchors.";
          metrics = { constructive: 88, pmr: 92, bio: 85, recruiter: 94, swiss: 92 };
        } else if (text.includes('neoclassic') || text.includes('palladian') || text.includes('portico')) {
          verdict = "CLASSICAL PROPORTIONAL DISCIPLINE";
          score = 93;
          q = "Your Palladian axial symmetry and tripartite elevation hierarchy honor Schinkel. How is universal PMR wheelchair access integrated into the monumental rusticated plinth without disrupting the axial portico?";
          vuln = "Monumental exterior staircases often force humiliating secondary side ramps for wheelchair users.";
          remedy = "Integrate a grade-level central accessible loggia beneath the portico podium directly linking to the main atrium elevator.";
          metrics = { constructive: 94, pmr: 96, bio: 84, recruiter: 95, swiss: 96 };
        } else if (text.includes('brutalist') || text.includes('béton brut') || text.includes('concrete')) {
          verdict = "TECTONIC HONESTY (BRUTALIST)";
          score = 91;
          q = "Your stereotomic massing and board-marked béton brut shuttering embody Banham's 'truth to materials'. How do you detail the structural thermal break at your cantilevered concrete slab to prevent thermal bridging?";
          vuln = "Cantilevered exposed concrete slabs create severe interstitial condensation risks if uninsulated.";
          remedy = "Detail a structural thermal break module (e.g. Schöck Isokorb type K) with 120mm continuous interior/exterior stone-wool wrapping.";
          metrics = { constructive: 94, pmr: 88, bio: 85, recruiter: 96, swiss: 92 };
        } else if (text.includes('phenomenological') || text.includes('bathhouse') || text.includes('granite')) {
          verdict = "ATMOSPHERIC MASTERY";
          score = 93;
          q = "Your spatial sequence and sensory material triptych recall Peter Zumthor's Vals. Show me your 1:5 shadow reveal (joint creux) between wet granite floor tiles and vertical wall panels.";
          vuln = "Sub-millimeter shadow reveals in high-humidity zones require concealed stainless steel reglets with capillary drainage.";
          remedy = "Incorporate a 5mm recessed anodized aluminum reglet with a continuous EPDM tanking membrane.";
          metrics = { constructive: 92, pmr: 90, bio: 95, recruiter: 94, swiss: 95 };
        } else if (text.includes('lumion') || text.includes('midjourney') || text.includes('render') && !text.includes('wall section')) {
          verdict = "RENDER TRAP ALERT";
          score = 38;
          q = "I have 15 seconds to review this portfolio: you showcase atmospheric 3D sunset renderings, but where is your 1:20 constructive proof? How does this wall envelope meet the ground plane?";
          vuln = "Over-reliance on photorealistic 3D imagery with zero verified constructive drawings.";
          remedy = "Dedicate Plate IV to an uncropped 1:20 wall section with material callouts, EPDM flashing, and dimension chains.";
          metrics = { constructive: 25, pmr: 45, bio: 30, recruiter: 20, swiss: 70 };
        } else if (text.includes('high-rise') || text.includes('curtain wall') || text.includes('glass')) {
          verdict = "REWORK REQUIRED";
          score = 58;
          q = "With a frameless unitized glass curtain wall, what is your calculated Solar Heat Gain Coefficient (SHGC) on the south and west facades, and where are your mechanical air shafts located?";
          vuln = "Unprotected large-span glazing risks extreme summer solar overheating and excessive chiller loads.";
          remedy = "Integrate vertical exterior fins or micro-perforated louvers with Uw <= 0.8 W/m²K triple glazing.";
          metrics = { constructive: 60, pmr: 75, bio: 40, recruiter: 65, swiss: 80 };
        } else if (text.includes('library') || text.includes('pmr') || text.includes('airlock')) {
          verdict = "EXEMPLARY COMPLIANCE";
          score = 94;
          q = "Your universal accessibility geometry and dual egress corridors meet IBC Chapter 10 flawlessly. Detail your acoustic reverberation control at the double-height atrium ceiling.";
          vuln = "High volumetric reverberation time (RT60) may exceed 1.4 seconds in the central atrium.";
          remedy = "Incorporate micro-perforated oak veneer ceiling panels backed with 50mm recycled acoustic fleece.";
          metrics = { constructive: 95, pmr: 98, bio: 90, recruiter: 96, swiss: 92 };
        } else if (text.includes('terrace') || text.includes('accessible')) {
          verdict = "STRONG CANDIDATE";
          score = 86;
          q = "Your spatial sequence is clear. Show me how your universal accessibility turning circle (1500mm) functions at the entrance airlock without obstructing egress door swing.";
          vuln = "Entrance vestibule depth requires verified 1500mm PMR clearance circles.";
          remedy = "Widen entry vestibule to 1800mm and offset secondary swing door 300mm from corner.";
          metrics = { constructive: 85, pmr: 92, bio: 82, recruiter: 88, swiss: 90 };
        }

        if (grillVerdict) grillVerdict.textContent = verdict;
        if (grillScore) grillScore.textContent = `SCORE: ${score}/100`;
        if (grillQuestion) grillQuestion.textContent = `"${q}"`;
        if (grillVuln) grillVuln.textContent = vuln;
        if (grillRemedy) grillRemedy.textContent = remedy;

        // Animate metrics
        if (metricConstructiveVal) metricConstructiveVal.textContent = `${metrics.constructive}%`;
        if (metricConstructiveBar) metricConstructiveBar.style.width = `${metrics.constructive}%`;
        if (metricPmrVal) metricPmrVal.textContent = `${metrics.pmr}%`;
        if (metricPmrBar) metricPmrBar.style.width = `${metrics.pmr}%`;
        if (metricBioVal) metricBioVal.textContent = `${metrics.bio}%`;
        if (metricBioBar) metricBioBar.style.width = `${metrics.bio}%`;
        if (metricRecruiterVal) metricRecruiterVal.textContent = `${metrics.recruiter}%`;
        if (metricRecruiterBar) metricRecruiterBar.style.width = `${metrics.recruiter}%`;
        if (metricSwissVal) metricSwissVal.textContent = `${metrics.swiss}%`;
        if (metricSwissBar) metricSwissBar.style.width = `${metrics.swiss}%`;

        runGrillBtn.innerHTML = `<i data-lucide="flame" class="w-4 h-4"></i><span>Grill My Design</span>`;
        if (window.lucide) lucide.createIcons();

        grillResult.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }, 450);
    });
  }

  
  // 5. PORTFOLIO DESIGN LIBRARY (LOOKS, FONTS & PALETTES)
  const PORTFOLIO_LOOKS_DATA = {
  "swiss_editorial": {
    "id": "swiss_editorial",
    "title": "01. The Swiss Editorial Monograph",
    "archetype": "The Swiss International Style (Lars M\u00fcller / El Croquis)",
    "ideal_for": "Junior to Senior Architects targeting European Design Consultancies & Competitions",
    "spread_aspect": "16:9 Landscape / Double-A3",
    "grid": "12-Column Modular Grid w/ 8pt Baseline Rhythm",
    "typography": {
      "display": "Space Grotesk (700)",
      "body": "Inter / Plus Jakarta Sans (400, 500)",
      "technical": "JetBrains Mono (600)"
    },
    "palette": [
      {
        "name": "Archival Bone",
        "hex": "#F8F8F5",
        "role": "Spread Canvas Paper"
      },
      {
        "name": "Deep Graphite",
        "hex": "#111110",
        "role": "Primary Ink & Cut Lines"
      },
      {
        "name": "Muted Hairline",
        "hex": "#DDD9D0",
        "role": "Drafting Grid & Margins"
      },
      {
        "name": "Subtle Wash",
        "hex": "#F1F1EB",
        "role": "Sectional Poch\u00e9 & Cards"
      }
    ],
    "key_proof_elements": "Uncropped 1:20 constructive sections, 20% opacity folio numbering ('01'-'06'), Project Passports, zero cosmetic render fluff.",
    "category": "architecture"
  },
  "french_luxury": {
    "id": "french_luxury",
    "title": "02. The French Luxury Atelier",
    "archetype": "Haute D\u00e9coration & Heritage Long\u00e8re Conversion (MJM / Parisian Ateliers)",
    "ideal_for": "Interior Architects, Spatial Scenographers & Luxury Boutique Studios",
    "spread_aspect": "A4 Landscape (1:1.414)",
    "grid": "Tripartite 6-Column Columnar Grid w/ 45%+ White Space",
    "typography": {
      "display": "Bodoni Moda / Playfair Display (600)",
      "body": "Plus Jakarta Sans (300, 400)",
      "technical": "IBM Plex Mono (500)"
    },
    "palette": [
      {
        "name": "Linen Greige",
        "hex": "#F4F1EA",
        "role": "Warm Ambient Background"
      },
      {
        "name": "Noir Saint-Laurent",
        "hex": "#1C1B1A",
        "role": "Marble Tone & High Contrast"
      },
      {
        "name": "French Raw Oak",
        "hex": "#D4C5B9",
        "role": "Joinery Woodgrain Tone"
      },
      {
        "name": "Satin Brass",
        "hex": "#B89F7D",
        "role": "Hardware Inlay Accent"
      }
    ],
    "key_proof_elements": "Tactile material triptychs, bespoke 1:5 millwork reveals (joint creux), luminaire schedules (L1-L29), verified on-site supervision photos.",
    "category": "interior"
  },
  "technical_blueprints": {
    "id": "technical_blueprints",
    "title": "03. The Technical Office Working Set",
    "archetype": "High-Density Execution Blueprints (Salma Sameh / General Contractors)",
    "ideal_for": "Technical Office Engineers, Site Architects & Permitting Specialists",
    "spread_aspect": "A3 / A4 Landscape",
    "grid": "High-Density 16-Column Engineering Grid",
    "typography": {
      "display": "Space Grotesk (700)",
      "body": "Inter (400, 600)",
      "technical": "JetBrains Mono (700 Heavy)"
    },
    "palette": [
      {
        "name": "Crisp Paper",
        "hex": "#FFFFFF",
        "role": "High-Contrast Blueprint Sheet"
      },
      {
        "name": "Drafting Ink",
        "hex": "#0F1115",
        "role": "Primary Cut Profiles (0.50mm)"
      },
      {
        "name": "Technical Slate",
        "hex": "#55544E",
        "role": "Secondary Assemblies (0.25mm)"
      },
      {
        "name": "Hairline Grid",
        "hex": "#E8E5DC",
        "role": "Dimension Strings & Hatches"
      }
    ],
    "key_proof_elements": "90% technical working drawings, 10% renders. Parapet waterproofing, mechanical anchor brackets, basement parking (68 stalls) coordination.",
    "category": "architecture"
  },
  "brutalist_tectonics": {
    "id": "brutalist_tectonics",
    "title": "04. Brutalist B\u00e9ton Brut & Tectonic Honesty",
    "archetype": "The New Brutalism (Banham / Alison & Peter Smithson / Louis Kahn)",
    "ideal_for": "Civic Monumentalists, Mass Concrete & Mass Timber Architecture Practices",
    "spread_aspect": "Square 1:1 or 16:9 Monolith",
    "grid": "Monumental 8-Column Block Grid",
    "typography": {
      "display": "Space Grotesk / Heavy Display (800)",
      "body": "JetBrains Mono (400)",
      "technical": "JetBrains Mono (700)"
    },
    "palette": [
      {
        "name": "B\u00e9ton Brut",
        "hex": "#E6E6E2",
        "role": "Raw Board-Formed Shuttering"
      },
      {
        "name": "Cast Charcoal",
        "hex": "#161615",
        "role": "Stereotomic Massing Cut"
      },
      {
        "name": "Shuttering Grain",
        "hex": "#D0CDC5",
        "role": "Texture & Formwork Tone"
      },
      {
        "name": "Weathered Steel",
        "hex": "#7A4D3B",
        "role": "Expressed Structural Flitch Plates"
      }
    ],
    "key_proof_elements": "Stereotomic weight, exposed board-marked concrete shuttering ties, uncropped 1:20 rebar and thermal break drawings, zero decorative trim.",
    "category": "architecture"
  },
  "vernacular_bioclimatic": {
    "id": "vernacular_bioclimatic",
    "title": "05. Vernacular Earth & Bioclimatic Clay",
    "archetype": "Ecological Publishing & Tropical Vernacular (Alif Ahammed / Geoffrey Bawa)",
    "ideal_for": "Bioclimatic Designers, Heritage Conservationists & Bamboo/Earth Architects",
    "spread_aspect": "Square 1:1 Format (Editorial Monograph)",
    "grid": "Organic Tripartite Grid w/ Deep Gutter Margins",
    "typography": {
      "display": "Space Grotesk (700)",
      "body": "Plus Jakarta Sans (400, 500)",
      "technical": "JetBrains Mono (500)"
    },
    "palette": [
      {
        "name": "Terracotta Clay",
        "hex": "#D97757",
        "role": "Primary Tectonic Accent"
      },
      {
        "name": "Rammed Earth",
        "hex": "#4A3B32",
        "role": "Loadbearing Wall Cut"
      },
      {
        "name": "Sun-Dried Lime",
        "hex": "#F7F4EE",
        "role": "Natural Plaster Canvas"
      },
      {
        "name": "Basalt Stone",
        "hex": "#2B2A29",
        "role": "Foundation Plinth"
      }
    ],
    "key_proof_elements": "Solar altitude vector geometry (65\u00b0 vs 18\u00b0), natural stack airflow chimney loops, quarry provenance coordinates, RE2020 net-negative carbon.",
    "category": "architecture"
  },
  "art_deco_moderne": {
    "id": "art_deco_moderne",
    "title": "06. Art Deco & Streamlined Geometric Moderne",
    "archetype": "1925 Paris Exposition & Skyscraper Moderne (Van Alen / Ruhlmann)",
    "ideal_for": "High-Rise Commercial Architects & Bespoke Furniture/Hospitality Designers",
    "spread_aspect": "A4 Vertical & 16:9 Stepped Spread",
    "grid": "Stepped Ziggurat 12-Column Grid",
    "typography": {
      "display": "Space Grotesk (800)",
      "body": "Inter (400, 500)",
      "technical": "JetBrains Mono (600)"
    },
    "palette": [
      {
        "name": "Belgian Black",
        "hex": "#121212",
        "role": "High-Gloss Granite Base"
      },
      {
        "name": "Satin Brass",
        "hex": "#D4AF37",
        "role": "Chevron & Spandrel Accent"
      },
      {
        "name": "Limestone Pier",
        "hex": "#EFECE6",
        "role": "Vertical Mullion Face"
      },
      {
        "name": "Macassar Ebony",
        "hex": "#2C221E",
        "role": "1:5 Joinery Casework"
      }
    ],
    "key_proof_elements": "Stepped massing setback diagrams, chevron spandrel details, 1:5 brass inlay millwork reveals, horizontal terrace waterproofing details.",
    "category": "interior"
  },
  "phenomenological_story": {
    "id": "phenomenological_story",
    "title": "07. The Phenomenological Storyboard",
    "archetype": "Sensory User Journey & Memorials (Neha George / Peter Zumthor)",
    "ideal_for": "Cultural Institutions, Memorial Competitions & Museum Scenographers",
    "spread_aspect": "24-26 Double Spreads / A4 Landscape",
    "grid": "6-Panel Sequential Storyboard Grid",
    "typography": {
      "display": "Space Grotesk (700)",
      "body": "Plus Jakarta Sans (300, 400)",
      "technical": "JetBrains Mono (500)"
    },
    "palette": [
      {
        "name": "Chiaroscuro Dark",
        "hex": "#141414",
        "role": "Deep Shadow Boundary"
      },
      {
        "name": "Raking Daylight",
        "hex": "#FFFDF8",
        "role": "Luminous Light Well"
      },
      {
        "name": "Acoustic Wood",
        "hex": "#C7B299",
        "role": "Slatted Ceiling Damping"
      },
      {
        "name": "Cleft Alpine Stone",
        "hex": "#8C8A84",
        "role": "Textured Plinth"
      }
    ],
    "key_proof_elements": "Sequential 6-panel graphic narrative, compression and release threshold chambers, acoustic reflection pools, physical clay and cast-plaster models.",
    "category": "architecture"
  },
  "structural_expression": {
    "id": "structural_expression",
    "title": "08. High-Tech Structural Expressionism",
    "archetype": "Legibility of Forces & Kinetic Assemblies (Piano, Rogers & Rice)",
    "ideal_for": "Transit Infrastructure, Stadium & Large-Span Mass Timber Specialists",
    "spread_aspect": "Panoramic 16:9 Double Spread",
    "grid": "16-Column High-Precision Engineering Grid",
    "typography": {
      "display": "Space Grotesk (700)",
      "body": "Inter (400, 600)",
      "technical": "JetBrains Mono (700)"
    },
    "palette": [
      {
        "name": "Machine Silver",
        "hex": "#E2E8F0",
        "role": "Anodized Aluminum Shrouds"
      },
      {
        "name": "Structural Steel",
        "hex": "#1E293B",
        "role": "Primary Compression Columns"
      },
      {
        "name": "Tension Tie-Rod",
        "hex": "#475569",
        "role": "Pin-Jointed Cables"
      },
      {
        "name": "Safety Signal",
        "hex": "#334155",
        "role": "Service Core Articulation"
      }
    ],
    "key_proof_elements": "Cast steel node details at 1:10, tension cable calculations, Louis Kahn serviced vs servant spaces, Vierendeel transfer trusses.",
    "category": "architecture"
  },
  "indic_spatial_systems": {
    "id": "indic_spatial_systems",
    "title": "09. Indic Spatial Systems & Cognitive Continuum",
    "archetype": "Sacred Geometry & Systems Architecture (Pearl Gupta / Balkrishna Doshi / Charles Correa)",
    "ideal_for": "Institutional Masterplanners, Educational Campuses & Cultural Research Fellows",
    "spread_aspect": "Square 1:1 or Double-A3 Landscape",
    "grid": "Mandala 9-Square Modular Matrix w/ Concentric Margins",
    "typography": {
      "display": "Space Grotesk / Cinzel (700)",
      "body": "Plus Jakarta Sans (400, 500)",
      "technical": "JetBrains Mono (600)"
    },
    "palette": [
      {
        "name": "Jaipur Sandstone",
        "hex": "#D9825B",
        "role": "Stereotomic Thermal Massing"
      },
      {
        "name": "Saffron Ochre",
        "hex": "#E59A38",
        "role": "Sacred Threshold & Axis"
      },
      {
        "name": "Deep Graphite Slate",
        "hex": "#1F2328",
        "role": "Precision Cut Profile"
      },
      {
        "name": "Temple Lime Plaster",
        "hex": "#F7F3EB",
        "role": "Courtyard Wash & Light Canvas"
      }
    ],
    "key_proof_elements": "V\u0101stu-Purusha mandala spatial grids, perception continuum charts, 100-year institutional lifecycle models, passive courtyard microclimates.",
    "category": "architecture"
  },
  "ephemeral_scenography": {
    "id": "ephemeral_scenography",
    "title": "10. Ephemeral Scenography & Olfactory Monument",
    "archetype": "Desert Scenography & Fragrance Architecture (Yasmine Chouchane / Atelier Adeline \u2014 Al-\u2019Ula)",
    "ideal_for": "Luxury Scenographers, Exhibition Designers & Spatial Brand Directors",
    "spread_aspect": "Cinematic 16:9 Landscape Monograph",
    "grid": "Cinematic Asymmetric 12-Column Grid w/ 50%+ White Space",
    "typography": {
      "display": "Playfair Display / Bodoni Moda (600)",
      "body": "Plus Jakarta Sans (300, 400)",
      "technical": "IBM Plex Mono (500)"
    },
    "palette": [
      {
        "name": "Petrol Blue Textile",
        "hex": "#103544",
        "role": "Sensory Fabric & Sea Memory"
      },
      {
        "name": "Al-\u2019Ula Sandstone",
        "hex": "#C49A6C",
        "role": "Canyon Wall & Mineral Mass"
      },
      {
        "name": "Mirrored Stainless",
        "hex": "#E2E8F0",
        "role": "Specular Desert Reflection"
      },
      {
        "name": "Desert Mist",
        "hex": "#F4F6F8",
        "role": "Atmospheric Diffusion & Muslin"
      }
    ],
    "key_proof_elements": "Material contrast dialectics (raw stone vs flowing drapery vs mirror stainless), sensory chamber isolated mist details, zero-clutter negative space, French chandeliers in open desert air.",
    "category": "scenography"
  },
  "japandi_wabi_sabi": {
    "id": "japandi_wabi_sabi",
    "category": "interior",
    "title": "11. Japandi Hybrid & Wabi-Sabi Tectonics",
    "archetype": "Muted Organic Asymmetry & Scandinavian Joinery (Kengo Kuma / Axel Vervoordt)",
    "ideal_for": "Boutique Residential Architects, Tea Pavilions & Meditative Wellness Designers",
    "spread_aspect": "Square 1:1 or A4 Landscape",
    "grid": "Asymmetric 9-Column Japanese Grid w/ Generous Ma (Negative Space)",
    "typography": {
      "display": "Space Grotesk / Cormorant Garamond (500)",
      "body": "Plus Jakarta Sans (300, 400)",
      "technical": "JetBrains Mono (400)"
    },
    "palette": [
      {
        "name": "Hinoki Cypress",
        "hex": "#E8DCB8",
        "role": "Joinery Substrate & Screening"
      },
      {
        "name": "Shou Sugi Ban",
        "hex": "#1B1B19",
        "role": "Charred Timber Massing"
      },
      {
        "name": "Washi Lime Plaster",
        "hex": "#F6F5F0",
        "role": "Tactile Textured Canvas"
      },
      {
        "name": "Raw Iron Patina",
        "hex": "#5A554C",
        "role": "Concealed Hardware Accents"
      }
    ],
    "key_proof_elements": "Concealed mortise-and-tenon joints, acoustic washi paper screens, raking light on hand-troweled lime, zero synthetic gloss."
  },
  "alpine_bivouac": {
    "id": "alpine_bivouac",
    "category": "architecture",
    "title": "12. Alpine Bivouac & Extreme Climate Shelter",
    "archetype": "Prefabricated Lightweight Monocoque & Extreme Terrain (Thibault Chr\u00e9tien / Charlotte Perriand)",
    "ideal_for": "High-Altitude Expedition Architects, Modular Prefab & Disaster-Resilience Specialists",
    "spread_aspect": "Panoramic 16:9 Landscape Monograph",
    "grid": "16-Column High-Precision Aeronautical Grid",
    "typography": {
      "display": "Space Grotesk (800 Bold)",
      "body": "Inter (500, 600)",
      "technical": "JetBrains Mono (700 Bold)"
    },
    "palette": [
      {
        "name": "Anodized Titanium",
        "hex": "#8E9399",
        "role": "Aerodynamic Exterior Cladding"
      },
      {
        "name": "Glacier White",
        "hex": "#FFFFFF",
        "role": "Reflective Thermal Insulation"
      },
      {
        "name": "Alpine Basalt",
        "hex": "#222326",
        "role": "Pin-Foundation Anchorage"
      },
      {
        "name": "Rescue Signal",
        "hex": "#E04E39",
        "role": "Aeronautical Contrast Accent"
      }
    ],
    "key_proof_elements": "Thermal bridge-free envelope details, 250 km/h wind deflection aerodynamic profiles, helicopter-drop assembly sequencing diagrams."
  },
  "landscape_ecology": {
  "id": "landscape_ecology",
  "category": "landscape",
  "title": "13. The Landscape Ecology & Topographical Monograph",
  "archetype": "Biophilic Landscape Systems & Heritage Mapping (Anu Kottummel Joy / Politecnico di Milano & OMGEVING)",
  "ideal_for": "Landscape Architects, Ecological Urbanists, Botanical & Environmental Heritage Designers",
  "spread_aspect": "Double-Page Hardcover Monograph (1:1.414)",
  "grid": "8-Column Asymmetrical Grid w/ Topographical Stippling Margin",
  "typography": {
    "display": "Inter Display / Light (300)",
    "body": "Neue Haas Grotesk / Inter (400)",
    "technical": "JetBrains Mono (500)"
  },
  "palette": [
    {
      "name": "Soft Sage Leaf",
      "hex": "#B7C4B2",
      "role": "Canopy Density & Shrub Layer"
    },
    {
      "name": "Chalk Paper Ground",
      "hex": "#FAFAF8",
      "role": "Monograph Spread Canvas"
    },
    {
      "name": "Topographical Charcoal",
      "hex": "#2D2E2B",
      "role": "Vector Contours & Text Stippling"
    },
    {
      "name": "Wetland Ochre",
      "hex": "#D8CEBC",
      "role": "Riparian Hydrology & Soil Swales"
    }
  ],
  "key_proof_elements": "QGIS topographical contour stippling, botanical planting density matrices, water runoff swales, Milan street tree microclimate study data."
},
  "urban_morphology": {
  "id": "urban_morphology",
  "category": "architecture",
  "title": "14. The Urban Morphology & Public Space Continuum",
  "archetype": "Morphological Public Space Analysis & Block Typology (Palak Bhattad / CEPT University MUD)",
  "ideal_for": "Master of Urban Design Candidates, City Planners & Civic Public Space Specialists",
  "spread_aspect": "2:1 Panoramic Double-Square Spread (1190 x 595 mm)",
  "grid": "12-Column Urban Morphology Grid w/ 50% Left Text Breathing Zone",
  "typography": {
    "display": "League Spartan / Oswald (700 Condensed Bold)",
    "body": "Inter / Helvetica Neue (400, 500)",
    "technical": "Space Mono (600)"
  },
  "palette": [
    {
      "name": "Krak\u00f3w Terracotta Roof",
      "hex": "#C8523D",
      "role": "Building Rooftops & Accent Grids"
    },
    {
      "name": "Rynek Plaza Sand",
      "hex": "#E8D8C8",
      "role": "Pedestrian Cobblestone Ground Plane"
    },
    {
      "name": "Planty Park Forest",
      "hex": "#3D6B5E",
      "role": "Green Belt Loop & Market Stalls"
    },
    {
      "name": "Urban Ink Black",
      "hex": "#1E1E1E",
      "role": "Medieval Burgage Lot Line Work"
    }
  ],
  "key_proof_elements": "Full-spread isometric market square axonometrics, medieval burgage lot subdivision plans, Planty green belt pedestrian loop flow diagrams."
},
  "tropical_resilience": {
  "id": "tropical_resilience",
  "category": "architecture",
  "title": "15. Tropical Resilience & Modular Public Infrastructure",
  "archetype": "Interlocking Demountable MSME Modules & Riparian Boardwalks (David Romaldo Sitepu / PUPR BIM 1st Place)",
  "ideal_for": "Architectural Designers, BIM Coordinators & Tropical Community Infrastructure Architects",
  "spread_aspect": "4:3 Studio Presentation Portfolio (Bound Book Mockup)",
  "grid": "10-Column Multi-Scale Technical Grid (Site Plan + Detail + Render)",
  "typography": {
    "display": "Montserrat / Poppins (700 Bold)",
    "body": "Inter (400 Regular)",
    "technical": "JetBrains Mono (600)"
  },
  "palette": [
    {
      "name": "Polycarbonate Cyan",
      "hex": "#4A90E2",
      "role": "Translucent Facade Panels"
    },
    {
      "name": "Modular Steel Blue",
      "hex": "#2C3E50",
      "role": "Interlocking Pin-Joint Frames"
    },
    {
      "name": "Riparian Timber Deck",
      "hex": "#C4A47C",
      "role": "Boardwalk Paving & Bamboo Blinds"
    },
    {
      "name": "Night Lantern Amber",
      "hex": "#F5A623",
      "role": "Diurnal MSME Night Lighting"
    }
  ],
  "key_proof_elements": "Non-Motorized Transport (NMT) parking matrices, demountable steel locking pin connection details, diurnal day/night elevation studies."
},
  "speculative_critical": {
  "id": "speculative_critical",
  "category": "architecture",
  "title": "16. Speculative Critical Fiction & Low-Gravity Habitats",
  "archetype": "Speculative Architecture & Planetary Adaptation (Hana Moharram / Aswan Retreat)",
  "ideal_for": "Speculative Architects, Critical Futurists, Aerospace & Extreme Environment Spatial Designers",
  "spread_aspect": "A4 Landscape (1:1.414)",
  "grid": "8-Column Chronological Narrative Grid w/ Cosmic Timeline Margin",
  "typography": {
    "display": "Space Grotesk / Syne (800 ExtraBold)",
    "body": "Inter / Plus Jakarta Sans (400, 500)",
    "technical": "JetBrains Mono (600)"
  },
  "palette": [
    {
      "name": "Nubian Ochre",
      "hex": "#C2884A",
      "role": "Rocky Nilotic Terrain & Ramps"
    },
    {
      "name": "Celestial Obsidian",
      "hex": "#1A1A1D",
      "role": "Deep Contrast Cut Lines & Headers"
    },
    {
      "name": "Micro-Gravity Slate",
      "hex": "#6C7A89",
      "role": "Planetary Trajectory & Ramps"
    },
    {
      "name": "Alabaster Ground",
      "hex": "#F8F8F6",
      "role": "Spread Canvas Paper"
    }
  ],
  "key_proof_elements": "Planetary gravitational decay timelines (G = 0.7 - 0.6), low-gravity body bounding trajectory diagrams, Nubian stone stereotomy ramp details."
},
  "trauma_informed_commons": {
  "id": "trauma_informed_commons",
  "category": "architecture",
  "title": "17. Trauma-Informed Civic Commons & Liminal Thresholds",
  "archetype": "Spatial Hesitation & Dignity-Centered Civic Infrastructure (Krithika Srivastva / Shared Thresholds)",
  "ideal_for": "Social Impact Architects, Healthcare & Sanctuary Designers, Civic Commons Specialists",
  "spread_aspect": "3:2 Studio Monograph Spread (840 x 560 mm)",
  "grid": "6-Column Asymmetrical Editorial Grid w/ Concept Sketch Overlay",
  "typography": {
    "display": "Helvetica Neue / Neue Haas Grotesk (700 Bold)",
    "body": "Inter (400 Light, 500 Medium)",
    "technical": "JetBrains Mono (500)"
  },
  "palette": [
    {
      "name": "Crimson Sanctuary",
      "hex": "#8B263E",
      "role": "Sanctuary Threshold Accent"
    },
    {
      "name": "Graphite Charcoal",
      "hex": "#1E1E1E",
      "role": "Hand-Drawn Concept Linework"
    },
    {
      "name": "Parchment White",
      "hex": "#FAFAF9",
      "role": "Civic Commons Background"
    },
    {
      "name": "Muted Pumice",
      "hex": "#DCD7D0",
      "role": "Transitional Buffer Zones"
    }
  ],
  "key_proof_elements": "Gradual civic-to-sanctuary gradient sections, spatial hesitation buffer diagrams, raw graphite concept overlays, sensory acoustic separation details."
},
  "environmental_simulation": {
  "id": "environmental_simulation",
  "category": "architecture",
  "title": "18. Climate-Simulated Cultural Vernacular & Craft Bazaars",
  "archetype": "Environmental Simulation & Regional Craft Infrastructure (Sneha Goel / SPA Bhopal)",
  "ideal_for": "Sustainable Architecture Graduates, Environmental Simulation Analysts (Ladybug/Honeybee)",
  "spread_aspect": "A4 Portrait & Landscape Working Set",
  "grid": "12-Column Technical Grid w/ Environmental Metric Sidebar",
  "typography": {
    "display": "Plus Jakarta Sans (700 Bold)",
    "body": "Inter (400)",
    "technical": "JetBrains Mono (600)"
  },
  "palette": [
    {
      "name": "Zari Terracotta",
      "hex": "#BF4E30",
      "role": "Bazaar Vaults & Shading Screens"
    },
    {
      "name": "Thermal Comfort Sage",
      "hex": "#5A7D7C",
      "role": "Ladybug Microclimate Heatmaps"
    },
    {
      "name": "Kutch Sand",
      "hex": "#E3DAC9",
      "role": "Courtyard Flooring & Plinth"
    },
    {
      "name": "Deep Graphite",
      "hex": "#1B1B1E",
      "role": "Structural Frame & Lintels"
    }
  ],
  "key_proof_elements": "Ladybug/Honeybee solar radiation maps, natural evaporative cooling courtyard sections, jali screen perforation acoustic specs."
},
  "commercial_courtyard": {
  "id": "commercial_courtyard",
  "category": "architecture",
  "title": "19. Contemporary Commercial Courtyard & Shaded Public Realm",
  "archetype": "Thermal Comfort Massing & Mixed-Use Commercial Ateliers (Yassin Saber / Avora Mall)",
  "ideal_for": "Commercial Architects, Retail & Hospitality Masterplanners, Mixed-Use Developers",
  "spread_aspect": "16:9 Panoramic Landscape Monograph",
  "grid": "12-Column Commercial Circulation Grid",
  "typography": {
    "display": "Space Grotesk / Montserrat (800 Bold)",
    "body": "Inter (400, 500)",
    "technical": "IBM Plex Mono (600)"
  },
  "palette": [
    {
      "name": "Avora Mediterranean Blue",
      "hex": "#2B4C7E",
      "role": "Hero Display Headers & Water Plazas"
    },
    {
      "name": "Travertine Limestone",
      "hex": "#E6DFD5",
      "role": "Building Facade & Shaded Porticos"
    },
    {
      "name": "Charcoal Glazing",
      "hex": "#1C1D21",
      "role": "Mullion Hairlines & Cut Sections"
    },
    {
      "name": "Canopy Palm Green",
      "hex": "#4A6B53",
      "role": "Central Courtyard Landscaping"
    }
  ],
  "key_proof_elements": "Self-shading facade stepped massing, natural wind funneling courtyard sections, multi-level retail pedestrian circulation diagrams."
}
};

  const lookTabs = document.querySelectorAll('.look-tab');
  const lookTitle = document.getElementById('look-title');
  const lookArchetype = document.getElementById('look-archetype');
  const lookIdeal = document.getElementById('look-ideal');
  const lookSwatches = document.getElementById('look-swatches');
  const lookFontDisplay = document.getElementById('look-font-display');
  const lookFontBody = document.getElementById('look-font-body');
  const lookFontTech = document.getElementById('look-font-tech');
  const lookAspect = document.getElementById('look-aspect');
  const lookGrid = document.getElementById('look-grid');
  const lookProof = document.getElementById('look-proof');
  const copyLookBtn = document.getElementById('copy-look-btn');
  const copyLookLabel = document.getElementById('copy-look-label');

  let activeLookKey = 'swiss_editorial';

  function renderLook(key) {
    const l = PORTFOLIO_LOOKS_DATA[key] || PORTFOLIO_LOOKS_DATA.swiss_editorial;
    activeLookKey = key;

    if (lookTitle) lookTitle.textContent = l.title;
    if (lookArchetype) lookArchetype.textContent = l.archetype;
    if (lookIdeal) lookIdeal.textContent = l.ideal_for;
    if (lookFontDisplay) lookFontDisplay.textContent = l.typography.display;
    if (lookFontBody) lookFontBody.textContent = l.typography.body;
    if (lookFontTech) lookFontTech.textContent = l.typography.technical;
    if (lookAspect) lookAspect.textContent = l.spread_aspect;
    if (lookGrid) lookGrid.textContent = l.grid;
    if (lookProof) lookProof.textContent = l.key_proof_elements;

    if (lookSwatches) {
      lookSwatches.innerHTML = l.palette.map(p => `
        <div class="flex items-center justify-between p-2 rounded-lg bg-studio-bone border border-studio-border">
          <div class="flex items-center gap-2.5">
            <span class="w-6 h-6 rounded border border-studio-border shadow-2xs" style="background-color: ${p.hex}"></span>
            <div class="flex flex-col">
              <span class="font-bold text-[11px] text-studio-textPrimary">${p.name}</span>
              <span class="text-[10px] text-studio-textMuted">${p.role}</span>
            </div>
          </div>
          <button type="button" class="swatch-copy-btn text-[10px] font-bold text-studio-textPrimary px-1.5 py-0.5 rounded bg-white border border-studio-border cursor-pointer hover:bg-studio-subtle" data-hex="${p.hex}" aria-label="Copy hex color ${p.hex}" title="Click to copy hex">${p.hex}</button>
        </div>
      `).join('');
      lookSwatches.querySelectorAll('.swatch-copy-btn').forEach(swatchBtn => {
        swatchBtn.addEventListener('click', () => {
          const hex = swatchBtn.getAttribute('data-hex');
          copyTextToClipboard(hex).then(() => {
            swatchBtn.textContent = "Copied!";
            clearTimeout(swatchBtn._swatchCopyTimer);
            swatchBtn._swatchCopyTimer = setTimeout(() => {
              swatchBtn.textContent = hex;
            }, 1500);
          }).catch(() => {});
        });
      });
    }
  }

  lookTabs.forEach(tab => {
    tab.addEventListener('click', () => {
      lookTabs.forEach(t => {
        t.className = "look-tab px-3.5 py-1.5 rounded-lg bg-white text-studio-textSecondary hover:text-studio-textPrimary border border-studio-border transition whitespace-nowrap";
      });
      tab.className = "look-tab active px-3.5 py-1.5 rounded-lg bg-studio-graphite text-white font-bold transition shadow-xs whitespace-nowrap";
      renderLook(tab.getAttribute('data-look'));
    });
  });

  if (copyLookBtn) {
    copyLookBtn.addEventListener('click', () => {
      const l = PORTFOLIO_LOOKS_DATA[activeLookKey];
      const payload = {
        look: l.title,
        aspect_ratio: l.spread_aspect,
        grid_system: l.grid,
        typography: l.typography,
        color_palette: l.palette
      };
      copyTextToClipboard(JSON.stringify(payload, null, 2)).then(() => {
        if (copyLookLabel) copyLookLabel.textContent = "Copied Config!";
        setTimeout(() => {
          if (copyLookLabel) copyLookLabel.textContent = "Copy Design Palette";
        }, 2000);
      }).catch(() => {});
    });
  }

  
  // --- Portfolio Looks Discipline Filtering ---
  const lookFilterBtns = document.querySelectorAll('.look-filter-btn');
  lookFilterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const filter = btn.getAttribute('data-filter');
      lookFilterBtns.forEach(b => {
        b.className = "look-filter-btn px-3.5 py-1.5 rounded-full bg-white hover:bg-studio-subtle text-studio-textSecondary hover:text-studio-textPrimary border border-studio-border font-semibold transition text-[11px]";
      });
      btn.className = "look-filter-btn active px-3.5 py-1.5 rounded-full bg-studio-graphite text-white font-semibold transition text-[11px] shadow-xs";

      let firstVisibleTab = null;
      lookTabs.forEach(tab => {
        const disc = tab.getAttribute('data-discipline') || '';
        if (filter === 'all' || disc.includes(filter)) {
          tab.style.display = 'inline-block';
          if (!firstVisibleTab) firstVisibleTab = tab;
        } else {
          tab.style.display = 'none';
        }
      });

      // If active tab is hidden, switch to first visible
      const currentActiveTab = document.querySelector('.look-tab.active');
      if (currentActiveTab && currentActiveTab.style.display === 'none' && firstVisibleTab) {
        firstVisibleTab.click();
      }
    });
  });

  // --- Movements Group Filtering ---
  const movementFilterBtns = document.querySelectorAll('.movement-filter-btn');
  const movementCards = document.querySelectorAll('.movement-card');
  movementFilterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const filter = btn.getAttribute('data-filter');
      movementFilterBtns.forEach(b => {
        b.className = "movement-filter-btn px-3.5 py-1.5 rounded-full bg-white hover:bg-studio-subtle text-studio-textSecondary hover:text-studio-textPrimary border border-studio-border font-semibold transition text-[11px]";
      });
      btn.className = "movement-filter-btn active px-3.5 py-1.5 rounded-full bg-studio-graphite text-white font-semibold transition text-[11px] shadow-xs";

      movementCards.forEach(card => {
        const grp = card.getAttribute('data-group');
        if (filter === 'all' || grp === filter) {
          card.style.display = 'flex';
        } else {
          card.style.display = 'none';
        }
      });
    });
  });

  // --- Copy Agent System Prompt Handler ---
  const copyPromptBtns = document.querySelectorAll('.copy-agent-prompt-btn');
  copyPromptBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const prompt = btn.getAttribute('data-prompt');
      const label = btn.querySelector('.prompt-btn-label');
      if (!prompt) return;

      copyTextToClipboard(prompt).then(() => {
        if (label) label.textContent = "✓ Prompt Copied!";
        btn.classList.add('bg-studio-graphite', 'text-white');
        btn.classList.remove('bg-white', 'text-studio-textSecondary');

        setTimeout(() => {
          if (label) label.textContent = "Copy Agent Prompt";
          btn.classList.remove('bg-studio-graphite', 'text-white');
          btn.classList.add('bg-white', 'text-studio-textSecondary');
        }, 2000);
      }).catch(() => {});
    });
  });

  // --- Master Dossier & Multi-Plate Vector Gallery ---
  const DOSSIER_PLATES = {
    p01: {
      title: "Plate 01: 1:20 Constructive Wall Section & Glaser Hygrothermal Analysis",
      desc: "Breton Granite & Lime-Hemp Biotamping with continuous thermal break and EPDM tanking.",
      src: "plates/01_wall_section_1_20.svg",
      badge: "PASSIVHAUS U=0.174 W/m²K",
      download: "plates/01_wall_section_1_20.svg",
      isTribunal: false,
      stats: [
        { label: "Envelope U-Value", val: "0.174 W/m²K" },
        { label: "Glaser Interstitial Risk", val: "Zero Condensation" },
        { label: "Dew Point Margin", val: "+4.2°C Clearance" },
        { label: "Acoustic Attenuation", val: "Rw 54 dB" }
      ]
    },
    p02: {
      title: "Plate 02: 1:100 Spatial Anatomy & Universal PMR/ADA Egress Plan",
      desc: "Verified Ø1500mm wheelchair turning circles, 900mm clear door openings, and ISO 128 column grids.",
      src: "plates/02_plan_1_100.svg",
      badge: "PMR / ADA 100% CODE COMPLIANT",
      download: "plates/02_plan_1_100.svg",
      isTribunal: false,
      stats: [
        { label: "Clear Door Arc", val: "900 mm (Pass)" },
        { label: "Wheelchair Turning Circle", val: "Ø1500 mm (Pass)" },
        { label: "Corridor Clearance", val: "1400 mm (>1200mm)" },
        { label: "Fire Exit Travel", val: "<25 m Protected" }
      ]
    },
    p03: {
      title: "Plate 03: Bioclimatic Vector Flows & Passive Thermodynamics",
      desc: "Solar azimuth altitude paths (Summer 65° / Winter 18°), prevailing wind vectors, and stack cooling.",
      src: "plates/03_bioclimatic_vectors.svg",
      badge: "PASSIVE THERMODYNAMICS",
      download: "plates/03_bioclimatic_vectors.svg",
      isTribunal: false,
      stats: [
        { label: "Summer Solar Cutoff", val: "65.0° (Zero Overheating)" },
        { label: "Winter Passive Gain", val: "18.0° Solar Penetration" },
        { label: "Courtyard Stereotomy", val: "H/W = 1.62 Self-Shading" },
        { label: "Stack Convection Rate", val: "v = 1.2 m/s" }
      ]
    },
    p04: {
      title: "Plate 04: Phenomenological Spatial Journey & Sensory Gradient Curves",
      desc: "Luminance lux logarithmic transitions, acoustic decibel dampening, and volumetric compression ratios.",
      src: "plates/04_spatial_journey.svg",
      badge: "SENSORY CHOREOGRAPHY",
      download: "plates/04_spatial_journey.svg",
      isTribunal: false,
      stats: [
        { label: "Lux Adaptation Step", val: "Δlog₁₀ = 1.15 ≤ 1.8" },
        { label: "Acoustic Attenuation", val: "62 dBA → 32 dBA" },
        { label: "Volumetric Ratio", val: "H_hall/H_gate = 3.2" },
        { label: "NRC Rating", val: "0.75 Acoustic Plaster" }
      ]
    },
    p05: {
      title: "Plate 05: 1:5 Custom Interior Joinery & Shadow Reveal Detailing",
      desc: "Bespoke solid French oak credenza, Blum Movento 760H concealed runners, and +15mm live sag deflection head.",
      src: "plates/05_interior_joinery_1_5.svg",
      badge: "1:5 FABRICATION BLUEPRINT",
      download: "plates/05_interior_joinery_1_5.svg",
      isTribunal: false,
      stats: [
        { label: "Blum Runner Clearance", val: "28.5 mm Precision" },
        { label: "Head Deflection Channel", val: "+15 mm Sag Allowance" },
        { label: "Shadow Line Reveal", val: "3 mm Anodized Black" },
        { label: "Acoustic Drop Seal", val: "Athmer Schall-Ex 48dB" }
      ]
    },
    p06: {
      title: "Plate 06: Swiss Typographic 16:9 Monograph Case Study Spread",
      desc: "12-column modular grid, synchronized baseline lock, and balanced tectonic hierarchy via Spatial Stitch.",
      src: "plates/06_monograph_spread.svg",
      badge: "SWISS EDITORIAL SPREAD",
      download: "plates/06_monograph_spread.svg",
      isTribunal: false,
      stats: [
        { label: "Modular Grid", val: "12 Columns / 16px Gutter" },
        { label: "Baseline Grid", val: "4pt Synchronized Lock" },
        { label: "Contrast Ratio", val: "14.2:1 (WCAG AAA)" },
        { label: "Aspect Ratio", val: "16:9 Widescreen" }
      ]
    },
    p07: {
      title: "Plate 07: Socratic Cross-Examination Tribunal & 100-Point Audit",
      desc: "Multi-persona jury evaluation scoring constructive proof, spatial egress, and recruiter trust.",
      src: "",
      badge: "94.5 / 100 TIER-1 APPOINTMENT",
      download: "plates/07_critique_dossier.json",
      isTribunal: true,
      stats: [
        { label: "Composite Score", val: "94.5 / 100" },
        { label: "Constructive Detailing", val: "95 / 100" },
        { label: "Spatial Egress", val: "100 / 100" },
        { label: "Bioclimatic Physics", val: "92 / 100" }
      ]
    }
  };

  function renderDossierPlate(plateKey) {
    const plate = DOSSIER_PLATES[plateKey];
    if (!plate) return;

    const badgeEl = document.getElementById('dossier-plate-badge');
    const titleEl = document.getElementById('dossier-plate-title');
    const descEl = document.getElementById('dossier-plate-desc');
    const downloadLink = document.getElementById('dossier-download-link');
    const svgObj = document.getElementById('dossier-svg-object');
    const tribunalView = document.getElementById('dossier-tribunal-view');
    const statsContainer = document.getElementById('dossier-stats-container');

    if (badgeEl) badgeEl.textContent = plate.badge;
    if (titleEl) titleEl.textContent = plate.title;
    if (descEl) descEl.textContent = plate.desc;
    if (downloadLink) {
      downloadLink.setAttribute('href', plate.download);
      downloadLink.setAttribute('download', plate.download.split('/').pop());
    }

    if (plate.isTribunal) {
      if (svgObj) svgObj.classList.add('hidden');
      if (tribunalView) {
        tribunalView.classList.remove('hidden');
        tribunalView.innerHTML = `
          <div class="bg-slate-900/90 border border-slate-800 rounded-xl p-6 text-slate-200">
            <div class="flex items-center justify-between pb-4 border-b border-slate-800 mb-6">
              <div>
                <span class="text-xs font-mono uppercase tracking-wider text-emerald-400 font-bold">VERDICT: TIER-1 ARCHITECTURAL APPOINTMENT</span>
                <h4 class="text-xl font-display font-bold text-white mt-1">Socratic Tribunal Evaluation Scorecard</h4>
              </div>
              <div class="text-3xl font-mono font-bold text-emerald-400">94.5<span class="text-sm text-slate-500 font-normal">/100</span></div>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div class="space-y-4">
                <h5 class="text-xs font-mono uppercase tracking-wider text-sky-400 font-bold">Dimension Breakdown</h5>
                <div class="space-y-3 font-mono text-xs">
                  <div>
                    <div class="flex justify-between mb-1"><span>1:20 Constructive Detailing</span><span class="text-sky-400 font-bold">95/100</span></div>
                    <div class="h-1.5 bg-slate-800 rounded-full overflow-hidden"><div class="h-full bg-gradient-to-r from-sky-400 to-emerald-400" style="width: 95%"></div></div>
                  </div>
                  <div>
                    <div class="flex justify-between mb-1"><span>Spatial Anatomy & PMR Egress</span><span class="text-sky-400 font-bold">100/100</span></div>
                    <div class="h-1.5 bg-slate-800 rounded-full overflow-hidden"><div class="h-full bg-gradient-to-r from-sky-400 to-emerald-400" style="width: 100%"></div></div>
                  </div>
                  <div>
                    <div class="flex justify-between mb-1"><span>Bioclimatic & Physics Logic</span><span class="text-sky-400 font-bold">92/100</span></div>
                    <div class="h-1.5 bg-slate-800 rounded-full overflow-hidden"><div class="h-full bg-gradient-to-r from-sky-400 to-emerald-400" style="width: 92%"></div></div>
                  </div>
                  <div>
                    <div class="flex justify-between mb-1"><span>Recruiter Trust & Attribution</span><span class="text-sky-400 font-bold">90/100</span></div>
                    <div class="h-1.5 bg-slate-800 rounded-full overflow-hidden"><div class="h-full bg-gradient-to-r from-sky-400 to-emerald-400" style="width: 90%"></div></div>
                  </div>
                  <div>
                    <div class="flex justify-between mb-1"><span>Swiss Typographic Grid (12-Col)</span><span class="text-sky-400 font-bold">96/100</span></div>
                    <div class="h-1.5 bg-slate-800 rounded-full overflow-hidden"><div class="h-full bg-gradient-to-r from-sky-400 to-emerald-400" style="width: 96%"></div></div>
                  </div>
                </div>
              </div>

              <div class="space-y-3">
                <h5 class="text-xs font-mono uppercase tracking-wider text-amber-400 font-bold">Passed Inquiries & Directives</h5>
                <div class="p-3.5 rounded-lg bg-slate-950/70 border border-slate-800 text-xs space-y-1.5">
                  <p class="text-white font-semibold">[Constructive Lead] Thermal Break Integrity</p>
                  <p class="text-slate-400 text-[11px]">Continuous Schöck Isokorb module decouples slab. Zero condensation verified by Glaser calculations.</p>
                </div>
                <div class="p-3.5 rounded-lg bg-slate-950/70 border border-slate-800 text-xs space-y-1.5">
                  <p class="text-white font-semibold">[Spatial Chair] Universal PMR Compliance</p>
                  <p class="text-slate-400 text-[11px]">1500mm turning clear circle in vestibule, 900mm door arcs, unobstructed fire egress corridors.</p>
                </div>
                <div class="p-3.5 rounded-lg bg-slate-950/70 border border-slate-800 text-xs space-y-1.5">
                  <p class="text-white font-semibold">[Detail Specifier] Joinery Deflection</p>
                  <p class="text-slate-400 text-[11px]">Bespoke deflection channel accommodates +15mm live ceiling sag without jamming Blum Movento runners.</p>
                </div>
              </div>
            </div>
          </div>
        `;
      }
    } else {
      if (tribunalView) tribunalView.classList.add('hidden');
      if (svgObj) {
        svgObj.classList.remove('hidden');
        svgObj.setAttribute('data', plate.src);
      }
    }

    if (statsContainer) {
      statsContainer.innerHTML = plate.stats.map(s => `
        <div class="border-b border-slate-800/60 pb-2">
          <div class="text-[10px] font-mono text-slate-400 uppercase">${s.label}</div>
          <div class="text-sm font-mono font-bold text-sky-400 mt-0.5">${s.val}</div>
        </div>
      `).join('');
    }
  }

  // Bind Dossier Tabs
  const dossierTabs = document.querySelectorAll('.dossier-tab');
  dossierTabs.forEach(tab => {
    tab.addEventListener('click', () => {
      dossierTabs.forEach(t => {
        t.className = "dossier-tab px-3.5 py-2 rounded-lg bg-slate-900/80 text-slate-400 hover:text-slate-200 hover:bg-slate-800 border border-slate-800 transition whitespace-nowrap flex items-center gap-2";
      });
      tab.className = "dossier-tab active px-3.5 py-2 rounded-lg bg-sky-500/20 text-sky-300 border border-sky-500/50 font-bold transition whitespace-nowrap flex items-center gap-2";
      const key = tab.getAttribute('data-plate');
      renderDossierPlate(key);
    });
  });

  // CLI Orchestrator Copy Button
  const copyOrchestratorBtn = document.getElementById('copy-orchestrator-cli-btn');
  if (copyOrchestratorBtn) {
    copyOrchestratorBtn.addEventListener('click', () => {
      const cmd = 'python skills/portfolio-monograph/scripts/orchestrate_case_study.py --title "Pavillon Tectonique" --output-dir my_case_study';
      copyTextToClipboard(cmd).then(() => {
        const lbl = document.getElementById('orchestrator-cli-lbl');
        if (lbl) {
          lbl.textContent = '✓ Command Copied!';
          setTimeout(() => {
            lbl.textContent = 'Copy CLI Orchestrator Command';
          }, 2000);
        }
      }).catch(() => {});
    });
  }

  renderDossierPlate('p01');

  renderLook('swiss_editorial');

  if (window.lucide) {
    lucide.createIcons();
  }
});

