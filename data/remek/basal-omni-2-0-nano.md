# Remek/basal-omni-2.0-nano

## Resumen

basal-omni-2.0-nano es un modelo de decisión tipada desarrollado por Remek, construido sobre google/gemma-4-E2B-it mediante ajuste fino. A diferencia de un modelo generativo convencional, no redacta respuestas: lee un estado (un mensaje, un documento, pasajes recuperados, una traza de agente o una página web en JSON) y responde a una pregunta tipada sobre ese estado, devolviendo una probabilidad calibrada para cada opción permitida en un único forward pass, sin generar texto. Las opciones de respuesta son `choice`, el binario `noul`, `score`, y en el motor basal también `multi`, `act` y `tool`.

Es el miembro más pequeño de la familia basal-omni 2.0, que se completa con basal-omni-2.0-mini (Gemma 4 E4B) y basal-omni-2.0-max (Gemma 4 12B). Con 5.104.297.539 parámetros y unos 10 GB de pesos, ocupa aproximadamente dos tercios del espacio de mini y ofrece una velocidad notablemente superior: 560 decisiones por segundo frente a 202 en una H100 con el motor basal 3.0.2, procesando 16 preguntas sobre un mismo estado en lotes de 8.

Su relevancia actual reside en que aborda un problema distinto al de la generación abierta: la toma de decisiones acotada y calibrada en pipelines de producción, donde la respuesta debe caer siempre dentro de un conjunto cerrado de opciones y acompañarse de una medida de confianza utilizable para el enrutamiento o la abstención. Está entrenado y evaluado en polaco e inglés, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B-it), ajuste fino para decisión tipada |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los resultados publicados se obtuvieron en bf16) |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer ajustado mediante fine-tuning supervisado para la tarea de decisión tipada. En lugar de producir texto libre, la cabeza de decisión emite una distribución de probabilidad sobre el conjunto de opciones permitidas que el cliente proporciona, de modo que la salida nunca puede quedar fuera de las alternativas válidas. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica principal es la calibración explícita: el repositorio incluye un fichero `CALIBRATION.json` con umbrales por tipo de pregunta que el servidor aplica para decidir automáticamente o derivar a una persona. El motor propietario basal 3.0.2 gestiona la inferencia con un modo `fast` por defecto en GPUs Hopper, soporta lectura bidireccional del estado y mantiene la misma API y las mismas preguntas tipadas que basal-omni-2.0-mini. Los resultados publicados se obtuvieron en bf16 sobre una NVIDIA H100 y, para Werdykt, sobre una RTX PRO 6000 Blackwell Max-Q.

## Capacidades

- Decisión tipada con salida calibrada: `choice` (elección entre opciones), `noul` (sí/no), `score` (puntuación) y, en el motor basal, `multi`, `act` y `tool`.
- Probabilidad por opción en un solo forward pass, sin generación de texto, lo que garantiza que la respuesta pertenezca siempre al conjunto permitido.
- Lectura bidireccional del estado: el mismo estado se puede consultar con varias preguntas tipadas de forma independiente.
- Enrutamiento y clasificación: selección entre categorías predefinidas con una estimación de confianza asociada.
- Evaluación de pasajes recuperados en pipelines RAG (juicio de relevancia y fidelidad).
- Evaluación de trazas de agente y de acciones candidatas (`act`) para selección de siguiente paso.
- Decisión sobre documentos reales, contratos y reglas, con rendimiento variable según la categoría.
- Capacidades multilingües limitadas a polaco e inglés.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Enrutamiento de peticiones en producción: dado un mensaje de usuario, el modelo elige entre categorías predefinidas (`choice`) y devuelve la probabilidad de cada una; con el umbral calibrado al 1 % de error decide automáticamente el 66,8 % de las preguntas `choice` con un 0,55 % de error observado. Es adecuado por su alta puntuación en la categoría routing (0,964 en Werdykt 2.0).
- Filtrado de pasajes en RAG: tras recuperar documentos, el modelo juzga la relevancia de cada pasaje (`noul`) antes de pasarlo al generador, reduciendo contexto irrelevante. La categoría retrieval obtiene 0,936.
- Verificación de fidelidad de respuestas: dado un par pregunta-respuesta y el contexto, el modelo decide si la respuesta está sustentada, útil como guardarraíl en pipelines de atención al cliente. La tarea RAGTruth obtiene 0,767.
- Clasificación de sentimiento financiero: con FinancialPhraseBank alcanza 0,923, por lo que sirve para etiquetar titulares y comunicados con una confianza explícita por clase.
- Selección de siguiente acción en agentes: con la pregunta tipada `act`, el modelo elige entre acciones candidatas de una traza; la categoría action obtiene 0,778, suficiente para entornos con revisión humana en los casos de baja confianza.
- Revisión de contratos y cláusulas: la tarea ContractNLI obtiene 0,797 y la categoría contract 0,668; es viable como primer filtro que deriva a revisión legal los casos por debajo del umbral.
- Triaje con abstención: gracias a los umbrales de calibración, el modelo puede operar en modo "decidir o escalar a persona"; al 5 % de error decide el 71,1 % de los casos con un 3,4 % de error observado, lo que permite dimensionar equipos de revisión.

## Benchmarks y rendimiento

Resultados publicados por el autor con el motor basal 3.0.2 en una NVIDIA H100 (bf16, modo `fast`), salvo Werdykt 2.0, medido en una RTX PRO 6000 Blackwell Max-Q.

| Benchmark | basal-omni-2.0-nano | basal-omni-2.0-mini |
|---|---|---|
| Werdykt 2.0, macro (PL + EN, 5.000 items) | 0,756 (IC 95 %: 0,745–0,767) | 0,822 |
| Werdykt 2.0, polaco / inglés | 0,744 / 0,768 | 0,819 / 0,825 |
| Decisiones PL (test held-out, 7.081 items) | 0,922 | 0,961 |
| PL general (conocimiento, exámenes, lectura; 3.079 items) | 0,674 | 0,753 |
| PL-Real (300 documentos reales) | 0,940 | 0,970 |
| Panel externo EN (10 tareas, 3.842 items) | 0,768 | 0,819 |
| Corpus test EN (1.479 items) | 0,667 | 0,720 |
| Cobertura al 1 % de error | 36,2 % con 0,55 % de error observado | 41,7 % con 0,36 % |
| Cobertura al 5 % de error | 71,1 % con 3,4 % de error observado | 88,5 % con 3,8 % |

Desglose de Werdykt 2.0 por categoría (500 items cada una, 250 PL y 250 EN):

| Categoría | nano | mini |
|---|---|---|
| routing | 0,964 | 0,986 |
| retrieval | 0,936 | 0,972 |
| real documents | 0,918 | 0,980 |
| judge | 0,820 | 0,880 |
| action | 0,778 | 0,886 |
| abstain | 0,768 | 0,852 |
| score | 0,732 | 0,814 |
| contract | 0,668 | 0,746 |
| long documents | 0,610 | 0,698 |
| rules | 0,366 | 0,404 |

Panel externo en inglés por tarea:

| Tarea | Items | nano | mini |
|---|---|---|---|
| FinancialPhraseBank | 300 | 0,923 | 0,953 |
| Belebele (inglés) | 300 | 0,917 | 0,947 |
| WinoGrande | 300 | 0,843 | 0,907 |
| ContractNLI | 300 | 0,797 | 0,777 |
| Circa | 300 | 0,787 | 0,843 |
| BIG-Bench Hard | 540 | 0,783 | 0,852 |
| RAGTruth | 300 | 0,767 | 0,817 |
| TabFact | 300 | 0,760 | 0,843 |
| TruthfulQA (binario) | 902 | 0,563 | 0,647 |
| JudgeBench | 300 | 0,543 | 0,603 |
| Media de las diez tareas | 3.842 | 0,768 | 0,819 |

El autor compara además con otros modelos pequeños de decisión tipada sobre los mismos 5.000 items de Werdykt 2.0: decider-2b obtiene 0,587 (ventaja de nano de +16,9 puntos, IC 95 % +15,6 a +18,3), basal-omni-pico 0,660 (+9,6) y basal-2.0-mini 0,618 (+13,8). En throughput, sobre una H100 con 16 preguntas por estado en lotes de 8, nano alcanza 560 decisiones/s frente a 202 de mini.

## Requisitos de hardware

- Pesos en bf16 de aproximadamente 10 GB, según el tamaño del repositorio (10,3 GB); el modelo mini ocupa unos 16 GB.
- GPU recomendadas: NVIDIA H100 (medición de referencia del autor) y RTX PRO 6000 Blackwell Max-Q (medición de Werdykt). El modo `fast` del motor basal está optimizado para Hopper.
- Cabe en GPUs de consumo con 16 GB o más de VRAM en bf16, y presumiblemente en menos con cuantización, aunque no se publican cuantizaciones oficiales.
- Despliegue mediante el motor basal (versión 3.0.2 o superior), disponible en el repositorio de GitHub del autor; al ser un modelo de transformers con safetensors, también es cargable con la pila estándar de Hugging Face.
- Throughput medido: 560 decisiones/s en una H100 con lotes de 8 y 16 preguntas por estado. No se publican cifras de latencia por petición individual.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Werdykt 2.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-omni-2.0-nano | 5,1 B | no disponible | 0,756 | Apache 2.0 | Hugging Face (26 descargas) |
| basal-omni-2.0-mini | no disponible (Gemma 4 E4B) | no disponible | 0,822 | no disponible | Hugging Face |
| basal-omni-2.0-max | no disponible (Gemma 4 12B) | no disponible | no disponible | no disponible | Hugging Face |
| decider-2b | ~2 B | no disponible | 0,587 | no disponible | servidor propio del autor |
| basal-omni-pico | no disponible | no disponible | 0,660 | no disponible | Hugging Face |
| basal-2.0-mini | no disponible | no disponible | 0,618 | no disponible | Hugging Face |

La comparación se limita a la familia basal y a decider-2b, los únicos modelos con puntuación Werdykt 2.0 publicada en la información disponible. No se dispone de datos de contexto ni de licencia de los competidores.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo probabilidades sobre opciones dadas; no sirve para redactar, resumir ni conversar de forma abierta.
- Rendimiento muy desigual por categoría: rules (0,366) y long documents (0,610) están muy por debajo de routing (0,964). No debe emplearse en decisiones basadas en reglas complejas sin revisión humana.
- La calibración solo está certificada para preguntas `choice` al objetivo del 1 % de error; las preguntas `noul` y `score` no tienen umbral certificado a ese nivel, y `score` carece de umbral certificado en ambos objetivos.
- Riesgo de alucinación inherente a la base Gemma: en TruthfulQA binario obtiene 0,563 y en JudgeBench 0,543, lo que indica fiabilidad limitada en juicios de veracidad y de calidad.
- Cobertura moderada: al 1 % de error solo decide automáticamente el 36,2 % de los casos; el resto requiere intervención humana.
- Idiomas limitados a polaco e inglés; no se documenta soporte de otros idiomas.
- El benchmark principal (Werdykt 2.0) es interno y oculto del autor, por lo que no es verificable de forma independiente; las comparaciones con competidores usan el servidor propio de cada fabricante.
- El mejor rendimiento depende del motor basal propietario y de su fichero de calibración; el comportamiento con la pila estándar de transformers puede diferir.
- No se publican datos sobre sesgos demográficos o culturales.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones heredadas del modelo base google/gemma-4-E2B-it.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-omni-2.0-nano
- Modelo hermano mini: https://huggingface.co/Remek/basal-omni-2.0-mini
- Modelo hermano max: https://huggingface.co/Remek/basal-omni-2.0-max
- Motor de inferencia basal en GitHub: https://github.com/rkinas/basal
- Sitio web del proyecto: https://basal.si5.pl/
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
