# Sefaria/BERURIA-NEL

## Resumen

BERURIA-NEL es un modelo de enlazado de entidades (entity linking) especializado en textos judíos en inglés, desarrollado por Sefaria sobre su modelo base BERURIA (basado en ModernBERT). Su función es recibir un span ya identificado como persona, lugar o término de Torá junto con su etiqueta y la referencia del pasaje, y devolver la entrada correspondiente del tesauro de Sefaria (un tópico de Sefaria o una entrada de glosario) o abstenerse. No detecta menciones: depende de BERURIA-NER, que debe ejecutarse antes en el pipeline.

El modelo es relevante en ingeniería de sistemas de conocimiento porque resuelve la desambiguación de entidades homónimas en el corpus talmúdico, uno de los problemas más difíciles del enlazado de entidades en textos religiosos: rabinos del Talmud que comparten nombre y se diferencian únicamente por contexto (generación, maestros, discípulos, rabinos que los citan). Reporta un 95,5% de precisión en enlaces mostrados y un 91,2% de menciones con entrada enlazadas correctamente sobre un conjunto de test de 1.096 menciones.

El repositorio ocupa 17,3 GB e incluye tres cross-encoders (pliegues 0-2), un bi-encoder y la base de conocimiento; la licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (fine-tuned desde Sefaria/BERURIA); pipeline de dos etapas: lookup de candidatos + bi-encoder + 3 cross-encoders de reranking |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (versión de Dic 29 2026; la versión previa usaba 256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | Sefaria/BERURIA |
| Dataset de entrenamiento | Sefaria/BERURIA-NEL-data |
| Tamaño del repo | 17,3 GB |
| Dependencia | Sefaria/BERURIA-NER (revisión `65aa977acb`, v2, Dic 23 2026) |

## Arquitectura y entrenamiento

El enlazado se organiza en dos etapas, ambas partiendo de `Sefaria/BERURIA` (ModernBERT). La primera etapa genera candidatos mediante búsqueda exacta plegada y propagación difusa sobre `kb.jsonl`, una base de 8.441 entradas (2.352 personas, 770 lugares y 5.319 términos) que se recorta a los 10 mejores resultados; a estos se añaden las 5 entradas del mismo tipo con mayor similitud de coseno según un bi-encoder (`biencoder/`) frente a embeddings de entidades precalculados, más una opción "ninguna de estas".

La segunda etapa son tres cross-encoders (`fold0`-`fold2`, entrenados cada uno en tres de los cinco pliegues de entrenamiento) que puntúan cada par (mención, candidato) y cuya media de logits se usa como decisión. La entrada del lado de la mención comienza con la etiqueta del NER y la categoría del libro (por ejemplo, `Tag: Person. Category: Tanakh / Prophets. | …`, tomadas de `book_cat.json`), seguidas de la referencia y una ventana de texto centrada en la mención con presupuesto de tokens repartido hacia atrás (hasta el segmento anterior) y hacia delante (hasta el siguiente), de modo que la mención nunca queda cortada por el límite de 512 tokens. Cada candidato aporta su nombre, hasta tres alias y su descripción. El enlace se emite solo con probabilidad ≥ 0,1; el umbral que da 95% de precisión out-of-fold sobre 10.599 menciones es 0,035, y se eligió 0,1 para conservar margen (95,4% out-of-fold). El entrenamiento usó 4 épocas en lugar de 2.

## Capacidades

- Enlazado de menciones de tipo persona, lugar y término de Torá a entradas del tesauro de Sefaria (tópico o glosario), con opción explícita de abstención.
- Desambiguación contextual de entidades homónimas apoyada en la etiqueta NER, la categoría del libro, la referencia y una ventana de texto centrada en la mención.
- Reranking de pares (mención, candidato) mediante tres cross-encoders promediados.
- Generación de candidatos por búsqueda exacta, aproximada y bi-encoder.
- Funciona en inglés únicamente.
- Requiere BERURIA-NER aguas arriba: no detecta spans ni asigna etiquetas.
- Compatible con endpoints de la Hugging Face Inference API (`endpoints_compatible` en los tags).
- No soporta tool calling, agentes ni salida generativa; es un clasificador/reranker.

## Casos de uso

- Enriquecimiento automático del corpus de Sefaria: enlazar menciones de personas, lugares y términos en pasajes traducidos al inglés a tópicos y entradas de glosario, sustituyendo anotaciones manuales.
- Desambiguación de rabinos homónimos en el Talmud: el modelo gana frente a la versión anterior precisamente en menciones de Bavli, Yerushalmi y Mishná con nombres compartidos (92,0% de precisión frente a 88,9% en el conjunto difícil de 4.635 menciones), gracias al contexto centrado y la categoría del libro.
- Detección de errores de enlazado existentes: puede reejecutarse sobre enlaces de Sefaria para señalar los que faltan o son incorrectos (87,0% de precisión en el subconjunto de 80 menciones donde el enlace propio de Sefaria falla, frente al 84,2% de la versión previa).
- Construcción de grafo de conocimiento para búsqueda y recomendación: los enlaces emitidos alimentan relaciones entre entidades del tesauro y pasajes, habilitando consultas tipo "pasajes donde aparece Rabbi X".
- Preprocesado para pipelines de traducción o generación aumentada: marcar y sustituir menciones ambiguas por su identificador canónico antes de pasar el texto a otro modelo, reduciendo alucinación de identidades.
- Control editorial asistido: priorizar menciones de probabilidad baja para revisión humana en lugar de publicar el enlace directamente.
- Análisis filológico a escala: medir la distribución de personas, lugares y términos citados por libro, categoría o período dentro de la biblioteca de Sefaria.

## Benchmarks y rendimiento

Los resultados provienen de la model card: conjunto de test reservado de 1.096 menciones de biblioteca, con etiquetas de dos jueces LLM (Claude Sonnet 5.5, Gemini 3.1 Pro) y Claude Opus 5.5 dictaminando desacuerdos, más revisión manual de la lista de entidades y de las etiquetas.

| Configuracion | Precision de enlaces mostrados | Menciones con entrada enlazadas correctamente |
|---|---|---|
| Este modelo (3 folds, umbral 0,1) | 95,5% (IC 95% bootstrap 94,0-96,9) | 91,2% (89,3-93,0) |
| Este modelo, 1 fold (`folds=1`) | 95,4% | 89,3% |
| `main` anterior (Dic 29, 256 tokens, 3 folds, umbral 0,12) | 95,1% (93,6-96,5) | 91,3% (89,5-93,1) |

Por tipo de entidad (precisión / menciones enlazadas correctamente): personas 95,1% / 91,9% (559 menciones), lugares 93,2% / 92,0% (90), términos 96,2% / 90,5% (447).

Conjuntos centrados en nombres compartidos (media de tres folds, cada uno con su propio umbral out-of-fold):

| Conjunto | Este modelo | `main` anterior |
|---|---|---|
| Pool difícil: 4.635 menciones out-of-fold de Bavli, Yerushalmi y Mishná de rabinos homónimos | 92,0% precisión, 89,7% enlazadas | 88,9%, 88,8% |
| 392 menciones nuevas de Talmud, corregidas a mano | 96,6%, 95,4% | 96,1%, 95,6% |
| Las 80 de esas menciones donde el enlace de Sefaria falta o es erróneo | 87,0%, 85,9% | 84,2%, 82,1% |

A igualdad de umbral (95% de precisión en cada modelo), la mejora sobre el modelo de 256 tokens es de +1,3 puntos en menciones enlazadas en el pool difícil (IC 95% bootstrap +0,5 a +2,1) y de +3,8 en el subconjunto de 80 menciones más difíciles (0 a +8,9). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K y similares) en la información disponible; son modelos de clasificación enlazada y no de generación.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (17,3 GB) incluye tres cross-encoders, un bi-encoder, la base de conocimiento y los embeddings precalculados, por lo que no equivale a la huella de un solo checkpoint cargado.
- GPU recomendadas: no disponibles. Al ser cross-encoders de tupe ModernBERT con ventana de 512 tokens, las dimensiones reales del modelo deberían confirmarse antes de dimensionar hardware.
- ¿Cabe en GPU de consumo?: no disponible.
- Opciones de despliegue: librería `transformers` (pipeline `text-classification`) y endpoints compatibles de Hugging Face. No hay información sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card indica que la entrada de 512 tokens hace el enlazado aproximadamente el doble de lento que el modelo de 256 tokens. No se aportan cifras absolutas.
- Dependencia en producción: requiere promover y ejecutar `Sefaria/BERURIA-NER` (revisión `65aa977acb`) en el mismo flujo.

## Comparativa con modelos similares

| Modelo | Tamano/arquitectura | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sefaria/BERURIA-NEL (este modelo) | ModernBERT + bi-encoder y 3 cross-encoders | 512 tokens | 95,5% precisión / 91,2% enlaces correctos en 1.096 menciones de test | no disponible | Hugging Face, 0 descargas, 1 like |
| Sefaria/BERURIA-NEL `dec29-n256` | Misma arquitectura, 256 tokens | 256 tokens | 95,1% / 91,3% | no disponible | Rama `dec29-n256` |
| Sefaria/BERURIA-NER | ModernBERT (NER) | no disponible | No disponible como EL, aporta spans y etiquetas | no disponible | Hugging Face |
| Sefaria/BERURIA | ModernBERT base | no disponible | No disponible | no disponible | Hugging Face |

No hay en la información disponible otros modelos de enlazado de entidades sobre textos judíos comparables.

## Limitaciones y advertencias

- Solo procesa inglés; no cubre hebreo ni arameo.
- No detecta menciones: sin BERURIA-NER aguas arriba no funciona. Si BERURIA-NER se reentrena, el 95% de precisión declarado deja de estar garantizado.
- Los enlaces de la "mención tipo Citation" no se enlazan en este modelo.
- Las 80 menciones de las que el enlazado de Sefaria carece o falla quedan por debajo del umbral del 95% (87,0% de precisión) y la model card recomienda revisión humana en ese caso.
- Umbral sensible: el corte operativo es 0,1 y el mínimo que alcanza 95% out-of-fold es 0,035; un cambio de umbral altera directamente el equilibrio cobertura/precisión.
- Cobertura acotada al tesauro de 8.441 entradas: las menciones sin entrada en `kb.jsonl` (que no aparezcan por nombre ni por similitud del bi-encoder) se pueden enlazar mal o abstenerse; la métrica de cobertura incluye esas menciones.
- Riesgo de error al alucinar entidades: el modelo nunca inventa una entrada, pero puede asignar una entrada existente errónea; en personas homónimas del Talmud es donde se concentra el riesgo.
- Sesgos de etiquetado: parte de las etiquetas de entrenamiento y evaluación son supervisiones de LLM juez, con arbitraje y revisión humana parcial; las generaciones de rabinos usadas para desambiguar son borradores de LLM.
- Cambios recientes en la lista de entidades pueden afectar a la reproducibilidad: se fusionaron duplicados, se separaron personas y lugares (Edom, Moab, las tribus) y se añadieron entradas como Jew e Yisrael, con 132 etiquetas movidas por la fusión de Rabbi Simon en Rabbi Shimon b. Pazzi.
- Coste computacional: 512 tokens duplican el tiempo de enlazado respecto a la versión de 256 tokens.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Fiabilidad de producción: la disponibilidad declarada es de 0 descargas y 1 like; conviene validar el modelo en datos propios antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sefaria/BERURIA-NEL
- Modelo NER del que depende: https://huggingface.co/Sefaria/BERURIA-NER
- Modelo base: https://huggingface.co/Sefaria/BERURIA
- Dataset de entrenamiento: https://huggingface.co/datasets/Sefaria/BERURIA-NEL-data
- Biblioteca principal: https://www.sefaria.org/
- Textos Tanakh: https://www.sefaria.org/texts/Tanakh
- Sitio de Sefaria (Kehot): https://kehot.sefaria.org/
- Sheets de Sefaria: https://voices.sefaria.org/getstarted/
- Traducciones al inglés: https://www.sefaria.org.il/translations/en?set-language-cookie
- Ramas de versiones previas citadas en la model card: `dec29-n256`, `dec29-inputs2`
- No se han encontrado papers ni blogs técnicos adicionales en la búsqueda web.
