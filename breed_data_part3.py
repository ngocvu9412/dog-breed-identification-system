# Breed documentary data - slice 3 of 3 (alphabetical positions 79-117).
# Source: E:/dog-breed-identification-system/docs
# Each entry: name, group, history, appearance, temperament, health, grooming,
# exercise, living, facts - plain strings, 3-6 sentences each.

BREEDS = {}


def _add(slug, name, group, history, appearance, temperament, health,
         grooming, exercise, living, facts):
    BREEDS[slug] = {
        "name": name,
        "group": group,
        "history": history,
        "appearance": appearance,
        "temperament": temperament,
        "health": health,
        "grooming": grooming,
        "exercise": exercise,
        "living": living,
        "facts": facts,
    }


_add(
    "norwegian_elkhound",
    "Norwegian Elkhound",
    "Hound",
    "The Norwegian Elkhound ranks among the oldest of European breeds, descended from the spitz-type dogs that traveled with Viking seafarers more than a thousand years ago. Excavations of Viking burial sites have yielded skeletal remains nearly identical to those of the modern dog, evidence of the breed's great antiquity. For centuries it hunted moose and elk alongside Norwegian farmers, boldly confronting game many times its size and holding it at bay with a distinctive ringing bark until the hunter arrived. The breed also guarded farms and herded livestock. It was recognized by the Norwegian Kennel Club in 1877 and is honored as Norway's national dog.",
    "The Norwegian Elkhound is a medium-sized gray spitz-type hound standing 45-52 cm and weighing 20-27 kg. Its weather-resistant double coat combines a hard, coarse outer layer with a soft, dense undercoat. Gray guard hairs with black tips produce the breed's distinctive silver-gray coloring, and a curled tail carried tightly over the back completes the classic spitz silhouette. Small, erect ears and dark brown eyes give the breed an alert, intelligent expression.",
    "Bold, energetic, and loyal, the Norwegian Elkhound is a friendly dog at heart whose strong watchdog bark announces every visitor. It is normally confident and even-tempered with its family, though it can be reserved with strangers. Like most hunting spitzes, it is independent-minded and can be stubborn, so training requires patience, consistency, and positive reinforcement.",
    "The typical lifespan is 12-15 years, quite long for a medium-sized breed. Health screening should address hip dysplasia, hypothyroidism, and progressive retinal atrophy. The breed has a hearty appetite and gains weight easily, so owners must monitor food intake carefully throughout life.",
    "The double coat needs brushing about once a week to remove dead hair and distribute skin oils. During the heavy seasonal sheds, brushing becomes a daily task to keep the loose undercoat from matting. Otherwise the breed is low-maintenance, needing only occasional baths and routine care of nails, teeth, and ears.",
    "The Norwegian Elkhound needs 60-90 minutes of exercise every day and thrives on vigorous activity such as hiking, jogging, or energetic play. Bred to hunt all day in rugged terrain, it possesses remarkable stamina and is unhappy without a real outlet. Mental exercise such as obedience work or scent games helps satisfy its working instincts. Recall is unreliable, so a leash or fenced area is essential outdoors.",
    "This breed does best in a home with a securely fenced yard and an active family. Its dense coat makes it superbly suited to cold climates and poorly suited to hot, humid weather, where exercise must be limited to the cool hours. It is generally good with children and other dogs when raised with them. Its fondness for barking makes close-quarters apartment living a challenge.",
    "Elkhounds sailed with the Vikings, and excavated Viking graves contain their remains, documenting a lineage of over a thousand years. The breed's Norwegian name, Norsk elghund, translates literally as Norwegian moose dog, reflecting the game it was bred to hunt. It was expected to hold a moose at bay by barking and dodging rather than by attacking. The Norwegian Kennel Club first recognized the breed in 1877, and it remains a national symbol of Norway.",
)

_add(
    "norwich_terrier",
    "Norwich Terrier",
    "Terrier",
    "The Norwich Terrier was developed in the eastern counties of England during the nineteenth century as a courageous farm, stable, and ratting terrier. Along with its close relative the Norfolk Terrier, it descends from the small working terriers kept by Cambridge students and horsemen. Drop-eared and prick-eared dogs were long shown and bred together as a single breed. In 1964 the breeds were formally separated, with the prick-eared dogs retaining the Norwich name.",
    "The Norwich Terrier is one of the smallest working terriers, standing about 25 cm and weighing 5-6 kg. Its hard, wiry coat comes in shades of red, wheaten, black and tan, or grizzle. Small, tightly set prick ears stand like exclamation points above a foxy expression. The body is short-coupled, sturdy, and low to the ground, built for going to ground after vermin rather than for speed.",
    "Fearless, affectionate, and perpetually busy, the Norwich Terrier retains the true spirit of a working terrier. It is bold and confident despite its small size and forms strong attachments to its family. Most Norwich are gregarious with people and other dogs, though they will happily pursue any small animal that runs. Its cheerfulness and portable size have made it a popular companion.",
    "The typical lifespan is 12-15 years. The breed is generally healthy, but patellar luxation and occasional heart conditions occur, so breeding dogs should have their hearts and knees checked. Regular dental care at home helps prevent the tartar buildup common in small breeds.",
    "The wiry coat is maintained by hand-stripping about twice a year to preserve texture and color. Light weekly brushing removes loose hair and dirt between sessions. Clipping is sometimes chosen for pets, but it softens and lightens the coat over time.",
    "About 30-45 minutes of daily exercise suits the breed, ideally split between walks and free play. It enjoys digging, fetching, and games that engage its quick mind. A safely fenced area lets it explore without pursuing wildlife.",
    "Compact and adaptable, the Norwich fits both apartments and country homes provided it gets daily exercise and companionship. It is good with considerate children and usually sociable with other dogs. A secure fence is essential, because it will chase any small animal that flees. It dislikes long hours alone and can become vocal or destructive when bored.",
    "Both drop- and prick-eared types share the same Cambridge-area farm roots, and the Norwich's ears stand like exclamation points. The Norwich and Norfolk were interbred and shown as one breed until the 1964 separation. Though tiny, it earned its keep as a formidable ratter in the stables and feed stores of eastern England. It remains one of the rarest terrier breeds in the show ring today.",
)

_add(
    "old_english_sheepdog",
    "Old English Sheepdog",
    "Herding",
    "The Old English Sheepdog was developed in the west of England during the eighteenth and nineteenth centuries as a drover's dog, driving cattle and sheep many miles to market. Its exact ancestry is obscure, though the Bearded Collie and continental mountain dogs are thought to figure in its background. Wealthy landowners of the era claimed a tax exemption for working dogs with docked tails, so drovers routinely bobbed their dogs' tails, giving rise to the breed's historic nickname Bobtail. The breed first appeared in the English show ring in the 1860s and was exported to America in the 1880s, where it gained fame as a show dog and family companion.",
    "The Old English Sheepdog is a strong, compact dog standing 53-61 cm and weighing 25-45 kg. Its most distinctive feature is a profuse shaggy coat of gray, grizzle, or blue merle with white markings. Beneath the coat the body is square and muscular, with a distinctive ambling, bear-like gait. Puppies are born black and white and develop their gray tones as they mature. Historically the tail was docked for the bobtail silhouette, though natural tails are common today.",
    "Playful, adaptable, and famously gentle, the Old English Sheepdog is often described as a clown with a herding instinct. It is affectionate with its family, typically good with children, and may try to herd them by bumping or circling. It remains watchful of its home without being aggressive. Its herding heritage gives it an independent streak that softens with kind, consistent training.",
    "The typical lifespan is 10-12 years. Health screening should address hip dysplasia, hereditary eye disease, and hearing, for which breeders use BAER testing. Like other deep-chested breeds it is at risk of bloat, and owners should know the warning signs. Regular veterinary checks of hips, eyes, and hearing are advised for breeding dogs.",
    "The full show coat demands many hours of attention each week to prevent matting, so many pet owners choose a practical short clip. Bearded areas collect food and debris and should be checked daily. Regular ear cleaning is necessary, because the ears hang beneath heavy coat. Nails and teeth need routine care as in any breed.",
    "About an hour of daily exercise keeps the Old English Sheepdog fit and content. It enjoys walks, free play, and games that let it use its herding brain. Puppies should not be over-exercised while their joints are growing.",
    "The breed does best with a yard and a family that can commit to its coat care. It adapts to town or country provided its exercise and grooming needs are met. Its shaggy coat carries mud and water generously, so neatness must not be a priority. It is generally reliable with children and other pets when socialized.",
    "Bobtail drovers walked sheep to market, and the breed's docked tail once meant a drover-dog tax exemption. The breed became an advertising icon in twentieth-century Britain as the face of Dulux paint. A shaggy Old English Sheepdog starred in the 1959 Walt Disney film The Shaggy Dog. Its working descendants still herd sheep on some British farms today.",
)

_add(
    "otterhound",
    "Otterhound",
    "Hound",
    "The Otterhound was developed in medieval England to hunt otters, which were then viewed as pests that depleted river fish stocks. Its ancestry likely blends Bloodhounds, rough-coated French griffons, and early terriers, producing an exceptional swimming scenthound. The breed peaked in the nineteenth century, when mounted hunts patrolled the rivers with packs of Otterhounds. Otter hunting was banned in Britain in 1978, collapsing the breed's purpose and pushing it into steep decline. Today the Otterhound is among the rarest dog breeds in the world, with an estimated global population of fewer than 1,000 dogs.",
    "The Otterhound is a large, rough-coated British hound standing about 61-69 cm and weighing 30-52 kg. Its waterproof double coat features a coarse, broken outer layer over a soft, oily undercoat. Webbed feet and a powerful swimmer's build reflect the breed's aquatic specialty. Pendulous ears and a rough beard and mustache give the head a shaggy, good-humored expression.",
    "Boisterous, amiable, and amenable, the Otterhound is often described as a big shaggy comedian. It is good-natured with its family, with children, and with other dogs. Bred for centuries to work in packs, it prefers company and can become destructive when left alone. Its independent hunting instincts call for secure fencing and patient training.",
    "The typical lifespan is 10-13 years. Hip and elbow dysplasia and bloat are the main concerns, and the breed's rarity makes health screening especially important. The hanging ears are prone to infection and need weekly inspection. Responsible breeders participate in genetic-diversity programs to safeguard the small population.",
    "The rough coat needs weekly brushing to remove debris and prevent matting. The beard should be rinsed after meals to keep it clean. Occasional baths suit a dog that considers every pond a personal spa. Ears require regular cleaning, and nails should be trimmed monthly.",
    "The Otterhound needs one to two hours of daily exercise, ideally including swimming, which is its greatest joy. Long walks, hiking, and energetic play satisfy its stamina. A safe swimming spot is worth more to this breed than any amount of yard.",
    "This is a big, wet, boisterous dog that does best in a rural or roomy home with secure fencing. It is unsuited to fastidious apartments, because mud and water follow it indoors. It adores children and thrives with other dogs. Its deep baying voice carries, which neighbors may not appreciate.",
    "Otter hunting was banned in Britain in 1978, collapsing the breed's purpose; it survives on rarity lists today. Otterhound packs once numbered hundreds of hounds across England. The UK Kennel Club lists it as a vulnerable native breed, and global numbers remain under an estimated 1,000. The Otterhound Club of America was founded in 1960 to support the breed in the New World.",
)

_add(
    "papillon",
    "Papillon",
    "Toy",
    "The Papillon descends from the dwarf spaniels of continental Europe and appears in paintings by Renaissance masters as early as the 1500s. Toy spaniels were favorites of royal courts, kept by figures such as Madame de Pompadour and Marie Antoinette. For centuries all varieties carried drop ears, until a prick-eared mutation arose in the late nineteenth century. The erect, fringed ears of the new type resembled butterfly wings, giving the breed its French name Papillon, while the drop-eared variety is called the Phalene, meaning moth.",
    "The Papillon is a fine-boned toy breed standing about 20-28 cm and weighing 2-5 kg. Its single coat is white with patches of any color, with long fringing on the ears, chest, tail, and legs. The signature ears are large, erect, and heavily feathered, framing a bright, alert face. A plumed tail arcs gracefully over the back.",
    "The Papillon is one of the smartest toy breeds: alert, friendly, and quick to learn tricks. It is outgoing with family and strangers alike, and many retain a busy, inquisitive nature. Some are surprisingly bold with dogs many times their size. It is a genuine little athlete rather than a fragile lap ornament.",
    "The typical lifespan is 13-15 years, and the breed is generally hardy. The main concerns are luxating patellas and dental disease, so knees should be checked and teeth brushed regularly. Annual veterinary exams catch the occasional heart murmur. Preventive dental care matters most in this small mouth.",
    "Grooming needs are moderate: weekly brushing keeps the single coat tangle-free. The fringed ears are the showpiece and should be kept clean and mat-free. Nails need regular trimming, and teeth benefit from frequent brushing.",
    "The Papillon needs 30-45 minutes of daily exercise plus brain games to stay content. It enjoys walks, fetch, and puzzle toys. The breed excels at agility for its size, routinely beating far larger dogs on the course.",
    "The Papillon adapts beautifully to apartments and city life. Its small size makes it easy to transport and house. It is better suited to considerate older children than to rough toddler play. It prefers company to long solo hours and will learn quickly whatever its owner rewards.",
    "Papillons appear in royal portraits from the 1500s, and the courts of Marie Antoinette's era adored them. The breed name is French for butterfly, a tribute to the erect fringed ears. Legend holds that a small spaniel accompanied Marie Antoinette to the scaffold during the Revolution. Modern Papillons rank among the most successful toy breeds in agility competition.",
)

_add(
    "pekingese",
    "Pekingese",
    "Toy",
    "The Pekingese is one of the oldest toy breeds, developed in the imperial palaces of China over many centuries. Court breeding programs produced small lion-like dogs, and the smallest were reportedly carried in the voluminous sleeves of courtiers, giving rise to the name sleeve dog. Theft of a palace dog was punishable by death in imperial China. The breed remained unknown in the West until 1860, when British forces occupied the Summer Palace during the Second Opium War and removed several dogs. One of these was presented to Queen Victoria, and these dogs founded the Western breeding population.",
    "The Pekingese is a small, surprisingly heavy-boned dog weighing 3-6 kg with a height of about 15-23 cm. Its long, flat double coat forms a mane around the neck, evoking its lion ancestry, and comes in gold, red, sable, black and tan, and many other colors. The flat face carries large dark eyes and a broad short muzzle. A deliberate, rolling gait completes the breed's dignified presence.",
    "Regal, independent, and loyal to their person, Pekingese carry themselves with comic self-importance. They are aloof with strangers and reserve their affection for their chosen family. Despite the courtly manner, most retain a stubborn streak and a fearless sense of entitlement. They are companions rather than sporting dogs, preferring to preside over the household.",
    "The typical lifespan is 12-14 years. As a brachycephalic breed, the Pekingese needs care in heat and attention to breathing. The prominent eyes are prone to injury and should be checked regularly, and luxating patellas occur in the breed. Weight management protects the short legs and back.",
    "The full coat needs daily brushing to prevent mats, and the facial folds should be cleaned weekly, particularly beneath the eyes. Many pet owners choose a short clip for ease. Regular attention to the eyes, folds, and teeth prevents the common problems of the breed. Nails should be trimmed monthly.",
    "The Pekingese needs about 20-30 minutes of daily activity, best taken in short walks on cool days. Indoor play satisfies much of its modest requirement. Over-exercise and heat must be avoided because of the flat face.",
    "The Pekingese is well suited to apartments and calm adult households. It cannot tolerate heat and must live indoors with air conditioning in warm climates. Rough handling by small children is unsafe for both the dog and the child. It bonds deeply to one or two people and is content in a quiet, predictable home.",
    "Breed theft was punishable by death in imperial China, and the British took several dogs after the 1860 Summer Palace raid. A palace legend held that the Pekingese sprang from a lion shrunk to lap size by the gods for the love of a tiny marmoset. The breed was renamed the Japanese spaniel in some early Western registries due to confusion, but its origins are Chinese. Queen Victoria received one of the first dogs brought to Britain, named Looty by her court.",
)

_add(
    "pembroke_corgi",
    "Pembroke Welsh Corgi",
    "Herding",
    "The Pembroke Welsh Corgi descends from cattle-herding dogs kept in Pembrokeshire, Wales, where tradition holds that Flemish weavers brought their dogs in the twelfth century. Corgis worked as heelers, nipping at the heels of cattle and ducking their kicks, so the low build was a working necessity. The Pembroke and the longer-backed Cardigan were long interbred and shown as one breed. The UK Kennel Club formally separated the two corgi breeds in 1934. The breed's global fame owes much to the patronage of Queen Elizabeth II.",
    "The Pembroke Welsh Corgi is a low-set, sturdy herder weighing 10-13 kg and standing about 25-30 cm at the shoulder. Its thick double coat comes in red, sable, fawn, or black and tan, usually with white markings. Large erect ears crown a foxy, intelligent head. Many Pembrokes are born with a natural bobtail or were traditionally docked, leaving the breed's characteristically short rear outline.",
    "Bold, friendly, and clever, the Pembroke is famously a big dog in a small body. It was the favorite breed of Queen Elizabeth II and remains a confident, willing worker. It bonds closely to its family and barks readily to announce visitors. Its herding intelligence means it learns quickly and needs clear, consistent rules.",
    "The typical lifespan is 12-15 years. Health screening should address hip dysplasia, progressive retinal atrophy, and other inherited eye diseases. The breed gains weight easily, and obesity stresses the short legs and spine. Annual eye exams and weight checks are the core of preventive care.",
    "The thick coat needs weekly brushing, with daily attention during the heavy seasonal sheds. The double coat should never be shaved. Routine nail, ear, and dental care completes a modest grooming program. Most Pembrokes shed heavily twice a year.",
    "The Pembroke needs 45-60 minutes of daily exercise, split between walks and play. Stairs and repeated jumping should be limited in puppyhood to protect the developing spine. Games that engage its herding brain, such as fetch and trick training, are as valuable as mileage.",
    "The Pembroke adapts well to apartments and houses provided it gets daily exercise. It is excellent with children but may attempt to herd them by nipping at heels. A fenced yard protects it from its own chasing instincts. It sheds heavily, so its owners must accept fur as a fact of life.",
    "Queen Elizabeth II kept more than 30 Pembrokes over her reign, cementing the breed's royal association. Welsh legend says fairies rode Pembrokes, and the white markings were said to be the traces of fairy harness. The word corgi is Welsh for dwarf dog. The breed herded cattle by darting at their heels and was valued on Welsh farms for centuries.",
)

_add(
    "pomeranian",
    "Pomeranian",
    "Toy",
    "The Pomeranian is the smallest of the spitz breeds, named for Pomerania, a historical region on the southern Baltic coast now divided between Germany and Poland. Its ancestors were considerably larger working sled dogs of the Arctic type, and the breed was deliberately bred down in size during the nineteenth century. Queen Victoria of England imported a small specimen named Marco in 1888 and popularized the diminutive type, reportedly asking that smaller dogs be preferred in the show classes. The breed was recognized by English registries in 1870 and by the AKC in 1900.",
    "The Pomeranian is a tiny spitz weighing 1.4-3.2 kg, compact and sturdy despite its toy size. A profuse double coat forms a distinctive frill over the neck and chest, with a plumed tail lying flat over the back. The orange-red coat is the most iconic color, though the breed comes in many shades and patterns. A foxlike head with small erect ears carries the alert expression of its spitz ancestors.",
    "Confident, curious, and extroverted, the Pomeranian is an alert watchdog that barks readily. It forgets its size and will happily challenge dogs twenty times its mass. Most Pomeranians are playful and sociable with their families, though they can be suspicious of strangers. Early socialization and consistent training keep the barking and boldness within polite bounds.",
    "The typical lifespan is 12-16 years. The main health concerns are patellar luxation, collapsing trachea, alopecia X, and dental disease. A harness is recommended over a collar to protect the delicate trachea. Daily dental care is essential in this small mouth, and tear stains and coat loss should be checked by a veterinarian.",
    "The thick double coat should be brushed two to three times weekly with a pin brush, because the dense undercoat mats easily. The coat should never be shaved, because it may not regrow properly. Daily dental care and routine nail trimming round out the program. Pomeranians are clean dogs that shed seasonally.",
    "The Pomeranian needs about 30 minutes of daily exercise, easily met with short walks and indoor play. Brain games and trick training satisfy its lively intelligence. Care is needed in hot weather, because the thick coat can cause overheating.",
    "The Pomeranian is an excellent apartment dog and a devoted companion for adults and considerate older children. Its small size makes it fragile around toddlers, so supervision is required. It barks at every sound, which suits watchdog duty but must be managed in shared buildings. It prefers to live inside with its family rather than in a yard.",
    "Two Pomeranians were among the survivors of the Titanic sinking in 1912, carried off in lifeboats. Queen Victoria's Marco popularized the tiny modern type, and her kennels reduced the breed's size dramatically within her lifetime. The breed's ancestors were Arctic sled dogs, and some early Pomeranians weighed twenty times today's standard. Mozart was said to have kept a Pomeranian as a composing companion.",
)

_add(
    "poodle",
    "Poodle (Standard)",
    "Non-Sporting",
    "The Poodle originated in Germany over 400 years ago as a water retriever, and its name derives from the German word for splashing dog. The breed was refined in France, where it became the national dog, used for duck retrieving in the larger sizes and for truffle hunting with the smaller ones. The elaborate clip historically served work: shaved strips lightened the swimming dog while pompons protected the joints and organs in cold water. The breed comes in three size varieties, the Standard over 38 cm, the Miniature, and the Toy, all judged by one standard. The AKC recognized the Poodle in 1887.",
    "The Standard Poodle is an elegant, squarely built dog standing over 38 cm and weighing 20-32 kg. Its dense, naturally curly coat grows continuously and comes in white, black, apricot, gray, and many solid colors. The head is long and refined, the ears long and dropped, and the carriage proud. Athletic rather than delicate, the Standard combines grace with the endurance of a retriever.",
    "Poodles are proud, extremely smart, and people-oriented, and the Standards are calmer than the smaller varieties. They learn with astonishing speed and need daily mental work or they will invent their own mischief. They are watchful of the home, affectionate with the family, and often reserved with strangers. A bored Poodle is a creative maker of problems, so training is a lifelong pleasure rather than a chore.",
    "The typical lifespan is 12-15 years, long for a dog of this size. Health screening should address hip dysplasia, epilepsy, Addison's disease, sebaceous adenitis, and bloat. Standard lines should be screened for Addison's history before breeding. Deep-chested Standards should be fed carefully and monitored for signs of gastric torsion.",
    "Professional grooming every 4-6 weeks is non-negotiable, because the curly coat mats and grows continuously. Brushing daily to weekly is needed depending on the clip length. The dropped ears need regular cleaning to prevent infections. Nails, teeth, and a consistent coat schedule keep the breed comfortable and show-ready.",
    "The Standard Poodle needs 60-90 minutes of daily exercise and thrives on activity with a purpose. The breed excels at obedience, agility, and dock diving, and swimming is excellent low-impact exercise. Mental work such as trick training is as necessary as mileage. A tired Poodle is a gracious housemate.",
    "The Standard Poodle adapts to apartments and estates alike provided its exercise and grooming needs are met. Its low-shedding coat is often better tolerated by allergy sufferers, though no dog is truly hypoallergenic. It wants to live with its people and does poorly as a kennel dog. Prospective owners should budget for regular professional grooming.",
    "The Poodle ranked second-smartest of all breeds in Stanley Coren's working-intelligence ranking, behind only the Border Collie. The breed was historically famous as a circus performer across Europe. France made the Poodle its national dog despite the breed's German origins. Grooming styles like the continental clip began as practical choices for working water dogs and later became show traditions.",
)

_add(
    "pug",
    "Pug",
    "Toy",
    "The Pug is an ancient Chinese breed, one of the oldest toy dogs, bred to live in palaces and monasteries and prized by emperors of successive dynasties. Dutch traders carried the dogs to Europe in the sixteenth century, where they became favorites of the House of Orange. A Pug is said to have saved William of Orange in 1572 by barking at an approaching Spanish ambush, securing the breed's place at court. The Pug spread through the royal houses of Europe, including Victorian Britain, and was recognized by the AKC in 1885.",
    "The Pug is a compact, square dog weighing 6-8 kg and standing 25-28 cm. Its smooth coat comes in fawn with a black mask or in solid black, and the fawn carries a distinctive dark facial trace. Deep wrinkles adorn the large round head, and the eyes are large, dark, and prominent. A tightly curled tail over the hip completes the breed's motto: much in little.",
    "The Pug is a charming clown bred for centuries to entertain, thriving on attention and food equally. It is even-tempered, sociable, and genuinely fond of everyone, strangers included. Minimal exercise needs pair with maximum companionship needs. A Pug wants to sit on the couch, not in the yard, and follows its family from room to room.",
    "The typical lifespan is 12-15 years. Brachycephalic anatomy defines the breed: the Pug snores normally, tolerates heat poorly, and risks heatstroke in hot weather. The prominent eyes are injury-prone, and the skin folds need regular care to prevent infection. Obesity is common and worsens the breathing, so lean body condition is a medical priority.",
    "Grooming is easy: weekly brushing controls the surprisingly heavy shedding. The facial folds should be cleaned several times per week and the nose fold kept dry. Monthly baths and monthly nail trims suit the short coat. Regular dental care matters in this small crowded mouth.",
    "The Pug needs 30-40 minutes of daily exercise, best given in two short walks. Heat and humidity must be avoided entirely, with walks reserved for cool hours. Keeping the dog lean does more for its health than any extra exercise.",
    "The Pug is a nearly perfect apartment companion, quiet, tidy, and devoted. It cannot live outdoors or tolerate summer heat without air conditioning. It is famously good with children and other pets. Its snoring and shedding are the two facts of life every prospective owner must accept.",
    "A Pug is said to have saved William of Orange in 1572 by barking at an approaching Spanish ambush, and the breed became the House of Orange's dog. The breed's Latin motto, multum in parvo, means much in little. Pugs appear in paintings of the Dutch golden age at the sides of their aristocratic owners. Buddhist monks in Tibet were also said to have kept Pugs in their monasteries.",
)

_add(
    "redbone_coonhound",
    "Redbone Coonhound",
    "Hound",
    "The Redbone Coonhound was developed in the American South, principally in Georgia and Tennessee, in the eighteenth and nineteenth centuries for treeing raccoons over rugged terrain. Early fanciers, among them the Georgia horse trader George Birdsong, crossed red foxhounds with Irish hound imports to fix a fast, solid-red dog. The breed was recognized by the United Kennel Club around 1902, one of the earliest coonhound registrations. The AKC admitted the Redbone to the Hound Group in 2009.",
    "The Redbone Coonhound is a sleek, racer-built hound weighing 20-32 kg and standing 53-66 cm. Its short, glossy coat is a solid rich red, sometimes with small white markings on the chest or feet. Long pendant ears frame a clean-cut head, and the dark eyes carry the pleading hound expression. The build emphasizes speed and endurance over mass.",
    "Even-tempered, eager to please, and tireless on the trail, the Redbone is famously good family dog material among the coonhounds. It is affectionate and sociable with people, typically gentle with children. In the field it turns fierce and single-minded, working the trail with a steady chop. Most Redbones would rather trail a raccoon than hold a grudge.",
    "The typical lifespan is 11-12 years. The breed is generally hardy, with no major breed-specific disease beyond typical hound concerns. Weekly ear checks and cleaning prevent the infections common to drop-eared hunting dogs. Hunting injuries, overheating, and parasites are the practical risks of a working life.",
    "Grooming is simple: weekly brushing removes dead hair and distributes oils in the short coat. Ears need weekly attention to stay clean and dry. Occasional baths and routine nail care complete the program.",
    "The Redbone needs 60-90 minutes of daily exercise, ideally including off-leash runs in safe, fenced areas. It was bred to run cold trails all night, so stamina is enormous. Without exercise it becomes restless and vocal indoors.",
    "The Redbone suits an active rural or suburban household with a fenced yard. Its loud, ringing bawl carries, which must be considered in close housing. It is an amiable housemate for children and usually lives well with other dogs. Secure fencing matters, because a scented trail will draw it for miles.",
    "The Redbone is the breed of Old Dan from Wilson Rawls' beloved novel Where the Red Fern Grows. It was among the first coonhounds recognized by the United Kennel Club. The breed's solid red color is its defining hallmark, setting it apart from the tricolor and bluetick coonhounds. Fanciers prize it as an all-around hunter that can tree coons and run big game as well.",
)

_add(
    "rhodesian_ridgeback",
    "Rhodesian Ridgeback",
    "Hound",
    "The Rhodesian Ridgeback was developed in southern Africa, where European settlers of the sixteenth century onward crossed their mastiffs, greyhounds, and scenthounds with the ridged native hunting dogs of the Khoikhoi people. The resulting breed was used by Boer farmers to bay lions, holding them at bay without killing, while the hunter closed for the shot. The breed also guarded homesteads and hunted antelope across vast distances. A standard was written in Rhodesia in the 1920s, and the AKC recognized the breed in 1955.",
    "The Rhodesian Ridgeback is a large, muscular hound standing 61-69 cm and weighing 30-39 kg. Its short, sleek wheaten coat ranges from light flaxen to deep red wheaten. The breed's hallmark is a ridge of backward-growing hair along the spine, formed from a strip of hair growing opposite the rest of the coat. Clean lines, a deep chest, and a long head give the impression of an athlete at rest.",
    "Dignified, loyal, and even-tempered, the Ridgeback is aloof with strangers and independent-minded. It is devoted to its family, gentle within the household, and famously tolerant of rough weather and hard work. Strong prey drive and a lion-baying heritage mean it needs an experienced, consistent hand. It is a thinking hound that will test rules rather than obey them blindly.",
    "The typical lifespan is 10-12 years. The breed-specific concern is dermoid sinus, a spinal defect screened for in puppies. Hip and elbow dysplasia occur and warrant breeder screening. Like other deep-chested breeds, Ridgebacks are at risk of bloat.",
    "Grooming is minimal: weekly brushing with a curry keeps the short coat gleaming. The breed sheds little and needs only occasional baths. Nails, ears, and teeth need routine attention.",
    "The Ridgeback needs one to two hours of daily exercise, including real running. It is a high-prey-drive athlete that thrives on canicross, coursing, or long trail runs. Mental exercise is equally important for this intelligent problem-solver. A tired Ridgeback is a calm Ridgeback.",
    "The Ridgeback suits an active home with a large fenced yard. It is not an off-leash dog outside secure fencing, because prey drive overrides recall. It lives well as a housedog and bonds deeply, but it must be part of the family rather than a kennel resident. Prospective owners should commit to socialization from puppyhood.",
    "Ridgebacks were bred in southern Africa to bay lions, holding them at bay rather than killing, for hunters on foot. The breed is also called the African Lion Hound. The characteristic ridge descends from the pariah dogs of the Khoikhoi people. Boer farmers prized them as all-around farm and hunting dogs on the veldt.",
)

_add(
    "rottweiler",
    "Rottweiler",
    "Working",
    "The Rottweiler descends from the mastiff-type cattle dogs that accompanied Roman legions over the Alps into southern Germany. In the market town of Rottweil the dogs drove cattle to slaughter, guarded the butchers' money on the return trip, and pulled laden carts, earning the German nickname Metzgerhund, meaning butcher's dog. When cattle driving was outlawed in the late nineteenth century, the breed declined sharply, but it revived in the early twentieth century as a police and military dog. The first German breed club formed in 1907, and the AKC recognized the Rottweiler in 1931.",
    "The Rottweiler is a powerful, substantial dog: males stand 61-69 cm and weigh 43-59 kg, with females somewhat smaller. Its short coat is black with clearly defined rust markings on the cheeks, muzzle, chest, legs, and eyebrows. The broad head and well-muscled neck convey the breed's strength, and the gait is balanced and ground-covering. Correct substance is always paired with endurance, never bulk alone.",
    "Calm, confident, and courageously loyal, the well-socialized Rottweiler is gentle and playful at home. It is aloof with strangers and slow to accept newcomers, reserving judgment for its family's sake. Docile in daily life, it can act fearlessly when the family is threatened. The breed needs a calm, consistent owner and thrives on firm, fair training.",
    "The typical lifespan is 8-10 years. Health screening should address hip dysplasia, subaortic stenosis, bloat, and the bone cancers seen in the breed. Reputable breeders screen hearts and hips before breeding. Rapid growth in puppyhood should be managed with proper diet to protect developing joints.",
    "Coat care is easy: weekly brushing, a few baths per year, and attention during the heavy seasonal shedding periods twice a year. The short coat needs no trimming. Routine nail, ear, and dental care completes the program.",
    "The Rottweiler needs two 20-40 minute sessions of daily exercise plus genuine mental work. Carting, tracking, obedience, and protection sports give this working dog a job. Without purpose and exercise it becomes restless and gains weight. An adult Rottie is a calm housedog only when its working needs are met.",
    "The Rottweiler needs space, training, and inclusion in family life. It is not a novice dog, because its strength and guardian instincts require skilled handling. It is patient with children of its family and protective of its home. Socialization throughout the first two years shapes the confident adult temperament.",
    "Rottweilers were butchers' dogs that pulled meat carts to market in Rottweil, hence the German nickname Metzgerhund, meaning butcher's dog. It is said that butchers tied their market earnings around the dogs' necks for safe keeping, since no thief dared approach. The breed was among the earliest German police dogs in the twentieth century. Roman cattle dogs in the town's region were the ancestors recorded even in medieval chronicles.",
)

_add(
    "saint_bernard",
    "Saint Bernard",
    "Working",
    "The Saint Bernard was developed by the monks of the Great St Bernard Hospice in the Swiss Alps, a refuge founded in the eleventh century on a perilous pass between Switzerland and Italy. The dogs were first kept as watchdogs and companions and later, from the seventeenth century onward, were used to find and rescue travelers buried in snowdrifts. The most famous rescue dog, Barry, is credited with saving more than forty people in the early 1800s. The breed was exported across Europe in the nineteenth century and recognized by the Swiss Kennel Club in 1884 and the AKC in 1885. It is regarded today as Switzerland's national dog.",
    "The Saint Bernard is a true giant: adults weigh 60-90 kg and stand 65-90 cm at the shoulder. The coat comes in smooth short-haired and rough long-haired varieties, both in white with red, tan, or brindle markings in the breed's classic mantle pattern. The massive head carries a broad skull, deep-set eyes, and a furrowed brow that gives the breed its thoughtful expression. Even the tallest individuals should remain balanced and powerful rather than merely heavy.",
    "Gentle, patient, and steady, the Saint Bernard is often described as a giant nanny with a rescue lineage. It is calm and affectionate with its family, typically tolerant of children, and sociable with strangers. Like all giant breeds, it matures slowly, remaining a boisterous adolescent for two years or more. It sheds and drools with equal generosity.",
    "The typical lifespan is 8-10 years, short as in all giant breeds. Health screening should address hip and elbow dysplasia, heart conditions, eyelid problems such as entropion and ectropion, and the ever-present risk of bloat. Puppies must grow slowly on a large-breed diet to protect their joints. White-coated dogs can be sensitive to heat and sun.",
    "Grooming is moderate: weekly brushing removes loose hair, and both coat varieties shed heavily. Bathing is occasional, but the facial wrinkles and eyes should be kept clean and dry. Drool management is a daily household reality. Nails and ears need routine care.",
    "The Saint Bernard needs 45-60 minutes of daily exercise, such as steady walks and free play. Puppies should never be forced to run or jump while the skeleton grows. Adult Saints enjoy carting and drafting work suited to their strength.",
    "The Saint Bernard needs room, a solid fence, and an owner prepared for drool and hair. It adapts surprisingly well to indoor family life, preferring a cool spot on the floor to a hot yard. Heat is its enemy; air conditioning matters in warm climates. It is generally dependable with children but must be supervised simply because of its size.",
    "Barry, the hospice's most famous dog, is credited with saving forty or more travelers around 1800, and his mounted body rests in the Natural History Museum of Bern. The brandy keg around the neck is a myth created by a Victorian painter, since warmth and body heat were the real rescue tools. The hospice dogs saved thousands of travelers over three centuries. The breed took its modern form from crosses with Newfoundland and other mastiffs after severe winters thinned the hospice's lines.",
)

_add(
    "saluki",
    "Saluki",
    "Hound",
    "The Saluki is one of the oldest domesticated dog breeds, treasured for millennia by the Bedouin and other peoples of the Middle East as a coursing hound for gazelle and hare. Depictions of slender sighthounds appear in Mesopotamian art from thousands of years BCE, and mummified Salukis have been found in Egyptian tombs. Bedouin tribes called the breed el Hor, meaning the Noble, and Salukis were permitted to sleep in the tents and share the family's food. The breed reached England in the nineteenth century, and the AKC recognized it in 1927.",
    "The Saluki is a slim, elegant sighthound weighing 16-29 kg and standing 58-71 cm. Its short, silky coat comes in a striking range of colors and often carries feathering on the ears, legs, and tail, though a smooth variety exists. The long narrow head, dark eyes, and pendulous feathered ears give the breed a graceful, dignified expression. Deep chest and long legs mark a sprinting athlete built for the desert chase.",
    "Gentle, reserved, and independent, the Saluki is a quiet indoor presence and a devoted, sensitive companion. It is aloof with strangers and bonds deeply to its own family. Indoors it is famously calm and catlike, but outdoors its chase instinct is absolute. It responds to gentle persuasion, not force, and shutters under harsh handling.",
    "The typical lifespan is 12-14 years, and the breed is generally healthy. Salukis are sensitive to anesthesia and to cold, which must be considered in veterinary care and housing. Deep chested sighthounds carry a bloat risk, and annual exams keep the athletic heart sound.",
    "Grooming is minimal: weekly brushing of the feathered areas keeps the silky coat tangle-free. The smooth variety needs even less care. Ears, nails, and teeth get routine attention, and a coat for winter keeps the thin-skinned breed comfortable.",
    "The Saluki needs about an hour of daily exercise with real sprinting in a secure space. It is a sprinter rather than a jogger and excels at lure coursing. Safe off-leash running is essential, because the chase instinct overrides recall entirely.",
    "The Saluki suits a calm household with access to secure running space. It is quiet and clean indoors, making it a surprisingly good housedog, but it must be leashed or fenced outdoors at all times. It tolerates cold poorly and needs warm bedding. It lives well with respect, comfort, and a soft couch.",
    "Bedouin tribes called the Saluki el Hor, meaning the Noble, and mummified Salukis sit in Egyptian tombs. The breed was never sold, only gifted, in accordance with Bedouin custom. Saluki-like dogs appear in art predating the pyramids, making it among the oldest of pure breeds. British importers brought the breed West in the 1840s and founded the modern standard after World War I.",
)

_add(
    "samoyed",
    "Samoyed",
    "Working",
    "The Samoyed takes its name from the Samoyedic peoples of Siberia, whose semi-nomadic reindeer-herding families kept the dogs for herding, guarding, sledding, and warmth on Arctic nights. For centuries the breed worked at every task of nomadic life, pulling sledges and keeping reindeer in order. European polar explorers of the nineteenth and twentieth centuries prized the dogs, and Samoyed teams carried the expeditions of Fridtjof Nansen, Ernest Shackleton, and Roald Amundsen into the polar regions. Amundsen's Samoyed team reached the South Pole in 1911.",
    "The Samoyed is a medium-to-large spitz weighing 16-30 kg and standing 48-59 cm. Its profuse white or cream double coat is dense enough to withstand extreme cold, and the long tail curls over the back. The signature Sammy smile, in which the upturned mouth prevents icicles from forming on the face, is the breed's most famous feature. Dark, intelligent eyes and erect triangular ears complete the animated expression.",
    "Gentle, sociable, and playful, the Samoyed is a smiling family dog that hates solitude. It is friendly with nearly everyone, including strangers, making it a poor guard dog but an excellent companion. Pack-bred for centuries, it needs company and can be destructive when left alone. Its barking and howling are conversation, not alarm.",
    "The typical lifespan is 12-14 years. Health screening should address hip dysplasia, progressive retinal atrophy and other eye diseases, and cardiac conditions such as subaortic stenosis. Samoyeds can be prone to diabetes in some lines. Annual eye exams and cardiac checks are advised for breeding dogs.",
    "The profuse coat needs brushing two to three times weekly and daily attention during seasonal sheds. The undercoat comes out in great quantities, so owners should plan for fur. The coat should never be shaved. Nails, ears, and teeth get routine care.",
    "The Samoyed needs 60-90 minutes of daily exercise and adores cold weather. Sled work, hiking, and vigorous play suit the breed. In warm climates it must be exercised in the cool hours and watched closely for overheating.",
    "The Samoyed does best with an active family and a fenced yard, though it can adapt to indoor life with enough exercise. Its friendliness suits homes with children and other dogs. The coat makes it unsuited to hot climates. It is not a dog for long days alone.",
    "The upturned Samoyed smile prevents icicle drool formation on the face in Arctic cold. Samoyed sled teams carried the Nansen and Shackleton polar expeditions, and Amundsen used them to reach the South Pole in 1911. The breed herded reindeer for the Samoyedic peoples and slept in the tents for warmth. Early British explorers brought the founding stock home and gave the breed its modern name.",
)

_add(
    "schipperke",
    "Schipperke",
    "Non-Sporting",
    "The Schipperke was developed in Flanders, in and around Brussels, as a small barge and watchdog for the canals of Belgium. The breed is thought to descend from an early black Belgian sheepdog, the Leuvenaar, reduced in size over generations for barge life. It guarded the cargo boats, hunted rats, and watched the shops and homes of working-class Belgium. It won the first-ever Brussels dog show in the 1880s, and the AKC recognized the breed in 1904.",
    "The Schipperke is a small, fox-faced dog weighing 4-7 kg and standing about 25-30 cm. Its thick black double coat forms a distinctive cape, ruff, and culotte, giving the silhouette a square, almost tailored look. The head is wedge-shaped with a pointed muzzle and small erect ears. Many Schipperkes are naturally bobtailed, and the breed standard accepts a tail of any length.",
    "Curious, busy, and alert, the Schipperke is called the little captain of the canals and is a famous watchdog. It is devoted to its family and suspicious of anything new. The breed retains a strong mischievous streak, exploring counters, closets, and garbage with scientific enthusiasm. Mental exercise is essential for this clever, problem-solving dog.",
    "The typical lifespan is 13-15 years. The breed is generally healthy, but patellar luxation, eye disease, and MPS IIIB, a rare neurological disorder, are screened by responsible breeders through DNA testing. A breed-specific test for MPS IIIB allows breeders to avoid producing affected puppies. Dental care and weight management complete preventive care.",
    "The thick double coat needs weekly brushing and sheds in heavy seasonal blows. The coat should never be shaved. Routine care of ears, nails, and teeth completes the program.",
    "The Schipperke needs about 45 minutes of daily exercise plus substantial mental work. It enjoys walks, fetch, and games, and it excels at dog sports such as agility and nose work. A bored Schipperke will invent its own entertainment, usually at the owner's expense.",
    "The Schipperke adapts well to apartments and boats alike, provided it gets exercise and companionship. It is a superb watchdog for small homes. Its suspicion of strangers and tolerance of rough play must be managed with early socialization. It dislikes being alone for long hours.",
    "Schipperkes sailed the Belgian canals guarding barge cargo, and one won the first-ever Brussels dog show in the 1880s. The name is Flemish for little captain or little boatman. The breed was never docked for fashion; many are simply born without tails. Queen Marie Henriette of Belgium kept Schipperkes, boosting their fashion in the 1880s.",
)

_add(
    "scottish_deerhound",
    "Scottish Deerhound",
    "Hound",
    "The Scottish Deerhound is the historic coursing hound of the Scottish Highland chieftains, bred for centuries to run down red deer on the craggy hills. So prized was the breed that old clan law reserved it for nobility; a chieftain's rank could be measured by the number of Deerhounds he kept. With the collapse of the clan system and the invention of modern rifles, the breed's purpose faded and it nearly vanished. A revival began in the nineteenth century, and the AKC recognized the Deerhound in 1886, among the earliest of its registrations.",
    "The Scottish Deerhound is a tall, rough-coated sighthound weighing 34-50 kg and standing 71-81 cm, one of the tallest of all breeds. The harsh, wiry coat about 8-10 cm long comes in shades of gray, brindle, and fawn, providing weather protection on the hills. The long head is carried high, and the dark eyes are soft and gentle. Greyhound-like beneath its coat, it is built for a long, low, tireless stride.",
    "Gentle, quiet, and polite, the Deerhound is often called the defender of the weak after the old clan law description. It is dignified, sweet-natured, and reserved rather than exuberant. It is courteous with strangers, gentle with children, and usually lives peaceably with other dogs. Its chase instinct toward running animals remains absolute.",
    "The typical lifespan is 8-11 years, short as in most giant breeds. Bloat is a serious risk given the deep chest, and heart disease such as dilated cardiomyopathy occurs. Bone cancer is seen in the breed, and anesthesia sensitivity must be considered. Owners should know the signs of bloat and never allow vigorous exercise around meals.",
    "The rough coat needs weekly brushing and stripping or tidying twice a year to maintain texture. Dead hair pulls out easily with fingers or a stripping knife. The beard collects food and water and should be rinsed. Routine nail, ear, and dental care completes the program.",
    "The Deerhound needs one to two hours of daily exercise with real running in a fenced space. It is a country dog that thrives on long walks and free gallops. Lure coursing suits its heritage perfectly.",
    "The Deerhound is a country dog best suited to homes with land and secure fencing, though adults are calm indoors. Its size makes apartment life awkward but not impossible with serious daily running. It is gentle and trustworthy with children. It must never be trusted off leash near traffic or running animals.",
    "The Scottish Deerhound was once so prized that only chieftains could own it under old clan law. The Knight in Sir Walter Scott's writing is a Deerhound, and Scott himself kept the breed. The breed's numbers fell to a few hundred in the early 1800s before the revival. Deerhounds coursed red deer for the Highland chiefs for centuries before modern rifles changed hunting.",
)

_add(
    "scottish_terrier",
    "Scottish Terrier",
    "Terrier",
    "The Scottish Terrier, affectionately the Scottie, was developed in the Scottish Highlands as a go-to-ground vermin dog, rooting foxes, badgers, and rats from their dens. Its ancestry lies with the old rough-coated terriers of Aberdeen, and it was long called the Aberdeen Terrier. The breed was standardized in the late nineteenth century and separated from other Highland terrier types; the AKC recognized it in 1885. Scotties emigrated worldwide and became a symbol of Scotland itself.",
    "The Scottish Terrier is a distinctive low terrier weighing 8-10 kg and standing about 25-28 cm. Its wiry coat in black, brindle, or wheaten forms eyebrows, a beard, and a shaggy skirt over short legs. The long head and pricked ears give the breed its keen, serious expression. The body is thick-set and powerful for its height, built for battle below ground.",
    "Dignified, independent, and often described as stoic, the Scottie is aloof with strangers but deeply devoted to its family. It is a serious-minded terrier with a stubborn streak and strong opinions. It typically bonds to one person and tolerates rather than adores everyone else. Early socialization keeps its suspicion of strangers from hardening into sharpness.",
    "The typical lifespan is 11-13 years. The breed is prone to Scottie cramp, a hereditary movement disorder, and to von Willebrand's disease and certain cancers. Skin allergies occur. Regular veterinary screening and prompt attention to lumps are the core of preventive care.",
    "The wiry coat needs hand-stripping or clipping every 8-10 weeks to maintain texture. Weekly brushing keeps the coat clean between sessions. The beard and eyebrows should be rinsed after meals. Routine dental care matters in this small mouth.",
    "The Scottie needs about 45 minutes of daily exercise, split between walks and play. It enjoys digging, which should be given a lawful outlet. Games and short training sessions satisfy its intelligent, serious mind.",
    "The Scottie adapts well to apartments and city life, given daily walks. It is reserved with strangers and needs early socialization to stay balanced. It can live with respectful children but dislikes rough handling. A secure fence matters, because a fleeing cat will test its terrier resolve.",
    "FDR's Fala is the most famous Scottie, immortalized in a Washington DC statue beside the president. The breed is a Monopoly token, one of the most recognized dogs in popular culture. Scotties were kept at the White House by three presidents in the twentieth century. The breed was standardized from Aberdeen-area stock, hence the early name Aberdeen Terrier.",
)

_add(
    "sealyham_terrier",
    "Sealyham Terrier",
    "Terrier",
    "The Sealyham Terrier was created at Sealyham House in Pembrokeshire, Wales, by Captain John Tucker-Edwardes, who began his breeding program around 1850 to produce the perfect working terrier. His aim was a bold, white, weatherproof dog to bolt otter, badger, and fox from the Welsh hills. He kept his exact crosses famously secret, though the breed clearly derives from terriers and corgi-type stock. The breed became hugely popular between the wars, then faded until it is now among the rarest of terriers. The AKC recognized it in 1911.",
    "The Sealyham Terrier is a wiry, low-set terrier weighing 8-10 kg and standing about 25-27 cm. Its dense, wiry all-white coat may carry lemon or badger markings on the head. A long head, beard, and mustache give the breed its distinctive humorous expression. The body is sturdy and flexible, built to follow quarry into rocky Welsh dens.",
    "Calm for a terrier, the Sealyham is inquisitive, humorous, and quietly self-assured. It is less strident than many terriers, more companionable, and famously funny in demeanor. It retains courage in the field and was once the gamest of Welsh working terriers. It is devoted to family and generally friendly with other dogs.",
    "The typical lifespan is 12-14 years, and the breed is generally healthy. Few hereditary problems are seen, though responsible breeders screen eyes and knees. The breed's rarity makes genetic diversity a continuing concern. Routine dental and ear care completes the program.",
    "The wiry coat needs hand-stripping about twice a year to keep texture and color. Weekly brushing removes dead hair between sessions. The beard should be rinsed after meals, and the ears checked regularly.",
    "The Sealyham needs about 45 minutes of daily exercise, given as walks and free play. It enjoys scent games and digging. Its moderate energy makes it an easy terrier to live with.",
    "The Sealyham fits town or country, apartment or estate, given daily exercise. It is adaptable, calm indoors, and good with considerate children. Its rarity means prospective owners may wait for a puppy. It is content as a companion and needs no working life to be happy.",
    "The breed was created by Captain John Tucker-Edwardes at Sealyham House, Pembrokeshire, from 1850, and he kept his recipe secret to the grave. Post-war stars included Alfred Hitchcock's Sealyhams. Hollywood owned them by the dozen; the breed was the height of 1930s fashion. Today it is one of the rarest terrier breeds, kept alive by devoted fanciers worldwide.",
)

_add(
    "shetland_sheepdog",
    "Shetland Sheepdog",
    "Herding",
    "The Shetland Sheepdog, the Sheltie, was developed in Scotland's Shetland Islands, where crofters kept small herding dogs to work sheep on sparse island pasture. Its ancestors likely include small collie-type dogs crossed with local breeds, and the breed was long known as the Shetland Collie. The Shetland Collie Club was founded in 1908 and later renamed the Shetland Sheepdog Club, and the AKC recognized the breed in 1911. Shelties were initially small farm all-rounders, herding, guarding, and keeping sheep out of the crofts.",
    "The Shetland Sheepdog is a small herder weighing 5-11 kg and standing 33-41 cm. A rough double coat, most commonly sable and white, forms a full mane and frilled chest; black and tan, and blue merle also occur. The head is refined and wedge-shaped, with small, semierect ears, and the expression is gentle and alert. It resembles a miniature rough Collie but is a separate breed.",
    "Sensitive, smart, and famously vocal, the Sheltie is devoted to its person and slow to warm to strangers. The bark announces everything: arrivals, departures, and the weather. It is sweet-natured and eager to please, but its sensitivity means harsh handling backfires. Its herding instincts lead it to circle and chase whatever moves.",
    "The typical lifespan is 12-14 years. Health concerns include collie eye anomaly, dermatomyositis, patellar luxation, and the MDR1 drug sensitivity that requires careful veterinary drug choices. Thyroid issues appear with age. Responsible breeders test for CEA and MDR1 before breeding.",
    "The double coat needs weekly brushing and daily attention during seasonal sheds. The mane and breeches can mat if neglected. The coat should never be shaved. Ears, nails, and teeth get routine care.",
    "The Sheltie needs 60 or more minutes of daily exercise plus real brain work. Agility is their sport, where they excel worldwide with quick, biddable, nimble runs. Trick training and scent work satisfy the busy mind. A bored Sheltie barks.",
    "The Sheltie adapts to apartments and houses alike, given daily exercise and company. It is gentle and devoted with children and usually lives well with other pets, especially cats raised alongside. Barking is its chief urban vice and must be trained early. It prefers to be inside with its family, not kenneled.",
    "Shelties herd by darting at the heels of sheep, and the breed excels at agility competitions worldwide. The name Shetland Collie so offended collie fanciers that the breed was renamed in the early 1900s. Island crofters valued them for keeping sheep out of the precious vegetable patches. A small all-rounder, they herded, watched, and companioned on the sparse Shetland pasture.",
)

_add(
    "shih_tzu",
    "Shih Tzu",
    "Toy",
    "The Shih Tzu, whose name means lion dog, was bred in Tibetan monasteries and perfected in the Chinese imperial palaces. Tibetan monks raised small lion-like dogs as gifts for Chinese emperors, and the dowager empress Cixi kept extensive kennels in the late nineteenth century. After her death the palace dogs were dispersed, and a handful survived through the twentieth century's upheavals to found the modern breed. DNA studies place the Shih Tzu among the most ancient dog breeds. It was recognized by the AKC in 1969.",
    "The Shih Tzu is a sturdy toy breed weighing 4-8 kg and standing about 27 cm. Its long flowing double coat comes in any color, though gold and white and black masks are common. The rounded head carries a short muzzle, large dark eyes, and a beard and mustache, giving a warm, sweet expression. A proud, up-carried tail arcs over the back.",
    "Affectionate lap dogs bred for centuries as palace companions, Shih Tzu want to be near their person, not to jog. They are alert and surprisingly sturdy for their size, friendly with nearly everyone they meet. They carry themselves with a certain imperial cheerfulness, never fragile or timid. Most are content to preside over the household from the nearest cushion.",
    "The typical lifespan is 10-16 years. Brachycephalic anatomy means heat and breathing must be watched. Patellar luxation is common, and the prominent eyes are injury-prone. Dental disease is near-universal in the breed, so daily tooth care is a genuine medical priority.",
    "A full coat needs daily brushing plus monthly professional grooming. Most pet owners keep a short puppy clip and brush every 2-3 days instead. The eye area should be kept dry and clean to avoid staining and skin issues. Regular dental care, nail trims, and ear checks complete the routine.",
    "The Shih Tzu needs short daily walks and indoor play; about 30 minutes is plenty. It tolerates heat poorly, so summer walks should come early or late. Gentle games satisfy it fully; it was never built for sport.",
    "The Shih Tzu is an ideal apartment and lap companion for adults and gentle children. It must live indoors, and it cannot manage summer heat without air conditioning. It sheds little, and its coat suits owners who enjoy grooming. It is a companion to its core, happiest at the center of family life.",
    "DNA studies place the Shih Tzu among the most ancient dog breeds. Tibetan little lion dogs were palace gifts to Chinese emperors, moving along ancient trade routes. The name Shih Tzu means lion dog in Chinese, reflecting its leonine appearance. The breed survived the fall of imperial China through the devotion of breeders in Peking and abroad.",
)

_add(
    "siberian_husky",
    "Siberian Husky",
    "Working",
    "The Siberian Husky was bred by the Chukchi people of northeastern Siberia as an endurance sled dog, pulling light loads over long distances in brutal Arctic conditions. The Chukchi valued the dogs as family members, sometimes bringing them inside to warm children, and husky teams were the economic backbone of their nomadic seal-hunting culture. Fur traders brought the breed to Alaska in the early twentieth century, where it dominated the new sport of sled racing. In 1925 Husky teams, led by dogs such as Balto and Togo, carried diphtheria antitoxin 1,085 km to Nome in the famous serum run. The AKC recognized the breed in 1930.",
    "The Siberian Husky is a medium working dog standing 51-60 cm and weighing 16-27 kg. Its thick double coat, in colors from black to pure white, often carries striking facial masks and markings. The medium almond eyes may be brown, blue, one of each, or parti-colored, and the erect triangular ears frame a keen, foxy expression. A balanced, light, effortless trot reveals the endurance athlete within.",
    "Famously friendly and free-spirited, the Husky is a terrible guard dog and an excellent comedian. It is pack-oriented and needs company; a lone Husky becomes a howling escape artist. Its independence, bred for teams that thought for themselves, makes recall famously unreliable. It is gentle and playful with children and welcomes strangers as new packmates.",
    "The typical lifespan is 12-14 years, and the breed is generally hardy. Watch for hip dysplasia, inherited eye diseases such as cataracts and progressive retinal atrophy, and zinc-responsive dermatosis. Secure fencing is a health-grade necessity, because the breed roams. Annual eye exams are advised for breeding dogs.",
    "The double coat needs weekly brushing, and during heavy seasonal coat blows 1-2 times yearly, daily brushing removes clumps of undercoat. The coat should never be shaved. The breed is clean and nearly odor-free. Nails, ears, and teeth get routine care.",
    "The Husky needs 1-2 hours of daily exercise minimum, because it was bred to run vast distances pulling sleds. Off-leash work is famously unreliable, so fenced yards and long lines are the rule. Sledding, canicross, and bikejoring are ideal outlets. An under-exercised Husky digs, chews, and howls.",
    "The Husky suits an active household with a very well fenced yard and company for most of the day. It cannot be trusted off leash in open country. It handles cold superbly and heat poorly. Its friendliness extends to everyone, so it should never be relied upon for protection.",
    "The 1925 serum run to Nome, the Balto story, was run by Husky teams, and Togo covered the longest leg at 145 km. Husky blue eyes are not linked to health problems. The Chukchi bred them to conserve warmth by sleeping with the children on Arctic nights. A statue of Balto stands in New York's Central Park honoring the breed's endurance.",
)

_add(
    "silky_terrier",
    "Silky Terrier",
    "Toy",
    "The Silky Terrier was developed in Sydney, Australia, in the late nineteenth century from crosses between Yorkshire Terriers and Australian Terriers. Breeders sought a small companion with the fine silky coat of the Yorkie and the hardiness of the local terrier. It was known by several names, including the Sydney Silky, before standardization. The AKC recognized the breed in 1959 as the Silky Terrier, while much of the world calls it the Australian Silky Terrier.",
    "The Silky Terrier is a small toy terrier weighing 4-5 kg and standing about 23-26 cm. Its single coat of fine, silky hair hangs straight and glossy, in blue and tan like its Yorkshire ancestor. A topknot of hair, small erect ears, and dark round eyes give it an alert, lively expression. The body is low-set and slightly longer than tall.",
    "Keen, confident, and active, the Silky is more terrier-like than its coat suggests. It retains genuine ratting instinct and the self-assurance of a much larger dog. It is affectionate with its family, busy and inquisitive in daily life. Most Silkys are friendly, though some are choosy about strange dogs.",
    "The typical lifespan is 12-15 years. Patellar luxation and dental disease are the main concerns, and annual exams catch minor issues early. The breed is generally healthy. Routine tooth brushing matters in the small crowded mouth.",
    "The long coat needs daily brushing if kept full, or regular trims if kept short. The fine hair tangles easily behind the ears and under the legs. Bathing brings out the silk. Nails, ears, and teeth get routine care.",
    "The Silky needs 30-45 minutes of daily exercise, split between walks and indoor play. It enjoys fetch and short training games. Its terrier brain appreciates puzzle toys.",
    "The Silky fits apartments and houses alike, given daily activity and company. It is a good choice for adults and considerate children who respect its small size. Its coat requires a genuine grooming commitment. It dislikes being left alone all day.",
    "The breed was developed in Sydney from Yorkshire Terriers and Australian Terriers. The AKC calls it the Silky Terrier, and elsewhere it is the Australian Silky Terrier. It was once called the Sydney Silky. Its coat, texture, and coloring are distinctly different from the Yorkie's despite the resemblance.",
)

_add(
    "soft_coated_wheaten",
    "Soft Coated Wheaten Terrier",
    "Terrier",
    "The Soft Coated Wheaten Terrier is the poor Irish farmer's dog, kept for centuries on tenant farms in Ireland as an all-around worker that hunted rats, herded livestock, and guarded the homestead. Its soft wheaten coat distinguished it from other Irish terriers. The breed was hidden on tenant farms for centuries, unrecorded until the twentieth century. The Irish Kennel Club recognized it in 1937, and the AKC followed in 1973.",
    "The Soft Coated Wheaten is a medium terrier weighing 14-18 kg and standing 43-48 cm. Its defining feature is the soft, silky, wheaten coat that curls gently and grows for years without shedding. The coat color matures from dark puppy wheat to the warm wheaten of adulthood. A square, sturdy body and steady dark eyes give the breed its open, friendly expression.",
    "Exuberant, cheerful, and people-focused, the Wheaten is a bounce-to-greet breed. It is friendlier than most terriers, sociable with strangers and children alike. It retains the terrier's courage and a stubborn, self-assured streak. Its joy in human company is the breed's signature.",
    "The typical lifespan is 12-14 years. The breed is prone to protein-losing conditions, protein-losing enteropathy and protein-losing nephropathy, in some lines. Responsible breeders track these conditions in their pedigrees. Routine exams and dental care complete the program.",
    "The coat needs daily brushing or regular scissoring to prevent mats. The soft hair tangles easily and collects debris. Many pet owners choose a shorter trim for ease. Ears, nails, and teeth get routine care.",
    "The Wheaten needs about an hour of daily exercise, given as walks and vigorous play. It enjoys games, and terrier sports such as earthdog work suit it. Mental exercise matters as much as mileage.",
    "The Wheaten suits an active family in town or country. Its friendliness makes it a poor guard dog but a superb companion. It is gentle with children and usually lives well with other dogs. The coat demands daily commitment, which prospective owners must weigh.",
    "The poor Irish farmer's dog, hidden in tenant farms for centuries, was an all-rounder for ratting, herding, and guarding. The breed's soft coat distinguishes it from Ireland's wiry terriers. It was first shown at Dublin's St Patrick's Day show in 1937. The breed is the foundation relative of both the Kerry Blue and the Irish Terrier in some accounts.",
)

_add(
    "staffordshire_bull_terrier",
    "Staffordshire Bull Terrier",
    "Terrier",
    "The Staffordshire Bull Terrier was developed in the English Midlands in the nineteenth century, from crosses between bulldogs and terriers, originally for the blood sports of bull baiting and dog fighting. When those sports were outlawed, the breed was refined into a courageous family companion, and its loyalty to people became its defining trait. The Staffordshire Bull Terrier Club was formed in England in 1935, and the AKC recognized the breed in 1974. It remains among the most beloved family dogs in Britain.",
    "The Staffordshire Bull Terrier is a muscular, stocky dog weighing 11-17 kg and standing 35-40 cm. Its short coat comes in many colors, and the broad skull, pronounced cheek muscles, and rose or half-prick ears give the head its distinctive power. Despite the formidable appearance, the body is agile and springy. The breed is all substance, with no exaggeration of type.",
    "Famously good-natured with people, the Staffordshire Bull Terrier carries the British nanny dog reputation and is renowned for its devotion to children. It is courageous, affectionate, and famously reliable in old British kennel-club literature. It adores its family and wants nothing more than to be with them. Its tolerance for rough play and pain makes supervision with other dogs important.",
    "The typical lifespan is 12-14 years. The breed is generally hardy, with hip dysplasia and hereditary cataracts the main screening concerns. The short coat makes skin allergies occasionally visible. Routine care and dental attention complete the program.",
    "Grooming is minimal: weekly brushing keeps the short coat gleaming. The breed sheds lightly and needs only occasional baths. Nails, ears, and teeth get routine care.",
    "The Staffie needs 60-90 minutes of daily exercise, split between walks and vigorous play. It is a powerful chewer that needs lawful outlets. Mental work such as trick training settles the busy mind.",
    "The Staffie adapts to apartments and houses, given real daily exercise and human company. It cannot live outdoors; it is a housedog to the bone. It is famously gentle with children and devoted to its family. Some retain dog-dog intolerance, so management and training matter.",
    "It is the only breed described as totally reliable in old British kennel-club literature, and it remains a beloved UK family dog. The nanny dog reputation was earned in the homes and mines of the English Midlands. Modern breeders preserve the courage without the combat. Its nickname in Britain, the Staffie, is spoken with affection nationwide.",
)

_add(
    "standard_schnauzer",
    "Standard Schnauzer",
    "Working",
    "The Standard Schnauzer is the prototype of the Schnauzer family, from which the Miniature and Giant were later developed. It worked for centuries as a German farm and ratting dog, guarding the farmyard, driving livestock, and killing vermin. The breed appears in fifteenth-century German art, and several Rembrandt-era paintings show Schnauzer-type dogs. Pinscher and Schnauzer fanciers standardized the breed in Germany in the late nineteenth century, and the AKC recognized it in 1904.",
    "The Standard Schnauzer is a mid-size working dog weighing 14-20 kg and standing 43-51 cm. The wiry coat in salt-and-pepper or solid black forms the breed's signature beard, mustache, and eyebrows. The square build is muscular and rugged rather than refined. Dark oval eyes carry a keen, intelligent expression beneath the arched brows.",
    "Smart, spirited, and reliable, the Standard Schnauzer is a versatile working dog of high intelligence. It is loyal and watchful, alert to every change on its territory. It bonds intensely to its family and can be reserved with strangers. Its intelligence demands real work, or it will find its own.",
    "The typical lifespan is 13-15 years, and the breed is generally hardy. Hip dysplasia is occasionally seen, and eye checks are advised for breeding dogs. Responsible breeders screen hips and eyes. Routine dental care completes the program.",
    "The wiry coat needs hand-stripping about twice a year to preserve texture, or clipping for pets. The beard should be rinsed after meals. Weekly brushing removes dead hair. Nails, ears, and teeth get routine care.",
    "The Standard Schnauzer needs about an hour of daily exercise plus mental work. It excels at obedience, agility, and protection sports, and it enjoys having a genuine job. Training is a pleasure with this biddable, clever breed.",
    "The Standard Schnauzer adapts to town or country, given daily exercise and inclusion in family life. Its watchfulness makes it a natural guardian. It is good with children and, when socialized, with other dogs. It dislikes being left alone for long days.",
    "The prototype Schnauzer, from which the miniature and giant varieties were bred, appears in fifteenth-century German art. The breed's name comes from the German for snout or muzzle. German artist Albrecht Dürer painted Schnauzer-type dogs in the 1490s. The breed was a ratting and guard dog on German farms for centuries before standardization.",
)

_add(
    "sussex_spaniel",
    "Sussex Spaniel",
    "Sporting",
    "The Sussex Spaniel was developed in Sussex, England, in the late eighteenth century at the estate of Mr Fuller of Rosehill as a slow, thorough flushing spaniel for dense cover. The breed was shown early in English dog shows and survived the World Wars by the narrowest of margins, with only five to ten dogs rebuilding the breed after World War II. It remains one of the rarest of British gundogs. The AKC recognized it in 1884, among the first of its registrations.",
    "The Sussex Spaniel is a low, heavy-bodied spaniel weighing 23-27 kg and standing 33-38 cm. Its distinctive golden-liver coat is abundant and flat or slightly waved, with feathering on the legs, ears, and tail. The breed is longer than tall, with a rolling, deliberate gait. Large hazel eyes beneath a solemn expression belie a friendly nature.",
    "Steady, calm, and somber-looking but friendly, the Sussex is a workmanlike flushing spaniel. It gives voice, baying steadily while working game, a trait unique among spaniels. It is devoted to its family, gentle with children, and usually friendly with other dogs. It is less frenetic than other spaniels, working slowly and thoroughly.",
    "The typical lifespan is 11-13 years. Health screening should address heart conditions, hip dysplasia, and ear infections, given the heavy hanging ears. The breed's small gene pool makes breeder care especially important. Routine dental and ear care complete the program.",
    "Weekly brushing prevents mats in the feathering, and the ears need regular cleaning and inspection. The coat benefits from trimming around the feet and ears. Nails and teeth get routine care.",
    "The Sussex needs about an hour of daily exercise, given as walks and free hunting play. It enjoys scent work, which honors its flushing heritage. Its moderate energy makes it an easy sporting dog to live with.",
    "The Sussex suits a calm household, town or country, given daily exercise. Its somber face hides a cheerful, friendly companion. It is gentle with children and adaptable indoors. Its rarity means prospective owners must seek dedicated breeders.",
    "The breed nearly went extinct after World War II; only five to ten dogs rebuilt it, and it remains one of the rarest UK gundogs. The Sussex gives voice, baying while hunting, a trait unique among spaniels. It was developed at Rosehill Park in Sussex in the 1790s. The breed's solemn expression was once described as frowning, but its nature is cheerful.",
)

_add(
    "tibetan_mastiff",
    "Tibetan Mastiff",
    "Working",
    "The Tibetan Mastiff is an ancient flock guardian of the Himalayan plateau, where nomadic herders have kept dogs of this type for millennia to protect sheep, goats, and camps from wolves, leopards, and bears. The breed type guarded nomad flocks for thousands of years, and both Marco Polo and early European travelers described the enormous Tibetan dogs. It was introduced to the West in the mid-nineteenth century, when the Prince of Wales received specimens and the breed entered early English shows. The AKC recognized the Tibetan Mastiff in 2006.",
    "The Tibetan Mastiff is a giant breed weighing 45-73 kg and standing 61-71 cm or more. Its heavy double coat, in black, black and tan, brown, or gold, forms a lion-like mane around the neck of mature dogs. The broad head, deep-set eyes, and solemn expression convey the breed's watchful gravity. It is one of the most impressive of all dogs in sheer presence.",
    "Independent, strong-willed, and watchful, the Tibetan Mastiff is a nocturnal guardian by ancient instinct, often most active and most vocal at night. It is intensely loyal to its family and aloof with strangers. It matures slowly and retains a guardian's judgment, deciding for itself what is a threat. It is emphatically not a beginner's dog.",
    "The typical lifespan is 10-12 years. Health screening should address hip dysplasia, thyroid disease, and eyelid problems such as entropion. Like other deep-chested giants, the breed is at risk of bloat. Slow growth on a large-breed diet protects the joints.",
    "The mane and double coat need weekly brushing and daily attention during seasonal blows. Males carry a heavier mane and shed dramatically once a year. The coat should never be shaved. Nails, ears, and teeth get routine care.",
    "The Tibetan Mastiff needs about an hour of daily exercise plus space to patrol. It is a guardian, not an athlete, and prefers purposeful perimeter walks to pointless laps. Mental work and consistent rules channel its independent judgment.",
    "The breed needs a rural or spacious home with very secure fencing; it patrols, digs, and can clear or defeat inadequate barriers. It barks at night by ancient instinct, so close neighbors must be considered. It is gentle with its family's children but must be supervised with visitors' children because of its guardian instincts. It prefers cold climates and struggles in heat.",
    "A Tibetan Mastiff was reportedly sold for two million dollars in China in 2014, one of the highest prices ever paid for a dog. The breed type guarded nomad flocks for millennia across the Himalayas. Marco Polo described Tibetan dogs as tall as donkeys. The breed's night watch instinct, barking through the dark hours, is unchanged from its working past.",
)

_add(
    "tibetan_terrier",
    "Tibetan Terrier",
    "Non-Sporting",
    "The Tibetan Terrier was kept for centuries in Tibetan monasteries and by village families as a companion, herder, and luck bringer, and it was known in its homeland as the Holy Dogs of Tibet. The dogs were never sold but only given as treasured gifts, an act said to bring good fortune to the giver. Dr Agnes Greig, a British surgeon working in India, received one in the 1920s and founded the Western breeding program. The AKC recognized the breed in 1973.",
    "The Tibetan Terrier is a medium breed weighing 9-12 kg and standing 35-41 cm. Its thick double coat, in any color or combination, parts along the back and hangs to the floor when kept long. The long head carries dark eyes and falling hair over the brow, with a gentle, intelligent expression. Despite its name, it is built square and balanced like a herding-companion dog, not a terrier.",
    "Gentle, sensitive, and watchful, the Tibetan Terrier is a family-oriented companion that forms close bonds. It is friendly but initially reserved with strangers, greeting newcomers with a careful sniff. It is intelligent and biddable, sensitive to tone, and quick to notice the household's moods. It can be wary in new situations, so early socialization matters.",
    "The typical lifespan is 12-15 years. Health concerns include patellar luxation, lens luxation and other eye diseases, and thyroid conditions. Responsible breeders screen eyes and knees. Dental care completes the preventive program.",
    "The thick double coat needs brushing every 2-3 days when kept long, or regular clipping for ease. The fine undercoat mats quickly if neglected, particularly behind the ears. Nails, ears, and teeth get routine care.",
    "The Tibetan Terrier needs 45-60 minutes of daily exercise, given as walks and play. It enjoys agility and scent games. Its moderate energy suits many households.",
    "The breed adapts to town or country life, given daily exercise and company. It is a housedog that wants to be with its family. It is gentle with children and usually lives well with other pets. Its coat demands a real grooming commitment.",
    "It was never actually a terrier; Western visitors named it for its size, and the name stuck. Monastery dogs were never sold, only gifted, because selling was thought to bring bad luck. Dr Agnes Greig founded the Western breed from a single gifted dog named Lily. It is one of three Tibetan breeds, with the Lhasa Apso and Tibetan Spaniel, kept as monastery dogs.",
)

_add(
    "treeing_walker",
    "Treeing Walker Coonhound",
    "Hound",
    "The Treeing Walker Coonhound descends from the Walker hounds of Virginia, which trace to a stolen foxhound known as Tennessee Lead, a founding sire from the early 1800s. The Walker family developed fast, cold-nosed foxhounds that later were selected for treeing raccoons. The breed was recognized by the United Kennel Club in 1945 and by the AKC in 2012, making it one of the newer AKC Hound Group entries. It is today the most popular coonhound in the United States.",
    "The Treeing Walker is a fast, leggy hound weighing 20-32 kg and standing 50-64 cm. Its short, glossy tri-color coat combines black, white, and tan in the classic hound pattern. Long ears, a proud neck, and a rangy, muscular build recall its foxhound ancestry. The breed is built for speed and endurance on rugged night trails.",
    "High-drive, confident, and affectionate, the Treeing Walker is the loudest bayer of the coonhound family. It is a determined trailer that can work a cold scent for miles, bawling steadily as it goes. At home it is an amiable, people-loving housedog. It does everything, sleeping and hunting, with total commitment.",
    "The typical lifespan is 12-13 years, and the breed is generally healthy. The long ears need weekly attention to prevent infections. Hunting and roaming dogs need parasite prevention and first-aid readiness. Obesity is the main risk in non-hunting pets.",
    "Grooming is minimal: weekly brushing with a soft brush or hound glove removes dead hair. The ears need weekly cleaning. Occasional baths and routine nail care complete the program.",
    "The Treeing Walker needs 90 or more minutes of daily exercise, ideally off-leash running in safe country. It was born to run trails, and a walk around the block will not do. Fenced running, hiking, and scent work satisfy the engine.",
    "The breed suits an active rural home with a tall, secure fence. Its tremendous voice must be considered near neighbors. It is affectionate with children and usually lives well with other dogs. It is not a city dog unless its exercise needs are met with serious commitment.",
    "The breed was developed from a stolen foxhound named Tennessee Lead, a founding sire from the 1800s. The Walker family of Virginia lent its name to the hounds that became the breed. It is the most popular coonhound in the United States today. In 2012 the AKC admitted it to the Hound Group.",
)

_add(
    "vizsla",
    "Vizsla",
    "Sporting",
    "The Vizsla, or Hungarian Pointer, is one of the oldest pointing breeds, depicted in old Hungarian artwork from as early as the 900s. Magyar hunting tribes carried precursors of the breed onto the plains of Hungary over a thousand years ago, and the aristocracy refined the dog into a swift pointer-retriever for the plains. The breed nearly vanished after the World Wars and was smuggled out of Communist Hungary in the 1950s by émigré fanciers. The AKC recognized the Vizsla in 1960.",
    "The Vizsla is a sleek, elegant gundog weighing 20-29 kg and standing 53-64 cm. Its short coat is a distinctive golden rust, uniform across the body. The head is lean and aristocratic, the ears long and silky, and the tail typically docked by a third where docking is practiced. The build balances pointer agility with retriever substance.",
    "Gentle, affectionate, and famously sensitive, the Vizsla is the original Velcro dog, wanting physical contact with its people at every moment. It is energetic in the field and gentle in the house, with a soft temperament that harsh handling ruins. It thrives on partnership and training that feels like teamwork. It forms deep bonds and can struggle with being alone.",
    "The typical lifespan is 12-14 years. Health screening should address hip dysplasia, eye diseases, and epilepsy seen in some lines. The short coat makes skin problems visible early. Responsible breeders screen hips and eyes before breeding.",
    "Grooming is minimal: weekly brushing with a soft glove keeps the coat gleaming. The breed sheds lightly and needs only occasional baths. Nails, ears, and teeth get routine care.",
    "The Vizsla needs 90 or more minutes of daily running. It is a high-endurance athlete that excels at field work, agility, and canicross. A tired Vizsla curls up against its person; a bored one dismantles the house.",
    "The Vizsla suits an active household that can provide serious daily exercise and constant company. It is not a kennel dog and should live indoors as part of the family. It is gentle with children and usually friendly with other dogs. Its short coat makes it a poor outdoor dog in cold winters.",
    "Old Hungarian artwork shows Vizslas from the 900s, and Magyar hunters bred them for over a thousand years. The breed survived both World Wars and the Communist era through smuggled breeding stock. The name Vizsla means alert or responsive in Hungarian. Its nickname, the Velcro dog, reflects its insistence on touching its person.",
)

_add(
    "weimaraner",
    "Weimaraner",
    "Sporting",
    "The Weimaraner was developed in the early nineteenth century at the court of Weimar in Germany, bred by nobility as an exclusive pointer-retriever for large game such as boar, bear, and deer, and later for birds. The German Weimaraner Club strictly controlled breeding and forbade the sale of dogs to outsiders well into the twentieth century, which preserved the breed's purity and its mystery. The gray ghost reached America in the late 1930s, and the AKC recognized it in 1943. The breed's striking looks and athleticism made it a modern favorite.",
    "The Weimaraner is a sleek, athletic gundog weighing 25-40 kg and standing 58-69 cm. Its short coat is the breed's signature silver-gray, from mouse gray to silver roe, giving it the Gray Ghost nickname. The head is long and aristocratic, the ears long and dropped, and the amber or blue-gray eyes striking against the gray coat. The build is that of a runner: racy, powerful, and always in motion.",
    "The Weimaraner is a clingy Velcro athlete: high-energy, extremely smart, and famously unable to be left alone. It wants to be everywhere its people are and suffers when separated. In the field it is bold and tireless. Without exercise and training, its intelligence turns to demolition.",
    "The typical lifespan is 11-14 years. The deep chest carries a significant bloat risk, and hip dysplasia and entropion are screened concerns. The breed is prone to separation anxiety, which owners should treat as a welfare issue. Blood disorders such as factor XI deficiency occur rarely.",
    "Grooming is minimal: weekly brushing with a soft glove removes dead hair. The breed sheds moderately and needs only occasional baths. Nails, ears, and teeth get routine care.",
    "The Weimaraner needs two or more hours of daily hard running. It is an elite athlete that thrives on field work, running companions, and dog sports. Exercise plus training is the daily requirement. An under-exercised Weimaraner is a destructive Weimaraner.",
    "The breed suits a very active household with a fenced yard and time to train. It must live indoors with its family; it cannot be a kennel dog. It is exuberant with children, sometimes too much so for small ones. Prospective owners should honestly assess their energy before taking on a Gray Ghost.",
    "The Gray Ghost of German nobility was guarded by a strictly controlled breeding club until the mid-twentieth century. The German Weimaraner Club forbade selling dogs to outsiders to keep the breed exclusive. Early Weimaraners hunted boar, bear, and deer before the breed turned to birds. President Eisenhower owned a Weimaraner named Heidi in the White House.",
)

_add(
    "welsh_springer",
    "Welsh Springer Spaniel",
    "Sporting",
    "The Welsh Springer Spaniel is one of the oldest of spaniel types: red-and-white hunting dogs appear in sixteenth-century Welsh tapestries and law texts, and the breed's type was known in Wales for centuries before formal standardization. It was used to spring, or flush, game for hunters in the Welsh hills. The breed declined in the nineteenth century and was revived by dedicated fanciers in the early twentieth century; the AKC recognized it in 1906.",
    "The Welsh Springer is a compact gundog weighing 16-20 kg and standing 46-48 cm. Its coat is a rich red and white, with feathering on the ears, chest, legs, and tail. The head is slightly rounded with a gentle expression, and the ears are long and pendant. It is a bit longer-legged and more reserved than its English cousin.",
    "Devoted, gentle, and slightly more reserved than the English Springer, the Welsh Springer is a loyal family dog and a willing worker. It is affectionate with its family and typically steady with children. In the field it is a tireless, methodical flusher. It is sensitive and responds best to kind, consistent training.",
    "The typical lifespan is 12-15 years. Health screening should address hip dysplasia and inherited eye diseases such as progressive retinal atrophy. The pendulous ears need regular care to prevent infection. Some lines carry epilepsy, which breeders work to avoid.",
    "The silky coat needs weekly brushing to prevent mats in the feathering. The ears require regular cleaning and inspection. Light trimming keeps the feet and ears tidy. Nails and teeth get routine care.",
    "The Welsh Springer needs 60-90 minutes of daily exercise, given as walks and free hunting play. It enjoys swimming, which honors its spaniel heritage. Scent games satisfy the working mind.",
    "The Welsh Springer suits an active family in town or country. It is gentle and devoted with children and usually lives well with other dogs. Its coat requires modest grooming. It dislikes being left alone for long days.",
    "The red-and-white dogs appear in sixteenth-century Welsh tapestries and law texts, making it one of the oldest spaniel types. The breed was revived from near obscurity in the early 1900s by dedicated Welsh fanciers. It was called the Welsh Cocker early in its history. Welsh Springers remain rarer worldwide than their English cousins.",
)

_add(
    "west_highland_white",
    "West Highland White Terrier",
    "Terrier",
    "The West Highland White Terrier was developed in the Scottish Highlands, principally at Poltalloch by Colonel Edward Malcolm, from the same root stock as the Cairn Terrier and the Scottish Terrier. The white color was deliberately fixed after Colonel Malcolm's reddish terrier was mistaken for a fox and shot, and thereafter he kept only white dogs that could be seen clearly on the hill. The breed was standardized as the West Highland White in the early twentieth century; the AKC recognized it in 1908.",
    "The Westie is a small, sturdy terrier weighing 6-8 kg and standing about 25-28 cm. Its double coat is always white, with a hard outer coat about 5 cm long over a soft undercoat. The head is domed and carried with a cocky, confident air, and dark eyes peer from beneath a fringe of white hair. The tail, carried like a carrot, is a breed hallmark.",
    "Confident, friendly, and busy, the Westie is a big personality in a small white package. It is hardier and more sociable than many terriers, typically cheerful with everyone it meets. It retains the terrier's boldness, chase instinct, and strong opinions about digging. It is alert and will announce all visitors.",
    "The typical lifespan is 13-15 years. Skin allergies and atopic dermatitis are the breed's signature health issue, along with dry eye. Owners should watch for itching and pursue early treatment. Dental care and weight management complete the program.",
    "The white coat needs clipping or hand-stripping on a regular schedule, and the white shows every stain, so wiping after meals is routine. Weekly brushing removes dead hair and dirt. Nails, ears, and teeth get routine care.",
    "The Westie needs about 45 minutes of daily exercise, split between walks and play. It enjoys digging, which should be channeled to a lawful spot. Games and short training sessions satisfy its busy mind.",
    "The Westie adapts well to apartments and houses, given daily exercise. It is friendly and sturdy with considerate children. Its chase instinct requires a leash and a fence. It sheds little and is often easier for allergy sufferers than many breeds, though no dog is hypoallergenic.",
    "Colonel Malcolm of Poltalloch kept only white dogs after a reddish one was mistaken for a fox and shot. The breed is the white cousin of the Cairn and Scottish Terriers, sharing Highland root stock. It was once called the Poltalloch Terrier after its founding estate. Its cocky carriage and carrot tail are recognized worldwide from advertising fame.",
)

_add(
    "whippet",
    "Whippet",
    "Hound",
    "The Whippet was developed in Victorian northern England, where coal miners and other workingmen bred small greyhounds for rag racing, a wager sport in which dogs chased a waved rag. The breed descends from small greyhounds crossed with terriers, giving it both speed and pluck. The Whippet was recognized by the English Kennel Club in 1891 and by the AKC in 1888. It remains one of the most popular racing and companion sighthounds.",
    "The Whippet is a medium sighthound weighing 9-19 kg and standing 44-57 cm. The elegant build features a deep chest, arched loin, and long tapering tail. Its short coat comes in virtually every color and pattern, and its skin is notably thin. Everything about the dog is aerodynamic.",
    "The Whippet is calm and gentle indoors, a genuine couch potato, and explosively fast outdoors, reaching speeds up to 55 km per hour, making it the fastest dog for its size. It is quiet, clean, and undemanding in the house. It is affectionate with its family and often shy with strangers. Two sprint sessions a day leave it content to nap for hours.",
    "The typical lifespan is 12-15 years, and the breed is generally healthy. The thin skin cuts and tears easily, and the breed feels cold acutely, needing coats in winter. Bloat risk comes with the deep chest. Cardiac exams are advised for breeding dogs.",
    "Grooming is minimal: a weekly rubdown with a soft glove or hound cloth keeps the coat gleaming. The breed sheds lightly and needs only occasional baths. Nails, ears, and teeth get routine care, and a warm coat is part of winter grooming.",
    "The Whippet needs about an hour of daily exercise, including sprint sessions in a fenced area. It is a sprinter rather than a distance runner, so short hard runs serve better than long jogs. Lure coursing and racing are the breed's sports.",
    "The Whippet is an excellent housedog and apartment dog, quiet, clean, and calm indoors. It must never be trusted off leash near traffic, because chase instinct overrides recall. It needs a warm bed and a coat in cold weather. It is gentle with children and usually lives well with other dogs.",
    "Victorian coal miners bred Whippets for rag racing, chasing a waved rag for wagers in the mining towns of northern England. It is the fastest dog for its size, reaching up to 55 km per hour. The breed earned the nickname the poor man's racehorse. English law once forbade commoners from keeping greyhounds, so the smaller Whippet filled the gap.",
)

_add(
    "wire_fox_terrier",
    "Wire Fox Terrier",
    "Terrier",
    "The Wire Fox Terrier was developed in the British Isles as a fox-bolting terrier, bred to go to ground and drive foxes from their dens during mounted hunts. Black-and-white and tan wire-haired terriers appear in nineteenth-century hunt records and early English dog shows. The breed was standardized from the same rough terrier stock as the smooth variety, with which it was long interbred. The AKC recognized the Wire Fox Terrier in 1885, and the breed dominated early shows like few others.",
    "The Wire Fox Terrier is a squarely built, wiry-coated terrier weighing 7-9 kg and standing about 37-39 cm. The dense, wiry coat is white with black, tan, or grizzle markings, providing both camouflage and weatherproofing. The long head with a barely perceptible stop and small dark eyes gives a keen, intelligent expression. The docked tail was carried gaily as a handle for pulling the dog from a dig.",
    "Energetic, playful, and famously mischievous, the Wire Fox Terrier is a big personality in a compact frame. It is bold, alert, and ready for anything, with a comedian's timing and a warrior's heart. It is devoted to its family and typically outgoing with people. Its chase instinct toward cats and small animals is absolute.",
    "The typical lifespan is 12-15 years. Health concerns include cataracts and patellar luxation, which breeders screen. Skin allergies occur in some lines. Routine dental and weight care completes the program.",
    "The wiry coat needs hand-stripping to keep the hard texture, or clipping for pets, with weekly brushing between sessions. The beard should be rinsed after meals. Nails, ears, and teeth get routine care.",
    "The Wire Fox Terrier needs about an hour of daily exercise, split between walks and vigorous play. It enjoys games, digging, and dog sports such as earthdog. Mental work is essential for this clever rascal.",
    "The breed adapts to town or country given daily exercise and a fenced yard. It is playful with children but too bouncy for toddlers. It often cannot live with cats, because chase is its nature. Its watchdog instincts and boldness make early training essential.",
    "Asta of The Thin Man films is a Wire Fox Terrier, one of the most famous dogs in movie history. The breed dominated early dog shows, winning Westminster's Best in Show more than any breed in the first half of the twentieth century. King Edward VII kept a beloved Wire Fox named Caesar, who walked behind his coffin in the 1910 funeral procession. The breed remains a favorite for those who love terrier spirit.",
)

_add(
    "xoloitzcuintli",
    "Xoloitzcuintli (Mexican Hairless)",
    "Non-Sporting",
    "The Xoloitzcuintli, the national dog of Mexico, is one of the oldest and rarest breeds in the world, with a history of over 3,000 years in the Americas. The breed is named for the Aztec god Xolotl, who was said to have created the dog from a shard of the bone of life to guide souls to the underworld. Aztec and Maya graves contain Xolos, and the dogs served as companions, guardians, healers, and food in pre-Columbian civilizations. The breed survived in remote Mexican villages and was revived in the twentieth century; the AKC recognized it in 2011.",
    "The Xoloitzcuintli comes in three sizes, toy, miniature, and standard, weighing from 4 to 20 kg or more, and in two varieties, hairless and coated. The hairless variety has smooth, tough skin that may show sparse hair on the head, tail, and feet, and comes in dark colors from black to slate to bronze. The coated variety carries a short, flat coat. The body is clean-cut and elegant, with a long neck, wedge head, and erect ears.",
    "Calm, loyal, and watchful, the Xolo is a quiet companion that needs early socialization to grow confident. It is deeply devoted to its family and naturally suspicious of strangers. It is a thoughtful, sensitive breed that responds to gentle, consistent handling. It can be wary of novelty, so broad early experiences matter.",
    "The typical lifespan is 13-15 years, and the breed is generally healthy and hardy. The hairless skin needs sunscreen and moisturizer, and the breed often has missing or crowded teeth, a harmless trait tied to the hairless gene. Coated varieties have normal dentition. Routine dental and skin care completes the program.",
    "Hairless dogs need regular skin care: baths to prevent acne, moisturizer for dryness, and sunscreen for exposure. Coated dogs need only weekly brushing. Nails, ears, and teeth get routine care.",
    "The Xolo needs 30-45 minutes of daily exercise, given as walks and play. Its moderate energy makes it an easy companion. Mental socialization continues for life.",
    "The Xolo suits apartments and houses alike, given daily exercise and company. It is a housedog that wants warmth and closeness. It is gentle with children and reserved with strangers. The hairless skin makes it a good choice for tidy homes, though it needs skin care.",
    "Over 3,000 years old, Aztec and Maya graves contain Xolos, and the breed was believed to guide souls to the underworld. It is named for the Aztec god Xolotl. Spanish explorers described hairless dogs across Mexico in the sixteenth century. AKC recognition came only in 2011, after fanciers rebuilt the breed from village stock.",
)

_add(
    "yorkshire_terrier",
    "Yorkshire Terrier",
    "Toy",
    "The Yorkshire Terrier was developed in Yorkshire, England, in the mid-nineteenth century by Scottish weavers who arrived with small terriers and crossed them, including breeds such as the Waterside Terrier, Paisley Terrier, and Skye-type dogs, to produce a tiny ratting dog for the textile mills. The breed was perfected in and around the mill towns of Yorkshire, where a famous champion named Huddersfield Ben set the type before 1870. The Yorkshire Terrier was named and recognized in England in 1886 and admitted to the AKC in 1885 as one of its early toy registrations.",
    "The Yorkshire Terrier is a tiny toy breed weighing 2-3 kg with a fine, silky, steel-blue and golden-tan coat. The long human-like hair grows continuously and, if kept in show coat, sweeps the floor. The small head is flat on top with a medium muzzle, dark sparkling eyes, and small V-shaped erect ears. The body is compact and well-proportioned, carrying itself with the confident air of a terrier.",
    "Feisty, brave, and bossy in a lap-dog body, the Yorkie carries true terrier spirit into a tiny frame. It is devoted to its person and wary of strangers and other dogs. It forgets its size entirely and will challenge anything that threatens. Its intelligence and cheek make it a delightful if opinionated companion.",
    "The typical lifespan is 13-16 years, among the longest of any breed. Health concerns include luxating patellas, collapsing trachea, which is why a harness is recommended over a collar, puppy hypoglycemia, and dental disease. The small mouth crowds the teeth, so daily dental care is a medical priority. Yearly exams catch the usual small-dog issues early.",
    "A full coat needs daily brushing to prevent tangles; most owners keep a shorter puppy cut brushed every 2-3 days. The silk coat should be handled gently to preserve texture. Regular dental care is essential. Nails, ears, and the topknot complete the routine.",
    "The Yorkie needs two short walks daily plus indoor play; about 30 minutes total is plenty. It enjoys games and short training sessions. Its energy easily outlasts its size.",
    "The Yorkie is an ideal apartment companion and travel dog, fitting into bags and laps alike. It is better suited to adults and gentle children than to rough play. It must live indoors and benefits from a warm sweater in cold weather. Small-animal supervision is required, because the terrier instinct is genuine.",
    "Smoky the Yorkshire Terrier ran telegraph wire through a drainpipe in WWII Luzon and is credited with 12 combat missions, earning 8 battle stars. The breed was perfected in Yorkshire mills to catch rats in the textile works. Huddersfield Ben, a champion of the 1860s, is considered the father of the breed. The Yorkie's coat texture, fine and silky like human hair, is unique among terriers.",
)

