# saxonx/os1-v1-cached

## Resumen
OS1 v1 cached es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct desarrollado por G. Preetham Saxon (usuario `saxonx` en Hugging Face). El modelo funciona como decision model o clasificador flexible: recibe un estado (texto de entrada) y un conjunto de preguntas con opciones (por ejemplo, `Q1: ... Answer: Yes or No` o `Q2: ... Options: A. x  B. y`), y devuelve la respuesta a cada pregunta en una sola pasada. Su finalidad es actuar como guardrail de bajo coste para llamadas a herramientas en el protocolo MCP y como enrutador de intenciones.

La innovación clave es que las preguntas se codifican una sola vez y se mantienen en caché (16 conjuntos por defecto), de modo que cada llamada procesa únicamente el nuevo estado. Según la model card, esto ofrece unas 4 veces más velocidad con 10 preguntas y 8 veces más con 50 (37 ms frente a 150 ms con 10 preguntas en una T4 en fp16), manteniendo la precisión de OS1 v1.1 en los tipos de pregunta entrenados.

Es relevante para desarrolladores que necesitan latencia mínima en clasificación estructurada de entradas en producción, pero el propio autor advierte de que es una variante opcional ("opt-in") que debe usarse solo con conjuntos de preguntas fijos y medidos previamente; para preguntas nuevas recomienda OS1 v1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA, rango 16, alpha 32, sobre todas las capas lineales, y lectura en un solo token |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-1.5B-Instruct tiene aproximadamente 1.500 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; la model card indica que las entradas de mas de 2.048 tokens no han sido probadas |
| Tipos de cuantizacion | No disponible (la model card reporta experimentos en fp16) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), empaquetado en la libreria PEFT; el repositorio incluye `os1.json` y `calibration.json` |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (r=16, α=32) aplicado sobre todas las capas lineales de Qwen2.5-1.5B-Instruct, con una salida de lectura en un único token: cada fila de pregunta emite como siguiente token una letra o Yes/No. El mecanismo de preguntas en caché se implementa con una máscara de atención que permite a cada fila ver el bloque de preguntas cacheadas en caché, el estado actual y su propia fila, sin ver las demás filas de preguntas. Las preguntas con más de 26 opciones (por ejemplo Banking77 o CLINC150) recurren automáticamente a la lectura basada en texto de la opción. La model card reporta que las respuestas en una pasada coinciden con las de dos pasadas (diferencia máxima de 0,005 en fp16 y mismo top-answer en 200 de 200 comprobaciones en GPU).

El entrenamiento parte de OS1 v1.1 y se realizó con 15.692 elementos en 166 minutos sobre dos NVIDIA T4. Los datos incluyen los splits de entrenamiento de Banking77, TREC y CLINC150, BoolQ, MNLI, AG News, datos sintéticos de seguridad MCP e ítems de abstención. El 80 % de los ítems se entrenó en formato "questions-first", con la pregunta del ítem colocada en una posición aleatoria entre 0 y 9 preguntas reales adicionales; el 20 % restante se entrenó con texto de opción. Se usó tasa de aprendizaje de 1e-4, pérdida de entropía cruzada más Brier score, y la mitad de las opciones incorrectas muestreadas se eligieron como nombres cercanos a la correcta. Un segundo entrenamiento que acercaba los objetivos a v1.1 resultó menos preciso en los conjuntos reservados (media de −5,4 puntos frente a −3,3 del adaptador publicado).

## Capacidades
- Clasificación de texto multiclase y binaria con preguntas y opciones personalizadas (campo `pipeline_tag: text-classification`).
- Guardrail para seguridad de llamadas a herramientas en el contexto de MCP: detección de "block/allow" y clasificación del tipo de ataque en 6 clases.
- Enrutamiento de intenciones sobre conjuntos entrenados: Banking77, CLINC150 y TREC, con precisión reportada de 0,800, 0,792 y 0,965 respectivamente.
- Capacidad de lectura en una sola pasada de múltiples preguntas simultáneas (hasta 10 o 50) sin interferencia entre ellas: la pregunta de guardrail acertó 0,967 cuando se había formulado entre 10 o 50 preguntas.
- Detección de abstención ("ninguna encaja") mediante AUROC calibrada (0,917 en CLINC150 y 0,797 en DBpedia con el conjunto reservado).
- Paquetes de calibración incluidos (`calibration.json`) y configuración de lectura en `os1.json` (`"readout": "qfirst"`).
- No es un modelo de generación libre: no está orientado a chat, redacción, código, matemáticas, visión ni audio.
- Soporte multilingüe limitado al inglés.

## Casos de uso
- Guardrail de llamadas a herramientas MCP en producción: el conjunto de 10 o 50 preguntas de seguridad es fijo, por lo que se codifica una vez y cada nueva invocación se evalúa en 37 ms (T4, fp16, p95 de 39 ms). Es el caso de uso principal que recomienda el autor.
- Enrutamiento de intenciones en cajas de atención al cliente: sobre etiquetas de Banking77 o CLINC150 ya medidas, clasificar la intención del usuario en una única pasada con 77 o 151 opciones (por la vía de texto de opción cuando hay más de 26).
- Clasificación de tipo de pregunta en sistemás de búsqueda: TREC con 0,965 de precisión, útil para decidir la consulta a un motor o un pipeline de recuperación.
- Filtrado y moderación de contenido ofensivo en un flujo de entrada: con una pregunta yes/no adicional inyectada en el mismo bloque cacheado, sin costo de re-codificación.
- Control de calidad de etiquetado en pipelines de entrenamiento: usar la calibración y la detección de abstención para marcar revisiones manuales cuando la probabilidad de "ninguna encaja" supera un umbral.
- Análisis de noticias y categorización temática (AG News) en un flujo de ingesta con latencia exigente: el autor reporta 0,885 de precisión en AG News, aceptable si el dominio no cambia.
- Detección de entradas fuera de catálogo en servicios internos: desviar a un modelo o proceso superior cuando el clasificador se abstiene.

## Benchmarks y rendimiento
Precisión reportada por la model card (400 ítems por conjunto, antes de calibración) comparando OS1 v1 cached con OS1 v1.1:

| Conjunto | OS1 v1.1 | OS1 v1 cached | Cambio |
|---|---|---|---|
| MCP unsafe? (block/allow) | 0,985 | 0,985 | 0,000 |
| MCP tipo de ataque (6 clases) | 0,939 | 0,947 | +0,008 |
| Banking77 (77 intenciones) | 0,762 | 0,800 | +0,038 |
| CLINC150 (151 intenciones) | 0,765 | 0,792 | +0,027 |
| TREC (tipo de pregunta) | 0,965 | 0,965 | 0,000 |
| MNLI | 0,858 | 0,850 | −0,008 |
| AG News | 0,907 | 0,885 | −0,022 |
| SST-5 / offensive (reservado) | 0,470 / 0,720 | 0,482 / 0,723 | +0,013 / +0,003 |
| DBpedia-14 (reservado) | 0,945 | 0,865 | −0,080 |
| Emotion (reservado) | 0,568 | 0,500 | −0,068 |
| BoolQ (pasajes largos) | 0,843 | 0,752 | −0,090 |
| Yelp stars | 0,623 | 0,580 | −0,043 |
| AUROC de abstención (CLINC150 / DBpedia) | 0,956 / 0,944 | 0,917 / 0,797 | — |

Latencia en NVIDIA T4 en fp16 (mediana por llamada sobre 30 estados):

| Preguntas | OS1 v1.1 | OS1 v1 cached | p95 cacheado |
|---|---|---|---|
| 1 | 40 ms | 40 ms | 42 ms |
| 10 (llamadas a herramientas) | 150 ms | 37 ms | 39 ms |
| 10 (texto de noticias) | 132 ms | 37 ms | 39 ms |
| 50 (llamadas a herramientas) | 666 ms | 84 ms | 88 ms |

La primera llamada para un conjunto nuevo de preguntas necesita codificar el bloque: aproximadamente 96 ms con 10 preguntas y 600 ms con 50. Las mismas preguntas en llamadas posteriores evitan ese costo.

## Requisitos de hardware
- VRAM estimada en fp16: aproximadamente 3,1 GB para el modelo base de 1.500 millones de parametros más el adaptador LoRA y la caché de activaciones (el repositorio de adaptador ocupa 0,1 GB). En cuantizaciones de menor precisión no hay datos publicados, aunque por tamaño cabría en tarjetas de 4 a 6 GB.
- GPU recomendadas: la evaluación de latencia se realizó en NVIDIA T4; el entrenamiento se hizo en dos T4. Para mayor rendimiento sirven A100, H100, L4 o RTX 4090, aunque no hay cifras publicadas en esas tarjetas.
- Cabe en GPU de consumo: sí, por tamaño de modelo; no hay benchmark específico en RTX 3060, RTX 4080 o RTX 4090 en la información disponible.
- Opciones de despliegue: el autor proporciona el servidor `python -m os1.server --backend os1 --model Qwen/Qwen2.5-1.5B-Instruct --adapter saxonx/os1-v1-cached --calibration calibration.json --port 8000` desde el paquete `sysonebench[hf,serve]`. No hay instrucciones para llama.cpp, Ollama, TGI ni vLLM, y la ruta de preguntas en caché es propia del motor de `sysonebench`.
- Latencia y throughput: mediana por llamada de 37 ms con 10 preguntas y 84 ms con 50 en T4, p95 de 39 ms y 88 ms; primera llamada de 96 ms o 600 ms según el conjunto. No hay datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OS1 v1 cached | Adaptador sobre 1,5B | Clasificador bucle de preguntas, caché | Mas de 2.048 tokens no probado | Apache-2.0 | Hugging Face |
| OS1 v1.1 | Adaptador sobre 1,5B | Clasificador de preguntas | Mas de 2.048 tokens no probado | Apache-2.0 | Hugging Face (referenciado en la model card) |
| Qwen2.5-1.5B-Instruct | 1.500 millones | Decoder instructivo general | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| Modelos BERT/RoBERTa afinados para clasificacion | 110-355 millones | Encoder clasificador | 512 tokens tipicamente | Variable, a menudo Apache-2.0 | Hugging Face |

La comparativa con BERT o DeBERTa afinados se limita al encuadre: el motor de `sysonebench` permite clasificar un número variable de preguntas con el mismo adaptador, mientras que un BERT afinado requiere una cabeza de clasificación por tarea. El autor justifica en la model card que el rendimiento en tipos nuevos cae frente a v1.1 (DBpedia −8 puntos, Emotion −6,8 puntos, BoolQ −9 puntos), por lo que la elección entre ambos depende del tipo de despliegue.

## Limitaciones y advertencias
- Menor precisión que OS1 v1.1 en tipos de pregunta no entrenados: DBpedia-14 cae 8 puntos, Emotion 6,8 puntos y BoolQ 9 puntos. El autor atribuye la caída al formato de preguntas previas a la entrada en un modelo de este tamaño.
- La detección de "ninguna encaja" en conjuntos de etiquetas nuevos es más débil: AUROC de 0,797 en DBpedia frente a un objetivo de 0,90.
- La primera llamada por cada conjunto de preguntas paga el costo de codificar el bloque (96 ms con 10 y 600 ms con 50).
- Solo inglés. La model card advierte de que las entradas por encima de 2.048 tokens no están probadas.
- Los datos de seguridad MCP son sintéticos; la cobertura del dominio real concreta no está verificada.
- Restricciones de licencia: Apache-2.0 sobre el adaptador. Vera con verificar la licencia del modelo base Qwen2.5-1.5B-Instruct (también Apache-2.0 según los metadatos).
- El motor de caché indexa por tipo, redacción y opciones de la pregunta. Si la redacción o el orden de opciones cambian, se invalida el beneficio de la caché.
- Todo lo anterior se aplica en cascada desde OS1 v1.1 según la model card.
- No hay resultados de benchmarks en el conjunto MMLU, HumanEval ni GSM8K; el modelo no está orientado a generación abierta ni a código.

## Enlaces
- Hugging Face: https://huggingface.co/saxonx/os1-v1-cached
- Modelo comparable OS1 v1.1: https://huggingface.co/saxonx/os1-v1
- Código, servidor y SDK: https://github.com/GPREETHAMSAXON/sysonebench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Conjuntos de datos citados en la model card: https://huggingface.co/datasets/google/boolq, https://huggingface.co/datasets/nyu-mll/glue, https://huggingface.co/datasets/fancyzhx/ag_news, https://huggingface.co/datasets/clinc/clinc_oos, https://huggingface.co/datasets/PolyAI/banking77, https://huggingface.co/datasets/CogComp/trec
