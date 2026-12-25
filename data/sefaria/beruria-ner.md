# Sefaria/BERURIA-NER

## Resumen

BERURIA-NER es un modelo de reconocimiento de entidades nombradas (NER) especializado en textos judíos en inglés, desarrollado por Sefaria sobre su modelo base BERURIA (una adaptación de ModernBERT-base con preentrenamiento continuado en el corpus inglés de Sefaria). El modelo etiqueta cuatro tipos de span: personas, lugares, términos de la Torá y citas bibliográficas, con etiquetado BIO (`O`, `B-`/`I-` para cada categoría).

Con 154,2 millones de parámetros, es un modelo encoder de tipo ModernBERT afinado para clasificación de tokens, pensado para alimentar el linker de citas y el sistema de anotación de la biblioteca digital de Sefaria. Su relevancia radica en que sustituye un reconocedor anterior que obtenía 71,6 de F1 en Person y Citation (y no etiquetaba ni lugares ni términos) por uno que alcanza 87,2 en esos mismos conjuntos y añade dos categorías nuevas.

El modelo se entrenó con 5.065 pasajes en inglés extraídos de la biblioteca de Sefaria y de fichas de estudio públicas, con etiquetado asistido por LLM y un conjunto dorado humano de 712 pasajes. Está publicado en el Hub de Hugging Face con la librería `transformers` y pesos en `safetensors`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 154.219.785 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización con herramientas estándar de transformers/PyTorch) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BERURIA-NER parte de Sefaria/BERURIA, que a su vez es `answerdotai/ModernBERT-base` con preentrenamiento continuado sobre el corpus inglés de Sefaria. Sobre esa base se realizó un ajuste fino para clasificación de tokens con 9 etiquetas BIO: `O`, `B-Person`, `I-Person`, `B-Place`, `I-Place`, `B-Term`, `I-Term`, `B-Citation`, `I-Citation`.

Los datos de entrenamiento son 5.065 pasajes en inglés, aproximadamente el 80 % procedentes de la biblioteca de Sefaria (muestreados entre libros) y el 20 % de texto en inglés escrito por los autores en fichas de estudio públicas. El etiquetado se generó con dos LLM de forma independiente (Gemini 3.8 Flash y Claude Sonnet 5.5) bajo un conjunto explícito de convenciones; un tercer LLM (Claude Opus 5.5) resolvió los desacuerdos y revisó los 600 pasajes más difíciles de aprender. Se añadieron 712 pasajes del conjunto dorado del linker inglés de Sefaria (con etiquetas humanas de Person y Citation) actualizados a las convenciones vigentes, y unos 2.000 pasajes seleccionados por aprendizaje activo en dos rondas según la incertidumbre del modelo o su desacuerdo con el linker actual.

El autor documenta el efecto del preentrenamiento de dominio: con los mismos datos y ajustes, `answerdotai/ModernBERT-base` sin ese preentrenamiento obtiene 80,7 en el conjunto aleatorio frente a 82,6 de BERURIA, y en el conjunto dorado 82,1 frente a 85,7 (Person y Citation) y 82,7 frente a 86,7 (Place y Term).

## Capacidades

- Etiquetado de entidades de tipo Person, Place, Term y Citation en inglés con formato BIO.
- Person incluye nombres de personas, nombres y epítetos divinos usados como nombre, y construcciones como "X son of Y" o "X, king of Y" como un único span.
- Place cubre lugares nombrados, incluidas expresiones como "the land of Naftali".
- Term cubre términos de la Torá en hebreo, arameo o inglés que un lector podría necesitar glosar (por ejemplo "etrog", "ritual bath", "terumah").
- Citation cubre referencias a obras o posiciones dentro de una obra, incluidas referencias relativas ("previous mishna", "note 2", "above").
- Convenciones de anotación documentadas: un localizador por span, rangos como un solo span, paréntesis de cierre fuera del span, títulos sin nombre no se marcan como Person.
- Integración directa con el pipeline `token-classification` de `transformers`.
- Incluye un script `postprocess.py` en el repositorio para unir spans divididos dentro de un mismo nombre.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido: es un encoder discriminativo de clasificación de tokens.

## Casos de uso

- Enlazado de citas en la biblioteca de Sefaria: el modelo identifica referencias como "Mishnah Arakhin 3:4" o "Ramban on Parshat Emor" para convertirlas en enlaces a pasajes concretos, sustituyendo al reconocedor anterior con una mejora de 71,6 a 87,2 de F1 en Person y Citation.
- Indexación y búsqueda de entidades en el corpus inglés: extraer personas y lugares de traducciones y comentarios para construir índices navegables y relaciones entre textos.
- Glosado automático de términos técnicos: detectar tokens como "terumah", "olive's bulk" o "corpse-impurity" para mostrar definiciones o notas al lector en fichas de estudio.
- Anotación asistida de fichas de estudio (source sheets): pre-etiquetar el texto en inglés escrito por usuarios y ofrecer sugerencias que el autor revisa, reduciendo el trabajo manual de marcado.
- Construcción de grafos de conocimiento judío: usar los spans de Person, Place y Citation para poblar un grafo de relaciones entre rabinos, localizaciones y obras citadas.
- Normalización y desambiguación de nombres: agrupar variantes como "Yoḥanan b. Nuri" o "Rabbi Akiva" antes de resolver la entidad contra un catálogo canónico.
- Evaluación comparativa de etiquetadores: servir como línea base de dominio para medir el efecto de preentrenamiento continuado en NER sobre corpus religiosos o históricos.

## Benchmarks y rendimiento

Métricas de span F1 con límites y etiquetas exactos; cada conjunto de test está excluido del entrenamiento.

| Conjunto de test | Person | Place | Term | Citation | All |
|---|---|---|---|---|---|
| 300 pasajes aleatorios de biblioteca y fichas (etiquetas LLM) | 87,9 | 87,8 | 81,9 | 85,3 | 85,3 |
| 171 pasajes del conjunto dorado del linker, Person y Citation (etiquetas humanas revisadas) | 84,8 | | | 88,6 | 86,6 |
| Mismos pasajes, Place y Term (etiquetas LLM revisadas) | | 89,6 | 86,0 | | 87,0 |

Comparativas declaradas por el autor:

| Modelo | Person + Citation (aleatorio) | Person + Citation (dorado) | Place + Term (dorado) |
|---|---|---|---|
| BERURIA-NER | 87,2 | 85,7 | 86,7 |
| Reconocedor actual del linker de Sefaria | 71,6 | no disponible | no etiqueta |
| ModernBERT-base afinado con los mismos datos | 82,6 (All, aleatorio) | 82,1 | 82,7 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,62 GB solo de pesos (154,2 M de parámetros), más activaciones y memoria del tokenizador; en la práctica cabe con holgura en 2 GB de VRAM.
- En fp16/bf16 los pesos ocupan unos 0,31 GB; en int8, unos 0,15 GB.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), servidores compatibles con la API de inferencia de Hugging Face (`endpoints_compatible`), y exportación a ONNX o cuantización con las herramientas estándar del ecosistema; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- El repositorio ocupa 1,2 GB, por encima de lo esperado para los pesos en fp32, lo que sugiere artefactos adicionales (imagen, scripts); conviene revisar el contenido antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sefaria/BERURIA-NER | 154,2 M | no disponible | NER en 4 categorías (Person, Place, Term, Citation) en inglés | no disponible | Hugging Face |
| answerdotai/ModernBERT-base | ~149 M (base) | no disponible | Encoder generalista; sin cabecera NER de dominio | MIT (según el modelo base) | Hugging Face |
| Reconocedor del linker de Sefaria | no disponible | no disponible | Person y Citation solamente | no disponible | Interno de Sefaria |
| Modelos basados en BEREL | no disponible | no disponible | NER para textos en hebreo | no disponible | Hugging Face |

La comparativa con `answerdotai/ModernBERT-base` es la más directa: misma familia de arquitectura y mismos datos de ajuste, con una diferencia de 1,9 puntos en el conjunto aleatorio y de 3,6 puntos en el dorado (Person y Citation) a favor de BERURIA-NER.

## Limitaciones y advertencias

- Solo inglés: para hebreo hay que usar los modelos basados en BEREL.
- La mayor parte de las etiquetas de entrenamiento y del conjunto de test aleatorio provienen de LLM, no de anotadores humanos; donde los dos etiquetadores discreparon, la etiqueta es menos fiable.
- Term es la etiqueta más difícil y subjetiva, y concentra casi la mitad de los errores.
- Riesgo de alucinación de entidades: como cualquier NER, puede marcar spans inexistentes o partir nombres compuestos; el autor recomienda aplicar `postprocess.py` para unir spans divididos.
- Licencia no disponible en la información proporcionada: antes de un uso comercial hay que verificar los términos en el repositorio.
- El modelo no genera texto ni razona: es un clasificador de tokens y no debe usarse para tareas generativas.
- El conjunto dorado tiene solo 712 pasajes y cubre únicamente Person y Citation con etiquetas humanas; Place y Term en ese conjunto están revisados pero proceden de LLM.
- No se documenta la longitud máxima de contexto efectiva ni el comportamiento con pasajes muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sefaria/BERURIA-NER
- Modelo base: https://huggingface.co/Sefaria/BERURIA
- ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Biblioteca Sefaria: https://www.sefaria.org/
- Sefaria en Wikipedia: https://en.wikipedia.org/wiki/Sefaria
- Fichas de estudio de Sefaria: https://voices.sefaria.org/getstarted/
