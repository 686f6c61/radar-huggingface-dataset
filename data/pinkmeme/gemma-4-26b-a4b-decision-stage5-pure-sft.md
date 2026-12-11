# pinkmeme/gemma-4-26b-a4b-decision-stage5-pure-sft

## Resumen

Gemma-4-26B-A4B Decision Model — Stage 5B-v1 es un ajuste fino completo (full fine-tuning) del modelo `google/gemma-4-26B-A4B-it` de Google, publicado por el usuario `pinkmeme`. No es un modelo generativo de propósito general: es un modelo de decisión especializado que reformula la tarea como una clasificación sobre un conjunto cerrado de 255 opciones, implementada mediante una cabeza de lectura lineal (`readout.safetensors`) que emite un único token de opción. El modelo conserva la arquitectura MoE del base (26B parámetros totales, aproximadamente 4B activos por token, de ahí el sufijo A4B) pero modifica la atención a un modo bidireccional no causal (`noncausal_full_attention`).

El entrenamiento se realizó sobre el dataset curado Stage 5 v3 (307.756 filas de entrenamiento más 49.966 filas de élite), con una configuración declarada como "100% pura" y sin fusionado de pesos (`alpha = 0.0`, sin model soup ni WiSE-FT). El autor reporta métricas verificadas con tres semillas (42, 43, 44) y temperatura 1.0, con un índice compuesto de 78,18 y precisiones de hasta el 90,61% en JevBench.

Es relevante por su enfoque poco habitual: en lugar de un LLM que razona en lenguaje natural, propone un cabezal de decisión de opción única sobre un transformer MoE de 26B, orientado a tareas de enrutamiento, clasificación de intenciones y decisión estructurada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de Gemma 4, con atención bidireccional no causal (`noncausal_full_attention`) y cabeza de lectura lineal de 255 opciones |
| Parametros totales | 25.805.936.206 (25,8B) |
| Parametros activos | Aproximadamente 4B (sufijo A4B del modelo base; valor exacto no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (términos de la licencia Gemma de Google) |
| Formato de pesos | safetensors (incluye `readout.safetensors` separado) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos (MoE) de 25,8B parámetros totales y unos 4B activos por token. El ajuste fino introduce dos cambios estructurales: la atención pasa a ser bidireccional completa (`noncausal_full_attention`), lo que permite que cada token atienda a todo el contexto en ambas direcciones, y se añade una cabeza de lectura lineal que proyecta el estado del modelo sobre 255 códigos de opción de un solo token. La inferencia se plantea como una selección argmax sobre esas 255 opciones a temperatura 1.0, no como generación autoregresiva libre.

El entrenamiento es un full fine-tuning sobre el dataset Stage 5 v3 (`stage5a_train.parquet` con 307.756 filas y `stage5b_elite.parquet` con 49.966 filas), con `alpha = 0.0`, es decir, sin fusión de pesos con el modelo base ni técnicas de model soup o WiSE-FT. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO; la etiqueta `pure-sft` sugiere únicamente supervisión fina. El autor reporta que el router MoE se mantiene en estado `HEALTHY` y que la inferencia sin tokenizador en línea (`Offline Tokenless Inference`, K=150) pasa la verificación.

## Capacidades

- Clasificación de decisión sobre un espacio cerrado de 255 opciones mediante lectura lineal de un solo token.
- Enrutamiento y selección de intención: evaluación en When2Call (63,11%), Banking77 (76,54%) y CLINC150 (85,84%).
- Razonamiento de decisión estructurado evaluado con Decision Index de 15 tareas (70,32%) y de 12 tareas estrictas no proxy (65,04%).
- Evaluación en OpenDecisions (82,99%) y JevBench (90,61%).
- Atención bidireccional completa, adecuada para tareas de comprensión y clasificación más que para generación de texto largo.
- Inferencia sin tokenizador en línea para el conjunto de 150 opciones (K=150), según la verificación del autor.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Cobertura multilingüe: no disponible; el autor solo reporta una métrica agregada de "Language Area (DI-15)" del 68,13%.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo selecciona una de las 255 opciones de intención predefinidas, lo que encaja con su rendimiento del 76,54% en Banking77 y del 85,84% en CLINC150 para clasificación de intenciones bancarias y de dominio abierto.
- Clasificación de tickets y triaje: la cabeza de lectura de opción única permite asignar categoría, prioridad o cola de destino en una sola pasada, sin generación de texto y con menor latencia que un LLM generativo.
- Decisión de cuándo invocar una herramienta o API (When2Call): con un 63,11% en la skill oficial, puede usarse como componente de decisión previo a un orquestador de agentes, seleccionando entre opciones de acción predefinidas.
- Moderación y etiquetado de contenido estructurado: el espacio cerrado de 255 códigos permite mapear políticas de moderación a opciones discretas y auditar la decisión de forma determinista.
- Evaluación comparativa de modelos de decisión: sirve como referencia para reproducir las métricas reportadas (DI-15, OpenDecisions, JevBench) con las semillas 42, 43 y 44 y temperatura 1.0.
- Investigación sobre cabezales de lectura lineal en MoE: el repositorio separa `readout.safetensors` del resto de pesos, lo que facilita estudiar el efecto de la cabeza de decisión sobre el backbone congelado o parcialmente ajustado.
- Enrutamiento interno de pipelines de datos: selección entre 255 clases de transformación o validación sobre registros, aprovechando la atención bidireccional para clasificar secuencias completas.

## Benchmarks y rendimiento

Métricas reportadas por el autor, verificadas con semillas 42, 43 y 44 y temperatura 1.0:

| Metrica | Resultado |
|---|---|
| Composite (0,50·DI15 + 0,30·OD + 0,20·JB) | 78,18 |
| Decision Index 15 tareas (matched-all) | 70,32% |
| Decision Index 12 tareas estrictas no proxy | 65,04% |
| OpenDecisions accuracy | 82,99% |
| JevBench accuracy | 90,61% |
| Language Area (DI-15) | 68,13% |
| When2Call skill oficial | 63,11% |
| Banking77 skill oficial (K=77) | 76,54% |
| CLINC150 skill oficial (K=150) | 85,84% |
| MoE Router Health | HEALTHY |
| Inferencia offline sin tokenizador (K=150) | PASS |

No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): alrededor de 52 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 64-80 GB.
- GPU recomendadas para precisión completa: A100 80 GB, H100 80 GB o múltiples GPU de 48 GB en paralelo.
- En cuantización de 8 bits, los pesos ocuparían aproximadamente 26 GB, lo que permitiría ejecución en una sola GPU de 40-48 GB (A6000, L40S, A100 40 GB).
- En cuantización de 4 bits, los pesos rondarían los 13-14 GB, lo que permitiría ejecución en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB), siempre que se disponga de una ruta de cuantización compatible con la arquitectura MoE y la atención no causal.
- El autor no documenta cuantizaciones GGUF ni recetas para llama.cpp u Ollama; dado que el modelo usa atención bidireccional y una cabeza de lectura separada, el despliegue estándar con vLLM o TGI requeriría adaptaciones específicas no descritas.
- No se dispone de datos de latencia ni throughput medidos en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo base `google/gemma-4-26B-A4B-it` comparte arquitectura MoE de 25,8B parámetros totales y aproximadamente 4B activos, pero no se han facilitado métricas de ese modelo ni de alternativas de decisión comparables para construir una tabla fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma-4-26b-a4b-decision-stage5-pure-sft | 25,8B totales / ~4B activos | No disponible | Gemma | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it | 25,8B totales / ~4B activos | No disponible | Gemma | Hugging Face |
| Alternativas de decisión comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de decisión cerrado: solo puede emitir una de las 255 opciones codificadas en la cabeza de lectura; no es adecuado para generación de texto libre ni para preguntas fuera de ese espacio.
- La atención es bidireccional no causal, lo que rompe la compatibilidad con toolchains de inferencia estándar para modelos causales; es necesario adaptar el runtime.
- El repositorio tiene 0 descargas y 0 likes, y las métricas proceden exclusivamente del autor, sin replicación independiente documentada.
- No se documentan sesgos conocidos, pero al derivar de Gemma 4 hereda los sesgos del modelo base y de los datasets Stage 5, cuya composición no se detalla.
- Riesgo de alucinación no evaluado en el espacio de decisión; sin embargo, una clasificación forzada sobre 255 opciones puede producir asignaciones erróneas con alta confianza cuando la entrada queda fuera de distribución.
- No se especifican idiomas soportados; la métrica de "Language Area" del 68,13% sugiere un rendimiento desigual entre lenguas.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que incluyen restricciones de uso aceptable y obligaciones de atribución; conviene revisarlos antes de un despliegue en producción.
- El autor declara `alpha = 0.0` y ausencia de fusionado, pero no se aportan detalles sobre hiperparámetros, épocas ni composición exacta del dataset, lo que dificulta la reproducibilidad.
- No hay información sobre el tokenizador utilizado en inferencia ni sobre el mapeo entre los 255 códigos de opción y etiquetas semánticas; ese mapeo depende de `stage5_option_codes.json`, que no está incluido en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pinkmeme/gemma-4-26b-a4b-decision-stage5-pure-sft
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/pinkmeme/gemma-4-decision-stage5-v3-datasets
- Licencia Gemma: https://ai.google.dev/gemma/terms
