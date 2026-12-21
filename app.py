# AI-generated code by Claude Sonnet 5.5 - reviewed by Laura
# All journalistic text in the following code is written by human.

"""
app.py  ·  Data story page (Streamlit)         run with:  streamlit run app.py
==========================================================================================

HOW THIS FILE IS ORGANISED
--------------------------
Every part of the page has a NUMBER (1–23, see "PAGE" at the bottom). The same number is used everywhere:

    TEXT["6"]          the words of block 6                       (section A)
    FONT_SIZES["6"]    the font size of block 6                   (section A)
    CSS class  .b6     the style of block 6                       (section D)
    "BLOCK 6"          the code that puts block 6 on the page     (section G)

Parts inside a block have letters:  1a = header waveform, 1b = title  ·  9a = chart title, 9b = scale line,
9c = labels inside the chart, 9d = caption below the chart.

Sections
    A  CONTENT        all texts + font sizes             ← edit here to change words / sizes
    B  DESIGN         colours, widths, animation ← edit here to change the look
    C  HELPERS        small functions (nothing to edit)
    D  PAGE CSS       styles of the text blocks
    E  CHART FRAME    shared look + shared JavaScript of all charts
    F  CHARTS         chart 1 (block 9), chart 2 (13), chart 3 (16), chart 4 (20)
    G  PAGE           the 23 blocks in reading order

Texts may contain simple HTML, e.g. <b>bold</b> or <a href="https://…">link</a>.
"""

import json
import re

import streamlit as st
from PIL import Image, ImageDraw

import data_prep as dp

# ══════════════════════════════════════════════════════════════════════════════════════════
# A · CONTENT  — all words on the page. 
# ══════════════════════════════════════════════════════════════════════════════════════════
TEXT = {
    "page_title": "A deep dive into Germany's most controversial podcast",  # text in the browser tab

    # ── BLOCK 1 · Header ── 1a = waveform (one bar per episode, drawn from data) · 1b = title
    #    1c = hover box labels · 1d = small caption at the bottom of the header
    "1b": "A deep dive into Germany's most controversial podcast",
    "1c_views": "{views} views",
    "1c_noguest": "No guest",
    "1c_aria": "Bar chart: views of every episode, oldest on the left",
    "1d": "Hover over the waveform to see each episode of the podcast “unscripted by Ben Berndt” from 2022 until today.",

    # ── BLOCK 2 · Teaser ──
    "2": "The German talk podcast “unscripted by Ben Berndt” claims to be the “Switzerland of "
         "podcasting”: neutral and committed to freedom of speech for everyone. Critics, however, accuse "
         "it of leaning right. This data-driven investigation puts those claims to the test by examining the "
         "podcast's guests and themes, and finds cues as to why it might feature right-wing voices prominently.",

    # ── BLOCK 3 · Byline ──
    "3": "By Laura Lugmair, 21 December 2026",

    # ── BLOCK 4 · Introduction  ──
    "4": [
        "The first ever guest in Ben Berndt's podcast [was a professional MMA "
        "fighter.](https://www.youtube.com/watch?v=r8yN6M7D--0&t=13s) They talk for almost two hours about "
        "overcoming setbacks and finding strength in God. The episode attracts roughly 120 000 views. "
        "Now, four years later [Björn Höcke takes a seat in the podcast "
        "studio.](https://www.youtube.com/watch?v=VO3QuFZ5rFg&t=1s) He is a "
        "[right-wing extremist](https://de.wikipedia.org/wiki/Bj%C3%B6rn_H%C3%B6cke) AfD politician, [who may "
        "legitimately be called a "
        "fascist](https://www.zeit.de/politik/deutschland/2019-09/afd-bjoern-hoecke-faschist-verwaltungsgericht-meinigen). "
        "Again, several hours of talk. With almost seven million views the episode makes the podcast "
        "known across the country. In 2026 it is a regular [in the German podcast "
        "charts.](https://podcastcharts.byspotify.com/de/top-podcasts)",
        "Not all the attention is positive: [politicians and journalists "
        "argue](https://www.deutschlandfunk.de/gipfelpunkt-der-entpolitisierung-von-rechtsextremismus-debatte-ueber-vierstuendiges-podcast-gespraec-102.html) "
        "that giving such a large platform to a far-right persona with no contextualization normalizes "
        "extremist views. Ben Berndt sees no problem. Contextualization is not what his podcast would be "
        "about.",
    ],

    # ── BLOCK 5 · subheading ──
    "5": "[“Whether someone is left or right, green, white or "
         "brown”](https://www.youtube.com/@ben_ungeskriptet)",

    # ── BLOCK 6 · Text block ──
    "6": [
        "In each episode another guest takes a seat in front of Berndt's microphone. Berndt [wants to be "
        "a friendly "
        "host](https://www.zeit.de/news/2026-07/06/ein-deutsches-medienphaenomen-podcaster-ben-berndt), "
        "and by his definition not a journalist. In his conversations he aims to “understand the human "
        "behind his guests” and learn from them, regardless of political views. Episodes last almost "
        "three hours on average. Berndt has one promise to everyone: no cuts, nothing edited out.",
        "As the podcast grows, so does the criticism. More and more critical voices say that the podcast would "
        "offer a big unfiltered stage to political stances, with a tendency towards positions further right. Is "
        "that so?",
    ],

    # ── BLOCK 7 · subheading ──
    "7": "The thematic turn",

    # ── BLOCK 8 · Text block ──
    "8": [
        "Let's first take a look at what the podcast is about. In the beginning, questions such as how to "
        "be successful in life, how to build a business or master psychological challenges dominate. Then "
        "there is a shift. From 2025 onwards episodes are more often about political topics. The "
        "conversations revolve around the role of media, party politics or the state of democracy and "
        "freedom of speech in Germany.",
    ],

    # ── BLOCK 9 · CHART 1 · topic shift over time ──
    "9a": "How topics shifted from lifestyle to politics, by years",  # chart title
    "9b": "This graph shows the share of episodes by main topic as a percentage of all episodes for each year. For "
          "each episode a main topic was identified using a set list of 15 "
          "topics based on transcripts.",  # scale line
    "9c_other": "Other topics",             # legend entry for the grey lines
    "9c_unit": "% of episodes",             # small label above the y-axis
    "9c_tip": "{count} of {total} episodes",  # second line in the hover box
    "9c_aria": "Line chart: share of episodes by main topic per year, 2022 to 2026",
    "9d": "Source: own collection of public YouTube data of 339 podcast episodes (08.05.2022-16.12.2026). Method: "
          "each episode was assigned one main topic out of a manually set list of 15 topics (based on transcripts) by the OpenAI model GPT-6-Luna. "
          "A random sample was manually re-checked. The number of episodes included in the graph is n=335 (2022: 22, "
          "2023: 45, 2024: 65, 2025: 100, 2026: 103). Four episodes are excluded from the analysis as no transcript was available.",  # caption

    # ── BLOCK 10 · Text block ──
    "10": [
        "The shift in themes does not prove political bias. However, it indicates a clear change in the "
        "agenda. Here, the guests matter too.",
    ],

    # ── BLOCK 11 · subheading ──
    "11": "What is discussed depends on the guest",

    # ── BLOCK 12 · Text block ──
    "12": [
        "Guests can make use of their stage in front of possibly millions: they are neither interrupted, "
        "critically questioned nor edited or cut afterwards. Whatever message they want to bring across, "
        "they can do so. So, who is taking a seat in the podcast studio?",
        "For the first time, this investigation has collected and compiled the names of all guests that "
        "have appeared on the podcast. This interactive tool makes it possible to explore who has been "
        "on the show. To date, 310 guests have taken a seat in front of the mic. 27 guests made multiple "
        "appearances. Noteworthy in this regard: Only about one in five of all guests is a woman.",
    ],

    # ── BLOCK 13 · CHART 2 · every guest as an icon ──
    "13a": "Browse all of Ben Berndt's podcast guests from 2022 until today",
    "13b": "Each circle is one guest. Hover to see name and episode date. Scroll right to see more. Click "
           "on the name to open a Google Search, click on the date to access the episode.",
    "13c_male": "Male",
    "13c_female": "Female",
    "13c_unidentified": "Gender not classified",
    "13c_prev": "Scroll left",
    "13c_next": "Scroll right",
    "13d": "Source: own collection of public YouTube data of 339 podcast episodes (08.05.2022-16.12.2026). Method: "
           "names extracted from YouTube title and description using a [local language "
           "model](https://ollama.com/); gender assumed based on the first name only [through "
           "genderize.io](https://genderize.io/). A random sample was manually re-checked. The number of unique guests included in the graph is n=310 "
           "within a total of 334 episodes. Five episodes have no guest.",

    # ── BLOCK 14 · subheading ──
    "14": "Welcome to politicians",

    # ── BLOCK 15 · Text block ──
    "15": [
        "Determining political leaning for guests is difficult. However, in the case of politicians who "
        "belong to a party, it is possible. Sixteen politicians affiliated with a German political party have "
        "appeared on the show, an analysis of the guest list shows. Similar to the shift in topics, "
        "politicians only started to appear in 2025.",
        "Across all German politician episodes, parties from the center-right to far-right are represented more "
        "often than left-wing ones. The podcast also offers a voice to smaller parties: [FDP and BSW have "
        "had no "
        "seats](https://www.bundeswahlleiterin.de/bundestagswahlen/2025/ergebnisse/bund-99.html) in the "
        "German parliament since the last national elections in February 2025 but still make up a considerable "
        "share in the podcast. Sahra Wagenknecht from BSW even visited twice, the only politician to do so.",
    ],

    # ── BLOCK 16 · CHART 3 · politicians as guests, animated timeline ──
    "16a": "Episodes with German politicians sorted by publication date",
    "16b": "The first party politician in the podcast came on in January 2025. Since then, 17 episodes with "
           "German politicians have been uploaded. The [center-right "
           "FDP](https://en.wikipedia.org/wiki/Free_Democratic_Party) and the [far-right "
           "AfD](https://en.wikipedia.org/wiki/Alternative_for_Germany) make up many of them. Hover over a circle and click "
           "to open the episode.",
    "16c_counter": "German politician episodes",
    "16c_empty": "{n} episodes, no German politician as a guest",
    "16c_replay": "Replay",
    "16c_aria": "Timeline of episodes with a politician as guest",
    "16d": "Source: own collection of public YouTube data of 339 podcast episodes (08.05.2022-16.12.2026). Method: "
           "political party classified by names matched against the "
           "[Wikidata](https://www.wikidata.org/wiki/Wikidata:Main_Page) database. The full sample was manually "
           "re-checked. Second guests (n=9) are not included in the classification.",

    # ── BLOCK 17 · Text block ──
    "17": [
        "One important limitation of the guest data: it only shows who ends up in the podcast studio. People "
        "who were invited but declined do not show in the data. A request to Berndt asking for a full "
        "list of invitees remained unanswered.",
    ],

    # ── BLOCK 18 · subheading ──
    "18": "Clicks above all",

    # ── BLOCK 19 · Text block ──
    "19": [
        "Inviting German party politicians seems to pay off for the podcast's reach. Episodes featuring German "
        "party politicians draw huge numbers of views and more engagement than other episodes. "
        "The most watched one is with AfD regional lead candidate [and now state "
        "premier](https://www.theguardian.com/world/2026/dec/08/far-right-afd-ulrich-siegmund-elected-germany-saxony-anhalt) "
        "Ulrich Siegmund, right before elections in Saxony-Anhalt. It hits more than 10.5 million views. "
        "AfD also stands out when it comes to likes. Since 2025 the four episodes with AfD politicians "
        "typically got about 36 likes per 1000 views, compared to 23 for episodes with no German "
        "politician.",
    ],

    # ── BLOCK 20 · CHART 4 · the top 5 comparison ──
    "20a": "AfD politicians are good for the numbers",
    "20b": "Toggle to see the top five for views, likes and comments of episodes with German "
           "politicians vs. all episodes with other guests.",
    "20c_views": "Views",                        # button + unit
    "20c_likes": "Likes",
    "20c_comments": "Comments",
    "20c_politicians": "Episodes with German party politicians",    # title of the left panel
    "20c_others": "All other episodes",          # title of the right panel
    "20c_together": "Top 5 together",            # small label under the sum in each panel
    "20c_noguest": "No guest",                   # name shown for an episode without a guest
    "20d": "Source: own collection of public YouTube data of 339 podcast episodes (08.05.2022-16.12.2026). Method: "
           "comparison of episodes with identified German politicians (n=17) against all other episodes "
           "(n=322) by total numbers of views, likes and comments.",

    # ── BLOCK 21 · Text block ──
    "21": [
        "Podcast host Ben Berndt is driven by numbers, [“SPIEGEL” journalists say"
        "](https://www.spiegel.de/politik/deutschland/ben-berndt-und-sein-podcast-ungescriptet-ob-das-alles-stimmt-steht-auf-einem-anderen-blatt-a-be50afde-179c-4244-ac1b-b6378053361c) "
        "after meeting him for an interview. What matters most to him is to keep the podcast growing, they report. "
        "Berndt's dream is hosting the best-known German-speaking podcast all over Europe. The numbers "
        "suggest: (AfD) guests and talking about politics might be a way to go.",
    ],

    # ── BLOCK 22 · Closing divider ──

    # ── BLOCK 23 · Transparency note ──
    "23a": "Transparency note:",
    "23b": "All data and numbers used in this article were collected up to the editorial deadline of 16 "
           "December 2026. The data including the guest list is available on [GitHub](https://github.com/lugmoarin/ben-uncoded). Transcripts are available upon request. For further "
           "questions about the data and methodology used in this piece, [please contact "
           "me](mailto:laura.lugmair@student.uva.nl).",
}

# Font sizes. Same keys as TEXT. Any CSS size works: "18px", "1.2rem", "clamp(2rem, 5vw, 3.8rem)".
BODY_SIZE = "1.15rem"  # one place to change ALL running text at once
FONT_SIZES = {
    "1b": "clamp(2.1rem, 6.2vw, 3.9rem)",  # title in the header (vw = share of the header width)
    "2": "1.35rem",                      # teaser
    "3": "0.95rem",                      # byline
    "4": BODY_SIZE,
    "5": "2rem",                         # subheadings (5, 7, 11, 14, 18)
    "6": BODY_SIZE,
    "7": "2rem",
    "8": BODY_SIZE,
    "10": BODY_SIZE,
    "11": "2rem",
    "12": BODY_SIZE,
    "14": "2rem",
    "15": BODY_SIZE,
    "17": BODY_SIZE,
    "18": "2rem",
    "19": BODY_SIZE,
    "21": BODY_SIZE,
    "23a": "1.05rem",                    # transparency note: title
    "23b": "0.95rem",                    # transparency note: text
}

# Font sizes INSIDE all four charts (same for every chart on purpose, so they look like one family).
CHART_FONT_SIZES = {
    "title": "1.2rem",     # 9a / 13a / 16a / 20a
    "sub": "0.92rem",      # 9b / 13b / 16b / 20b
    "label": "0.84rem",    # legend, direct labels, names next to bars
    "axis": "0.8rem",      # axis numbers, ruler
    "caption": "0.78rem",  # 9d / 13d / 16d / 20d
}

# ══════════════════════════════════════════════════════════════════════════════════════════
# B · DESIGN  — colours, widths, animation speeds
# ══════════════════════════════════════════════════════════════════════════════════════════
COLORS = {
    "bg": "#12141A",        # page background
    "surface": "#1A1D26",   # chart cards, boxes
    "surface2": "#232734",  # pills, tooltips, ruler
    "line": "#2F3443",      # thin lines, borders
    "text": "#FFFFFF",      # headings
    "muted": "#A9B0BF",     # secondary text
    "red": "#E5484D",       # main accent
    "amber": "#F5A524",
    "teal": "#2DC4B2",
    "blue": "#6C8DFF",
    "grey": "#6B7285",      # the "other topics" lines
}
LINK_LINE = "rgba(255,255,255,.38)"  # the thin underline of links (turns red when you hover)
BODY_TEXT_COLOR = "#EEF0F5"  # running text
FONT_FAMILY = 'Arial, "Helvetica Neue", Helvetica, sans-serif'

PAGE_WIDTH = 920  # px: ONE width for everything (header, text, charts, note). Smaller = shorter text lines.
                  # Below about 880 the timeline in chart 3 starts to scroll sideways.

# Block 1 (header): the waveform. Both numbers are shares of HERO_HEIGHT.
HERO_HEIGHT = 560          # px
HERO_WAVE = {"middle": 0.40,      # where the centre line of the waveform lies (0 = top, 1 = bottom)
             "amplitude": 0.30}   # half height of the highest bar

# Chart 1 (block 9): colours of the four highlighted lines + which years are shaded
TOPIC_COLORS = {
    "media": COLORS["red"],
    "parties_democracy": COLORS["amber"],
    "personal_development": COLORS["teal"],
    "work_business": COLORS["blue"],
}
SHIFT_YEARS = (2025, 2026)

# Chart 2 (block 13): icon colours by gender, and the size of the scroll area
GENDER_COLORS = {"male": COLORS["blue"], "female": COLORS["red"], "unidentified": "#8E94A8"}
GUEST_GRID = {"rows": 5, "size": 48, "gap": 14}  # rows of icons · icon diameter px · space px

# Chart 3 + 4 (blocks 15, 19): party colours
PARTY_COLORS = {
    "AfD": "#009EE0",
    "CDU": "#8E94A3",    # official colour is black, which is invisible on a dark page
    "SPD": "#E3000F",
    "FDP": "#FFED00",
    "GRÜNE": "#4CAF3A",
    "LINKE": "#D0399A",
    "BSW": "#B5527A",
    "PARTEI": "#C8283C",
}
PARTY_FALLBACK = "#8E94A3"
OTHER_EPISODES_COLOR = "#8FA0C2"  # chart 4: bars of the episodes WITHOUT a politician

POLITICIAN_POP_MS = 700  # pause between two politicians popping up in chart 3 (block 16)

# Start height of each chart frame in px.
CHART_HEIGHTS = {"9": 700, "13": 630, "16": 670, "20": 600}

# ══════════════════════════════════════════════════════════════════════════════════════════
# page config 
# ══════════════════════════════════════════════════════════════════════════════════════════
def play_icon() -> Image.Image:
    """The small icon in the browser tab: a plain black play triangle with a thin white edge (so it also shows on
    dark browser tabs). Drawn big, then shrunk = smooth edges. For a pure black triangle delete the draw.line(...) row."""
    img = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    triangle = [(66, 30), (66, 226), (226, 128)]
    draw.polygon(triangle, fill="white")
    draw.line(triangle + [triangle[0]], fill="white", width=26, joint="curve")
    draw.polygon([(78, 52), (78, 204), (200, 128)], fill="black")
    return img.resize((64, 64), Image.LANCZOS)


st.set_page_config(page_title=TEXT["page_title"], page_icon=play_icon(), layout="wide",
                   initial_sidebar_state="collapsed")


# ══════════════════════════════════════════════════════════════════════════════════════════
# C · HELPERS
# ══════════════════════════════════════════════════════════════════════════════════════════
LINK = re.compile(r"\[([^\]]+)\]\(((?:https?://|mailto:)[^)\s]+)\)")


def links(text: str) -> str:
    """Turns [word](https://...) into a clickable link (opens in a new tab; [word](mailto:...) opens an e-mail)."""
    def one(m):
        url = m.group(2).replace("&", "&amp;")
        blank = ' target="_blank" rel="noopener noreferrer"' if url.startswith("http") else ""
        return f'<a href="{url}"{blank}>{m.group(1)}</a>'
    return LINK.sub(one, text)


def html(s: str) -> None:
    """Puts HTML on the page. Whitespace is collapsed so Markdown never misreads it. Links: see links()."""
    st.markdown(links(" ".join(s.split())), unsafe_allow_html=True)


def rgba(hex_color: str, alpha: float) -> str:
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{alpha})"


def fill(template: str, values: dict) -> str:
    """Replaces __KEY__ placeholders in a template string."""
    for key, val in values.items():
        template = template.replace(f"__{key}__", str(val))
    return template


@st.cache_data
def load_data(csv_mtime: float):
    """Reads the CSV once. csv_mtime is only there so that the data refreshes when you change the CSV."""
    df = dp.load_videos()
    return dp.topic_shift(df), dp.guests(df), dp.politicians(df), dp.top_episodes(df), dp.all_episodes(df)


def paragraphs(key: str) -> str:
    return "".join(f"<p>{p}</p>" for p in TEXT[key])


def embed(page: str, height: int) -> None:
    """Shows a self-contained HTML page in a frame of the given height (px). Uses st.iframe (new Streamlit)
    or components.html (older Streamlit). Charts then fit the frame to their content themselves (fitFrame)."""
    if hasattr(st, "iframe"):
        st.iframe(page, height=height)
    else:
        import streamlit.components.v1 as components
        components.html(page, height=height)


def to_json(obj) -> str:
    return json.dumps(obj).replace("</", "<\\/")  # safe inside a <script> tag


# ══════════════════════════════════════════════════════════════════════════════════════════
# D · PAGE CSS  — style of header, text blocks, subheadings, dividers, boxes
# ══════════════════════════════════════════════════════════════════════════════════════════
PAGE_CSS = r"""
/* hide Streamlit's own chrome, set background + font */
html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
  background: __BG__ !important; color: __TEXT__; color-scheme: dark; font-family: __FONT__;
}
header[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"], footer { display: none !important; }
[data-testid="stMainBlockContainer"] { max-width: calc(__PAGE_W__px + 48px); padding: 24px 24px 96px; }  /* ONE width for everything */
[data-testid="stVerticalBlock"] { gap: 0 !important; }
.stMarkdown, .stMarkdown * { font-family: __FONT__; }
.stMarkdown p { color: inherit; }
[data-testid="stMarkdownContainer"] { margin-bottom: 0 !important; }  /* Streamlit pulls every text 16px up; undo it so our margins are exact */
[data-testid="stElementContainer"]:has(iframe) { margin: 1.5rem 0; height: auto !important; }  /* charts set their own height */
[data-testid="stElementContainer"]:has(iframe):last-child { margin: 0; height: 0 !important; overflow: hidden; }  /* the invisible scroll-effects frame */
iframe { border: 0; border-radius: 28px; display: block; }
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-thumb { background: #3A4052; border-radius: 99px; }

/* 1 · header: a frame like the charts, but without margin and with round corners only on top
   (the marker div right before it tells the CSS which frame is the header) */
[data-testid="stElementContainer"]:has(.hero-mark) + [data-testid="stElementContainer"] { margin: 0 !important; }
[data-testid="stElementContainer"]:has(.hero-mark) + [data-testid="stElementContainer"] iframe { border-radius: 32px 32px 0 0; }

/* 2–4, 6, 8, 10, 12, 15, 17, 19, 21 · text (same width as the charts) */
.b2 { font-style: italic; line-height: 1.5; margin-top: .4rem; }
.b3 { color: __MUTED__; margin-top: 1rem; margin-bottom: 1.6rem; }
.tx p { margin: 0 0 1.05em; line-height: 1.7; color: __BODY__; }
.tx p:last-child { margin-bottom: 0; }
/* links inside any text: white, thin quiet underline, red on hover */
.tx a, .sh a, .b2 a, .b3 a, .note a { color: #fff !important; text-decoration: underline !important;
    text-decoration-color: __LINK_LINE__ !important; text-decoration-thickness: 1px !important;
    text-underline-offset: 4px !important; transition: color .2s, text-decoration-color .2s; }
.tx a:hover, .sh a:hover, .b2 a:hover, .b3 a:hover, .note a:hover { color: __RED__ !important; text-decoration-color: __RED__ !important; }

/* 5, 7, 11, 14, 18 · subheadings (small red bar above) */
.sh { margin-top: 2.5rem; margin-bottom: .8rem; font-weight: 800; line-height: 1.15; letter-spacing: -0.015em; color: #fff; }
.sh::before { content: ""; display: block; width: 44px; height: 5px; border-radius: 99px; background: __RED__; margin-bottom: 12px; }

/* 22 · closing divider */
.end { display: flex; justify-content: center; align-items: center; gap: 10px; margin: 2.6rem 0 2rem; }
.end span { width: 10px; height: 10px; border-radius: 99px; background: #3A4052; transition: width .8s cubic-bezier(.2,.8,.2,1); }
.end span:nth-child(2) { background: __RED__; }
.end.in span:nth-child(2) { width: 72px; }

/* 23 · transparency note */
.note { padding: 1.4rem 1.6rem; border-radius: 26px; background: __SURFACE__;
        border: 1px solid __LINE__; display: flex; gap: 16px; align-items: flex-start; }
.note .ic { flex: 0 0 38px; height: 38px; border-radius: 50%; background: __RED_A18__; color: __RED__; display: grid;
            place-items: center; font-weight: 800; font-style: italic; font-family: Georgia, serif; font-size: 1.2rem; }
.note .b23a { margin: 0 0 .35rem; font-weight: 800; color: #fff; }
.note .b23b { margin: 0; color: __MUTED__; line-height: 1.6; }

/* scroll reveal (only used if the scroll script in section G works; otherwise everything is simply visible) */
.rv-wait { opacity: 0; transform: translateY(18px) scale(.985); }
.rv-wait.in { opacity: 1; transform: none; transition: opacity .8s ease, transform .8s cubic-bezier(.2,.8,.2,1); }
@media (prefers-reduced-motion: reduce) { .rv-wait, .rv-wait.in { opacity: 1; transform: none; transition: none; } }
"""


def build_page_css() -> str:
    c = COLORS
    css = fill(PAGE_CSS, {
        "BG": c["bg"], "SURFACE": c["surface"], "LINE": c["line"], "TEXT": c["text"], "MUTED": c["muted"],
        "RED": c["red"], "BODY": BODY_TEXT_COLOR, "FONT": FONT_FAMILY,
        "PAGE_W": PAGE_WIDTH,
        "RED_A18": rgba(c["red"], .18), "LINK_LINE": LINK_LINE,
    })
    md = ".stMarkdown"  # raises specificity 
    sizes = "".join(f"{md} .b{k}, {md} .b{k} p {{ font-size: {v}; }}" for k, v in FONT_SIZES.items())
    return css + sizes


# ══════════════════════════════════════════════════════════════════════════════════════════
# E · CHART FRAME  — every chart is a small self-contained web page inside an iframe.
#     This section is the shared look (card, title, caption, tooltip) + shared JavaScript.
# ══════════════════════════════════════════════════════════════════════════════════════════
CHART_HTML = r"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark">
<style>__THEME__ __BASE_CSS__ __CSS__</style></head><body>
<div class="card"><h3>__TITLE__</h3><p class="sub">__SUB__</p>__BODY__<p class="cap">__CAP__</p></div>
__D3__
<script>
const CFG = __CFG__;
const DATA = __DATA__;
const L = CFG.labels, C = CFG.colors;
__COMMON_JS__
__SCRIPT__
</script></body></html>"""

D3_TAG = '<script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js"></script>'

BASE_CSS = r"""
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--bg);color:var(--text);font-family:var(--font)}
.card{background:var(--surface);border:1px solid var(--line);border-radius:28px;padding:26px 30px 22px;overflow:hidden}
.card h3{margin:0 0 6px;font-size:var(--fs-title);font-weight:800;line-height:1.25;letter-spacing:-.01em}
.card .sub{margin:0 0 18px;color:var(--muted);font-size:var(--fs-sub);line-height:1.45;max-width:760px}
.card a{color:var(--text);text-decoration:underline;text-decoration-color:var(--link-line);text-decoration-thickness:1px;text-underline-offset:3px;transition:color .2s,text-decoration-color .2s}
.card a:hover{color:var(--red);text-decoration-color:var(--red)}
.card .cap{margin:20px 0 0;padding-top:14px;border-top:1px solid var(--line);color:var(--muted);font-size:var(--fs-caption);line-height:1.55}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}
.pill{display:inline-flex;align-items:center;gap:8px;padding:6px 13px;border-radius:999px;background:var(--surface2);
  border:1px solid var(--line);font-size:var(--fs-label);color:var(--text);transition:opacity .15s}
.pill i{width:10px;height:10px;border-radius:50%;background:var(--c);display:inline-block}
.btn{font:inherit;font-size:var(--fs-label);color:var(--text);background:var(--surface2);border:1px solid var(--line);
  border-radius:999px;padding:7px 16px;cursor:pointer;transition:background .15s}
.btn:hover{background:var(--red)}
text{font-family:var(--font)}
text.axis{fill:var(--muted);font-size:var(--fs-axis)}
/* tooltip */
.tip{position:fixed;z-index:50;max-width:290px;padding:12px 15px;border-radius:18px;background:var(--surface2);
  border:1px solid rgba(255,255,255,.16);box-shadow:0 14px 40px rgba(0,0,0,.55);font-size:var(--fs-label);line-height:1.45;
  opacity:0;transform:translateY(4px);transition:opacity .14s,transform .14s;pointer-events:none}
.tip.sticky.on{pointer-events:auto}
.tip.on{opacity:1;transform:none}
.tip .tn{font-weight:800;font-size:calc(var(--fs-label) * 1.1);display:flex;align-items:center;gap:8px}
.tip .dot{width:10px;height:10px;border-radius:50%;display:inline-block;flex:none}
.tip .tp{color:var(--muted)}
.tip .td{margin-top:4px;display:flex;flex-direction:column;gap:2px}
.tip a{color:var(--text);text-decoration:underline;text-decoration-color:var(--link-line);text-decoration-thickness:1px;text-underline-offset:3px}
.tip a:hover{color:var(--red);text-decoration-color:var(--red)}
"""

COMMON_JS = r"""
const $ = (s, r = document) => r.querySelector(s);
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const sleep = ms => new Promise(r => setTimeout(r, reduce ? 0 : ms));

// runs fn once, as soon as el is on screen
function whenVisible(el, fn, threshold = 0.25) {
  if (!('IntersectionObserver' in window)) { fn(); return; }
  const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); fn(); } }, { threshold });
  io.observe(el);
}

// hover box. sticky = true: box stays open while the mouse is on it (needed for links)
function makeTip(sticky) {
  const el = document.createElement('div');
  el.className = 'tip' + (sticky ? ' sticky' : '');
  document.body.appendChild(el);
  let timer = null;
  const api = {
    el,
    // rect = what the box points at. o.x = horizontal centre of the box (default: centre of rect),
    // o.gap = distance to rect (default 10; a negative number lets the box overlap rect, so the mouse can reach it)
    show(htmlText, rect, o = {}) {
      clearTimeout(timer);
      el.innerHTML = htmlText;
      el.classList.add('on');
      const w = el.offsetWidth, h = el.offsetHeight, m = 8, gap = o.gap ?? 10;
      let x = (o.x ?? rect.left + rect.width / 2) - w / 2;
      let y = rect.top - h - gap;
      if (y < m) y = rect.bottom + gap;
      x = Math.max(m, Math.min(x, innerWidth - w - m));
      y = Math.max(m, Math.min(y, innerHeight - h - m));
      el.style.left = x + 'px'; el.style.top = y + 'px';
    },
    keep() { clearTimeout(timer); },                                   // cancels a pending hide()
    isOpen() { return el.classList.contains('on'); },
    hide(delay = 0) { clearTimeout(timer); timer = setTimeout(() => el.classList.remove('on'), delay); },
  };
  el.addEventListener('mouseenter', () => clearTimeout(timer));
  el.addEventListener('mouseleave', () => api.hide(200));
  document.addEventListener('click', e => { if (!el.contains(e.target)) api.hide(0); });
  return api;
}

// makes the frame exactly as tall as the chart card (the height set in Python is only the start value)
(function fitFrame() {
  try {
    const frame = window.frameElement, card = document.querySelector('.card');
    if (!frame || !card) return;
    const fit = () => { frame.style.height = Math.ceil(card.getBoundingClientRect().height) + 'px'; };
    new ResizeObserver(fit).observe(card); fit();
  } catch (err) { /* not allowed here: the height from Python stays */ }
})();
"""


def theme_css() -> str:
    """Colours, font and font sizes as CSS variables (the same for the header and all charts)."""
    return ":root{" + "".join(f"--{k}:{v};" for k, v in COLORS.items()) + f"--link-line:{LINK_LINE};--font:{FONT_FAMILY};" \
        + "".join(f"--fs-{k}:{v};" for k, v in CHART_FONT_SIZES.items()) + "}"


def render_chart(block: str, body: str, script: str, data: dict, caption_vars: dict, css: str = "",
                 d3: bool = True, extra_cfg: dict | None = None) -> None:
    """Builds one chart page from the texts of the block (e.g. 9a, 9b, 9c_*, 9d) and shows it."""
    labels = {k.split("_", 1)[1]: v for k, v in TEXT.items() if k.startswith(f"{block}c_")}
    cfg = {
        "colors": COLORS, "topicColors": TOPIC_COLORS, "genderColors": GENDER_COLORS,
        "shift": SHIFT_YEARS, "guests": GUEST_GRID, "popMs": POLITICIAN_POP_MS, "labels": labels,
    }
    cfg.update(extra_cfg or {})
    page = fill(CHART_HTML, {
        "THEME": theme_css(), "BASE_CSS": BASE_CSS, "CSS": css,
        "TITLE": links(TEXT[f"{block}a"]), "SUB": links(TEXT[f"{block}b"]),
        "CAP": links(TEXT[f"{block}d"].format(**caption_vars)),
        "BODY": body, "D3": D3_TAG if d3 else "", "CFG": to_json(cfg), "DATA": to_json(data),
        "COMMON_JS": COMMON_JS, "SCRIPT": script,
    })
    embed(page, CHART_HEIGHTS[block])


# ══════════════════════════════════════════════════════════════════════════════════════════
# F · CHARTS
# ══════════════════════════════════════════════════════════════════════════════════════════

# ── HEADER · BLOCK 1 · waveform: one bar per episode, height = views ─────────────────────
#    1a waveform · 1b title · 1c hover labels · 1d caption (texts in section A, size and position in section B)
HERO_HTML = r"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark">
<style>__THEME__ __BASE_CSS__ __CSS__</style></head><body>
<div class="hero"><svg id="wave" role="img" aria-label="__ARIA__"></svg>
<h1 class="h1">__TITLE__</h1><p class="hcap">__CAP__</p></div>
<script>
const CFG = __CFG__;
const DATA = __DATA__;
const L = CFG.labels, C = CFG.colors;
__COMMON_JS__
__SCRIPT__
</script></body></html>"""

HERO_CSS = r"""
.hero{position:relative;height:__HERO_H__px;overflow:hidden;display:flex;align-items:flex-end;
  padding:0 0 96px;
  background:radial-gradient(ellipse 60% 55% at 82% 40%,__RED_GLOW__,transparent 70%)}
.hero::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:linear-gradient(180deg,__BG_A0__ 30%,__BG_A55__ 64%,__BG__ 100%)}   /* fades into the page */
#wave{position:absolute;inset:0;width:100%;height:100%;display:block}
.h1{position:relative;z-index:1;margin:0;max-width:900px;color:#fff;font-weight:800;line-height:1.07;letter-spacing:-.02em;
  font-size:__H1_SIZE__;text-shadow:0 2px 26px rgba(0,0,0,.55);pointer-events:none}   /* hover reaches the bars below */
.hcap{position:absolute;z-index:1;left:0;right:0;bottom:26px;margin:0;
  color:var(--muted);font-size:var(--fs-caption);line-height:1.5;max-width:760px;pointer-events:none}
.bar.on{fill:#fff;fill-opacity:1}
.bar.grow{transform-box:fill-box;transform-origin:center;
  animation:grow .9s cubic-bezier(.2,.8,.2,1) calc(var(--i) * 3.5ms) backwards}
@keyframes grow{from{transform:scaleY(0);opacity:0}}
@media (prefers-reduced-motion:reduce){.bar.grow{animation:none}}
"""

HERO_JS = r"""
const E = DATA.episodes, n = E.length;
const svg = $('#wave'), tip = makeTip(true);
const fmtNum = new Intl.NumberFormat('en-US');
const vmax = Math.max(...E.map(e => e.views));

// colour of bar i: quiet grey for the oldest episodes, the red of the page for the newest
const rgb = hex => [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16));
const c0 = rgb(C.grey), c1 = rgb(C.red);
const colorOf = t => 'rgb(' + c0.map((a, k) => Math.round(a + (c1[k] - a) * t ** 1.6)).join(',') + ')';

let step = 1, padL = 0, mid = 0, heights = [], bars = [], hot = -1, first = true;

function draw(animate) {
  const W = svg.clientWidth, H = svg.clientHeight;
  padL = Math.min(40, W * 0.03); step = (W - 2 * padL) / n; mid = CFG.wave.middle * H;
  const amp = CFG.wave.amplitude * H, bw = Math.max(1, step * 0.68);
  // square-root scale: the small episodes of 2022 stay visible next to the 10-million hit
  heights = E.map(e => Math.max(6, 2 * amp * Math.sqrt(e.views / vmax)));
  svg.innerHTML = E.map((e, i) =>
    `<rect class="bar${animate ? ' grow' : ''}" style="--i:${i}" x="${padL + i * step + (step - bw) / 2}" y="${mid - heights[i] / 2}"
       width="${bw}" height="${heights[i]}" rx="${bw / 2}" fill="${colorOf(i / (n - 1))}" fill-opacity="${0.55 + 0.45 * i / (n - 1)}"/>`).join('');
  bars = [...svg.children]; hot = -1;
}
new ResizeObserver(() => { draw(first); first = false; }).observe(svg);   // draws once, and again if the width changes

// which bar is under the pointer? (the bar's column, and a little room above and below it)
const ZONE = 18;
function barAt(ev) {
  const r = svg.getBoundingClientRect(), i = Math.floor((ev.clientX - r.left - padL) / step);
  if (i < 0 || i >= n) return -1;
  return Math.abs(ev.clientY - r.top - mid) <= Math.max(heights[i] / 2, 12) + ZONE ? i : -1;
}
const mark = i => { if (hot >= 0) bars[hot].classList.remove('on'); hot = i; if (i >= 0) bars[i].classList.add('on'); };

function open(i) {
  mark(i);
  const e = E[i];
  tip.show(`<div class="tn">${esc(e.name || L.noguest)}</div>
    <div class="td"><a href="${e.url}" target="_blank" rel="noopener">${e.date}</a>
    <span class="tp">${L.views.replace('{views}', fmtNum.format(e.views))}</span></div>`, bars[i].getBoundingClientRect(), { gap: 6 });
}
svg.addEventListener('pointermove', ev => {
  if (ev.pointerType !== 'mouse') return;
  const i = barAt(ev);
  svg.style.cursor = i >= 0 ? 'pointer' : 'default';
  if (i < 0) { mark(-1); tip.hide(350); }
  else if (i !== hot) open(i);
  else tip.keep();
});
svg.addEventListener('pointerleave', ev => { if (ev.pointerType === 'mouse') { mark(-1); tip.hide(350); } });
svg.addEventListener('click', ev => { const i = barAt(ev); if (i >= 0) { open(i); ev.stopPropagation(); } });   // touch screens
"""


def render_hero(data: dict) -> None:
    """Builds the header (waveform + title + caption) as a frame of its own and shows it."""
    labels = {k.split("_", 1)[1]: v for k, v in TEXT.items() if k.startswith("1c_")}
    css = fill(HERO_CSS, {
        "HERO_H": HERO_HEIGHT, "BG": COLORS["bg"], "BG_A0": rgba(COLORS["bg"], 0), "BG_A55": rgba(COLORS["bg"], .55),
        "RED_GLOW": rgba(COLORS["red"], .2), "H1_SIZE": FONT_SIZES["1b"],
    })
    page = fill(HERO_HTML, {
        "THEME": theme_css(), "BASE_CSS": BASE_CSS, "CSS": css, "TITLE": TEXT["1b"], "ARIA": TEXT["1c_aria"],
        "CAP": TEXT["1d"].format(n=len(data["episodes"])),
        "CFG": to_json({"colors": COLORS, "labels": labels, "wave": HERO_WAVE}), "DATA": to_json(data),
        "COMMON_JS": COMMON_JS, "SCRIPT": HERO_JS,
    })
    embed(page, HERO_HEIGHT)


# ── CHART 1 · BLOCK 9 · line chart: topic shift ─────────────────────────────────────────
#    9a title · 9b scale line · 9c in-chart labels · 9d caption (texts in section A)
C1_BODY = '<div class="pills" id="legend"></div><div id="chart"></div>'
C1_CSS = r"""
#chart svg{display:block;overflow:visible}
.endlbl{font-size:var(--fs-label);font-weight:700}
"""
C1_JS = r"""
const years = DATA.years, topics = DATA.topics, TC = CFG.topicColors;
const wrap = $('#chart'), tip = makeTip(false);
const heightFor = w => (w < 640 ? 380 : 450);                     // chart height in px: phone / desktop
wrap.style.minHeight = heightFor(wrap.clientWidth) + 'px';        // reserve the space so the page does not jump
const colorOf = t => t.highlight ? TC[t.key] : C.grey;
const ymax = Math.ceil(d3.max(topics, t => d3.max(t.shares)) / 5) * 5;   // 27.3 -> 30
let started = false, current = null;

// legend pills (hovering a pill highlights its line)
const legend = $('#legend');
topics.filter(t => t.highlight).forEach(t => legend.insertAdjacentHTML('beforeend',
  `<span class="pill" data-key="${t.key}" style="--c:${TC[t.key]}"><i></i>${esc(t.label)}</span>`));
legend.insertAdjacentHTML('beforeend',
  `<span class="pill" data-key="_grey" style="--c:${C.grey}"><i></i>${esc(L.other)}</span>`);
legend.querySelectorAll('.pill').forEach(p => {
  p.addEventListener('mouseenter', () => emphasize(p.dataset.key));
  p.addEventListener('mouseleave', () => emphasize(null));
});

// key = topic key, '_grey' = all grey lines, null = reset
function emphasize(key) {
  d3.selectAll('.topic').each(function () {
    const g = d3.select(this), k = g.attr('data-key'), hl = g.attr('data-hl') === '1';
    const on = key === null || k === key || (key === '_grey' && !hl);
    const lift = !hl && key !== null && on;                       // a grey line that is being looked at
    g.select('.ln').attr('opacity', on ? (hl || key !== null ? 1 : 0.55) : 0.12)
      .attr('stroke', lift ? C.muted : g.attr('data-col'))
      .attr('stroke-width', lift ? 2.6 : (hl ? 3.5 : 1.6));
    g.selectAll('.dot').attr('opacity', on ? 1 : 0.15);
  });
  d3.selectAll('.pill').style('opacity', function () { return key === null || this.dataset.key === key ? 1 : 0.4; });
}

function render(animate) {
  wrap.innerHTML = '';
  const W = wrap.clientWidth, narrow = W < 640;
  const H = heightFor(W);
  wrap.style.minHeight = H + 'px';
  const m = { top: 30, right: narrow ? 22 : 184, bottom: 42, left: 48 };
  const iw = W - m.left - m.right, ih = H - m.top - m.bottom;
  const x = d3.scaleLinear().domain([years[0], years[years.length - 1]]).range([0, iw]);
  const y = d3.scaleLinear().domain([0, ymax]).range([ih, 0]);
  const svg = d3.select(wrap).append('svg').attr('width', W).attr('height', H).attr('role', 'img').attr('aria-label', L.aria);
  const g = svg.append('g').attr('transform', `translate(${m.left},${m.top})`);
  const fade = (sel, delay) => { if (animate && !reduce) sel.attr('opacity', 0).transition().delay(delay).duration(800).attr('opacity', 1); };

  // highlighted years (the shift)
  const bx0 = x(CFG.shift[0] - 0.25), bx1 = x(CFG.shift[1]) + (narrow ? 14 : 10);   // 10 px: stays clear of the end labels
  const band = g.append('g');
  band.append('rect').attr('x', bx0).attr('y', 0).attr('width', bx1 - bx0).attr('height', ih).attr('rx', 18)
    .attr('fill', C.red).attr('fill-opacity', 0.07);
  fade(band, 2100);

  // grid + axis
  g.append('text').attr('class', 'axis').attr('x', -m.left + 4).attr('y', -16).text(L.unit);
  y.ticks(ymax / 5).forEach(v => {
    g.append('line').attr('x1', 0).attr('x2', iw).attr('y1', y(v)).attr('y2', y(v))
      .attr('stroke', C.line).attr('stroke-width', v === 0 ? 1.6 : 1);
    g.append('text').attr('class', 'axis').attr('x', -10).attr('y', y(v)).attr('dy', '0.35em').attr('text-anchor', 'end').text(v + '%');
  });
  years.forEach(yr => g.append('text').attr('class', 'axis').attr('x', x(yr)).attr('y', ih + 28).attr('text-anchor', 'middle').text(yr));

  // lines: grey first, coloured on top
  const line = d3.line().x((v, i) => x(years[i])).y(v => y(v));
  const hlTopics = topics.filter(t => t.highlight);
  const order = [...topics].sort((a, b) => a.highlight - b.highlight);
  const linesG = g.append('g');
  order.forEach((t, k) => {
    const col = colorOf(t), hl = t.highlight;
    const grp = linesG.append('g').attr('class', 'topic').attr('data-key', t.key).attr('data-hl', hl ? 1 : 0).attr('data-col', col);
    const path = grp.append('path').attr('class', 'ln').attr('d', line(t.shares)).attr('fill', 'none').attr('stroke', col)
      .attr('stroke-width', hl ? 3.5 : 1.6).attr('stroke-linecap', 'round').attr('stroke-linejoin', 'round').attr('opacity', hl ? 1 : 0.55);
    const dots = hl ? grp.selectAll('.dot').data(t.shares).join('circle').attr('class', 'dot')
      .attr('cx', (v, i) => x(years[i])).attr('cy', v => y(v)).attr('r', 5.2).attr('fill', col)
      .attr('stroke', C.surface).attr('stroke-width', 2) : null;
    if (animate && !reduce) {
      const start = hl ? 700 + hlTopics.indexOf(t) * 180 : k * 45, dur = hl ? 1700 : 1100;
      const len = path.node().getTotalLength();
      path.attr('stroke-dasharray', `${len} ${len}`).attr('stroke-dashoffset', len)
        .transition().delay(start).duration(dur).ease(d3.easeCubicInOut).attr('stroke-dashoffset', 0)
        .on('end', () => path.attr('stroke-dasharray', null));
      if (dots) dots.attr('opacity', 0).transition().delay((v, i) => start + dur * (i / (years.length - 1)) * 0.9).duration(300).attr('opacity', 1);
    }
  });

  // direct labels at the line ends (wide screens only), pushed apart if they would overlap
  if (!narrow) {
    const items = hlTopics.map(t => ({ t, y: y(t.shares[t.shares.length - 1]) })).sort((a, b) => a.y - b.y);
    for (let i = 1; i < items.length; i++) if (items[i].y - items[i - 1].y < 19) items[i].y = items[i - 1].y + 19;
    const lbl = g.append('g');
    items.forEach(it => lbl.append('text').attr('class', 'endlbl').attr('x', iw + 16).attr('y', it.y).attr('dy', '0.35em')
      .attr('fill', TC[it.t.key]).text(it.t.label));
    fade(lbl, 2300);
  }

  // hover: invisible fat lines on top, nearest year is picked from the mouse position
  const mark = g.append('circle').attr('r', 8).attr('fill', 'none').attr('stroke', '#fff').attr('stroke-width', 2.5)
    .attr('opacity', 0).style('pointer-events', 'none');
  const hitG = g.append('g');
  order.forEach(t => {
    hitG.append('path').attr('d', line(t.shares)).attr('fill', 'none').attr('stroke', 'transparent').attr('stroke-width', 18)
      .style('cursor', 'pointer')
      .on('mousemove', ev => {
        const i = Math.max(0, Math.min(years.length - 1, Math.round(x.invert(d3.pointer(ev, g.node())[0]) - years[0])));
        if (current !== t.key) { current = t.key; emphasize(t.key); }
        mark.attr('cx', x(years[i])).attr('cy', y(t.shares[i])).attr('opacity', 1);
        tip.show(`<div class="tn"><i class="dot" style="background:${colorOf(t)}"></i>${esc(t.label)}</div>
          <div class="tp">${years[i]}: <b style="color:#fff">${t.shares[i].toFixed(1)}%</b></div>
          <div class="tc">${L.tip.replace('{count}', t.counts[i]).replace('{total}', DATA.totals[i])}</div>`,
          mark.node().getBoundingClientRect());
      })
      .on('mouseleave', () => { current = null; emphasize(null); mark.attr('opacity', 0); tip.hide(0); });
  });
}

whenVisible(wrap, () => { started = true; render(true); }, 0.3);
let rt, lastW = wrap.clientWidth;      // redraw only when the WIDTH changes (not for every tiny resize)
addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => {
  if (started && wrap.clientWidth !== lastW) { lastW = wrap.clientWidth; render(false); } }, 150); });
"""

# ── CHART 2 · BLOCK 13 · scrollable grid of guests ───────────────────────────────────────
#    13a title · 13b scale line · 13c legend/button labels · 13d caption
# the round person icon (used by chart 2 and chart 3): background = colour --c
PERSON_ICON = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><clipPath id="pc"><circle cx="50" cy="50" r="50"/></clipPath></defs>
<symbol id="person" viewBox="0 0 100 100"><circle cx="50" cy="50" r="50" style="fill:var(--c)"/>
<g clip-path="url(#pc)" fill="#12141A" fill-opacity=".82"><circle cx="50" cy="39" r="17"/><path d="M14 104 C14 70 86 70 86 104 Z"/></g></symbol></svg>"""
C2_BODY = PERSON_ICON + """
<div class="pills" id="legend"></div>
<div class="gridwrap">
  <button class="nav" id="prev" type="button">&#8249;</button>
  <div class="scroller" id="scroller"><div class="inner"><div class="years" id="years"></div><div class="grid" id="grid"></div></div></div>
  <button class="nav" id="next" type="button">&#8250;</button>
</div>
"""
C2_CSS = r"""
.gridwrap{position:relative;margin:0 -6px}
.scroller{overflow-x:auto;overflow-y:hidden;padding:12px 0 16px;scrollbar-width:thin;scrollbar-color:#3A4052 transparent;
  -webkit-mask-image:linear-gradient(90deg,transparent 0,#000 34px,#000 calc(100% - 34px),transparent 100%);
  mask-image:linear-gradient(90deg,transparent 0,#000 34px,#000 calc(100% - 34px),transparent 100%)}
.inner{width:max-content}
.years{position:relative;height:30px;margin-bottom:4px}   /* year marks: small label above the first column of each year */
.yr{position:absolute;top:0;left:calc(40px + var(--col) * (var(--sz) + var(--gap)));height:26px;padding:2px 0 0 8px;
  border-left:2px solid var(--line);color:var(--muted);font-size:var(--fs-axis);font-weight:700;line-height:1.2;
  opacity:0;transition:opacity .7s ease .3s}
.years.in .yr{opacity:1}
.grid{display:grid;grid-template-rows:repeat(var(--rows),var(--sz));grid-auto-flow:column;grid-auto-columns:var(--sz);
  gap:var(--gap);padding:6px 40px;width:max-content}
.av{width:var(--sz);height:var(--sz);padding:0;border:0;border-radius:50%;background:none;cursor:pointer;
  transition:transform .16s,box-shadow .16s}
.av svg{display:block;width:100%;height:100%}
.av:hover,.av:focus-visible{transform:scale(1.14);box-shadow:0 0 0 3px #fff;outline:none}
.grid:not(.in) .av{opacity:0}
.grid.in .av{animation:avpop .55s cubic-bezier(.2,.9,.3,1.3) var(--d) backwards}
@keyframes avpop{from{opacity:0;transform:scale(.55)}to{opacity:1;transform:scale(1)}}
.nav{position:absolute;top:50%;transform:translateY(-50%);z-index:5;width:42px;height:42px;border-radius:50%;
  background:var(--surface2);border:1px solid var(--line);color:#fff;font-size:26px;line-height:1;cursor:pointer;
  box-shadow:0 6px 18px rgba(0,0,0,.4);transition:background .15s,opacity .15s}
#prev{left:8px}#next{right:8px}
.nav:hover{background:var(--red)}
.nav[disabled]{opacity:0;pointer-events:none}
@media (prefers-reduced-motion:reduce){.grid.in .av{animation:none}}
"""
C2_JS = r"""
const P = DATA.people, G = CFG.guests;
const grid = $('#grid'), scroller = $('#scroller'), tip = makeTip(true);
const gcol = g => CFG.genderColors[g] || CFG.genderColors.unidentified;
const root = document.documentElement.style;
root.setProperty('--rows', G.rows); root.setProperty('--sz', G.size + 'px'); root.setProperty('--gap', G.gap + 'px');
$('#prev').setAttribute('aria-label', L.prev); $('#next').setAttribute('aria-label', L.next);

// legend with counts
$('#legend').innerHTML = ['male', 'female', 'unidentified'].filter(g => DATA.gender_counts[g] > 0).map(g =>
  `<span class="pill" style="--c:${gcol(g)}"><i></i>${esc(L[g])} (${DATA.gender_counts[g]})</span>`).join('');

// one round person icon per guest (all identical, only the colour tells the gender: blue = male, red = female)
grid.innerHTML = P.map((p, i) =>
  `<button class="av" type="button" data-i="${i}" aria-label="${esc(p.name)}"
     style="--c:${gcol(p.gender)};--d:${Math.min(Math.floor(i / G.rows) * 26, 900)}ms"><svg viewBox="0 0 100 100"><use href="#person"/></svg></button>`).join('');

const tipHtml = p => `<div class="tn"><a href="${p.google}" target="_blank" rel="noopener">${esc(p.name)}</a></div>
  <div class="td">${p.episodes.map(e => `<a href="${e.url}" target="_blank" rel="noopener">${e.date}</a>`).join('')}</div>`;
const open = b => tip.show(tipHtml(P[+b.dataset.i]), b.getBoundingClientRect());
grid.addEventListener('mouseover', e => { const b = e.target.closest('.av'); if (b) open(b); });
grid.addEventListener('focusin', e => { const b = e.target.closest('.av'); if (b) open(b); });
grid.addEventListener('mouseout', e => { if (e.target.closest('.av')) tip.hide(250); });
grid.addEventListener('click', e => { const b = e.target.closest('.av'); if (b) { open(b); e.stopPropagation(); } });  // touch screens

// year marks: the year of the first guest in a column (guests are sorted by first appearance)
const years = $('#years');
let lastYear = '';
P.forEach((p, i) => {
  const y = p.episodes[0].date.slice(-4);          // dates look like "14 Dec 2026"
  if (y === lastYear) return;
  lastYear = y;
  years.insertAdjacentHTML('beforeend', `<span class="yr" style="--col:${Math.floor(i / G.rows)}">${y}</span>`);
});

// sideways buttons
const prev = $('#prev'), next = $('#next');
const step = () => Math.max(200, scroller.clientWidth * 0.8);
const sync = () => {
  prev.disabled = scroller.scrollLeft < 8;
  next.disabled = scroller.scrollLeft > scroller.scrollWidth - scroller.clientWidth - 8;
};
prev.onclick = () => scroller.scrollBy({ left: -step(), behavior: 'smooth' });
next.onclick = () => scroller.scrollBy({ left: step(), behavior: 'smooth' });
scroller.addEventListener('scroll', () => { tip.hide(0); sync(); }, { passive: true });
addEventListener('resize', sync); sync();

whenVisible(scroller, () => { grid.classList.add('in'); years.classList.add('in'); }, 0.3);   // watch the visible window, not the (very wide) grid
"""

# ── CHART 3 · BLOCK 16 · animated timeline of the politician episodes ────────────────────
#    16a title · 16b scale line · 16c labels · 16d caption
C3_BODY = PERSON_ICON + """
<div class="tl-head"><div class="stat"><b id="num">0</b><span id="numlbl"></span></div>
<button class="btn" id="replay" type="button"></button></div>
<div class="tl-scroll" id="tl"></div>
"""
C3_CSS = r"""
.tl-head{display:flex;justify-content:space-between;align-items:center;margin:0 0 6px}
.stat{display:flex;align-items:baseline;gap:12px}
.stat b{font-size:2.6rem;line-height:1;font-weight:800;color:var(--red);letter-spacing:-.03em;display:inline-block;min-width:1.4ch}
.stat b.bump{animation:bump .35s ease-out}
.stat span{color:var(--muted);font-size:var(--fs-label)}
@keyframes bump{40%{transform:scale(1.25)}}
.tl-scroll{overflow-x:auto;overflow-y:hidden;min-height:420px;scrollbar-width:thin;scrollbar-color:#3A4052 transparent}
.tl-scroll svg{display:block}
text.yr{fill:#fff;font-weight:700;font-size:var(--fs-axis)}
text.mo{fill:var(--muted);font-size:var(--fs-axis)}
text.lbl{fill:#fff;font-weight:700;font-size:calc(var(--fs-label) * .96)}
text.party{fill:var(--muted);font-size:calc(var(--fs-label) * .92)}
text.note1{fill:#fff;font-weight:700;font-size:calc(var(--fs-label) * 1.1)}
text.note2{fill:var(--muted);font-size:var(--fs-label)}
.pop{transform-box:fill-box;transform-origin:center;transition:transform .2s}
.pol{cursor:pointer;outline:none}
.pol:hover .pop,.pol:focus .pop{transform:scale(1.13)}
.pol.anim .pop{animation:popin .55s cubic-bezier(.2,.9,.3,1.25) .25s backwards}
.pol.anim text{animation:fadein .5s ease .45s backwards}
.pulse{transform-box:fill-box;transform-origin:center;animation:pulse 1.3s ease-out 2}
@keyframes popin{from{transform:scale(0);opacity:0}}
@keyframes fadein{from{opacity:0}}
@keyframes pulse{from{transform:scale(1);opacity:.85}to{transform:scale(3.6);opacity:0}}
@media (prefers-reduced-motion:reduce){.pol.anim .pop,.pol.anim text,.pulse,.stat b.bump{animation:none}}
"""
C3_JS = r"""
const eps = DATA.episodes.map(e => Object.assign({}, e, { t: new Date(e.iso + 'T00:00:00Z') }));
const wrap = $('#tl'), tip = makeTip(true), num = $('#num');
const utc = s => new Date(s + 'T00:00:00Z');
const full0 = d3.utcYear.floor(utc(DATA.start_iso));                          // ruler starts in January of the first year
const first0 = d3.utcMonth.floor(utc(DATA.start_iso));                        // month of the first episode ever
const focus0 = d3.utcYear.floor(eps[0].t);                                    // start of the year of the first politician
const end = d3.utcYear.offset(d3.utcYear.floor(utc(DATA.end_iso)), 1);        // end of the last year
const fmtMonthYear = d3.utcFormat('%b %Y'), fmtMonth = d3.utcFormat('%b');
$('#numlbl').textContent = L.counter; $('#replay').textContent = L.replay;

// geometry (px). Icons sit above and below a ruler; thin curves connect each icon to its real date on the ruler.
const R = 26, LABEL_H = 48, GAP = 10, CURVE = 78, BAR_H = 32, TOP = 6, PAD_X = 36, LH = 14.5;
const yA = TOP + LABEL_H + GAP + R;          // centre line of the icons above the ruler
const barTop = yA + R + CURVE, barBot = barTop + BAR_H;
const yB = barBot + CURVE + R;               // centre line of the icons below the ruler
const H = yB + R + GAP + LABEL_H + TOP;

let svg, gRuler, gNote, gLinks, gDots, gIcons, x, iw, W, slots, run = 0, started = false;

function setCount(n) {
  num.textContent = n; num.classList.remove('bump'); void num.offsetWidth; if (n > 0) num.classList.add('bump');
}

function build() {
  wrap.innerHTML = '';
  W = Math.max(wrap.clientWidth, 820); iw = W - 2 * PAD_X;     // narrower than 820 px: the timeline scrolls sideways
  x = d3.scaleUtc().range([PAD_X, PAD_X + iw]);
  svg = d3.select(wrap).append('svg').attr('width', W).attr('height', H).attr('role', 'img').attr('aria-label', L.aria);
  gRuler = svg.append('g'); gNote = svg.append('g'); gLinks = svg.append('g'); gDots = svg.append('g'); gIcons = svg.append('g');
  // slot of every icon: even numbers above the ruler, odd numbers below, in a brick pattern
  const nA = Math.ceil(eps.length / 2), nB = Math.floor(eps.length / 2);
  slots = eps.map((e, i) => i % 2 === 0
    ? { above: true, x: PAD_X + (i / 2 + 0.5) * iw / nA }
    : { above: false, x: PAD_X + ((i - 1) / 2 + 1) * iw / (nB + 1) });
}

function drawRuler(d0, d1) {
  x.domain([d0, d1]);
  gRuler.selectAll('*').remove();
  const left = PAD_X, right = PAD_X + iw, spanMonths = (d1 - d0) / (30.44 * 864e5);
  gRuler.append('rect').attr('x', left - 10).attr('y', barTop).attr('width', iw + 20).attr('height', BAR_H).attr('rx', BAR_H / 2)
    .attr('fill', C.surface2).attr('stroke', C.line);
  d3.utcMonth.range(d3.utcMonth.ceil(d0), d1).forEach(d => {
    const px = x(d);
    if (px < left || px > right) return;
    const jan = d.getUTCMonth() === 0, quarter = d.getUTCMonth() % 3 === 0;
    gRuler.append('line').attr('x1', px).attr('x2', px).attr('y1', barTop + (jan ? 6 : 11)).attr('y2', barBot - (jan ? 6 : 11))
      .attr('stroke', jan ? C.muted : C.line).attr('stroke-width', jan ? 1.5 : 1);
    const label = jan ? d.getUTCFullYear() : (quarter && spanMonths <= 36 ? fmtMonth(d) : null);
    if (label !== null && px < right - 34)
      gRuler.append('text').attr('class', jan ? 'yr' : 'mo').attr('x', px + 7).attr('y', barTop + BAR_H / 2).attr('dy', '0.35em').text(label);
  });
}

// the note over the long empty stretch (only visible at the start)
function drawNote(opacity) {
  gNote.selectAll('*').remove();
  if (opacity <= 0) return;
  const x0 = Math.max(PAD_X, x(first0)), x1 = Math.min(PAD_X + iw, x(focus0));
  if (x1 - x0 < 60) return;
  const yb = barTop - 40, xm = (x0 + x1) / 2;
  gNote.attr('opacity', opacity);
  gNote.append('path').attr('d', `M${x0},${yb + 9} V${yb} H${x1} V${yb + 9}`).attr('fill', 'none').attr('stroke', C.muted)
    .attr('stroke-width', 2).attr('stroke-dasharray', '1 6').attr('stroke-linecap', 'round');
  gNote.append('text').attr('class', 'note1').attr('x', xm).attr('y', yb - 32).attr('text-anchor', 'middle')
    .text(L.empty.replace('{n}', DATA.n_before));
  gNote.append('text').attr('class', 'note2').attr('x', xm).attr('y', yb - 13).attr('text-anchor', 'middle')
    .text(fmtMonthYear(first0) + ' – ' + fmtMonthYear(d3.utcDay.offset(focus0, -1)));
}

// "Jan van Aken" -> ["Jan van", "Aken"]; short names stay on one line
function nameLines(name) {
  const w = name.split(' ');
  if (w.length === 1 || name.length <= 11) return [name];
  let best = null;
  for (let k = 1; k < w.length; k++) {
    const a = w.slice(0, k).join(' '), b = w.slice(k).join(' '), s = Math.max(a.length, b.length);
    if (!best || s < best.s) best = { lines: [a, b], s };
  }
  return best.lines;
}

const tipHtml = e => `<div class="tn"><i class="dot" style="background:${e.color}"></i>${esc(e.name)}</div>
  <div class="tp">${esc(e.party)}</div>
  <div class="td"><a href="${e.url}" target="_blank" rel="noopener">${e.date}</a></div>`;

function popOne(i, animate) {
  const e = eps[i], s = slots[i], dx = x(e.t), col = e.color;
  const iconY = s.above ? yA : yB;
  const yIcon = s.above ? iconY + R + 2 : iconY - R - 2, yRuler = s.above ? barTop : barBot, ym = (yIcon + yRuler) / 2;

  // curve from the ruler to the icon, dot on the ruler
  const path = gLinks.append('path').attr('d', `M${dx},${yRuler} C${dx},${ym} ${s.x},${ym} ${s.x},${yIcon}`)
    .attr('fill', 'none').attr('stroke', col).attr('stroke-width', 1.7).attr('stroke-opacity', 0.85);
  const dot = gDots.append('g').attr('transform', `translate(${dx},${yRuler})`);
  if (animate && !reduce) {
    dot.append('circle').attr('class', 'pulse').attr('r', 5).attr('fill', col);
    const len = path.node().getTotalLength();
    path.attr('stroke-dasharray', `${len} ${len}`).attr('stroke-dashoffset', len)
      .transition().duration(420).ease(d3.easeCubicOut).attr('stroke-dashoffset', 0).on('end', () => path.attr('stroke-dasharray', null));
  }
  dot.append('circle').attr('r', 5.5).attr('fill', col).attr('stroke', C.surface2).attr('stroke-width', 2);

  // icon: party ring, and inside it the person icon (same as the guests in chart 2) on a party-coloured background
  const ic = gIcons.append('g').attr('class', 'pol' + (animate && !reduce ? ' anim' : '')).attr('transform', `translate(${s.x},${iconY})`).attr('tabindex', 0);
  const pop = ic.append('g').attr('class', 'pop');
  pop.append('circle').attr('r', R).attr('fill', C.surface2).attr('stroke', col).attr('stroke-width', 3.5);
  pop.append('use').attr('href', '#person').attr('x', -(R - 6)).attr('y', -(R - 6))
    .attr('width', 2 * (R - 6)).attr('height', 2 * (R - 6)).style('--c', col);

  // label: name (1–2 lines) + party. Above the ruler the label sits over the icon, below the ruler under it.
  const lines = nameLines(e.name);
  const put = (txt, y, cls, colour) => {
    const t = ic.append('text').attr('class', cls).attr('x', 0).attr('y', y).attr('text-anchor', 'middle');
    if (colour) { t.append('tspan').attr('fill', colour).text('● '); t.append('tspan').text(txt); } else t.text(txt);
  };
  if (s.above) {
    let y = -(R + 12);
    put(e.party, y, 'party', col);
    lines.slice().reverse().forEach(l => { y -= LH; put(l, y, 'lbl'); });
  } else {
    let y = R + 19;
    lines.forEach(l => { put(l, y, 'lbl'); y += LH; });
    put(e.party, y, 'party', col);
  }

  if (animate && wrap.scrollWidth > wrap.clientWidth)       // small screens: follow the newest icon
    wrap.scrollTo({ left: s.x - wrap.clientWidth / 2, behavior: 'smooth' });

  const open = () => tip.show(tipHtml(e), pop.node().getBoundingClientRect());
  ic.on('mouseenter', open).on('focus', open).on('mouseleave', () => tip.hide(250)).on('blur', () => tip.hide(250))
    .on('click', ev => { open(); ev.stopPropagation(); });
}

function finalState() {
  build(); drawRuler(+focus0, +end); drawNote(0);
  eps.forEach((e, i) => popOne(i, false)); setCount(eps.length);
}

function zoom(id, ms) {                       // slides the ruler from the full history to the last two years
  return new Promise(resolve => {
    const t0 = performance.now(), a0 = +full0, a1 = +focus0;
    (function frame(now) {
      if (id !== run) return resolve();
      const k = Math.min(1, (now - t0) / ms), e = d3.easeCubicInOut(k);
      drawRuler(a0 + (a1 - a0) * e, +end); drawNote(1 - Math.min(1, k * 2.2));
      k < 1 ? requestAnimationFrame(frame) : resolve();
    })(t0);
  });
}

async function play() {
  const id = ++run;
  build(); drawRuler(+full0, +end); drawNote(1); setCount(0);
  if (reduce) { finalState(); return; }
  await sleep(1700); if (id !== run) return;      // 1) long empty stretch is visible
  await zoom(id, 2000); if (id !== run) return;   // 2) focus on the last two years
  await sleep(350);
  for (let i = 0; i < eps.length; i++) {          // 3) one politician after the other
    if (id !== run) return;
    popOne(i, true); setCount(i + 1);
    await sleep(CFG.popMs);
  }
}

$('#replay').onclick = play;
wrap.addEventListener('scroll', () => tip.hide(0), { passive: true });
whenVisible(wrap, () => { started = true; play(); }, 0.35);
let rt, lastW = wrap.clientWidth;      // redraw only when the WIDTH changes (not for every tiny resize)
addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => {
  if (started && wrap.clientWidth !== lastW) { lastW = wrap.clientWidth; run++; finalState(); } }, 200); });
"""

# ── CHART 4 · BLOCK 20 · the top 5 ──
#    20a title · 20b scale line · 20c labels (buttons, panel titles) · 20d caption
C4_BODY = '<div class="seg" id="seg" role="group"></div><div class="duo" id="duo"></div>'
C4_CSS = r"""
.seg{display:inline-flex;gap:4px;padding:4px;margin:0 0 16px;border-radius:999px;background:var(--surface2);border:1px solid var(--line)}
.segb{font:inherit;font-size:var(--fs-label);color:var(--muted);background:none;border:0;border-radius:999px;padding:8px 18px;
  cursor:pointer;transition:background .2s,color .2s}
.segb:hover{color:#fff}
.segb.on{background:var(--red);color:#fff;font-weight:700}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.panel{background:var(--surface2);border:1px solid var(--line);border-radius:24px;padding:18px 16px 12px}
.ph{display:flex;justify-content:space-between;align-items:flex-end;gap:12px;margin:0 6px 10px;padding-bottom:12px;border-bottom:1px solid var(--line)}
.ph h4{margin:0;font-size:calc(var(--fs-title) * .92);font-weight:800;line-height:1.2}
.sum{text-align:right;flex:none}
.sum b{display:block;font-size:1.7rem;font-weight:800;letter-spacing:-.02em;line-height:1.05;color:#fff}
.sum span{color:var(--muted);font-size:calc(var(--fs-label) * .92)}
.row{display:grid;grid-template-columns:minmax(120px,170px) minmax(0,1fr);column-gap:14px;align-items:center;min-height:50px;
  padding:5px 6px;border-radius:14px;cursor:pointer;transition:background .15s}
.row:hover{background:rgba(255,255,255,.05)}
.who{min-width:0;display:flex;flex-direction:column;line-height:1.3}
.nm,.pt{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nm{font-size:var(--fs-label);font-weight:700}
.pt{font-size:calc(var(--fs-label) * .9);color:var(--muted)}
.cell{position:relative;height:26px}
.bar{position:absolute;left:0;top:50%;height:16px;margin-top:-8px;width:0;border-radius:8px;background:var(--c);
  transition:width .9s cubic-bezier(.2,.8,.2,1) var(--d)}
.val{position:absolute;top:50%;transform:translateY(-50%);left:8px;font-size:var(--fs-label);
  font-variant-numeric:tabular-nums;opacity:0;
  transition:left .9s cubic-bezier(.2,.8,.2,1) var(--d),opacity .4s ease calc(var(--d) + .5s)}
.go .bar{width:var(--w)}.go .val{opacity:1;left:calc(var(--w) + 8px)}
@media (max-width:760px){.duo{grid-template-columns:1fr}}
@media (max-width:560px){.row{grid-template-columns:1fr;row-gap:3px}.seg{display:flex}.segb{flex:1;padding:8px 6px}}
@media (prefers-reduced-motion:reduce){.bar,.val{transition:none}}
"""
C4_JS = r"""
// every group holds its OWN top 5 for each number: top.views / top.likes / top.comments (already sorted, highest first)
const groups = [{ title: L.politicians, top: DATA.top.politicians }, { title: L.others, top: DATA.top.others }];
const metrics = [['views', L.views], ['likes', L.likes], ['comments', L.comments]];
const BAR_SHARE = 80;            // the longest bar fills 80 % of its column, the rest is room for the number
let metric = 'views';
const tip = makeTip(true), duo = $('#duo');
const fmt = n => n >= 1e6 ? (n / 1e6).toFixed(1) + 'M' : n >= 1e5 ? Math.round(n / 1e3) + 'K' : n >= 1e3 ? (n / 1e3).toFixed(1) + 'K' : String(n);
const full = n => n.toLocaleString('en-US');
const nameOf = e => e.name || L.noguest;

$('#seg').innerHTML = metrics.map(([k, n]) => `<button type="button" class="segb" data-m="${k}">${esc(n)}</button>`).join('');
duo.innerHTML = groups.map((g, gi) => `<section class="panel">
  <div class="ph"><h4>${esc(g.title)}</h4><div class="sum"><b data-sum="${gi}"></b><span>${esc(L.together)}</span></div></div>
  <div data-rows="${gi}"></div>
</section>`).join('');

// builds the rows for the chosen number: the 5 best episodes FOR THIS NUMBER, in this order.
// Both panels use ONE scale, so the bars can be compared.
function update() {
  const max = Math.max(...groups.flatMap(g => g.top[metric].map(e => e[metric])));
  groups.forEach((g, gi) => {
    const eps = g.top[metric];
    $(`[data-rows="${gi}"]`).innerHTML = eps.map((e, i) => `<div class="row" data-g="${gi}" data-i="${i}">
      <div class="who"><span class="nm">${esc(nameOf(e))}</span><span class="pt">${e.party ? esc(e.party) + ' · ' : ''}${esc(e.date)}</span></div>
      <div class="cell" style="--c:${e.color};--d:${i * 80}ms;--w:${e[metric] / max * BAR_SHARE}%"><span class="bar"></span><span class="val">${fmt(e[metric])}</span></div></div>`).join('');
    $(`[data-sum="${gi}"]`).textContent = fmt(eps.reduce((s, e) => s + e[metric], 0));
  });
  document.querySelectorAll('.segb').forEach(b => { const on = b.dataset.m === metric; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
}
$('#seg').addEventListener('click', ev => {
  const b = ev.target.closest('.segb');
  if (!b || b.dataset.m === metric) return;
  metric = b.dataset.m;
  tip.hide(0);
  const shown = duo.classList.contains('go');
  duo.classList.remove('go');                       // new rows start empty ...
  update();
  void duo.offsetWidth;
  if (shown) requestAnimationFrame(() => duo.classList.add('go'));   // ... and grow in again
});
update();

// hover box: name(s) link to a Google search, the date links to the episode
const guestLinks = e => e.guests.length
  ? e.guests.map(g => `<a href="${g.google}" target="_blank" rel="noopener">${esc(g.name)}</a>`).join(' &amp; ') : esc(L.noguest);
const tipHtml = e => `<div class="tn"><i class="dot" style="background:${e.color}"></i><span>${guestLinks(e)}</span></div>
  ${e.party ? `<div class="tp">${esc(e.party)}</div>` : ''}
  <div class="td"><a href="${e.url}" target="_blank" rel="noopener">${e.date}</a></div>
  <div class="tc" style="margin-top:6px">${metrics.map(([k, n]) => `${full(e[k])} ${esc(n.toLowerCase())}`).join('<br>')}</div>`;
// The box sits directly on top of the row (a little overlap, no gap) and under the mouse, so the mouse can move
// straight up into it. While the box is open, the mouse has to rest on ANOTHER row for a moment before the box
// switches to it, so crossing a neighbouring row on the way to a link does not make the box jump away.
let cur = null, wait = null;
const openTip = (r, x) => { cur = r; tip.show(tipHtml(groups[+r.dataset.g].top[metric][+r.dataset.i]), r.getBoundingClientRect(), { x, gap: -6 }); };
duo.addEventListener('mouseover', ev => {
  const r = ev.target.closest('.row'); if (!r) return;
  if (r === cur && tip.isOpen()) { clearTimeout(wait); tip.keep(); return; }
  clearTimeout(wait);
  wait = setTimeout(() => openTip(r, ev.clientX), tip.isOpen() ? 180 : 0);
});
duo.addEventListener('mouseout', ev => { if (ev.target.closest('.row')) { clearTimeout(wait); tip.hide(300); } });
tip.el.addEventListener('mouseenter', () => clearTimeout(wait));                // the mouse reached the box: stay
duo.addEventListener('click', ev => { const r = ev.target.closest('.row'); if (r) { openTip(r, ev.clientX); ev.stopPropagation(); } });  // touch screens

whenVisible(duo, () => duo.classList.add('go'), 0.2);
"""

# ══════════════════════════════════════════════════════════════════════════════════════════
# G · PAGE — all website 23 blocks in reading order
# ══════════════════════════════════════════════════════════════════════════════════════════
topic_data, guest_data, pol_data, top_data, wave_data = load_data(dp.csv_path().stat().st_mtime)

# politician episodes with the colour of their party (chart 3)
pol_episodes = [{**ep, "color": PARTY_COLORS.get(ep["party"], PARTY_FALLBACK)} for ep in pol_data["episodes"]]
pol_payload = {**pol_data, "episodes": pol_episodes}

html(f"<style>{build_page_css()}</style>")

# ── BLOCK 1 · Header: waveform of all episodes (1a) with the title (1b) on top, fading into the background ──
html('<div class="hero-mark"></div>')  # marks the next frame as the header (see PAGE_CSS)
render_hero(wave_data)

# ── BLOCK 2 · Teaser ──
html(f'<div class="b2">{TEXT["2"]}</div>')

# ── BLOCK 3 · Byline ──
html(f'<div class="b3">{TEXT["3"]}</div>')

# ── BLOCK 4 · Introduction ──
html(f'<div class="tx b4">{paragraphs("4")}</div>')

# ── BLOCK 5 · Subheading ──
html(f'<div class="sh b5" role="heading" aria-level="2">{TEXT["5"]}</div>')

# ── BLOCK 6 · Text block ──
html(f'<div class="tx b6">{paragraphs("6")}</div>')

# ── BLOCK 7 · Subheading ──
html(f'<div class="sh b7" role="heading" aria-level="2">{TEXT["7"]}</div>')

# ── BLOCK 8 · Text block ──
html(f'<div class="tx b8">{paragraphs("8")}</div>')

# ── BLOCK 9 · CHART 1 · topic shift ──
render_chart(
    "9", C1_BODY, C1_JS, topic_data, css=C1_CSS,
    caption_vars={
        "n": topic_data["n"],
        "years": ", ".join(f"{y}: {n}" for y, n in zip(topic_data["years"], topic_data["totals"])),
        "last_date": topic_data["last_date"],
    })

# ── BLOCK 10 · Text block ──
html(f'<div class="tx b10">{paragraphs("10")}</div>')

# ── BLOCK 11 · Subheading ──
html(f'<div class="sh b11" role="heading" aria-level="2">{TEXT["11"]}</div>')

# ── BLOCK 12 · Text block ──
html(f'<div class="tx b12">{paragraphs("12")}</div>')

# ── BLOCK 13 · CHART 2 · guests as person icons ──
render_chart(
    "13", C2_BODY, C2_JS, guest_data, css=C2_CSS, d3=False,
    caption_vars={"n_guests": guest_data["n_guests"], "n_episodes": guest_data["n_episodes"]})

# ── BLOCK 14 · Subheading ──
html(f'<div class="sh b14" role="heading" aria-level="2">{TEXT["14"]}</div>')

# ── BLOCK 15 · Text block ──
html(f'<div class="tx b15">{paragraphs("15")}</div>')

# ── BLOCK 16 · CHART 3 · politicians timeline ──
render_chart(
    "16", C3_BODY, C3_JS, pol_payload, css=C3_CSS,
    caption_vars={"n": len(pol_episodes), "n_total": pol_data["n_total"]})

# ── BLOCK 17 · Text block ──
html(f'<div class="tx b17">{paragraphs("17")}</div>')

# ── BLOCK 18 · Subheading ──
html(f'<div class="sh b18" role="heading" aria-level="2">{TEXT["18"]}</div>')

# ── BLOCK 19 · Text block ──
html(f'<div class="tx b19">{paragraphs("19")}</div>')

# ── BLOCK 20 · CHART 4 · the top 5 ──
top_payload = {"top": {
    "politicians": {m: [{**e, "color": PARTY_COLORS.get(e["party"], PARTY_FALLBACK)} for e in eps]
                    for m, eps in top_data["politicians"].items()},
    "others": {m: [{**e, "color": OTHER_EPISODES_COLOR} for e in eps] for m, eps in top_data["others"].items()},
}}
render_chart("20", C4_BODY, C4_JS, top_payload, css=C4_CSS, d3=False,
             caption_vars={"n_politicians": top_data["n_politicians"], "n_others": top_data["n_others"]})

# ── BLOCK 21 · Text block ──
html(f'<div class="tx b21">{paragraphs("21")}</div>')

# ── BLOCK 22 · Closing divider ──
html('<div class="end io"><span></span><span></span><span></span></div>')

# ── BLOCK 23 · Transparency note (23a title, 23b text) ──
html(f"""<div class="note rv"><div class="ic">i</div>
  <div><p class="b23a">{TEXT["23a"]}</p><p class="b23b">{TEXT["23b"]}</p></div></div>""")

# ── SCROLL EFFECTS: red reading-progress bar, blocks 22 / 23 animate in. 
SCROLL_FX = """<script>
(function () {
  try {
    var doc = window.parent.document;
    var scroller = doc.querySelector('[data-testid="stMain"]') || doc.scrollingElement;
    var bar = doc.getElementById('fx-progress');
    if (!bar) {
      bar = doc.createElement('div'); bar.id = 'fx-progress';
      bar.style.cssText = 'position:fixed;top:0;left:0;width:100%;height:4px;background:__RED__;border-radius:0 4px 4px 0;' +
        'transform-origin:0 50%;transform:scaleX(0);z-index:999999;pointer-events:none';
      doc.body.appendChild(bar);
      scroller.addEventListener('scroll', function () {
        var max = scroller.scrollHeight - scroller.clientHeight;
        bar.style.transform = 'scaleX(' + (max > 0 ? scroller.scrollTop / max : 0) + ')';
      }, { passive: true });
    }
    function setup() {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
      }, { threshold: 0.3 });
      doc.querySelectorAll('.rv, .io').forEach(function (el) {
        if (el.dataset.fx) return;
        el.dataset.fx = '1';
        if (el.classList.contains('rv')) el.classList.add('rv-wait');
        io.observe(el);
      });
    }
    setup(); setTimeout(setup, 800);
  } catch (err) { /* parent page not reachable: no effects, page still works */ }
})();
</script>"""
embed(fill(SCROLL_FX, {"RED": COLORS["red"]}), height=1)