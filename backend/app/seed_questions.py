from sqlalchemy import text
from sqlalchemy.orm import Session

from . import models


def seed_world_history_questions(db: Session) -> None:
    """
    Seed the database with world history questions.
    Ensures at least 30 questions per difficulty level per category.
    """
    # Ensure the difficulty column exists on the questions table (for older DBs)
    try:
        db.execute(text("ALTER TABLE questions ADD COLUMN difficulty VARCHAR(10) NOT NULL DEFAULT 'medium'"))
    except Exception:
        # Column already exists or table not yet created; ignore
        pass

    # Check existing question counts
    existing_counts = {}
    for category in ["ancient", "medieval", "modern"]:
        for difficulty in ["easy", "medium", "hard"]:
            count = db.query(models.Question).filter(
                models.Question.category == category,
                models.Question.difficulty == difficulty
            ).count()
            existing_counts[f"{category}_{difficulty}"] = count
    
    # Check if database is empty or needs more questions
    has_questions = db.query(models.Question).first() is not None
    needs_more_questions = any(count < 30 for count in existing_counts.values())
    
    if has_questions and not needs_more_questions:
        # Already have enough questions
        return
    
    # If database has questions but needs more, we'll skip the original questions
    # and only add the additional ones to avoid duplicates
    skip_original = has_questions

    # NOTE:
    # - Categories: "ancient", "medieval", "modern"
    # - Difficulties: "easy", "medium", "hard"
    # - We aim to have a healthy mix so 10, 20, or 30-question rounds
    #   always have enough material across categories and difficulties.
    sample_questions = [
        models.Question(
            category="ancient",
            difficulty="easy",
            text="Which ancient civilization built the pyramids at Giza?",
            option_a="Romans",
            option_b="Greeks",
            option_c="Egyptians",
            option_d="Persians",
            correct_option="C",
        ),
        models.Question(
            category="medieval",
            difficulty="medium",
            text="The Black Death in the 14th century was primarily caused by which disease?",
            option_a="Smallpox",
            option_b="Bubonic plague",
            option_c="Cholera",
            option_d="Influenza",
            correct_option="B",
        ),
        models.Question(
            category="modern",
            difficulty="easy",
            text="World War I began in which year?",
            option_a="1914",
            option_b="1918",
            option_c="1939",
            option_d="1945",
            correct_option="A",
        ),
        models.Question(
            category="modern",
            difficulty="easy",
            text="Who was the first President of the United States?",
            option_a="George Washington",
            option_b="Thomas Jefferson",
            option_c="Abraham Lincoln",
            option_d="John Adams",
            correct_option="A",
        ),
        # Additional ancient questions
        models.Question(
            category="ancient",
            difficulty="easy",
            text="The ancient city of Rome was founded on which river?",
            option_a="Nile",
            option_b="Tiber",
            option_c="Danube",
            option_d="Rhine",
            correct_option="B",
        ),
        models.Question(
            category="ancient",
            difficulty="medium",
            text="Who was the Macedonian king who created one of the largest empires of the ancient world?",
            option_a="Alexander the Great",
            option_b="Julius Caesar",
            option_c="Cyrus the Great",
            option_d="Hannibal Barca",
            correct_option="A",
        ),
        models.Question(
            category="ancient",
            difficulty="hard",
            text="The Code of Hammurabi was issued by a king of which ancient civilization?",
            option_a="Babylon",
            option_b="Phoenicia",
            option_c="Sumer",
            option_d="Assyria",
            correct_option="A",
        ),
        models.Question(
            category="ancient",
            difficulty="medium",
            text="Which ancient civilization is credited with developing cuneiform writing?",
            option_a="Egyptian",
            option_b="Babylonian",
            option_c="Sumerian",
            option_d="Minoan",
            correct_option="C",
        ),
        models.Question(
            category="ancient",
            difficulty="hard",
            text="The Battle of Thermopylae took place during which larger conflict?",
            option_a="Peloponnesian War",
            option_b="Greco‑Persian Wars",
            option_c="Punic Wars",
            option_d="Macedonian Wars",
            correct_option="B",
        ),
        models.Question(
            category="ancient",
            difficulty="easy",
            text="The Hanging Gardens are traditionally associated with which ancient city?",
            option_a="Babylon",
            option_b="Athens",
            option_c="Carthage",
            option_d="Memphis",
            correct_option="A",
        ),
        models.Question(
            category="ancient",
            difficulty="medium",
            text="Which ancient Chinese philosophy emphasized harmony with the Tao?",
            option_a="Legalism",
            option_b="Confucianism",
            option_c="Daoism (Taoism)",
            option_d="Mohism",
            correct_option="C",
        ),
        models.Question(
            category="ancient",
            difficulty="hard",
            text="Which ruler completed the construction of the Great Wall's first unified sections?",
            option_a="Qin Shi Huang",
            option_b="Kublai Khan",
            option_c="Emperor Wu of Han",
            option_d="Emperor Taizong",
            correct_option="A",
        ),
        # Additional medieval questions
        models.Question(
            category="medieval",
            difficulty="easy",
            text="Joan of Arc fought in which major conflict?",
            option_a="Hundred Years' War",
            option_b="Thirty Years' War",
            option_c="Crusades",
            option_d="War of the Roses",
            correct_option="A",
        ),
        models.Question(
            category="medieval",
            difficulty="medium",
            text="Which empire used the city of Constantinople as its capital?",
            option_a="Holy Roman Empire",
            option_b="Byzantine Empire",
            option_c="Mongol Empire",
            option_d="Ottoman Empire",
            correct_option="B",
        ),
        models.Question(
            category="medieval",
            difficulty="hard",
            text="The Magna Carta was originally issued in which year?",
            option_a="1066",
            option_b="1154",
            option_c="1215",
            option_d="1314",
            correct_option="C",
        ),
        models.Question(
            category="medieval",
            difficulty="easy",
            text="Knights, lords, and vassals are most closely associated with which system?",
            option_a="Democracy",
            option_b="Feudalism",
            option_c="Mercantilism",
            option_d="Capitalism",
            correct_option="B",
        ),
        models.Question(
            category="medieval",
            difficulty="medium",
            text="Which city was the capital of the Umayyad Caliphate in Al‑Andalus?",
            option_a="Granada",
            option_b="Córdoba",
            option_c="Seville",
            option_d="Toledo",
            correct_option="B",
        ),
        models.Question(
            category="medieval",
            difficulty="hard",
            text="Which English king lost most of his French territories after the Battle of Bouvines in 1214?",
            option_a="Henry II",
            option_b="Richard I",
            option_c="John",
            option_d="Edward I",
            correct_option="C",
        ),
        models.Question(
            category="medieval",
            difficulty="medium",
            text="The Mongol Empire reached its greatest territorial extent under which ruler?",
            option_a="Genghis Khan",
            option_b="Kublai Khan",
            option_c="Ögedei Khan",
            option_d="Tamerlane",
            correct_option="B",
        ),
        models.Question(
            category="medieval",
            difficulty="hard",
            text="In 1054, the Christian Church split into Eastern Orthodox and Roman Catholic branches in an event called what?",
            option_a="Diet of Worms",
            option_b="Council of Trent",
            option_c="Great Schism",
            option_d="Investiture Controversy",
            correct_option="C",
        ),
        # Additional modern questions
        models.Question(
            category="modern",
            difficulty="medium",
            text="Which revolution began in 1789 and led to the rise of Napoleon Bonaparte?",
            option_a="American Revolution",
            option_b="French Revolution",
            option_c="Russian Revolution",
            option_d="Haitian Revolution",
            correct_option="B",
        ),
        models.Question(
            category="modern",
            difficulty="medium",
            text="The Cold War was primarily a geopolitical struggle between which two superpowers?",
            option_a="USA and China",
            option_b="USA and USSR",
            option_c="UK and Germany",
            option_d="France and USSR",
            correct_option="B",
        ),
        models.Question(
            category="modern",
            difficulty="hard",
            text="Which treaty officially ended World War I?",
            option_a="Treaty of Paris",
            option_b="Treaty of Utrecht",
            option_c="Treaty of Versailles",
            option_d="Treaty of Vienna",
            correct_option="C",
        ),
        models.Question(
            category="modern",
            difficulty="easy",
            text="The Wright brothers are famous for pioneering which technology?",
            option_a="Radio",
            option_b="Powered flight",
            option_c="Electric light",
            option_d="Steam engines",
            correct_option="B",
        ),
        models.Question(
            category="modern",
            difficulty="medium",
            text="Which event on October 29, 1929, is often seen as the start of the Great Depression?",
            option_a="Black Monday",
            option_b="Black Tuesday",
            option_c="Black Friday",
            option_d="Black Thursday",
            correct_option="B",
        ),
        models.Question(
            category="modern",
            difficulty="hard",
            text="Which agreement in 1993 created the European Union in its modern form?",
            option_a="Treaty of Rome",
            option_b="Single European Act",
            option_c="Maastricht Treaty",
            option_d="Lisbon Treaty",
            correct_option="C",
        ),
        models.Question(
            category="modern",
            difficulty="medium",
            text="Which country underwent a revolution in 1917 that led to the creation of the Soviet Union?",
            option_a="Germany",
            option_b="Russia",
            option_c="Italy",
            option_d="China",
            correct_option="B",
        ),
        models.Question(
            category="modern",
            difficulty="hard",
            text="Which conflict from 1955 to 1975 is sometimes called 'America's longest war' of the 20th century?",
            option_a="Korean War",
            option_b="Vietnam War",
            option_c="Gulf War",
            option_d="Afghan‑Soviet War",
            correct_option="B",
        ),
    ]
    
    # Add additional questions to reach 30 per difficulty per category
    additional_questions = []
    
    # Additional Ancient Easy Questions (need 27 more, currently have 3)
    additional_questions.extend([
        models.Question(category="ancient", difficulty="easy", text="The ancient Olympic Games originated in which country?", option_a="Greece", option_b="Rome", option_c="Egypt", option_d="Persia", correct_option="A"),
        models.Question(category="ancient", difficulty="easy", text="Which famous library was located in Alexandria?", option_a="Library of Pergamon", option_b="Library of Alexandria", option_c="Library of Nineveh", option_d="Library of Babylon", correct_option="B"),
        models.Question(category="ancient", difficulty="easy", text="The ancient city of Pompeii was destroyed by a volcanic eruption from which volcano?", option_a="Mount Etna", option_b="Mount Vesuvius", option_c="Mount Olympus", option_d="Mount Aetna", correct_option="B"),
        models.Question(category="ancient", difficulty="easy", text="Which ancient civilization developed the first known system of writing?", option_a="Egyptians", option_b="Sumerians", option_c="Greeks", option_d="Chinese", correct_option="B"),
        models.Question(category="ancient", difficulty="easy", text="The Parthenon is a temple dedicated to which Greek goddess?", option_a="Hera", option_b="Athena", option_c="Aphrodite", option_d="Artemis", correct_option="B"),
        models.Question(category="ancient", difficulty="easy", text="Which river was central to ancient Egyptian civilization?", option_a="Tigris", option_b="Euphrates", option_c="Nile", option_d="Indus", correct_option="C"),
        models.Question(category="ancient", difficulty="easy", text="The Colosseum is located in which ancient city?", option_a="Athens", option_b="Alexandria", option_c="Rome", option_d="Carthage", correct_option="C"),
        models.Question(category="ancient", difficulty="easy", text="Which ancient empire was ruled by Darius and Xerxes?", option_a="Roman Empire", option_b="Persian Empire", option_c="Greek Empire", option_d="Egyptian Empire", correct_option="B"),
        models.Question(category="ancient", difficulty="easy", text="Sparta was a city-state in which ancient civilization?", option_a="Roman", option_b="Egyptian", option_c="Greek", option_d="Persian", correct_option="C"),
        models.Question(category="ancient", difficulty="easy", text="Which ancient Chinese dynasty is known for constructing the earliest parts of the Great Wall?", option_a="Han", option_b="Tang", option_c="Qin", option_d="Ming", correct_option="C"),
        models.Question(category="ancient", difficulty="easy", text="The Trojan War is described in which epic poem?", option_a="The Aeneid", option_b="The Odyssey", option_c="The Iliad", option_d="The Argonautica", correct_option="C"),
        models.Question(category="ancient", difficulty="easy", text="Cleopatra was the last pharaoh of which ancient kingdom?", option_a="Egypt", option_b="Greece", option_c="Rome", option_d="Persia", correct_option="A"),
        models.Question(category="ancient", difficulty="easy", text="Which ancient civilization built Machu Picchu?", option_a="Aztecs", option_b="Mayans", option_c="Incas", option_d="Olmecs", correct_option="C"),
        models.Question(category="ancient", difficulty="easy", text="The ancient city of Troy was located in which modern country?", option_a="Greece", option_b="Turkey", option_c="Italy", option_d="Bulgaria", correct_option="B"),
        models.Question(category="ancient", difficulty="easy", text="Which ancient Greek philosopher was sentenced to death by drinking hemlock?", option_a="Plato", option_b="Aristotle", option_c="Socrates", option_d="Pythagoras", correct_option="C"),
        models.Question(category="ancient", difficulty="easy", text="The Rosetta Stone helped decipher which ancient language?", option_a="Greek", option_b="Latin", option_c="Hieroglyphics", option_d="Cuneiform", correct_option="C"),
        models.Question(category="ancient", difficulty="easy", text="Which ancient civilization invented the wheel?", option_a="Egyptians", option_b="Sumerians", option_c="Greeks", option_d="Romans", correct_option="B"),
        models.Question(category="ancient", difficulty="easy", text="The ancient city of Carthage was located in which region?", option_a="Spain", option_b="Italy", option_c="North Africa", option_d="Greece", correct_option="C"),
        models.Question(category="ancient", difficulty="easy", text="Which ancient wonder was a massive statue in Rhodes?", option_a="Colossus of Rhodes", option_b="Statue of Zeus", option_c="Great Sphinx", option_d="Colossus of Nero", correct_option="A"),
        models.Question(category="ancient", difficulty="easy", text="The ancient Olympic Games were held in honor of which god?", option_a="Apollo", option_b="Zeus", option_c="Poseidon", option_d="Ares", correct_option="B"),
        models.Question(category="ancient", difficulty="easy", text="Which ancient Roman leader was assassinated on the Ides of March?", option_a="Augustus", option_b="Julius Caesar", option_c="Mark Antony", option_d="Nero", correct_option="B"),
        models.Question(category="ancient", difficulty="easy", text="The ancient city of Thebes was located in which country?", option_a="Greece", option_b="Egypt", option_c="Turkey", option_d="Italy", correct_option="B"),
        models.Question(category="ancient", difficulty="easy", text="Which ancient civilization used papyrus for writing?", option_a="Greeks", option_b="Romans", option_c="Egyptians", option_d="Sumerians", correct_option="C"),
        models.Question(category="ancient", difficulty="easy", text="The ancient Persian Empire was founded by which ruler?", option_a="Darius", option_b="Xerxes", option_c="Cyrus the Great", option_d="Artaxerxes", correct_option="C"),
        models.Question(category="ancient", difficulty="easy", text="Which ancient Greek city-state was known for its democracy?", option_a="Sparta", option_b="Athens", option_c="Thebes", option_d="Corinth", correct_option="B"),
        models.Question(category="ancient", difficulty="easy", text="The ancient Etruscans lived in which region before the rise of Rome?", option_a="Greece", option_b="Italy", option_c="Spain", option_d="France", correct_option="B"),
        models.Question(category="ancient", difficulty="easy", text="Which ancient civilization developed the concept of zero in mathematics?", option_a="Greeks", option_b="Romans", option_c="Indians", option_d="Egyptians", correct_option="C"),
    ])
    
    # Additional Ancient Medium Questions (need 27 more, currently have 3)
    additional_questions.extend([
        models.Question(category="ancient", difficulty="medium", text="The Peloponnesian War was fought between which two Greek powers?", option_a="Athens and Sparta", option_b="Athens and Thebes", option_c="Sparta and Corinth", option_d="Athens and Corinth", correct_option="A"),
        models.Question(category="ancient", difficulty="medium", text="Which Roman general defeated Hannibal at the Battle of Zama?", option_a="Scipio Africanus", option_b="Julius Caesar", option_c="Pompey", option_d="Marcellus", correct_option="A"),
        models.Question(category="ancient", difficulty="medium", text="The Battle of Marathon took place during which war?", option_a="Peloponnesian War", option_b="Greco-Persian Wars", option_c="Punic Wars", option_d="Trojan War", correct_option="B"),
        models.Question(category="ancient", difficulty="medium", text="Which ancient Greek historian wrote 'The Histories'?", option_a="Thucydides", option_b="Herodotus", option_c="Xenophon", option_d="Plutarch", correct_option="B"),
        models.Question(category="ancient", difficulty="medium", text="The ancient city of Persepolis was the ceremonial capital of which empire?", option_a="Roman", option_b="Persian", option_c="Greek", option_d="Egyptian", correct_option="B"),
        models.Question(category="ancient", difficulty="medium", text="Which Roman emperor built a wall across northern Britain?", option_a="Hadrian", option_b="Trajan", option_c="Augustus", option_d="Nero", correct_option="A"),
        models.Question(category="ancient", difficulty="medium", text="The ancient kingdom of Kush was located south of which civilization?", option_a="Greece", option_b="Egypt", option_c="Rome", option_d="Persia", correct_option="B"),
        models.Question(category="ancient", difficulty="medium", text="Which ancient Chinese philosophy was founded by Confucius?", option_a="Daoism", option_b="Legalism", option_c="Confucianism", option_d="Buddhism", correct_option="C"),
        models.Question(category="ancient", difficulty="medium", text="The ancient city of Palmyra was located in which region?", option_a="Greece", option_b="Syria", option_c="Egypt", option_d="Turkey", correct_option="B"),
        models.Question(category="ancient", difficulty="medium", text="Which Punic War resulted in the destruction of Carthage?", option_a="First Punic War", option_b="Second Punic War", option_c="Third Punic War", option_d="Fourth Punic War", correct_option="C"),
        models.Question(category="ancient", difficulty="medium", text="The ancient Minoan civilization was centered on which island?", option_a="Cyprus", option_b="Sicily", option_c="Crete", option_d="Rhodes", correct_option="C"),
        models.Question(category="ancient", difficulty="medium", text="Which ancient Roman structure was used for chariot racing?", option_a="Colosseum", option_b="Circus Maximus", option_c="Forum", option_d="Pantheon", correct_option="B"),
        models.Question(category="ancient", difficulty="medium", text="The ancient kingdom of Axum was located in which modern country?", option_a="Egypt", option_b="Ethiopia", option_c="Sudan", option_d="Kenya", correct_option="B"),
        models.Question(category="ancient", difficulty="medium", text="Which ancient Greek playwright wrote 'Oedipus Rex'?", option_a="Aristophanes", option_b="Euripides", option_c="Sophocles", option_d="Aeschylus", correct_option="C"),
        models.Question(category="ancient", difficulty="medium", text="The ancient Mauryan Empire was located in which region?", option_a="China", option_b="India", option_c="Persia", option_d="Greece", correct_option="B"),
        models.Question(category="ancient", difficulty="medium", text="Which Roman emperor divided the empire into eastern and western halves?", option_a="Diocletian", option_b="Constantine", option_c="Theodosius", option_d="Augustus", correct_option="A"),
        models.Question(category="ancient", difficulty="medium", text="The ancient city of Tikal was a major center of which civilization?", option_a="Aztec", option_b="Inca", option_c="Maya", option_d="Olmec", correct_option="C"),
        models.Question(category="ancient", difficulty="medium", text="Which ancient Chinese dynasty is known for the Terracotta Army?", option_a="Han", option_b="Qin", option_c="Tang", option_d="Song", correct_option="B"),
        models.Question(category="ancient", difficulty="medium", text="The ancient Hittite Empire was located in which region?", option_a="Greece", option_b="Anatolia", option_c="Mesopotamia", option_d="Egypt", correct_option="B"),
        models.Question(category="ancient", difficulty="medium", text="Which ancient Greek mathematician is known for his theorem about right triangles?", option_a="Archimedes", option_b="Euclid", option_c="Pythagoras", option_d="Aristotle", correct_option="C"),
        models.Question(category="ancient", difficulty="medium", text="The ancient Nabataean civilization built which famous city carved into rock?", option_a="Petra", option_b="Palmyra", option_c="Baalbek", option_d="Jerash", correct_option="A"),
        models.Question(category="ancient", difficulty="medium", text="Which Roman general was known as 'The Shield of Rome'?", option_a="Scipio", option_b="Marcellus", option_c="Fabius Maximus", option_d="Marius", correct_option="C"),
        models.Question(category="ancient", difficulty="medium", text="The ancient kingdom of Lydia is credited with inventing what?", option_a="Writing", option_b="Coined money", option_c="Wheel", option_d="Iron", correct_option="B"),
        models.Question(category="ancient", difficulty="medium", text="Which ancient Egyptian pharaoh attempted to establish monotheism?", option_a="Ramesses II", option_b="Tutankhamun", option_c="Akhenaten", option_d="Hatshepsut", correct_option="C"),
        models.Question(category="ancient", difficulty="medium", text="The ancient city of Mohenjo-daro was part of which civilization?", option_a="Mesopotamian", option_b="Indus Valley", option_c="Egyptian", option_d="Chinese", correct_option="B"),
        models.Question(category="ancient", difficulty="medium", text="Which ancient Greek city was known for its oracle?", option_a="Athens", option_b="Delphi", option_c="Olympia", option_d="Thebes", correct_option="B"),
        models.Question(category="ancient", difficulty="medium", text="The ancient kingdom of Pontus was located on which sea?", option_a="Mediterranean", option_b="Black Sea", option_c="Aegean", option_d="Red Sea", correct_option="B"),
    ])
    
    # Additional Ancient Hard Questions (need 27 more, currently have 3)
    additional_questions.extend([
        models.Question(category="ancient", difficulty="hard", text="Which battle in 479 BCE ended the second Persian invasion of Greece?", option_a="Battle of Plataea", option_b="Battle of Marathon", option_c="Battle of Salamis", option_d="Battle of Thermopylae", correct_option="A"),
        models.Question(category="ancient", difficulty="hard", text="The ancient Greek city of Byzantium was later renamed to what?", option_a="Constantinople", option_b="Alexandria", option_c="Antioch", option_d="Nicomedia", correct_option="A"),
        models.Question(category="ancient", difficulty="hard", text="Which Seleucid king was defeated by the Romans at the Battle of Magnesia?", option_a="Antiochus III", option_b="Seleucus I", option_c="Antiochus IV", option_d="Demetrius I", correct_option="A"),
        models.Question(category="ancient", difficulty="hard", text="The ancient Assyrian capital of Nineveh was destroyed by which coalition in 612 BCE?", option_a="Persians and Medes", option_b="Babylonians and Medes", option_c="Hittites and Egyptians", option_d="Greeks and Persians", correct_option="B"),
        models.Question(category="ancient", difficulty="hard", text="Which ancient Roman law code was published in 450 BCE?", option_a="Twelve Tables", option_b="Justinian Code", option_c="Code of Theodosius", option_d="Lex Cornelia", correct_option="A"),
        models.Question(category="ancient", difficulty="hard", text="The ancient kingdom of Saba (Sheba) controlled trade in which valuable commodity?", option_a="Gold", option_b="Spices", option_c="Incense", option_d="Silk", correct_option="C"),
        models.Question(category="ancient", difficulty="hard", text="Which Carthaginian general crossed the Alps with elephants during the Second Punic War?", option_a="Hamilcar Barca", option_b="Hannibal Barca", option_c="Hasdrubal", option_d="Mago", correct_option="B"),
        models.Question(category="ancient", difficulty="hard", text="The ancient Greek colony of Massalia is now known as which French city?", option_a="Nice", option_b="Marseille", option_c="Lyon", option_d="Toulouse", correct_option="B"),
        models.Question(category="ancient", difficulty="hard", text="Which ancient Chinese philosopher is associated with the concept of 'wu wei' (non-action)?", option_a="Confucius", option_b="Mencius", option_c="Laozi", option_d="Zhuangzi", correct_option="C"),
        models.Question(category="ancient", difficulty="hard", text="The ancient city of Pergamon was known for what significant achievement?", option_a="Library", option_b="Academy", option_c="Medical school", option_d="Astronomical observatory", correct_option="A"),
        models.Question(category="ancient", difficulty="hard", text="Which ancient Egyptian dynasty is considered the last native dynasty?", option_a="Twenty-sixth", option_b="Twenty-seventh", option_c="Thirtieth", option_d="Thirty-first", correct_option="C"),
        models.Question(category="ancient", difficulty="hard", text="The ancient Bactrian Kingdom was located in which modern region?", option_a="Iran", option_b="Afghanistan", option_c="Pakistan", option_d="Central Asia", correct_option="B"),
        models.Question(category="ancient", difficulty="hard", text="Which Roman emperor issued the Edict of Milan?", option_a="Diocletian", option_b="Constantine", option_c="Theodosius", option_d="Galerius", correct_option="B"),
        models.Question(category="ancient", difficulty="hard", text="The ancient Kushan Empire was located at the crossroads of which trade routes?", option_a="Silk Road", option_b="Amber Road", option_c="Spice Route", option_d="Incense Route", correct_option="A"),
        models.Question(category="ancient", difficulty="hard", text="Which ancient Greek mathematician calculated a close approximation of pi?", option_a="Pythagoras", option_b="Euclid", option_c="Archimedes", option_d="Eratosthenes", correct_option="C"),
        models.Question(category="ancient", difficulty="hard", text="The ancient kingdom of Colchis was located in which modern country?", option_a="Turkey", option_b="Georgia", option_c="Armenia", option_d="Azerbaijan", correct_option="B"),
        models.Question(category="ancient", difficulty="hard", text="Which ancient Roman general was known as 'The Butcher of Gaul'?", option_a="Caesar", option_b="Pompey", option_c="Marius", option_d="Sulla", correct_option="A"),
        models.Question(category="ancient", difficulty="hard", text="The ancient city of Susa was an important center of which empire?", option_a="Babylonian", option_b="Persian", option_c="Assyrian", option_d="Median", correct_option="B"),
        models.Question(category="ancient", difficulty="hard", text="Which ancient Chinese text is attributed to Sun Tzu?", option_a="Tao Te Ching", option_b="The Art of War", option_c="Analects", option_d="Book of Changes", correct_option="B"),
        models.Question(category="ancient", difficulty="hard", text="The ancient kingdom of Numidia was located in which region?", option_a="Egypt", option_b="North Africa", option_c="Spain", option_d="Italy", correct_option="B"),
        models.Question(category="ancient", difficulty="hard", text="Which ancient Roman structure was built to bring water to the city?", option_a="Aqueduct", option_b="Via Appia", option_c="Forum", option_d="Basilica", correct_option="A"),
        models.Question(category="ancient", difficulty="hard", text="The ancient city of Teotihuacan reached its peak during which period?", option_a="Classic Period", option_b="Pre-Classic", option_c="Post-Classic", option_d="Formative Period", correct_option="A"),
        models.Question(category="ancient", difficulty="hard", text="Which ancient Greek historian wrote about the Peloponnesian War?", option_a="Herodotus", option_b="Thucydides", option_c="Xenophon", option_d="Polybius", correct_option="B"),
        models.Question(category="ancient", difficulty="hard", text="The ancient kingdom of Dacia was conquered by which Roman emperor?", option_a="Hadrian", option_b="Trajan", option_c="Marcus Aurelius", option_d="Septimius Severus", correct_option="B"),
        models.Question(category="ancient", difficulty="hard", text="Which ancient civilization developed the Long Count calendar?", option_a="Aztec", option_b="Maya", option_c="Inca", option_d="Olmec", correct_option="B"),
        models.Question(category="ancient", difficulty="hard", text="The ancient city of Carthage was founded by which people?", option_a="Romans", option_b="Greeks", option_c="Phoenicians", option_d="Berbers", correct_option="C"),
        models.Question(category="ancient", difficulty="hard", text="Which ancient Chinese dynasty established the civil service examination system?", option_a="Qin", option_b="Han", option_c="Tang", option_d="Song", correct_option="B"),
    ])
    
    # Additional Medieval Easy Questions (need 28 more, currently have 2)
    additional_questions.extend([
        models.Question(category="medieval", difficulty="easy", text="Which event marks the beginning of the Middle Ages?", option_a="Fall of Rome", option_b="Renaissance", option_c="Crusades", option_d="Black Death", correct_option="A"),
        models.Question(category="medieval", difficulty="easy", text="Knights belonged to which social class?", option_a="Peasants", option_b="Nobility", option_c="Merchants", option_d="Clergy", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Castles were primarily used for what purpose?", option_a="Entertainment", option_b="Defense", option_c="Farming", option_d="Trade", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="The medieval period is also known as what?", option_a="The Renaissance", option_b="The Dark Ages", option_c="The Enlightenment", option_d="The Reformation", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Which weapon was commonly used by knights?", option_a="Gun", option_b="Sword", option_c="Bow and arrow", option_d="Spear", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Monasteries were centers of what during the Middle Ages?", option_a="Trade", option_b="Learning", option_c="Warfare", option_d="Entertainment", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="The medieval church was led by whom?", option_a="King", option_b="Pope", option_c="Emperor", option_d="Bishop", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Which disease killed millions during the Middle Ages?", option_a="Smallpox", option_b="Black Death", option_c="Cholera", option_d="Influenza", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Serfs were part of which social group?", option_a="Nobility", option_b="Peasants", option_c="Clergy", option_d="Merchants", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="The medieval period roughly spans from which centuries?", option_a="5th to 15th", option_b="3rd to 10th", option_c="10th to 18th", option_d="6th to 16th", correct_option="A"),
        models.Question(category="medieval", difficulty="easy", text="Which medieval structure was used to attack castles?", option_a="Tower", option_b="Catapult", option_c="Bridge", option_d="Gate", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Chivalry was a code of conduct for whom?", option_a="Monks", option_b="Knights", option_c="Kings", option_d="Merchants", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="The medieval trade route between Europe and Asia was called what?", option_a="Silk Road", option_b="Spice Route", option_c="Amber Road", option_d="Salt Route", correct_option="A"),
        models.Question(category="medieval", difficulty="easy", text="Which medieval city was the capital of the Byzantine Empire?", option_a="Rome", option_b="Constantinople", option_c="Alexandria", option_d="Athens", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Manors were large estates owned by whom?", option_a="Merchants", option_b="Lords", option_c="Peasants", option_d="Monks", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="The medieval period ended with which event?", option_a="Crusades", option_b="Renaissance", option_c="Reformation", option_d="Enlightenment", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Which medieval institution preserved knowledge and books?", option_a="Castles", option_b="Monasteries", option_c="Towns", option_d="Markets", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="The Hundred Years' War was fought between which two countries?", option_a="France and Germany", option_b="England and France", option_c="Spain and France", option_d="Italy and France", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Vikings came from which region?", option_a="Mediterranean", option_b="Scandinavia", option_c="Eastern Europe", option_d="Asia", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Which medieval structure was the center of a manor?", option_a="Church", option_b="Castle", option_c="Market", option_d="Mill", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="The medieval period is divided into how many parts?", option_a="Two", option_b="Three", option_c="Four", option_d="Five", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Which medieval group traveled to spread Christianity?", option_a="Knights", option_b="Monks", option_c="Merchants", option_d="Peasants", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="The medieval Islamic Golden Age occurred during which centuries?", option_a="5th-8th", option_b="8th-13th", option_c="10th-15th", option_d="12th-16th", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Which medieval structure protected cities?", option_a="Walls", option_b="Towers", option_c="Bridges", option_d="Gates", correct_option="A"),
        models.Question(category="medieval", difficulty="easy", text="The medieval period saw the rise of which religion in Europe?", option_a="Islam", option_b="Christianity", option_c="Judaism", option_d="Buddhism", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Which medieval invention improved farming?", option_a="Plow", option_b="Wheel", option_c="Gunpowder", option_d="Compass", correct_option="A"),
        models.Question(category="medieval", difficulty="easy", text="The medieval period began with the fall of which empire?", option_a="Byzantine", option_b="Roman", option_c="Persian", option_d="Greek", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="Which medieval group lived in monasteries?", option_a="Knights", option_b="Monks", option_c="Merchants", option_d="Peasants", correct_option="B"),
        models.Question(category="medieval", difficulty="easy", text="The medieval period is also called what?", option_a="Classical Age", option_b="Middle Ages", option_c="Modern Age", option_d="Ancient Times", correct_option="B"),
    ])
    
    # Additional Medieval Medium Questions (need 26 more, currently have 4)
    additional_questions.extend([
        models.Question(category="medieval", difficulty="medium", text="The Battle of Hastings took place in which year?", option_a="1066", option_b="1067", option_c="1065", option_d="1068", correct_option="A"),
        models.Question(category="medieval", difficulty="medium", text="Which medieval order of knights was associated with the Holy Land?", option_a="Templars", option_b="Jesuits", option_c="Benedictines", option_d="Franciscans", correct_option="A"),
        models.Question(category="medieval", difficulty="medium", text="The medieval university of Bologna was founded in which country?", option_a="France", option_b="Italy", option_c="Spain", option_d="Germany", correct_option="B"),
        models.Question(category="medieval", difficulty="medium", text="Which medieval pope called for the First Crusade?", option_a="Pope Urban II", option_b="Pope Gregory VII", option_c="Pope Innocent III", option_d="Pope Leo IX", correct_option="A"),
        models.Question(category="medieval", difficulty="medium", text="The medieval Islamic caliphate was centered in which city?", option_a="Mecca", option_b="Medina", option_c="Baghdad", option_d="Damascus", correct_option="C"),
        models.Question(category="medieval", difficulty="medium", text="Which medieval battle marked the end of Viking raids in England?", option_a="Battle of Stamford Bridge", option_b="Battle of Hastings", option_c="Battle of Agincourt", option_d="Battle of Crecy", correct_option="A"),
        models.Question(category="medieval", difficulty="medium", text="The medieval Hanseatic League was a trading alliance in which region?", option_a="Mediterranean", option_b="Baltic", option_c="North Sea", option_d="Black Sea", correct_option="B"),
        models.Question(category="medieval", difficulty="medium", text="Which medieval king was known as 'The Lionheart'?", option_a="Henry II", option_b="Richard I", option_c="John", option_d="Edward I", correct_option="B"),
        models.Question(category="medieval", difficulty="medium", text="The medieval Song Dynasty was in which country?", option_a="Japan", option_b="Korea", option_c="China", option_d="Vietnam", correct_option="C"),
        models.Question(category="medieval", difficulty="medium", text="Which medieval document limited the power of the English king?", option_a="Domesday Book", option_b="Magna Carta", option_c="Doomsday Book", option_d="Book of Kells", correct_option="B"),
        models.Question(category="medieval", difficulty="medium", text="The medieval Almohad Caliphate was located in which region?", option_a="Middle East", option_b="North Africa", option_c="Spain", option_d="Both B and C", correct_option="D"),
        models.Question(category="medieval", difficulty="medium", text="Which medieval Italian city-state was a major trading power?", option_a="Florence", option_b="Venice", option_c="Milan", option_d="Genoa", correct_option="B"),
        models.Question(category="medieval", difficulty="medium", text="The medieval Battle of Agincourt was part of which war?", option_a="Hundred Years' War", option_b="War of the Roses", option_c="Thirty Years' War", option_d="Crusades", correct_option="A"),
        models.Question(category="medieval", difficulty="medium", text="Which medieval scholar wrote 'The Canterbury Tales'?", option_a="Geoffrey Chaucer", option_b="William Shakespeare", option_c="Dante Alighieri", option_d="Petrarch", correct_option="A"),
        models.Question(category="medieval", difficulty="medium", text="The medieval Seljuk Empire was a Turkic state in which region?", option_a="Central Asia", option_b="Anatolia", option_c="Middle East", option_d="All of the above", correct_option="D"),
        models.Question(category="medieval", difficulty="medium", text="Which medieval battle saw the defeat of the French by the English?", option_a="Battle of Crecy", option_b="Battle of Poitiers", option_c="Battle of Agincourt", option_d="All of the above", correct_option="D"),
        models.Question(category="medieval", difficulty="medium", text="The medieval Kingdom of Jerusalem was established during which event?", option_a="First Crusade", option_b="Second Crusade", option_c="Third Crusade", option_d="Fourth Crusade", correct_option="A"),
        models.Question(category="medieval", difficulty="medium", text="Which medieval empire was known as the 'Third Rome'?", option_a="Holy Roman Empire", option_b="Byzantine Empire", option_c="Russian Empire", option_d="Ottoman Empire", correct_option="C"),
        models.Question(category="medieval", difficulty="medium", text="The medieval Inquisition was established by which pope?", option_a="Pope Innocent III", option_b="Pope Gregory IX", option_c="Pope Urban II", option_d="Pope Boniface VIII", correct_option="B"),
        models.Question(category="medieval", difficulty="medium", text="Which medieval Spanish city was the capital of the Umayyad Caliphate?", option_a="Toledo", option_b="Córdoba", option_c="Seville", option_d="Granada", correct_option="B"),
        models.Question(category="medieval", difficulty="medium", text="The medieval Aztec Empire was located in which region?", option_a="South America", option_b="Central America", option_c="North America", option_d="Caribbean", correct_option="B"),
        models.Question(category="medieval", difficulty="medium", text="Which medieval English king was forced to sign the Magna Carta?", option_a="Henry II", option_b="Richard I", option_c="John", option_d="Edward I", correct_option="C"),
        models.Question(category="medieval", difficulty="medium", text="The medieval Battle of Tours stopped the advance of which force?", option_a="Vikings", option_b="Muslims", option_c="Huns", option_d="Mongols", correct_option="B"),
        models.Question(category="medieval", difficulty="medium", text="Which medieval dynasty ruled China during the 7th-10th centuries?", option_a="Song", option_b="Tang", option_c="Ming", option_d="Qing", correct_option="B"),
        models.Question(category="medieval", difficulty="medium", text="The medieval Angevin Empire was ruled by which dynasty?", option_a="Plantagenet", option_b="Capetian", option_c="Valois", option_d="Bourbon", correct_option="A"),
        models.Question(category="medieval", difficulty="medium", text="Which medieval scholar wrote 'The Divine Comedy'?", option_a="Geoffrey Chaucer", option_b="Dante Alighieri", option_c="Petrarch", option_d="Boccaccio", correct_option="B"),
    ])
    
    # Additional Medieval Hard Questions (need 27 more, currently have 3)
    additional_questions.extend([
        models.Question(category="medieval", difficulty="hard", text="The medieval Investiture Controversy was a conflict between which two powers?", option_a="Pope and Emperor", option_b="King and Nobles", option_c="Church and State", option_d="Both A and C", correct_option="D"),
        models.Question(category="medieval", difficulty="hard", text="Which medieval battle in 732 CE stopped Muslim expansion into France?", option_a="Battle of Tours", option_b="Battle of Poitiers", option_c="Battle of Toulouse", option_d="Both A and B", correct_option="D"),
        models.Question(category="medieval", difficulty="hard", text="The medieval Abbasid Caliphate moved its capital from Damascus to where?", option_a="Baghdad", option_b="Cairo", option_c="Mecca", option_d="Medina", correct_option="A"),
        models.Question(category="medieval", difficulty="hard", text="Which medieval English king was known as 'Longshanks'?", option_a="Henry III", option_b="Edward I", option_c="Edward II", option_d="Richard II", correct_option="B"),
        models.Question(category="medieval", difficulty="hard", text="The medieval Great Schism of 1378 resulted in how many popes?", option_a="Two", option_b="Three", option_c="Four", option_d="One", correct_option="A"),
        models.Question(category="medieval", difficulty="hard", text="Which medieval order was known as the 'Warrior Monks'?", option_a="Benedictines", option_b="Knights Templar", option_c="Franciscans", option_d="Dominicans", correct_option="B"),
        models.Question(category="medieval", difficulty="hard", text="The medieval Battle of Manzikert in 1071 saw the defeat of which empire?", option_a="Byzantine", option_b="Seljuk", option_c="Abbasid", option_d="Fatimid", correct_option="A"),
        models.Question(category="medieval", difficulty="hard", text="Which medieval French king was known as 'Saint Louis'?", option_a="Louis VII", option_b="Louis VIII", option_c="Louis IX", option_d="Louis X", correct_option="C"),
        models.Question(category="medieval", difficulty="hard", text="The medieval Battle of Lepanto in 1571 was fought against which empire?", option_a="Byzantine", option_b="Ottoman", option_c="Holy Roman", option_d="Spanish", correct_option="B"),
        models.Question(category="medieval", difficulty="hard", text="Which medieval scholar is known as the 'Father of Scholasticism'?", option_a="Thomas Aquinas", option_b="Anselm of Canterbury", option_c="Peter Abelard", option_d="Duns Scotus", correct_option="C"),
        models.Question(category="medieval", difficulty="hard", text="The medieval Reconquista was the Christian reconquest of which region?", option_a="Holy Land", option_b="Iberian Peninsula", option_c="Sicily", option_d="Baltic", correct_option="B"),
        models.Question(category="medieval", difficulty="hard", text="Which medieval English king was deposed in 1327?", option_a="Edward I", option_b="Edward II", option_c="Edward III", option_d="Richard II", correct_option="B"),
        models.Question(category="medieval", difficulty="hard", text="The medieval Fourth Crusade resulted in the sack of which city?", option_a="Jerusalem", option_b="Damascus", option_c="Constantinople", option_d="Alexandria", correct_option="C"),
        models.Question(category="medieval", difficulty="hard", text="Which medieval Byzantine emperor restored the empire in 1261?", option_a="Michael VIII", option_b="Andronikos II", option_c="John V", option_d="Manuel II", correct_option="A"),
        models.Question(category="medieval", difficulty="hard", text="The medieval Battle of Bosworth Field ended which war?", option_a="Hundred Years' War", option_b="War of the Roses", option_c="English Civil War", option_d="Barons' War", correct_option="B"),
        models.Question(category="medieval", difficulty="hard", text="Which medieval dynasty ruled the Holy Roman Empire for most of the Middle Ages?", option_a="Hohenstaufen", option_b="Hohenzollern", option_c="Habsburg", option_d="Ottonian", correct_option="A"),
        models.Question(category="medieval", difficulty="hard", text="The medieval Battle of Crécy demonstrated the effectiveness of which weapon?", option_a="Longbow", option_b="Crossbow", option_c="Cannon", option_d="Cavalry", correct_option="A"),
        models.Question(category="medieval", difficulty="hard", text="Which medieval pope issued the bull 'Unam Sanctam'?", option_a="Boniface VIII", option_b="Innocent III", option_c="Gregory VII", option_d="Urban II", correct_option="A"),
        models.Question(category="medieval", difficulty="hard", text="The medieval Albigensian Crusade targeted which group?", option_a="Muslims", option_b="Jews", option_c="Cathars", option_d="Waldensians", correct_option="C"),
        models.Question(category="medieval", difficulty="hard", text="Which medieval battle saw the death of King Harold II of England?", option_a="Battle of Stamford Bridge", option_b="Battle of Hastings", option_c="Battle of Fulford", option_d="Battle of York", correct_option="B"),
        models.Question(category="medieval", difficulty="hard", text="The medieval Kingdom of Aragon was located in which modern country?", option_a="France", option_b="Spain", option_c="Italy", option_d="Portugal", correct_option="B"),
        models.Question(category="medieval", difficulty="hard", text="Which medieval English king was killed at the Battle of Bosworth?", option_a="Edward IV", option_b="Richard III", option_c="Henry VI", option_d="Edward V", correct_option="B"),
        models.Question(category="medieval", difficulty="hard", text="The medieval Sicilian Vespers was a rebellion against which power?", option_a="Byzantines", option_b="Arabs", option_c="French", option_d="Spanish", correct_option="C"),
        models.Question(category="medieval", difficulty="hard", text="Which medieval French king was captured at the Battle of Poitiers?", option_a="Philip IV", option_b="John II", option_c="Charles V", option_d="Charles VI", correct_option="B"),
        models.Question(category="medieval", difficulty="hard", text="The medieval Battle of Nicopolis in 1396 was fought against which empire?", option_a="Byzantine", option_b="Ottoman", option_c="Mongol", option_d="Mamluk", correct_option="B"),
        models.Question(category="medieval", difficulty="hard", text="Which medieval English document limited royal power in 1215?", option_a="Magna Carta", option_b="Domesday Book", option_c="Doomsday Book", option_d="Charter of Liberties", correct_option="A"),
        models.Question(category="medieval", difficulty="hard", text="The medieval Battle of Ain Jalut in 1260 saw the defeat of which force?", option_a="Crusaders", option_b="Mongols", option_c="Byzantines", option_d="Seljuks", correct_option="B"),
    ])
    
    # Additional Modern Easy Questions (need 27 more, currently have 3)
    additional_questions.extend([
        models.Question(category="modern", difficulty="easy", text="World War II ended in which year?", option_a="1943", option_b="1944", option_c="1945", option_d="1946", correct_option="C"),
        models.Question(category="modern", difficulty="easy", text="The Industrial Revolution began in which country?", option_a="France", option_b="Germany", option_c="United States", option_d="United Kingdom", correct_option="D"),
        models.Question(category="modern", difficulty="easy", text="Which event started World War I?", option_a="Invasion of Poland", option_b="Assassination of Archduke Franz Ferdinand", option_c="Bombing of Pearl Harbor", option_d="Russian Revolution", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="The Berlin Wall fell in which year?", option_a="1987", option_b="1988", option_c="1989", option_d="1990", correct_option="C"),
        models.Question(category="modern", difficulty="easy", text="Which country dropped atomic bombs on Japan in 1945?", option_a="Soviet Union", option_b="United States", option_c="United Kingdom", option_d="China", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="The Russian Revolution occurred in which year?", option_a="1915", option_b="1916", option_c="1917", option_d="1918", correct_option="C"),
        models.Question(category="modern", difficulty="easy", text="Which war was fought between the North and South in the United States?", option_a="Revolutionary War", option_b="Civil War", option_c="World War I", option_d="World War II", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="The fall of the Soviet Union occurred in which year?", option_a="1989", option_b="1990", option_c="1991", option_d="1992", correct_option="C"),
        models.Question(category="modern", difficulty="easy", text="Which man walked on the moon first?", option_a="Buzz Aldrin", option_b="Neil Armstrong", option_c="Michael Collins", option_d="John Glenn", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="The American Civil War was fought in which century?", option_a="17th", option_b="18th", option_c="19th", option_d="20th", correct_option="C"),
        models.Question(category="modern", difficulty="easy", text="Which country was divided into East and West after World War II?", option_a="France", option_b="Germany", option_c="Italy", option_d="Poland", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="The Space Race was primarily between which two countries?", option_a="USA and UK", option_b="USA and USSR", option_c="UK and USSR", option_d="France and USA", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="Which war was fought in Korea in the 1950s?", option_a="Korean War", option_b="Vietnam War", option_c="World War II", option_d="Cold War", correct_option="A"),
        models.Question(category="modern", difficulty="easy", text="The Great Depression started in which decade?", option_a="1910s", option_b="1920s", option_c="1930s", option_d="1940s", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="Which country was known as the USSR?", option_a="Russia", option_b="Soviet Union", option_c="China", option_d="Germany", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="The French Revolution began in which year?", option_a="1787", option_b="1788", option_c="1789", option_d="1790", correct_option="C"),
        models.Question(category="modern", difficulty="easy", text="Which event is known as D-Day?", option_a="End of World War I", option_b="Allied invasion of Normandy", option_c="Pearl Harbor attack", option_d="Fall of Berlin", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="The Cold War lasted approximately how long?", option_a="20 years", option_b="30 years", option_c="40 years", option_d="50 years", correct_option="C"),
        models.Question(category="modern", difficulty="easy", text="Which country was NOT part of the Allied Powers in WWII?", option_a="USA", option_b="UK", option_c="USSR", option_d="Japan", correct_option="D"),
        models.Question(category="modern", difficulty="easy", text="The American Declaration of Independence was signed in which year?", option_a="1775", option_b="1776", option_c="1777", option_d="1778", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="Which leader was known as 'The Iron Lady'?", option_a="Indira Gandhi", option_b="Margaret Thatcher", option_c="Golda Meir", option_d="Angela Merkel", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="The Berlin Wall was built in which year?", option_a="1959", option_b="1960", option_c="1961", option_d="1962", correct_option="C"),
        models.Question(category="modern", difficulty="easy", text="Which war was known as 'The Great War'?", option_a="World War I", option_b="World War II", option_c="Napoleonic Wars", option_d="Civil War", correct_option="A"),
        models.Question(category="modern", difficulty="easy", text="The fall of the Berlin Wall symbolized the end of what?", option_a="World War II", option_b="Cold War", option_c="Vietnam War", option_d="Korean War", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="Which country was the first to put a man in space?", option_a="United States", option_b="Soviet Union", option_c="China", option_d="United Kingdom", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="The Vietnam War ended in which decade?", option_a="1960s", option_b="1970s", option_c="1980s", option_d="1990s", correct_option="B"),
        models.Question(category="modern", difficulty="easy", text="Which event marked the beginning of World War II in Europe?", option_a="Invasion of Poland", option_b="Invasion of France", option_c="Battle of Britain", option_d="Operation Barbarossa", correct_option="A"),
    ])
    
    # Additional Modern Medium Questions (need 26 more, currently have 4)
    additional_questions.extend([
        models.Question(category="modern", difficulty="medium", text="The Scramble for Africa occurred during which period?", option_a="1800-1850", option_b="1850-1900", option_c="1880-1914", option_d="1900-1950", correct_option="C"),
        models.Question(category="modern", difficulty="medium", text="Which conference divided Africa among European powers?", option_a="Versailles", option_b="Berlin Conference", option_c="Yalta", option_d="Potsdam", correct_option="B"),
        models.Question(category="modern", difficulty="medium", text="The Meiji Restoration modernized which country?", option_a="China", option_b="Japan", option_c="Korea", option_d="Thailand", correct_option="B"),
        models.Question(category="modern", difficulty="medium", text="Which war resulted in the unification of Germany?", option_a="Franco-Prussian War", option_b="World War I", option_c="Seven Years' War", option_d="Napoleonic Wars", correct_option="A"),
        models.Question(category="modern", difficulty="medium", text="The Boxer Rebellion occurred in which country?", option_a="Japan", option_b="China", option_c="Korea", option_d="Vietnam", correct_option="B"),
        models.Question(category="modern", difficulty="medium", text="Which battle was the turning point of World War II in the Pacific?", option_a="Pearl Harbor", option_b="Midway", option_c="Guadalcanal", option_d="Iwo Jima", correct_option="B"),
        models.Question(category="modern", difficulty="medium", text="The Opium Wars were fought between China and which country?", option_a="France", option_b="United States", option_c="United Kingdom", option_d="Russia", correct_option="C"),
        models.Question(category="modern", difficulty="medium", text="Which event marked the end of apartheid in South Africa?", option_a="Release of Nelson Mandela", option_b="Election of 1994", option_c="Sharpeville Massacre", option_d="Both A and B", correct_option="D"),
        models.Question(category="modern", difficulty="medium", text="The Spanish-American War was fought in which year?", option_a="1896", option_b="1897", option_c="1898", option_d="1899", correct_option="C"),
        models.Question(category="modern", difficulty="medium", text="Which revolution led to the establishment of the People's Republic of China?", option_a="Xinhai Revolution", option_b="Chinese Civil War", option_c="Cultural Revolution", option_d="Both A and B", correct_option="B"),
        models.Question(category="modern", difficulty="medium", text="The Suez Crisis occurred in which decade?", option_a="1940s", option_b="1950s", option_c="1960s", option_d="1970s", correct_option="B"),
        models.Question(category="modern", difficulty="medium", text="Which war was fought between India and Pakistan in 1971?", option_a="First Kashmir War", option_b="Second Kashmir War", option_c="Bangladesh Liberation War", option_d="Kargil War", correct_option="C"),
        models.Question(category="modern", difficulty="medium", text="The Cuban Missile Crisis occurred in which year?", option_a="1960", option_b="1961", option_c="1962", option_d="1963", correct_option="C"),
        models.Question(category="modern", difficulty="medium", text="Which treaty ended World War I?", option_a="Treaty of Paris", option_b="Treaty of Versailles", option_c="Treaty of Brest-Litovsk", option_d="Treaty of Trianon", correct_option="B"),
        models.Question(category="modern", difficulty="medium", text="The Iran-Iraq War lasted how many years?", option_a="6", option_b="7", option_c="8", option_d="9", correct_option="C"),
        models.Question(category="modern", difficulty="medium", text="Which event is known as 'The Long March'?", option_a="Chinese Communist retreat", option_b="British evacuation at Dunkirk", option_c="Napoleon's retreat from Russia", option_d="German advance into Russia", correct_option="A"),
        models.Question(category="modern", difficulty="medium", text="The Partition of India occurred in which year?", option_a="1945", option_b="1946", option_c="1947", option_d="1948", correct_option="C"),
        models.Question(category="modern", difficulty="medium", text="Which conference decided the post-WWII division of Europe?", option_a="Tehran", option_b="Yalta", option_c="Potsdam", option_d="Both B and C", correct_option="D"),
        models.Question(category="modern", difficulty="medium", text="The Six-Day War was fought in which region?", option_a="Persian Gulf", option_b="Middle East", option_c="Balkans", option_d="Central Asia", correct_option="B"),
        models.Question(category="modern", difficulty="medium", text="Which revolution overthrew the Russian Tsar in 1917?", option_a="February Revolution", option_b="October Revolution", option_c="Both A and B", option_d="November Revolution", correct_option="C"),
        models.Question(category="modern", difficulty="medium", text="The Berlin Airlift occurred during which crisis?", option_a="Berlin Blockade", option_b="Cuban Missile Crisis", option_c="Korean War", option_d="Suez Crisis", correct_option="A"),
        models.Question(category="modern", difficulty="medium", text="Which war is also known as 'The Forgotten War'?", option_a="Vietnam War", option_b="Korean War", option_c="Falklands War", option_d="Gulf War", correct_option="B"),
        models.Question(category="modern", difficulty="medium", text="The Balfour Declaration supported the establishment of what?", option_a="Jewish state in Palestine", option_b="Arab state in Palestine", option_c="United Arab Republic", option_d="State of Israel", correct_option="A"),
        models.Question(category="modern", difficulty="medium", text="Which conflict was known as 'The Great War for Empire'?", option_a="Seven Years' War", option_b="Thirty Years' War", option_c="Hundred Years' War", option_d="Napoleonic Wars", correct_option="A"),
        models.Question(category="modern", difficulty="medium", text="The Fall of Saigon marked the end of which war?", option_a="Korean War", option_b="Vietnam War", option_c="Cold War", option_d="World War II", correct_option="B"),
        models.Question(category="modern", difficulty="medium", text="Which event is known as 'Bloody Sunday' in Russian history?", option_a="1905 massacre", option_b="1917 revolution", option_c="1991 coup", option_d="2004 Beslan", correct_option="A"),
    ])
    
    # Additional Modern Hard Questions (need 27 more, currently have 3)
    additional_questions.extend([
        models.Question(category="modern", difficulty="hard", text="The Treaty of Tordesillas in 1494 divided the New World between which two countries?", option_a="Spain and Portugal", option_b="Spain and France", option_c="Portugal and England", option_d="France and England", correct_option="A"),
        models.Question(category="modern", difficulty="hard", text="Which battle was Napoleon's final defeat?", option_a="Battle of Leipzig", option_b="Battle of Waterloo", option_c="Battle of Borodino", option_d="Battle of Austerlitz", correct_option="B"),
        models.Question(category="modern", difficulty="hard", text="The Congress of Vienna redrew the map of Europe after which conflict?", option_a="Seven Years' War", option_b="Napoleonic Wars", option_c="Thirty Years' War", option_d="French Revolution", correct_option="B"),
        models.Question(category="modern", difficulty="hard", text="Which event is known as 'The Night of Long Knives'?", option_a="Kristallnacht", option_b="Nazi purge of 1934", option_c="Reichstag fire", option_d="Munich Putsch", correct_option="B"),
        models.Question(category="modern", difficulty="hard", text="The Balfour Declaration was issued in which year?", option_a="1915", option_b="1916", option_c="1917", option_d="1918", correct_option="C"),
        models.Question(category="modern", difficulty="hard", text="Which conference established the United Nations?", option_a="Yalta", option_b="Potsdam", option_c="San Francisco", option_d="Tehran", correct_option="C"),
        models.Question(category="modern", difficulty="hard", text="The Schlieffen Plan was Germany's strategy for which war?", option_a="Franco-Prussian War", option_b="World War I", option_c="World War II", option_d="Cold War", correct_option="B"),
        models.Question(category="modern", difficulty="hard", text="Which operation was the code name for D-Day?", option_a="Operation Overlord", option_b="Operation Barbarossa", option_c="Operation Torch", option_d="Operation Market Garden", correct_option="A"),
        models.Question(category="modern", difficulty="hard", text="The Battle of Stalingrad was a turning point in which war?", option_a="World War I", option_b="World War II", option_c="Cold War", option_d="Russo-Japanese War", correct_option="B"),
        models.Question(category="modern", difficulty="hard", text="Which agreement ended the Suez Crisis?", option_a="Camp David Accords", option_b="Paris Peace Accords", option_c="Geneva Accords", option_d="London Agreement", correct_option="D"),
        models.Question(category="modern", difficulty="hard", text="The Marshall Plan was designed to rebuild which region after WWII?", option_a="Asia", option_b="Europe", option_c="Middle East", option_d="Africa", correct_option="B"),
        models.Question(category="modern", difficulty="hard", text="Which event is known as 'The Prague Spring'?", option_a="1968 reform movement", option_b="Velvet Revolution", option_c="Warsaw Pact invasion", option_d="Both A and C", correct_option="D"),
        models.Question(category="modern", difficulty="hard", text="The Bay of Pigs invasion targeted which country?", option_a="Cuba", option_b="Nicaragua", option_c="Dominican Republic", option_d="Haiti", correct_option="A"),
        models.Question(category="modern", difficulty="hard", text="Which war is also known as 'The War to End All Wars'?", option_a="World War I", option_b="World War II", option_c="Napoleonic Wars", option_d="Hundred Years' War", correct_option="A"),
        models.Question(category="modern", difficulty="hard", text="The Katyn Massacre was committed by which country?", option_a="Germany", option_b="Soviet Union", option_c="Poland", option_d="Both A and B", correct_option="B"),
        models.Question(category="modern", difficulty="hard", text="Which treaty established the European Economic Community?", option_a="Treaty of Paris 1951", option_b="Treaty of Rome 1957", option_c="Maastricht Treaty", option_d="Lisbon Treaty", correct_option="B"),
        models.Question(category="modern", difficulty="hard", text="The Cultural Revolution in China was launched by which leader?", option_a="Mao Zedong", option_b="Deng Xiaoping", option_c="Zhou Enlai", option_d="Liu Shaoqi", correct_option="A"),
        models.Question(category="modern", difficulty="hard", text="Which event is known as 'The Night of Broken Glass'?", option_a="Kristallnacht", option_b="Reichstag fire", option_c="Nazi purge", option_d="Munich Putsch", correct_option="A"),
        models.Question(category="modern", difficulty="hard", text="The Potsdam Conference occurred in which year?", option_a="1944", option_b="1945", option_c="1946", option_d="1947", correct_option="B"),
        models.Question(category="modern", difficulty="hard", text="Which operation was the code name for the German invasion of the Soviet Union?", option_a="Operation Barbarossa", option_b="Operation Sea Lion", option_c="Operation Overlord", option_d="Operation Market Garden", correct_option="A"),
        models.Question(category="modern", difficulty="hard", text="The Sykes-Picot Agreement divided which region?", option_a="Africa", option_b="Middle East", option_c="Asia", option_d="Balkans", correct_option="B"),
        models.Question(category="modern", difficulty="hard", text="Which war is also known as 'The First Indochina War'?", option_a="Korean War", option_b="Vietnam War", option_c="Franco-Vietnamese War", option_d="Sino-Vietnamese War", correct_option="C"),
        models.Question(category="modern", difficulty="hard", text="The Helsinki Accords were signed in which year?", option_a="1973", option_b="1974", option_c="1975", option_d="1976", correct_option="C"),
        models.Question(category="modern", difficulty="hard", text="Which event is known as 'The Iron Curtain Speech'?", option_a="Churchill's 1946 speech", option_b="Truman Doctrine", option_c="Marshall Plan announcement", option_d="Berlin Blockade", correct_option="A"),
        models.Question(category="modern", difficulty="hard", text="The Warsaw Pact was established in response to which alliance?", option_a="NATO", option_b="European Union", option_c="United Nations", option_d="League of Nations", correct_option="A"),
        models.Question(category="modern", difficulty="hard", text="Which conference decided the post-WWII occupation zones of Germany?", option_a="Tehran", option_b="Yalta", option_c="Potsdam", option_d="Both B and C", correct_option="D"),
        models.Question(category="modern", difficulty="hard", text="The Tiananmen Square protests occurred in which year?", option_a="1987", option_b="1988", option_c="1989", option_d="1990", correct_option="C"),
    ])
    
    # Only add questions that don't already exist
    # If database is empty, add all questions; otherwise only add additional ones
    questions_to_add = additional_questions if skip_original else (sample_questions + additional_questions)
    
    # Check for existing questions by text to avoid duplicates
    existing_questions = db.query(models.Question).all()
    existing_texts = {q.text for q in existing_questions}
    new_questions = [q for q in questions_to_add if q.text not in existing_texts]
    
    if new_questions:
        db.add_all(new_questions)
        db.commit()


