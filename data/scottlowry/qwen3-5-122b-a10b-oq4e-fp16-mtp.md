# scottlowry/Qwen3.5-122B-A10B-oQ4e-fp16-mtp

## Resumen

Qwen3.5-122B-A10B-oQ4e-fp16-mtp es una cuantización mixta del modelo Qwen3.5-122B-A10B, publicado por el usuario scottlowry en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado del modelo base de Qwen, convertido al formato MLX y cuantizado con la herramienta oQ (oMLX v0.7.4.dev1) para su ejecución eficiente en hardware Apple Silicon. El resultado es un checkpoint de 125.086 millones de parámetros reales almacenados en 69,925 GiB, con una media efectiva de 4,802 bits por peso.

El modelo base es un transformer de tipo MoE (mixture of experts) con 122B parámetros en el modelo de lenguaje, a los que se suman 0,451B del codificador visual y 2,524B de una cabeza MTP (multi-token prediction) que actúa como mecanismo de decodificación especulativa. La cuantización mixta preserva en 8 y 16 bits las capas más sensibles (5,733B y 0,060B respectivamente), mientras que el 94,6% de los pesos se almacenan en 4 bits afín con grupo de 64.

Su relevancia práctica radica en que permite ejecutar un modelo de 122B parámetros en equipos con memoria unificada de 96-128 GB, algo imposible con el checkpoint original en FP16 (que requeriría unos 244 GB). Es, por tanto, una pieza orientada a inferencia local en Mac Studio o MacBook Pro de gama alta, no a despliegue en clústeres GPU tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con cabeza MTP y codificador visual |
| Parametros totales | 125.086.497.008 (122,112B LM + 0,451B vision + 2,524B MTP) |
| Parametros activos | no disponible (el modelo base se denomina A10B, lo que sugiere ~10B activos, pero no se confirma en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4-bit afín grupo 64 (94,639%), 8-bit afín grupo 128 (0,370%), 8-bit afín grupo 64 (4,583%), FP16 (0,048%), FP32 (0,361%); media 4,802 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 75,1 GB en repositorio |
| Tamano en disco | 75,081 GB / 69,925 GiB |
| Libreria de inferencia | MLX |
| Modelo base | Qwen/Qwen3.5-122B-A10B |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen3.5-122B-A10B, un transformer de mezcla de expertos con 122.112B parámetros en el modelo de lenguaje, complementado por un codificador visual de 0,451B (lo que confirma capacidades multimodales) y una cabeza MTP de 2,524B. La cabeza MTP es una innovación relevante: predice varios tokens por paso y se emplea habitualmente como borrador en esquemas de decodificación especulativa, acelerando la generación sin sacrificar calidad. El sufijo "mtp" en el nombre del checkpoint indica que esa cabeza se ha preservado explícitamente durante la cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO; esos datos corresponden a la model card de Qwen y no se incluyen en la información proporcionada. La aportación técnica de este checkpoint es la cuantización mixta de oQ: asigna 4 bits al 94,6% de los pesos, pero mantiene en 8 bits un 4,58% (5,733B parámetros, presumiblemente capas de atención, embeddings o expertos críticos) y en FP32 un 0,36% (0,451B, coincidente con el tamaño del codificador visual). El resultado es una degradación mínima con una reducción de tamaño de aproximadamente 3,5x frente a FP16.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Qwen3.5-122B-A10B.
- Procesamiento de imagen: el checkpoint incluye un codificador visual de 0,451B parámetros, por lo que conserva capacidades de visión.
- Decodificación especulativa mediante la cabeza MTP de 2,524B, que acelera la inferencia.
- Ejecución local en hardware Apple Silicon gracias al formato MLX y a la cuantización de 4,8 bits efectivos.
- Capacidades de código, matemáticas y tool calling: no confirmadas explícitamente en la información disponible, aunque plausibles en la familia Qwen3.5.
- Soporte multilingüe: no disponible en la información proporcionada.
- Modo thinking con etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Inferencia local de gran modelo en Mac Studio: con 69,9 GiB de pesos, el checkpoint cabe en equipos con 96-128 GB de memoria unificada, permitiendo ejecutar un modelo de 122B sin GPU dedicada.
- Asistente de código en estación de trabajo: la ventana de contexto y las capacidades de código del modelo base, junto con la ejecución local, permiten autocompletado y revisión de código sin enviar datos a la nube.
- Análisis de documentos con imagen: el codificador visual permite procesar capturas, diagramas o páginas escaneadas junto con texto en un mismo flujo.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP reduce la latencia en bucles de razonamiento multi-paso, útil para experimentar con agentes antes de migrar a producción.
- Investigación en cuantización: el checkpoint sirve como referencia para estudiar el impacto de la cuantización mixta (4/8/16/32 bits) en la calidad de un MoE de gran tamaño.
- Evaluación comparativa de hardware Apple: permite medir throughput y latencia de MLX frente a llama.cpp o vLLM en el mismo modelo base.
- Generación de texto largo en local para periodismo o documentación técnica, donde la confidencialidad impide usar APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 69,925 GiB; se recomienda al menos 96 GB de memoria unificada para dejar margen a la caché KV y al contexto.
- Hardware objetivo: Apple Silicon con memoria unificada grande (Mac Studio M2/M3 Ultra de 96-192 GB, MacBook Pro M3/M4 Max de 128 GB). El formato MLX no está pensado para GPU NVIDIA.
- GPU dedicadas: no aplicable de forma nativa; requeriría conversión a otro formato (no incluida en el repositorio).
- Despliegue: MLX (librería declarada en el repositorio); compatible con el ecosistema mlx-lm y herramientas derivadas. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP está diseñada para reducirlos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia |
|---|---|---|---|---|---|
| scottlowry/Qwen3.5-122B-A10B-oQ4e-fp16-mtp | 125,086B | no disponible | 4,802 bits/peso media | MLX safetensors | no disponible |
| Qwen/Qwen3.5-122B-A10B (base) | 122,112B LM + vision | no disponible | FP16/BF16 original | safetensors | no disponible |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | 4-8 bits típicos | GGUF | no disponible |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base Qwen/Qwen3.5-122B-A10B antes de cualquier despliegue.
- La cuantización a 4 bits puede degradar tareas sensibles (matemáticas de precisión, código con sintaxis estricta); el autor no publica evaluaciones de calidad tras la cuantización.
- El checkpoint está atado a MLX: no es directamente utilizable en vLLM, TGI o llama.cpp sin conversión adicional.
- Requiere hardware Apple con memoria unificada muy alta; no es viable en GPU de consumo convencionales.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio tiene 79 descargas y 0 likes, y fue re-cuantizado el 2026-11-11; conviene descargar la versión más reciente para evitar checkpoints antiguos.
- No se documentan idiomas soportados ni longitud de contexto; verificar en la model card del modelo base antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scottlowry/Qwen3.5-122B-A10B-oQ4e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
