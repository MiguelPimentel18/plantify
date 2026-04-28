import asyncio
from prisma import Prisma

PLANTS = [
    {
        "name": "Apple",
        "description": "Manzano común, cultivo frutal ampliamente distribuido.",
        "diseases": [
            {
                "classLabel": "Apple___Apple_scab",
                "name": "Apple Scab",
                "description": "Enfermedad fúngica causada por Venturia inaequalis. Produce manchas oscuras y aterciopeladas en hojas y frutos jóvenes.",
                "treatment": "Aplicar fungicidas a base de cobre o azufre en etapas tempranas. Retirar hojas caídas infectadas para reducir inóculo.",
                "severity": "MEDIUM",
                "imageUrl": "https://ik.imagekit.io/plantifyapi/diseases/apple_scab.jpg?updatedAt=1777343457074",
                "featured": True,
            },
            {
                "classLabel": "Apple___Black_rot",
                "name": "Black Rot",
                "description": "Causada por el hongo Botryosphaeria obtusa. Afecta hojas, frutos y ramas con manchas negras en expansión.",
                "treatment": "Podar ramas infectadas, aplicar fungicidas preventivos y eliminar frutos momificados del árbol.",
                "severity": "HIGH",
                "imageUrl": None,
                "featured": False,
            },
            {
                "classLabel": "Apple___Cedar_apple_rust",
                "name": "Cedar Apple Rust",
                "description": "Enfermedad causada por Gymnosporangium juniperi-virginianae. Requiere dos hospedantes: manzano y cedro.",
                "treatment": "Eliminar cedros cercanos si es posible. Aplicar fungicidas sistémicos desde brotación.",
                "severity": "MEDIUM",
                "imageUrl": None,
                "featured": False,
            },
            {
                "classLabel": "Apple___healthy",
                "name": "Saludable",
                "description": "Hoja de manzano sin signos de enfermedad.",
                "treatment": None,
                "severity": "LOW",
                "imageUrl": None,
                "featured": False,
            },
        ],
    },
    {
        "name": "Corn",
        "description": "Maíz (Zea mays), uno de los cereales más importantes del mundo.",
        "diseases": [
            {
                "classLabel": "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot",
                "name": "Gray Leaf Spot",
                "description": "Causada por Cercospora zeae-maydis. Genera lesiones rectangulares grises o cafés paralelas a las nervaduras.",
                "treatment": "Rotar cultivos, usar híbridos resistentes y aplicar fungicidas foliares en etapas V8-VT.",
                "severity": "HIGH",
                "imageUrl": "https://ik.imagekit.io/plantifyapi/diseases/gray_leaf_spot.png?updatedAt=1777343457465",
                "featured": True,
            },
            {
                "classLabel": "Corn_(maize)___Common_rust_",
                "name": "Common Rust",
                "description": "Causada por Puccinia sorghi. Produce pústulas de color marrón-rojizo en ambas caras de la hoja.",
                "treatment": "Usar variedades resistentes. Aplicar fungicidas triazoles si la infección es severa antes de floración.",
                "severity": "MEDIUM",
                "imageUrl": "https://ik.imagekit.io/plantifyapi/diseases/commont_rust.jpeg?updatedAt=1777343456693",
                "featured": True,
            },
            {
                "classLabel": "Corn_(maize)___Northern_Leaf_Blight",
                "name": "Northern Leaf Blight",
                "description": "Causada por Exserohilum turcicum. Lesiones elípticas grisáceas de hasta 15 cm que pueden necrosar toda la hoja.",
                "treatment": "Rotar cultivos, usar híbridos tolerantes y aplicar fungicidas en aparición de primeros síntomas.",
                "severity": "HIGH",
                "imageUrl": None,
                "featured": False,
            },
            {
                "classLabel": "Corn_(maize)___healthy",
                "name": "Saludable",
                "description": "Hoja de maíz sin signos de enfermedad.",
                "treatment": None,
                "severity": "LOW",
                "imageUrl": None,
                "featured": False,
            },
        ],
    },
    {
        "name": "Pepper",
        "description": "Pimiento morrón (Capsicum annuum), hortaliza de amplio consumo.",
        "diseases": [
            {
                "classLabel": "Pepper__bell___Bacterial_spot",
                "name": "Bacterial Spot",
                "description": "Causada por Xanthomonas campestris. Manchas acuosas que se tornan necróticas en hojas y frutos.",
                "treatment": "Usar semilla certificada, aplicar bactericidas a base de cobre y evitar riego por aspersión.",
                "severity": "MEDIUM",
                "imageUrl": "https://ik.imagekit.io/plantifyapi/diseases/bacteria_spot.jpg?updatedAt=1777343456893",
                "featured": True,
            },
            {
                "classLabel": "Pepper__bell___healthy",
                "name": "Saludable",
                "description": "Hoja de pimiento sin signos de enfermedad.",
                "treatment": None,
                "severity": "LOW",
                "imageUrl": None,
                "featured": False,
            },
        ],
    },
    {
        "name": "Potato",
        "description": "Papa (Solanum tuberosum), tubérculo de alta importancia alimentaria.",
        "diseases": [
            {
                "classLabel": "Potato___Early_blight",
                "name": "Early Blight",
                "description": "Causada por Alternaria solani. Manchas oscuras con anillos concéntricos en hojas inferiores.",
                "treatment": "Rotar cultivos, aplicar fungicidas preventivos (mancozeb, clorotalonil) y eliminar tejido infectado.",
                "severity": "MEDIUM",
                "imageUrl": None,
                "featured": False,
            },
            {
                "classLabel": "Potato___Late_blight",
                "name": "Late Blight",
                "description": "Causada por Phytophthora infestans. Lesiones acuosas que se expanden rápidamente pudiendo destruir el cultivo en días.",
                "treatment": "Aplicar fungicidas sistémicos (metalaxil) de forma preventiva. Eliminar plantas infectadas inmediatamente.",
                "severity": "HIGH",
                "imageUrl": None,
                "featured": False,
            },
            {
                "classLabel": "Potato___healthy",
                "name": "Saludable",
                "description": "Hoja de papa sin signos de enfermedad.",
                "treatment": None,
                "severity": "LOW",
                "imageUrl": None,
                "featured": False,
            },
        ],
    },
    {
        "name": "Tomato",
        "description": "Tomate (Solanum lycopersicum), hortaliza más cultivada a nivel mundial.",
        "diseases": [
            {
                "classLabel": "Tomato_Bacterial_spot",
                "name": "Bacterial Spot",
                "description": "Causada por Xanthomonas spp. Manchas pequeñas acuosas en hojas, tallos y frutos que se necrosan.",
                "treatment": "Usar semilla tratada, aplicar cobre y streptomicina, evitar salpicaduras de agua.",
                "severity": "MEDIUM",
                "imageUrl": None,
                "featured": False,
            },
            {
                "classLabel": "Tomato_Early_blight",
                "name": "Early Blight",
                "description": "Causada por Alternaria solani. Manchas oscuras con halo amarillo y patrón de anillos concéntricos.",
                "treatment": "Aplicar fungicidas preventivos, rotar cultivos y evitar riego nocturno.",
                "severity": "MEDIUM",
                "imageUrl": None,
                "featured": False,
            },
            {
                "classLabel": "Tomato_Late_blight",
                "name": "Late Blight",
                "description": "Causada por Phytophthora infestans. Lesiones acuosas en hojas y frutos, con micelio blanquecino en el envés.",
                "treatment": "Aplicar fungicidas sistémicos preventivamente. Eliminar y quemar material infectado.",
                "severity": "HIGH",
                "imageUrl": None,
                "featured": False,
            },
            {
                "classLabel": "Tomato_Leaf_Mold",
                "name": "Leaf Mold",
                "description": "Causada por Passalora fulva. Manchas amarillas en el haz con moho oliváceo en el envés. Común en invernaderos.",
                "treatment": "Mejorar ventilación, reducir humedad relativa y aplicar fungicidas foliares.",
                "severity": "MEDIUM",
                "imageUrl": None,
                "featured": False,
            },
            {
                "classLabel": "Tomato_Septoria_leaf_spot",
                "name": "Septoria Leaf Spot",
                "description": "Causada por Septoria lycopersici. Manchas circulares pequeñas con centro claro y halo oscuro, comenzando en hojas inferiores.",
                "treatment": "Eliminar hojas inferiores infectadas, aplicar fungicidas con clorotalonil o mancozeb.",
                "severity": "MEDIUM",
                "imageUrl": None,
                "featured": False,
            },
            {
                "classLabel": "Tomato_Spider_mites_Two_spotted_spider_mite",
                "name": "Spider Mites (Two-spotted)",
                "description": "Infestación por Tetranychus urticae. Produce punteado amarillo en hojas con telarañas finas en el envés.",
                "treatment": "Aplicar acaricidas específicos, aumentar humedad ambiental y liberar depredadores naturales.",
                "severity": "MEDIUM",
                "imageUrl": None,
                "featured": False,
            },
            {
                "classLabel": "Tomato__Target_Spot",
                "name": "Target Spot",
                "description": "Causada por Corynespora cassiicola. Manchas necróticas con anillos concéntricos similares a una diana.",
                "treatment": "Aplicar fungicidas, mejorar drenaje y evitar exceso de nitrógeno.",
                "severity": "MEDIUM",
                "imageUrl": None,
                "featured": False,
            },
            {
                "classLabel": "Tomato__Tomato_YellowLeaf__Curl_Virus",
                "name": "Yellow Leaf Curl Virus",
                "description": "Virus transmitido por mosca blanca (Bemisia tabaci). Enrollamiento y amarillamiento de hojas, retraso en el crecimiento.",
                "treatment": "Controlar mosca blanca con insecticidas y trampas amarillas. Usar variedades resistentes.",
                "severity": "HIGH",
                "imageUrl": "https://ik.imagekit.io/plantifyapi/diseases/yellow-leaf-curl-virus.jpeg?updatedAt=1777343456768",
                "featured": True,
            },
            {
                "classLabel": "Tomato__Tomato_mosaic_virus",
                "name": "Tomato Mosaic Virus",
                "description": "Virus de transmisión mecánica. Produce mosaico verde-amarillo en hojas y deformación del fruto.",
                "treatment": "No tiene cura. Eliminar plantas infectadas, desinfectar herramientas y usar semilla certificada.",
                "severity": "HIGH",
                "imageUrl": None,
                "featured": False,
            },
            {
                "classLabel": "Tomato_healthy",
                "name": "Saludable",
                "description": "Hoja de tomate sin signos de enfermedad.",
                "treatment": None,
                "severity": "LOW",
                "imageUrl": None,
                "featured": False,
            },
        ],
    },
]


async def main() -> None:
    db = Prisma()
    await db.connect()

    print("🌱 Iniciando seed...")

    plant_count = 0
    disease_count = 0

    for plant_data in PLANTS:
        diseases = plant_data.pop("diseases")

        plant = await db.plant.upsert(
            where={"name": plant_data["name"]},
            data={
                "create": plant_data,
                "update": {"description": plant_data.get("description")},
            },
        )
        plant_count += 1
        print(f"  🌿 Planta: {plant.name}")

        for disease_data in diseases:
            await db.disease.upsert(
                where={"classLabel": disease_data["classLabel"]},
                data={
                    "create": {**disease_data, "plantId": plant.id},
                    "update": {
                        "name": disease_data["name"],
                        "description": disease_data.get("description"),
                        "treatment": disease_data.get("treatment"),
                        "severity": disease_data["severity"],
                        "imageUrl": disease_data.get("imageUrl"),
                        "featured": disease_data["featured"],
                    },
                },
            )
            disease_count += 1
            print(f"    🦠 Enfermedad: {disease_data['name']}")

    await db.disconnect()
    print(f"\n✅ Seed completado: {plant_count} plantas, {disease_count} enfermedades.")


if __name__ == "__main__":
    asyncio.run(main())