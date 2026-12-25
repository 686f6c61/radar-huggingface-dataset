# vitiligo-initiative/vitiligo-relation-extractor

## Resumen

Vitiligo Relation Extractor es un modelo de extracción de relaciones biomédicas desarrollado por Vitiligo Initiative, una plataforma de investigación abierta y sin ánimo de lucro. Se construye sobre BiomedBERT (base, uncased) y clasifica la relación entre pares de entidades biomédicas —Chemical, Disease, Gene y Variant— ya anotadas en un texto, asignando una de las ocho categorías de BioRED (Association, Positive_Correlation, Negative_Correlation, Bind, Cotreatment, Comparison, Drug_Interaction, Conversion) o "none".

Su relevancia radica en que procesa textos que PubTator 3.0 no cubre: cuerpos de artículos completos y resúmenes fuera de PubMed. A diferencia de enfoques que codifican cada par de entidades por separado, este modelo codifica el pasaje una sola vez y puntúa todos los pares de entidades en esa pasada, lo que permite procesar volúmenes grandes (821.413 pares candidatos en textos completos) de forma práctica.

Con 113,6 millones de parámetros, licencia Apache-2.0 y pesos en safetensors, el modelo está pensado para construir grafos de conocimiento biomédicos donde cada relación conserva la frase de origen para su verificación. No está destinado a decisiones clínicas ni a usos en los que una relación no verificada se tome como hecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiomedBERT encoder con ATLOP localized context pooling |
| Parametros totales | 113.587.954 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un encoder BiomedBERT con ATLOP (localized context pooling mediante self-attention sobre pares), pooling entre spans por mención más cercana, embeddings de distancia entre tokens y de co-sentencia, y enmascaramiento por tipo de entidad. Un pasaje se codifica una sola vez y todos los pares de entidades se puntúan a partir de esa pasada única.

El entrenamiento se realizó en dos fases: primero con datos plateados (silver) procedentes de las relaciones de PubTator 3.0 en 11.106 resúmenes del corpus de Vitiligo Initiative, excluyendo los resúmenes de BioRED y un conjunto fijo reservado de 1 de cada 20; después con datos dorados (gold) de los 400 resúmenes de entrenamiento de BioRED, partiendo del modelo silver. La época (5 de 10) y el umbral de decisión (bias = 0,4) se seleccionaron sobre el split de desarrollo de BioRED (F1 0,603). El historial por época está en `relations.json`. Se evaluó frente a DeBERTa-v3-base, BiomedBERT sin context pooling y BiomedBERT entrenado solo con silver.

## Capacidades

- Clasificación de relaciones entre pares de entidades biomédicas en ocho tipos de BioRED más la clase "none".
- Reconocimiento de entidades de tipos Chemical, Disease, Gene y Variant (requiere que las entidades ya estén anotadas externamente, por ejemplo con PubTator 3.0).
- Procesamiento de cuerpos de artículos completos y resúmenes fuera de PubMed.
- Codificación única por pasaje con puntuación de todos los pares de entidades en una sola pasada.
- Conservación de la frase de origen de cada relación para su verificación.
- No realiza detección de entidades por sí mismo.
- No soporta tool calling, agentes ni capacidades multimodales según la información disponible.

## Casos de uso

- Construcción de grafos de conocimiento biomédicos: extraer relaciones a partir de literatura y convertirlas en aristas del grafo, asignándoles una confianza inferior a la de fuentes curadas o registros, y manteniendo la frase de origen para trazabilidad.
- Revisión sistemática de literatura científica: procesar cuerpos completos de artículos para identificar asociaciones, correlaciones positivas o negativas entre fármacos y enfermedades fuera de PubMed.
- Investigación en vitíligo: analizar el corpus específico de Vitiligo Initiative, donde el modelo se ha validado frente a PubTator 3.0 con un acuerdo de 0,748 en F1 de pares sobre 591 resúmenes retenidos.
- Enriquecimiento de bases de datos internas: clasificar pares de entidades ya anotadas en un corpus propio en las categorías de BioRED para poblar un esquema relacional.
- Detección de interacciones farmacológicas: aplicar la categoría Drug_Interaction sobre pares fármaco-fármaco anotados, restringiendo el uso a indicadores sujetos a revisión humana.
- Extracción de relaciones de conversión y comparación: identificar relaciones de tipo Conversion y Comparison en estudios comparativos entre tratamientos o entidades químicas.
- Pre-procesamiento para pipelines de minería de texto: generar candidatos de relación con probabilidad ≥ 0,8 fuera de tablas y figuras, como hace Vitiligo Initiative, y filtrar manualmente los restantes.
- Evaluación reproducible: reproducir las puntuaciones de test de BioRED mediante la herramienta de línea de comandos del proyecto con `vitiligo relations evaluate`.

## Benchmarks y rendimiento

| Benchmark | Pair F1 | Pair + type F1 |
|---|---|---|
| BioRED test (100 resúmenes, anotación experta) | 0,730 | 0,602 |
| Acuerdo con PubTator 3.0 (591 resúmenes de vitíligo retenidos) | 0,748 | 0,645 |

| Entrenamiento | Dev F1 | Test pair F1 | Test pair + type F1 |
|---|---|---|---|
| DeBERTa-v3-base en BioRED | 0,475 | 0,645 | 0,451 |
| BiomedBERT en BioRED | 0,499 | 0,642 | 0,459 |
| BiomedBERT con silver de PubTator | 0,510 | 0,635 | 0,537 |
| BiomedBERT (sin context pooling), silver y luego BioRED | 0,554 | 0,687 | 0,540 |
| BiomedBERT + ATLOP + Span, silver y luego BioRED (este modelo) | 0,603 | 0,730 | 0,602 |

Precisión de par + tipo: 0,624; recall de par + tipo: 0,580. Precisión solo de par: 0,758; recall solo de par: 0,704. Según la model card, PubMedBERT del artículo de BioRED alcanza 0,729 y 0,589 codificando cada par por separado; este modelo los supera (0,730 y 0,602) codificando cada pasaje una sola vez.

En uso sobre textos completos: de 120 relaciones leídas de cuerpos completos y verificadas manualmente contra sus frases, el 68 % fueron correctas. Bajo la regla de carga de Vitiligo Initiative (probabilidad ≥ 0,8, fuera de tablas y figuras, excluyendo coadministración, y aceptando "treats" solo cuando la enfermedad es vitíligo), 45 de 60 relaciones (75 %) fueron correctas, y 15 de 17 donde el vitíligo es una de las entidades.

## Requisitos de hardware

- Parámetros: 113,6 M. Con precisión FP32, los pesos ocupan aproximadamente 0,45 GB; en FP16/BF16, unos 0,23 GB; en el repositorio se almacenan 0,9 GB en total.
- Cabe en GPU de consumo: un modelo de este tamaño puede ejecutarse en cualquier GPU consumer con 4 GB de VRAM o más (RTX 3060, RTX 4090, etc.), aunque no se han publicado cifras oficiales de VRAM recomendada.
- GPU de centro de datos: puede ejecutarse en A100, H100 o T4 sin problema por tamaño, aunque la información disponible no especifica configuraciones validadas.
- Opciones de despliegue: el modelo se ejecuta mediante el código propio del proyecto (`vitiligo.relations.train.load`), no mediante una clase de transformers; no consta soporte oficial para vLLM, llama.cpp, Ollama ni TGI. El campo `inference` de la model card está marcado como `false`, lo que indica que el modelo no se ejecuta con el pipeline estándar de transformers.
- Instalación: `pip install "vitiligo[train] @ git+https://github.com/recepsirin/vitiligo-initiative"`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Test pair + type F1 (BioRED) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vitiligo Relation Extractor | 113,6 M | BiomedBERT + ATLOP + Span, una pasada por pasaje | 0,602 | Apache-2.0 | Hugging Face |
| PubMedBERT (BioRED paper) | 110 M aprox. | Codificación por par separada | 0,589 | no disponible | BioRED paper |
| BiomedBERT en BioRED | 110 M aprox. (base) | Finetune estándar, sin context pooling | 0,459 | no disponible | como base |
| DeBERTa-v3-base en BioRED | 184 M aprox. | Finetune estándar | 0,451 | no disponible | como base |
| BiomedBERT con silver de PubTator | 110 M aprox. (base) | Finetune solo con datos silver | 0,537 | no disponible | como base |

## Limitaciones y advertencias

- Aproximadamente una cuarta parte de las relaciones que carga en la práctica son erróneas; cada relación debe leerse junto con la frase de origen.
- Las filas de tablas, los pies de figura y las listas de fármacos son fuentes frecuentes de error.
- Los datos de entrenamiento silver provienen de la literatura de una sola enfermedad (vitíligo); la precisión en otros dominios no se ha probado más allá de BioRED.
- El modelo no detecta entidades: requiere una anotación previa, por ejemplo con PubTator 3.0.
- No debe usarse para decisiones clínicas ni en cualquier escenario donde una relación no verificada se tome como hecho.
- No soporta tool calling ni capacidades multimodales.
- Idioma limitado al inglés.
- En el repositorio se incluye el código de uso en el proyecto externo; la model card advierte de que el modelo no funciona con clases estándar de transformers.
- Licencia Apache-2.0, con atribución a BiomedBERT (© Microsoft, MIT License), BioRED (distribuido por NCBI) y PubTator 3.0 (obra del Gobierno de EE. UU.).

## Enlaces

- Hugging Face: https://huggingface.co/vitiligo-initiative/vitiligo-relation-extractor
- Repositorio de código: https://github.com/recepsirin/vitiligo-initiative
- Directorio de relaciones: https://github.com/recepsirin/vitiligo-initiative/tree/master/src/vitiligo/relations
- Modelo base BiomedBERT: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Dataset BioRED: https://huggingface.co/datasets/bigbio/biored
- Citación Zenodo: https://doi.org/10.5281/zenodo.25452855 (Concept DOI: https://doi.org/10.5281/zenodo.25288392)
