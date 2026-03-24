from sqlalchemy.orm import Session
from . import models


def seed_philippines_questions(db: Session) -> None:
    """
    Seed the database with Philippines quiz questions.
    Categories: geography, history, culture
    Difficulties: easy, medium, hard
    """
    # Delete all existing questions first
    db.query(models.Question).delete()
    db.commit()

    questions = [
        # ===== GEOGRAPHY - EASY =====
        models.Question(category="geography", difficulty="easy", text="What is the capital city of the Philippines?", option_a="Cebu", option_b="Davao", option_c="Manila", option_d="Quezon City", correct_option="C"),
        models.Question(category="geography", difficulty="easy", text="How many major islands make up the Philippines?", option_a="3", option_b="7", option_c="10", option_d="15", correct_option="A"),
        models.Question(category="geography", difficulty="easy", text="Which is the largest island in the Philippines?", option_a="Mindanao", option_b="Luzon", option_c="Visayas", option_d="Palawan", correct_option="B"),
        models.Question(category="geography", difficulty="easy", text="What body of water lies to the west of the Philippines?", option_a="Pacific Ocean", option_b="South China Sea", option_c="Indian Ocean", option_d="Celebes Sea", correct_option="B"),
        models.Question(category="geography", difficulty="easy", text="Which volcano is known as the 'Perfect Cone'?", option_a="Mount Pinatubo", option_b="Taal Volcano", option_c="Mount Mayon", option_d="Mount Apo", correct_option="C"),
        models.Question(category="geography", difficulty="easy", text="What is the highest mountain in the Philippines?", option_a="Mount Mayon", option_b="Mount Pulag", option_c="Mount Apo", option_d="Mount Halcon", correct_option="C"),
        models.Question(category="geography", difficulty="easy", text="Which Philippine region is known as the 'Rice Granary of the Philippines'?", option_a="Ilocos", option_b="Central Luzon", option_c="Bicol", option_d="Visayas", correct_option="B"),
        models.Question(category="geography", difficulty="easy", text="What is the longest river in the Philippines?", option_a="Pasig River", option_b="Cagayan River", option_c="Agusan River", option_d="Pampanga River", correct_option="B"),
        models.Question(category="geography", difficulty="easy", text="Which island group is located in the central part of the Philippines?", option_a="Luzon", option_b="Mindanao", option_c="Visayas", option_d="Palawan", correct_option="C"),
        models.Question(category="geography", difficulty="easy", text="Boracay Island is famous for its what?", option_a="Volcanoes", option_b="White sand beaches", option_c="Waterfalls", option_d="Rice terraces", correct_option="B"),
        
        # ===== GEOGRAPHY - MEDIUM =====
        models.Question(category="geography", difficulty="medium", text="Which province is home to the Banaue Rice Terraces?", option_a="Benguet", option_b="Ifugao", option_c="Mountain Province", option_d="Kalinga", correct_option="B"),
        models.Question(category="geography", difficulty="medium", text="What is the smallest province in the Philippines by land area?", option_a="Batanes", option_b="Siquijor", option_c="Camiguin", option_d="Marinduque", correct_option="A"),
        models.Question(category="geography", difficulty="medium", text="Which strait separates Luzon from the Visayas?", option_a="Surigao Strait", option_b="San Bernardino Strait", option_c="Balabac Strait", option_d="Basilan Strait", correct_option="B"),
        models.Question(category="geography", difficulty="medium", text="The Chocolate Hills are located in which province?", option_a="Cebu", option_b="Bohol", option_c="Leyte", option_d="Samar", correct_option="B"),
        models.Question(category="geography", difficulty="medium", text="Which lake is the largest in the Philippines?", option_a="Taal Lake", option_b="Lake Lanao", option_c="Laguna de Bay", option_d="Lake Sebu", correct_option="C"),
        models.Question(category="geography", difficulty="medium", text="The Puerto Princesa Underground River is located in which island?", option_a="Cebu", option_b="Mindoro", option_c="Palawan", option_d="Bohol", correct_option="C"),
        models.Question(category="geography", difficulty="medium", text="Which city is known as the 'Summer Capital of the Philippines'?", option_a="Tagaytay", option_b="Baguio", option_c="Sagada", option_d="Davao", correct_option="B"),
        models.Question(category="geography", difficulty="medium", text="How many regions does the Philippines have?", option_a="15", option_b="16", option_c="17", option_d="18", correct_option="C"),
        models.Question(category="geography", difficulty="medium", text="Which Philippine province has the most islands?", option_a="Palawan", option_b="Sulu", option_c="Tawi-Tawi", option_d="Romblon", correct_option="B"),
        models.Question(category="geography", difficulty="medium", text="Mayon Volcano is located in which province?", option_a="Sorsogon", option_b="Albay", option_c="Camarines Sur", option_d="Catanduanes", correct_option="B"),
        
        # ===== GEOGRAPHY - HARD =====
        models.Question(category="geography", difficulty="hard", text="What is the deepest point in the Philippine Trench called?", option_a="Galathea Depth", option_b="Emden Deep", option_c="Philippine Deep", option_d="Mindanao Trench", correct_option="B"),
        models.Question(category="geography", difficulty="hard", text="Which fault line runs through Metro Manila?", option_a="West Valley Fault", option_b="East Valley Fault", option_c="Marikina Fault", option_d="Both A and C", correct_option="D"),
        models.Question(category="geography", difficulty="hard", text="The Tubbataha Reefs Natural Park is located in which sea?", option_a="Philippine Sea", option_b="Celebes Sea", option_c="Sulu Sea", option_d="South China Sea", correct_option="C"),
        models.Question(category="geography", difficulty="hard", text="Which mountain range divides eastern and western Luzon?", option_a="Zambales Mountains", option_b="Sierra Madre", option_c="Cordillera Central", option_d="Caraballo Mountains", correct_option="B"),
        models.Question(category="geography", difficulty="hard", text="The Philippine archipelago consists of approximately how many islands?", option_a="5,000", option_b="7,641", option_c="8,500", option_d="10,000", correct_option="B"),
        models.Question(category="geography", difficulty="hard", text="Which province is the northernmost in the Philippines?", option_a="Cagayan", option_b="Ilocos Norte", option_c="Batanes", option_d="Isabela", correct_option="C"),
        models.Question(category="geography", difficulty="hard", text="Lake Lanao is sacred to which ethnic group?", option_a="T'boli", option_b="Maranao", option_c="Tausug", option_d="Badjao", correct_option="B"),
        models.Question(category="geography", difficulty="hard", text="What type of volcano is Taal considered?", option_a="Shield volcano", option_b="Stratovolcano", option_c="Caldera", option_d="Complex volcano", correct_option="D"),
        models.Question(category="geography", difficulty="hard", text="Which river system is the largest in Mindanao?", option_a="Cagayan de Oro River", option_b="Agusan River", option_c="Mindanao River", option_d="Davao River", correct_option="C"),
        models.Question(category="geography", difficulty="hard", text="The Kabayan Mummies are found in which province?", option_a="Ifugao", option_b="Benguet", option_c="Kalinga", option_d="Mountain Province", correct_option="B"),

        # ===== HISTORY - EASY =====
        models.Question(category="history", difficulty="easy", text="Who is considered the national hero of the Philippines?", option_a="Andres Bonifacio", option_b="Jose Rizal", option_c="Emilio Aguinaldo", option_d="Apolinario Mabini", correct_option="B"),
        models.Question(category="history", difficulty="easy", text="When did the Philippines gain independence from Spain?", option_a="June 12, 1898", option_b="July 4, 1946", option_c="February 4, 1899", option_d="August 23, 1896", correct_option="A"),
        models.Question(category="history", difficulty="easy", text="Who was the first President of the Philippines?", option_a="Manuel Quezon", option_b="Jose Rizal", option_c="Emilio Aguinaldo", option_d="Sergio Osmeña", correct_option="C"),
        models.Question(category="history", difficulty="easy", text="Which explorer 'discovered' the Philippines for Spain in 1521?", option_a="Christopher Columbus", option_b="Ferdinand Magellan", option_c="Vasco da Gama", option_d="Miguel López de Legazpi", correct_option="B"),
        models.Question(category="history", difficulty="easy", text="What was the Philippines named after?", option_a="King Philip I", option_b="King Philip II", option_c="King Ferdinand", option_d="Queen Isabella", correct_option="B"),
        models.Question(category="history", difficulty="easy", text="Who founded the Katipunan?", option_a="Jose Rizal", option_b="Emilio Aguinaldo", option_c="Andres Bonifacio", option_d="Apolinario Mabini", correct_option="C"),
        models.Question(category="history", difficulty="easy", text="What famous novels did Jose Rizal write?", option_a="Florante at Laura", option_b="Noli Me Tangere and El Filibusterismo", option_c="Ibong Adarna", option_d="Biag ni Lam-ang", correct_option="B"),
        models.Question(category="history", difficulty="easy", text="Where was the Philippine Declaration of Independence proclaimed?", option_a="Manila", option_b="Malolos", option_c="Kawit, Cavite", option_d="Biak-na-Bato", correct_option="C"),
        models.Question(category="history", difficulty="easy", text="Which war did the Bataan Death March occur during?", option_a="Spanish-American War", option_b="Philippine Revolution", option_c="World War I", option_d="World War II", correct_option="D"),
        models.Question(category="history", difficulty="easy", text="Who was the dictator ousted during the 1986 People Power Revolution?", option_a="Manuel Roxas", option_b="Ferdinand Marcos", option_c="Carlos Garcia", option_d="Diosdado Macapagal", correct_option="B"),

        # ===== HISTORY - MEDIUM =====
        models.Question(category="history", difficulty="medium", text="What was the secret revolutionary society founded in 1892?", option_a="La Liga Filipina", option_b="Katipunan", option_c="Propaganda Movement", option_d="Ilustrado", correct_option="B"),
        models.Question(category="history", difficulty="medium", text="Which battle ended Spanish colonial rule and began American occupation?", option_a="Battle of Manila Bay", option_b="Battle of Tirad Pass", option_c="Battle of Mactan", option_d="Battle of Caloocan", correct_option="A"),
        models.Question(category="history", difficulty="medium", text="In what year did the Philippine-American War begin?", option_a="1896", option_b="1898", option_c="1899", option_d="1901", correct_option="C"),
        models.Question(category="history", difficulty="medium", text="Who was known as the 'Brains of the Revolution'?", option_a="Andres Bonifacio", option_b="Emilio Aguinaldo", option_c="Apolinario Mabini", option_d="Antonio Luna", correct_option="C"),
        models.Question(category="history", difficulty="medium", text="What was the first capital of the Philippine Republic?", option_a="Manila", option_b="Malolos", option_c="Kawit", option_d="Baguio", correct_option="B"),
        models.Question(category="history", difficulty="medium", text="Which chieftain killed Ferdinand Magellan?", option_a="Rajah Humabon", option_b="Lapu-Lapu", option_c="Rajah Soliman", option_d="Datu Puti", correct_option="B"),
        models.Question(category="history", difficulty="medium", text="The Cry of Pugad Lawin marked the start of which event?", option_a="Philippine-American War", option_b="EDSA Revolution", option_c="Philippine Revolution", option_d="World War II resistance", correct_option="C"),
        models.Question(category="history", difficulty="medium", text="Who was the American general who said 'I shall return'?", option_a="Arthur MacArthur", option_b="Douglas MacArthur", option_c="Dwight Eisenhower", option_d="George Patton", correct_option="B"),
        models.Question(category="history", difficulty="medium", text="What year was Martial Law declared by Ferdinand Marcos?", option_a="1970", option_b="1971", option_c="1972", option_d="1973", correct_option="C"),
        models.Question(category="history", difficulty="medium", text="Which treaty ended the Spanish-American War and ceded the Philippines to the US?", option_a="Treaty of Manila", option_b="Treaty of Paris", option_c="Treaty of Biak-na-Bato", option_d="Treaty of Versailles", correct_option="B"),

        # ===== HISTORY - HARD =====
        models.Question(category="history", difficulty="hard", text="What was the pre-colonial writing system used in the Philippines?", option_a="Sanskrit", option_b="Baybayin", option_c="Arabic", option_d="Chinese characters", correct_option="B"),
        models.Question(category="history", difficulty="hard", text="Who was the American Governor-General who established public education?", option_a="William Howard Taft", option_b="Arthur MacArthur", option_c="Leonard Wood", option_d="Frank Murphy", correct_option="A"),
        models.Question(category="history", difficulty="hard", text="The Laguna Copperplate Inscription dates back to what year?", option_a="800 AD", option_b="900 AD", option_c="1000 AD", option_d="1100 AD", correct_option="B"),
        models.Question(category="history", difficulty="hard", text="Who was the youngest Filipino general who died at the Battle of Tirad Pass?", option_a="Antonio Luna", option_b="Gregorio del Pilar", option_c="Miguel Malvar", option_d="Macario Sakay", correct_option="B"),
        models.Question(category="history", difficulty="hard", text="What was the Hukbalahap primarily fighting against during WWII?", option_a="American forces", option_b="Spanish colonizers", option_c="Japanese occupation", option_d="Philippine government", correct_option="C"),
        models.Question(category="history", difficulty="hard", text="Which act established the Philippine Commonwealth?", option_a="Jones Act", option_b="Tydings-McDuffie Act", option_c="Philippine Autonomy Act", option_d="Philippine Bill of 1902", correct_option="B"),
        models.Question(category="history", difficulty="hard", text="What was the name of the first Filipino saint?", option_a="San Pedro Calungsod", option_b="San Lorenzo Ruiz", option_c="San Roque", option_d="San Isidro", correct_option="B"),
        models.Question(category="history", difficulty="hard", text="The Moro Rebellion lasted until approximately what year?", option_a="1910", option_b="1913", option_c="1920", option_d="1926", correct_option="B"),
        models.Question(category="history", difficulty="hard", text="Who assassinated Andres Bonifacio?", option_a="Emilio Aguinaldo directly", option_b="Spanish soldiers", option_c="Mariano Noriel and Lazaro Makapagal", option_d="American soldiers", correct_option="C"),
        models.Question(category="history", difficulty="hard", text="What was the Sakdalista movement of the 1930s primarily advocating?", option_a="Spanish return", option_b="Immediate independence", option_c="American statehood", option_d="Communist revolution", correct_option="B"),

        # ===== CULTURE - EASY =====
        models.Question(category="culture", difficulty="easy", text="What is the national flower of the Philippines?", option_a="Rose", option_b="Sampaguita", option_c="Orchid", option_d="Sunflower", correct_option="B"),
        models.Question(category="culture", difficulty="easy", text="What is the national bird of the Philippines?", option_a="Eagle", option_b="Maya", option_c="Philippine Eagle", option_d="Hornbill", correct_option="C"),
        models.Question(category="culture", difficulty="easy", text="What is the traditional Filipino hand gesture of respect to elders called?", option_a="Mano po", option_b="Beso", option_c="Bowing", option_d="Handshake", correct_option="A"),
        models.Question(category="culture", difficulty="easy", text="What is adobo?", option_a="A dance", option_b="A popular Filipino dish", option_c="A musical instrument", option_d="A festival", correct_option="B"),
        models.Question(category="culture", difficulty="easy", text="What is the term for the Filipino community spirit of helping one another?", option_a="Fiesta", option_b="Bayanihan", option_c="Pakikisama", option_d="Kundiman", correct_option="B"),
        models.Question(category="culture", difficulty="easy", text="What is the national dance of the Philippines?", option_a="Singkil", option_b="Tinikling", option_c="Pandanggo", option_d="Itik-Itik", correct_option="B"),
        models.Question(category="culture", difficulty="easy", text="What is the major religion in the Philippines?", option_a="Islam", option_b="Buddhism", option_c="Roman Catholicism", option_d="Protestantism", correct_option="C"),
        models.Question(category="culture", difficulty="easy", text="What is the Filipino word for 'thank you'?", option_a="Salamat", option_b="Paalam", option_c="Kamusta", option_d="Mabuhay", correct_option="A"),
        models.Question(category="culture", difficulty="easy", text="Which festival is celebrated in Cebu every January?", option_a="Pahiyas", option_b="Sinulog", option_c="Ati-Atihan", option_d="Panagbenga", correct_option="B"),
        models.Question(category="culture", difficulty="easy", text="What is lechon?", option_a="A fruit", option_b="A dance", option_c="Roasted pig", option_d="A musical instrument", correct_option="C"),

        # ===== CULTURE - MEDIUM =====
        models.Question(category="culture", difficulty="medium", text="What is the traditional Filipino bamboo musical instrument?", option_a="Kulintang", option_b="Kudyapi", option_c="Tongali", option_d="All of the above", correct_option="D"),
        models.Question(category="culture", difficulty="medium", text="The Ati-Atihan Festival is celebrated in which province?", option_a="Cebu", option_b="Aklan", option_c="Iloilo", option_d="Davao", correct_option="B"),
        models.Question(category="culture", difficulty="medium", text="What is the Filipino term for godparent in baptism?", option_a="Kumare/Kumpare", option_b="Ninang/Ninong", option_c="Tita/Tito", option_d="Lola/Lolo", correct_option="B"),
        models.Question(category="culture", difficulty="medium", text="What fabric is uniquely Filipino and made from pineapple fibers?", option_a="Sinamay", option_b="Piña", option_c="Jusi", option_d="Abaca", correct_option="B"),
        models.Question(category="culture", difficulty="medium", text="What is the traditional Filipino sword?", option_a="Katana", option_b="Bolo", option_c="Kris", option_d="Both B and C", correct_option="D"),
        models.Question(category="culture", difficulty="medium", text="The Pahiyas Festival celebrates the feast of which saint?", option_a="San Pedro", option_b="San Isidro Labrador", option_c="San Lorenzo", option_d="San Roque", correct_option="B"),
        models.Question(category="culture", difficulty="medium", text="What is the Filipino martial art called?", option_a="Karate", option_b="Taekwondo", option_c="Arnis/Kali/Eskrima", option_d="Judo", correct_option="C"),
        models.Question(category="culture", difficulty="medium", text="What is halo-halo?", option_a="A soup", option_b="A shaved ice dessert", option_c="A meat dish", option_d="A rice cake", correct_option="B"),
        models.Question(category="culture", difficulty="medium", text="What is the Filipino concept of shame or social propriety?", option_a="Utang na loob", option_b="Hiya", option_c="Pakikisama", option_d="Bayanihan", correct_option="B"),
        models.Question(category="culture", difficulty="medium", text="What is the jeepney originally derived from?", option_a="Japanese trucks", option_b="US military jeeps", option_c="Spanish carriages", option_d="British buses", correct_option="B"),

        # ===== CULTURE - HARD =====
        models.Question(category="culture", difficulty="hard", text="The Kalinga tribe is famous for which traditional art?", option_a="Weaving", option_b="Tattooing (batok)", option_c="Woodcarving", option_d="Pottery", correct_option="B"),
        models.Question(category="culture", difficulty="hard", text="What is the T'boli tribe known for making?", option_a="Brass instruments", option_b="T'nalak cloth", option_c="Pottery", option_d="Jewelry", correct_option="B"),
        models.Question(category="culture", difficulty="hard", text="The epic 'Darangen' belongs to which ethnic group?", option_a="Ifugao", option_b="Maranao", option_c="T'boli", option_d="Mangyan", correct_option="B"),
        models.Question(category="culture", difficulty="hard", text="What is the Ifugao rice god called?", option_a="Kabunian", option_b="Bulul", option_c="Bathala", option_d="Diwata", correct_option="B"),
        models.Question(category="culture", difficulty="hard", text="The Hanunuo Mangyan script is called what?", option_a="Baybayin", option_b="Hanunuo", option_c="Buhid", option_d="Tagbanwa", correct_option="B"),
        models.Question(category="culture", difficulty="hard", text="What is the traditional Maranao royal residence called?", option_a="Bahay kubo", option_b="Torogan", option_c="Bahay na bato", option_d="Simbahan", correct_option="B"),
        models.Question(category="culture", difficulty="hard", text="The kulintang ensemble is most associated with which region?", option_a="Cordillera", option_b="Mindanao", option_c="Visayas", option_d="Luzon", correct_option="B"),
        models.Question(category="culture", difficulty="hard", text="What is the ancient Filipino concept of the spirit world called?", option_a="Anito", option_b="Aswang", option_c="Diwata", option_d="Kapre", correct_option="A"),
        models.Question(category="culture", difficulty="hard", text="The Hudhud chants are associated with which indigenous group?", option_a="Ibaloi", option_b="Ifugao", option_c="Kalinga", option_d="Bontoc", correct_option="B"),
        models.Question(category="culture", difficulty="hard", text="What is the Yakan tribe famous for crafting?", option_a="Brass gongs", option_b="Woven textiles", option_c="Woodcarvings", option_d="Silver jewelry", correct_option="B"),
    ]

    db.add_all(questions)
    db.commit()
