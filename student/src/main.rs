#[derive(Debug, Clone)]
struct Student {
    nom: String,
    prenom: String,
    filiere: Filiere,
}

#[derive(Debug, Clone, Copy)]
enum Filiere {
    Chimie, GEA, GMP, GTE, Info, QLIO
}

impl Filiere  {
    fn appreciation(self) -> f32 {
        match self {
            Filiere::Info => 10.0,
            _ => 7.0
        }
    }
}

fn affiche_etu(e: Student){
    println!("M ou Mme {} {}", e.prenom, e.nom);
}

impl Student{
    fn  affiche(&self){
        println!("M ou Mme {} {}", self.prenom, self.nom);
    }
}


fn main(){
    let og = Student {
        nom: String::from("Fett"),
        prenom: String::from("Boba"),
    };
    let mut clone = og.clone();
    clone.prenom = String::from("Huit");
    println!("Bonjour, "); affiche_etu(og);
    println!("Bonjour, "); affiche_etu(clone);
    let gea = Filiere::GEA;
    println!("J'aime GEA à: {}%", gea.appreciation()*10.0);
    println!("Et toi t'aime GEA à: {}%", gea.appreciation()*10.0);
}