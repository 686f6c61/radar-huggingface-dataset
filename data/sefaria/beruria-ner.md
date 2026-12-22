# Sefaria/BERURIA-NER

## Resumen

BERURIA-NER es un modelo de reconocimiento de entidades nombradas (NER) especializado en textos judíos en inglés, desarrollado por Sefaria. Se trata de un fine-tuning de Sefaria/BERURIA, un ModernBERT-base cuyo preentrenamiento se continuó sobre el corpus en inglés de Sefaria, y que aquí se ajusta para etiquetar cuatro tipos de entidades: personas, lugares, términos judíos o hebreo-arameos y citas bibliográficas.

El modelo resuelve un problema concreto de la biblioteca digital de Sefaria: la identificación automática de referencias y entidades en traducciones al inglés, comentarios y hojas de fuentes (source sheets), tarea en la que el reconocedor previo de Sefaria obtenía puntuaciones notablemente inferiores. Con 154.219.785 parámetros y una arquitectura ModernBERT, el modelo está orientado a la clasificación de tokens y se distribuye en formato safetensors para su uso con la librería transformers.

Su relevancia radica en que combina un dominio muy específico (texto judío en inglés) con un etiquetado BIO de nueve clases y una metodología de entrenamiento que incluye etiquetado por LLM, un conjunto gold auditado y aprendizaje activo, lo que permite enlazar entidades y citas dentro del corpus de Sefaria a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 154.219.785 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification (NER) |
| Modelo base | Sefaria/BERURIA |
| Tamano del repositorio | 0,6 GB |
| Etiquetas BIO | O, B-Person, I-Person, B-Place, I-Place, B-Term, I-Term, B-Citation, I-Citation |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer de la familia BERT con mejoras de eficiencia, sobre el que Sefaria continuó el preentrenamiento con su corpus en inglés (Sefaria/BERURIA). El ajuste posterior es de clasificación de tokens con esquema BIO para cuatro categorías de entidad: Person, Place, Term y Citation.

El entrenamiento utilizó 5.065 pasajes en inglés procedentes de Sefaria: aproximadamente el 80 % son pasajes de la biblioteca muestreados entre libros y el 20 % son texto propio de los autores en source sheets públicos. Cada pasaje fue etiquetado de forma independiente por dos LLM (Gemini 3.8 Flash y Claude Sonnet 5.5), y Claude Opus 5.5 resolvió los desacuerdos. El conjunto gold incluye 712 pasajes del linker gold set de Sefaria en inglés, con etiquetas humanas de Person y Citation auditadas por Opus. Además, se aplicó aprendizaje activo en dos rondas con unos 2.000 pasajes seleccionados por incertidumbre del modelo y por desacuerdo con el reconocedor actual de Sefaria, mezclando pasajes aleatorios y sin entidades.

Las convenciones de anotación son explícitas: un localizador por span (por ejemplo, *Deut. 23:16, 17* son dos spans), *X son of Y* como un único span de Person, los epítetos no se etiquetan solos salvo en frases fijas como *Moshe Rabbenu*, y *Torah* solo se marca como Citation cuando designa la obra y no el estudio de la Torá.

## Capacidades

- Reconocimiento de entidades nombradas en inglés con cuatro tipos: Person, Place, Term y Citation.
- Etiquetado BIO con nueve clases, apto para extracción de spans con límites exactos.
- Detección de personas nombradas, incluidos nombres y epítetos de Dios usados como nombres.
- Detección de lugares nombrados y términos judíos o hebreo-arameos que requieren glosa.
- Detección de citas a obras y localizaciones dentro de ellas (por ejemplo, *Mishnah Arakhin 3:4*, *Rif Bava Metzia 12a*).
- Integración directa con el pipeline `token-classification` de transformers mediante `aggregation_strategy="simple"`.
- Capacidad de procesar pasajes de la biblioteca de Sefaria, comentarios y source sheets.
- No dispone de tool calling, modo de razonamiento, visión ni audio: es un modelo exclusivamente de clasificación de tokens.

## Casos de uso

- Enlazado de citas en la biblioteca de Sefaria: el modelo extrae referencias como *Mishnah Berakhot 1:1* o *Rif Bava Metzia 12a* para convertirlas en enlaces navegables dentro del corpus, tarea en la que supera al reconocedor previo de Sefaria (90 frente a 69 en Person y Citation sobre pasajes aleatorios).
- Indexación de entidades para búsqueda: al etiquetar personas, lugares y términos en traducciones y comentarios, permite construir índices y filtros de búsqueda sobre el catálogo en inglés.
- Glosado automático de términos: la etiqueta Term identifica vocabulario judío o hebreo-arameo (*etrog*, *nazirite vow*, *Gehinom*, *terumah*) que un lector puede necesitar aclarado, lo que facilita generar notas o definiciones emergentes.
- Anotación asistida de source sheets: los autores que crean hojas de fuentes en Sefaria pueden obtener sugerencias de entidades y citas sobre su propio texto en inglés.
- Construcción de grafos de conocimiento: la extracción de Person y Place con límites exactos permite poblar un grafo de relaciones entre rabinos, lugares y obras citadas.
- Normalización de referencias bibliográficas: las convenciones de un localizador por span y el tratamiento de rangos permiten convertir citas en estructuras canónicas para enlazado y validación.
- Evaluación y control de calidad de anotaciones: el modelo puede usarse como preanotador en flujos de revisión humana, dado que su entrenamiento incluyó aprendizaje activo y etiquetado por LLM.

## Benchmarks y rendimiento

Los resultados publicados son span F1 con límites y etiquetas exactos, sobre conjuntos de test excluidos del entrenamiento.

| Conjunto de test | Person | Place | Term | Citation | All |
|---|---|---|---|---|---|
| 300 pasajes aleatorios de biblioteca y sheets (etiquetas LLM) | 92 | 88 | 80 | 85 | 87 |
| 171 pasajes del linker gold set, Person y Citation (etiquetas humanas auditadas) | 87 | no disponible | no disponible | 84 | 86 |
| 171 pasajes del linker gold set, etiquetas originales sin auditar | 84 | no disponible | no disponible | 82 | 83 |

En los mismos pasajes aleatorios, el reconocedor actual del linker de Sefaria obtiene 69 en Person y Citation, frente a 90 de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 154,2 millones de parámetros, en precisión completa (fp32) los pesos ocupan aproximadamente 0,6 GB, y en fp16/bf16 alrededor de 0,3 GB, a lo que hay que sumar el overhead de activaciones y del pipeline.
- GPU recomendadas: no hay recomendaciones publicadas por el autor; por tamaño, el modelo es apto para GPU de consumo.
- Cabe en GPU de consumo: sí, por su tamaño (ModernBERT-base), aunque el autor no publica requisitos concretos.
- Opciones de despliegue: transformers mediante `pipeline("token-classification")`; el autor no documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sefaria/BERURIA-NER | 154.219.785 | no disponible | NER en inglés para textos judíos (Person, Place, Term, Citation) | no disponible | Hugging Face (Sefaria/BERURIA-NER) |
| Reconocedor del linker de Sefaria (referencia interna) | no disponible | no disponible | Person y Citation en textos de Sefaria | no disponible | Integrado en Sefaria |
| Modelos BEREL para hebreo (mencionados por el autor) | no disponible | no disponible | NER en hebreo | no disponible | no disponible |

El autor indica que para hebreo deben usarse los modelos basados en BEREL, pero no se proporcionan datos comparativos de parámetros, contexto ni rendimiento de esos modelos en la información disponible.

## Limitaciones y advertencias

- Solo inglés: el modelo no cubre hebreo; para hebreo el autor remite a los modelos basados en BEREL.
- Etiquetas mayoritariamente generadas por LLM: la mayor parte de las etiquetas de entrenamiento y del test aleatorio provienen de LLM, no de anotadores humanos. En los spans donde los dos etiquetadores discreparon, el modelo coincide con la etiqueta el 65 % de las veces, frente al 92 % donde coincidieron.
- Term es la etiqueta más difícil: es la más subjetiva y concentra casi la mitad de los errores.
- Predicciones cortadas a mitad de palabra: los spans pueden dividirse dentro de palabras con puntos vocálicos hebreos; el pipeline propio de Sefaria expande los spans a palabras completas y recorta puntuación en los bordes.
- Licencia no disponible: no se especifica la licencia en la información proporcionada, por lo que el uso comercial no puede confirmarse.
- Longitud de contexto no disponible: no se documenta el máximo de tokens de entrada.
- Riesgo de alucinación de spans: al ser un modelo de clasificación de tokens, puede generar falsos positivos en términos ambiguos (por ejemplo, *Torah* como obra frente a estudio de la Torá), aunque las convenciones de anotación mitigan parte de este riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sefaria/BERURIA-NER
- Modelo base: https://huggingface.co/Sefaria/BERURIA
- Sefaria (biblioteca de textos judíos): https://www.sefaria.org/
- Traducciones al francés de Sefaria: https://www.sefaria.org/translations/fr
- Sefaria Kehot: https://kehot.sefaria.org/
- Source sheets de Sefaria: https://voices.sefaria.org/getstarted/
- Acceso a Sefaria Voices: https://voices.sefaria.org/login
