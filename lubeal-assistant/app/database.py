import sqlite3
from sqlalchemy import Column, Integer, String, Float, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

# Configuración de SQLite
SQLALCHEMY_DATABASE_URL = "sqlite:///./lubeal_catalog.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Modelo de Producto
class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    slug = Column(String, unique=True, index=True)
    sku = Column(String, index=True, nullable=True)
    description = Column(Text)
    price = Column(Float)
    stock = Column(Integer)
    category = Column(String)

def init_db():
    # Forzar recreación de tablas para actualizar esquema en desarrollo
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    seed_data()

def seed_data():
    db = SessionLocal()
    # Limpiar para asegurar datos frescos en esta fase de expansión
    db.query(Product).delete()
    db.commit()

    products = [
        # Iluminación Interior - Spots y Apliques
        Product(name="Spot Candil Konus 1 Luz", slug="spot-candil-konus-1-luz", sku="SCK01", description="Spot de chapa para techo o pared, color blanco/negro. Zócalo GU10 dicroica. Diseño moderno.", price=18500.0, stock=25, category="Iluminación Interior"),
        Product(name="Spot Candil Konus 2 Luces", slug="spot-candil-konus-2-luces", sku="SCK02", description="Riel de chapa con 2 cabezales móviles. Zócalo GU10 para dicroica led. Color acero.", price=32000.0, stock=15, category="Iluminación Interior"),
        Product(name="Aplique Olivo Móvil", slug="aplique-olivo-movil", sku="AOM01", description="Aplique de pared orientable, un cabezal de chapa. Ideal para cabeceras de cama. Foco GU10.", price=15400.0, stock=30, category="Iluminación Interior"),
        Product(name="Spot Embutir Redondo LED", slug="spot-embutir-redondo-led", sku="SERL01", description="Spot de embutir en cielorraso, aluminio blanco. Incluye LED 7W luz cálida. Diámetro 9cm.", price=8900.0, stock=100, category="Iluminación Interior"),
        Product(name="Plafón LED Cuadrado 18W", slug="plafon-led-cuadrado-18w", sku="PLC18", description="Plafón de aplicar led 18W, luz fría. Superficie blanca, 22x22cm. Ahorro de energía.", price=12500.0, stock=45, category="Iluminación Interior"),
        
        # Colgantes
        Product(name="Lámpara Colgante Sheila", slug="lampara-colgante-sheila", sku="LCS01", description="Colgante de chapa tipo campana, diámetro 30cm, exterior negro interior cobre. Cable textil.", price=42000.0, stock=10, category="Lámparas Colgantes"),
        Product(name="Colgante Globo Vidrio Opal", slug="colgante-globo-vidrio-opal", sku="CGVO01", description="Lámpara colgante con esfera de vidrio blanco opal de 25cm. Base de metal cromado. E27.", price=55000.0, stock=8, category="Lámparas Colgantes"),
        Product(name="Colgante Industrial Riel 3", slug="colgante-industrial-riel-3", sku="CIR03", description="Riel colgante con 3 campanas de metal, estilo vintage/industrial. Largo 1 metro.", price=88000.0, stock=5, category="Lámparas Colgantes"),
        
        # Exterior
        Product(name="Tortuga LED Exterior", slug="tortuga-led-exterior", sku="TLE01", description="Luminaria de pared tipo tortuga, policarbonato resistente. LED 12W integrado. IP65 intemperie.", price=11200.0, stock=60, category="Iluminación Exterior"),
        Product(name="Reflector LED 50W", slug="reflector-led-50w", sku="RL50", description="Proyector led exterior alta potencia, 50W, luz fría. Carcasa de aluminio, resistente al agua.", price=28000.0, stock=20, category="Iluminación Exterior"),
        Product(name="Farola de Jardín Colonial", slug="farola-jardin-colonial", sku="FJC01", description="Farola exterior estilo antiguo, metal y vidrio. Altura 40cm. Apto para lampara led E27.", price=35000.0, stock=12, category="Iluminación Exterior"),
        
        # Material Eléctrico y Accesorios
        Product(name="Lámpara LED Dicroica GU10", slug="lampara-led-dicroica-gu10", sku="LLDG10", description="Foco led dicroico 7W, zócalo GU10. Disponible en luz cálida o fría. Marca Candil.", price=2500.0, stock=200, category="Accesorios"),
        Product(name="Lámpara LED Bulbo E27", slug="lampara-led-bulbo-e27", sku="LLBE27", description="Foco led común 9W, rosca E27. Reemplazo de lamparas incandescentes. Luz neutra.", price=1800.0, stock=150, category="Accesorios"),
        Product(name="Riel Electrificado 1 metro", slug="riel-electrificado-1-metro", sku="RE01", description="Riel de aluminio para spots, 1 metro de largo, color negro. Incluye conectores.", price=15000.0, stock=18, category="Accesorios"),
        
        # Nuevos de Lubeal
        Product(name="Aplique Bernon Moderno", slug="aplique-bernon-moderno", sku="ABM01", description="Aplique de pared bidireccional (sube y baja), chapa color negro. 2 Luces GU10.", price=19800.0, stock=22, category="Iluminación Interior"),
        Product(name="Spot Cap Vidrio", slug="spot-cap-vidrio", sku="SCV01", description="Spot para techo con tulipa de vidrio soplado, base de metal. Elegante y moderno.", price=24500.0, stock=14, category="Iluminación Interior"),
        Product(name="Plafón Ferrolux Circular", slug="plafon-ferrolux-circular", sku="PFC01", description="Plafón de techo circular de alta potencia. Diseño minimalista por Ferrolux.", price=48000.0, stock=6, category="Iluminación Interior"),
        Product(name="Aplique Faenza Exterior", slug="aplique-faenza-exterior", sku="AFE01", description="Aplique de pared para exterior, diseño cuadrado, emite luz hacia abajo. Aluminio.", price=21000.0, stock=10, category="Iluminación Exterior"),
        Product(name="Kit Spot Vulcanos x3", slug="kit-spot-vulcanos-x3", sku="KSV03", description="Combo de 3 spots Vulcanos con riel incluido. Oferta especial iluminación living.", price=95000.0, stock=4, category="Iluminación Interior"),
        Product(name="Lámpara Filamento Vintage", slug="lampara-filamento-vintage", sku="LFV01", description="Foco decorativo de filamento led G95, luz muy cálida. Ideal para colgantes.", price=6500.0, stock=40, category="Accesorios")
    ]

    db.add_all(products)
    db.commit()
    db.close()
    print("Base de datos de SQLite actualizada con catálogo real de Lubeal.")

if __name__ == "__main__":
    init_db()
