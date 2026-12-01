# -*- coding: utf-8 -*-
"""Rotating variants for the blocks that would otherwise be byte-identical on every
suburb page: the lede, the owner paragraph, section headings, the process steps
and the CTA line.

On the Ronin build, rotating these took the worst same-archetype pair from 0.78 to
0.62 - more than widening the archetype pools did. Placeholders: {suburb}, {pc},
{km}.
"""

LEDES = [
    "Mobile car detailing, ceramic coating and paint correction for {suburb} {pc} &mdash; at "
    "your home or workplace, or at our Berwick studio about {km} km away.",
    "GYEON and ONYX ceramic coatings, machine paint correction and mobile car detailing for "
    "{suburb} drivers. We come to you, or you bring the car to our Berwick studio "
    "({km} km from {suburb}).",
    "Professional paint protection and mobile detailing for {suburb} {pc}: decontamination, "
    "correction and a certified coating, carried out on site in {suburb} or at the CDS studio in Berwick.",
    "From a mobile detail to a multi-year graphene coating, {suburb} cars are looked after two "
    "ways: mobile, at your place, or at our Berwick studio roughly {km} km up the road.",
]

OWNER = [
    "Every {suburb} booking is handled by Andy himself &mdash; owner-operated, 30+ years "
    "on paint, and the same standard for a daily driver, a work ute or a weekend car. "
    "Tell us the car and what is bothering you and you will get a straight answer.",
    "There is no sales team and no subcontracting. Andy assesses, corrects and coats "
    "every car from {suburb} himself, with more than thirty years on paint behind him, "
    "and will tell you honestly if a job is not worth doing.",
    "CDS is owner-operated. The person who looks at your paint is the person who "
    "corrects and coats it &mdash; Andy, with 30+ years of experience &mdash; so what "
    "you are quoted for {suburb} is exactly what gets done.",
]

H_LOCAL = [
    "Local to {suburb}",
    "Looking after cars in {suburb}",
    "{suburb}, and what it does to paint",
]
H_COND = [
    "What your paint is up against in {suburb}.",
    "What {suburb} does to a car&rsquo;s finish.",
    "The things that wear paint down in {suburb}.",
    "Local conditions in {suburb}, and how we handle them.",
]
H_SERV = [
    "Ceramic coating services for {suburb}.",
    "What we do for {suburb} cars.",
    "Paint protection services near {suburb}.",
]
H_PROC = [
    "How a {suburb} booking runs.",
    "From first look to final cure.",
    "What happens on the day.",
]
H_FAQ = [
    "{suburb} ceramic coating questions.",
    "Questions we get from {suburb}.",
    "Before you book from {suburb}.",
]
H_NEAR = [
    "Also servicing near {suburb}.",
    "Suburbs around {suburb} we look after.",
    "Close to {suburb}.",
]
CTA = [
    "Protect your paint in {suburb}",
    "Book your {suburb} car in",
    "Get a straight quote for your car",
    "Sort your paint out properly",
]

# Three complete four-step process strips, each true of a mobile job and a studio job alike.
PROCESS = [
    [("01", "Assessment", "We inspect the paint under proper lighting and measure the clear coat, then tell you what it actually needs."),
     ("02", "Decontaminate", "Iron-fallout treatment and a clay strip, so nothing is ever sealed in under the coating."),
     ("03", "Correct", "Machine polishing in measured stages to remove swirls and etching rather than fill them."),
     ("04", "Coat &amp; cure", "GYEON or ONYX applied panel by panel and cured under cover &mdash; in the studio, or in your garage on a mobile job &mdash; with the warranty registered.")],
    [("01", "Look and measure", "Paint depth readings and a close look under the lights before anything touches the car."),
     ("02", "Deep clean", "A full wash, then chemical and clay decontamination to strip out what washing leaves behind."),
     ("03", "Polish", "Correction matched to your paint - gentler on soft clear coats, more passes on hard ones."),
     ("04", "Seal", "The coating goes on panel by panel and cures under cover before the car goes back on the road.")],
    [("01", "Honest quote", "You get a straight assessment of what the paint needs, and what it does not."),
     ("02", "Prep", "Wash, iron treatment and clay, so the surface is genuinely clean before it is corrected."),
     ("03", "Refine", "Swirls, holograms and etching are levelled out by machine, measured as we go."),
     ("04", "Protect", "A certified coating, a proper cure, a registered warranty and a simple wash routine.")],
]

SERVICES = [
    ("car-detailing-melbourne.html", "Car detailing from $99"),   # pinned first on every page
    ("truck-detailing-melbourne.html", "Truck &amp; heavy vehicle detailing"),
    ("ceramic-coating-melbourne.html", "Ceramic &amp; graphene coating"),
    ("graphene-coating-melbourne.html", "Graphene coating"),
    ("paint-correction-melbourne.html", "Paint correction"),
    ("swirl-mark-removal-melbourne.html", "Swirl &amp; scratch removal"),
    ("overspray-removal-melbourne.html", "Overspray removal"),
    ("industrial-fallout-removal-melbourne.html", "Industrial fallout removal"),
    ("wheel-glass-interior-coating.html", "Wheel, glass &amp; interior coating"),
    ("new-car-paint-protection-melbourne.html", "New car protection"),
    ("ute-4wd-ceramic-coating-melbourne.html", "Ute &amp; 4WD coating"),
    ("ceramic-coating-maintenance.html", "Coating maintenance"),
]

# Mobile detailing block (Andy, 30 Nov 2026: "add mobile detailing to all suburbs"). One heading
# and one paragraph per page, both rotated by slug hash like everything else. Cars AND trucks:
# the booking form offers "Book Your Truck Detail". Packages are Andy's own names, Standard
# Detail and Full Deluxe. Nothing here states inclusions, prices or call-out terms.
H_MOBILE = [
    "Mobile car detailing in {suburb}.",
    "We also detail cars in {suburb}.",
    "Mobile detailing in {suburb}: cars and trucks.",
    "A proper detail, at your place in {suburb}.",
]
MOBILE_DETAIL = [
    "Not every car in {suburb} needs a coating. For a proper clean we offer a "
    "<a href=\"mobile-deluxe-car-detailing.html\">mobile car detail</a> at your home or workplace: a "
    "Standard Detail for a regular freshen-up, or the Full Deluxe when the car deserves the lot, inside "
    "and out. Trucks, vans and work vehicles are detailed on site too.",
    "CDS is mobile as well as studio-based, so a {suburb} driveway or car park is all we need. Choose a "
    "Standard Detail or the Full Deluxe, book it for your car or your truck, and the same owner-operator "
    "standard applies as on a coating job. <a href=\"mobile-deluxe-car-detailing.html\">See what a mobile "
    "detail involves</a>.",
    "Mobile detailing in {suburb} works the simple way: you book a time, we come to you, and the car is "
    "washed, decontaminated and cleaned through inside and out where it stands. "
    "<a href=\"mobile-deluxe-car-detailing.html\">Standard Detail or Full Deluxe</a>, cars and trucks alike.",
    "If the paint is already in good shape and just needs looking after, a "
    "<a href=\"mobile-deluxe-car-detailing.html\">mobile detail</a> in {suburb} is the sensible step: a "
    "Standard Detail to keep it fresh or the Full Deluxe for a complete inside-and-out reset. It is also "
    "the right starting point before any coating.",
    "Detailing comes to {suburb} as well as coatings. Book a Standard Detail when the car needs a good "
    "clean, or the Full Deluxe for the full inside-and-out treatment, and we do it in your driveway or at "
    "work. Trucks and work utes are welcome. <a href=\"mobile-deluxe-car-detailing.html\">More on mobile "
    "detailing</a>.",
    "A lot of {suburb} customers start with a mobile detail and move to a coating later. The Standard "
    "Detail and the Full Deluxe are both done at your place, car or truck, and Andy will tell you "
    "honestly whether the paint would benefit from correction or protection next. "
    "<a href=\"mobile-deluxe-car-detailing.html\">Mobile detailing explained</a>.",
]

# Pinned detailing FAQ (second pinned FAQ on every page, after mobile-or-studio): the suburb
# pages have to answer "do you do auto detailing here, or only coatings?" for local search.
DETAIL_Q = [
    "Do you do car detailing in {suburb}, or only ceramic coatings?",
    "Can I book just a detail in {suburb}, without a coating?",
    "Is mobile auto detailing available in {suburb}?",
    "What does a car detail in {suburb} cost?",
]
DETAIL_A = [
    "Auto detailing is a core service, not an add-on. In {suburb} you can book a Standard Detail from $99 "
    "or the Full Deluxe for a car, ute, van or truck, done at your place or in the Berwick studio, with no "
    "coating required.",
    "Yes. Most {suburb} bookings are details rather than coatings: a Standard Detail for a regular clean-up, "
    "from $99, or the Full Deluxe when the car needs a proper reset inside and out. Andy quotes the exact "
    "price for your vehicle when you book.",
    "Car detailing from $99 is available mobile across {suburb} and the surrounding suburbs, and at the "
    "studio in Berwick. Standard Detail or Full Deluxe, cars and trucks, and the same owner-operator on every job.",
    "Mobile auto detailing in {suburb} starts at $99 for a Standard Detail on a standard-size car. Larger "
    "vehicles, trucks and heavily soiled interiors are quoted when you book, and the Full Deluxe is priced "
    "on the car. There is no obligation to add a coating.",
    "You can book a detail on its own in {suburb}: a Standard Detail from $99 or the Full Deluxe, mobile at "
    "your home or workplace or at the Berwick studio. If the paint would benefit from correction or a coating, "
    "Andy will say so, and if it would not, he will say that too.",
]
