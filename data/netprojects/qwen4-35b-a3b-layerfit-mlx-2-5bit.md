# netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba Group), empaquetada por NetProjects para su ejecucion en Apple Silicon mediante MLX. El modelo base es un transformer de mezcla de expertos (MoE) de tipo vision-lenguaje, con 35B parametros totales y 3B activos por token, al que se anaden una tabla de embeddings n-gram de 20B parametros y una cabeza MTP (multi-token prediction) nativa. Esta build reduce los pesos a 27,8 GB repartidos en 6 shards, frente a los aproximadamente 70 GB que ocuparia el modelo en BF16.

La relevancia de esta ficha esta en que demuestra que un MoE multimodal de 35B puede ejecutarse en un Mac de gama alta. La cuantizacion LayerFit asigna 8 bits a las rutas siempre activas (proyecciones de atencion, expertos compartidos, tabla de embeddings, cabeza de salida) y 2 bits a los expertos enrutados, que solo se activan 8 de 256 por token. El resultado es una huella de memoria que cabe en un M5 Max con limite de MLX de 10 GB si se usa offload de expertos a SSD, o de 16,7 GB con todos los expertos en memoria.

La contrapartida es la fidelidad: la concordancia top-1 frente al BF16 original es del 76,7% en texto y codigo y del 83,8% en respuestas de chat, con una KL media de 0,283 y 0,353 respectivamente. Es una build pensada para prototipado local y experimentacion, no para produccion con requisitos estrictos de calidad. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE vision-lenguaje con atencion lineal hibrida, embeddings n-gram y cabeza MTP |
| Parametros totales | 56.823.261.843 (incluye tabla n-gram de 20B y cabeza MTP) |
| Parametros activos | 3B (MoE con 256 expertos, 8 activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit 2,5 bits (expertos enrutados a 2 bits grupo 64, down-projections a 3 bits en 16 capas sensibles, rutas siempre activas a 8 bits, tabla n-gram a 4 bits afín grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 shards, 27,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion lineal hibrida, disenado para procesar texto e imagenes en un unico pipeline (pipeline_tag image-text-to-text). Incorpora una tabla de embeddings n-gram de 20B parametros que actua como memoria asociativa y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa nativa. Los expertos enrutados son 256, de los cuales solo 8 se activan por token, lo que explica que con 35B parametros totales solo se computen 3B por paso.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La build cuantizada se genero con oMLX 0.8.5 en modo enhanced con calibracion en streaming: 1.024 muestras de calibracion de 512 tokens recogidas sobre los pesos BF16 originales, capa a capa, y redondeo mediante matriz de importancia. La tabla n-gram de 12,8 GB se cuantizo a 4 bits afín con grupo 32 y puede mapearse en memoria. La cabeza MTP se actualizo el 8 de diciembre de 2026 a los nuevos pesos publicados por Qwen el 7 de diciembre; los pesos principales no cambiaron.

## Capacidades

- Generacion de texto y razonamiento multi-turno en conversaciones.
- Comprension de imagenes: el modelo acepta entrada image-text-to-text y responde preguntas sobre el contenido visual.
- Tool calling y function calling estructurado; la model card confirma que la build paso una llamada a herramienta estructurada y el uso del resultado devuelto.
- Razonamiento multi-paso y uso de agentes, apoyado por la cabeza MTP para decodificacion especulativa.
- Generacion de codigo, verificado en el conjunto de evaluacion de texto y codigo (24 ventanas, 7.488 posiciones).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la model card no menciona etiquetas think para esta build; no disponible.
- Vision nativa integrada en el mismo modelo, sin proyector externo en la version MLX.

## Casos de uso

- Prototipado local en Mac: ejecutar un MoE multimodal de 35B en un M5 Max con 16,7 GB de memoria MLX para validar prompts, flujos de agente y respuestas visuales antes de pasar a un despliegue en servidor con el modelo BF16.
- Asistente de escritorio con vision: usar el runner `run_qwen4.py` con `--image` para responder preguntas sobre capturas de pantalla, diagramas o fotografias sin enviar datos a la nube, aprovechando que la tabla n-gram puede quedar en SSD.
- Automatizacion de tareas con tool calling: integrar el modelo en oMLX como servidor local y encadenar llamadas a funciones (busqueda, calculo, acceso a ficheros) para agentes de escritorio; la model card confirma que la build completo una llamada estructurada y el uso del resultado.
- Analisis de documentos con imagen y texto: procesar capturas de formularios o graficos junto a instrucciones textuales en un unico prompt, adecuado por la ventana de contexto del modelo base y la entrada multimodal nativa.
- Generacion de codigo en local para entornos con restricciones de privacidad: la build mantiene capacidad de codigo (evaluada en el conjunto de texto y codigo) y permite autocompletado o generacion de funciones sin conexion.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite medir aceleraciones de decodificacion en MLX y comparar con la build de 3 bits, que alcanza aproximadamente 100 tok/s con todos los expertos en memoria.
- Docencia e investigacion en cuantizacion: usar las metricas de fidelidad publicadas (top-1 y KL) como referencia para estudiar el impacto de LayerFit frente a cuantizaciones uniformes de 4, 5, 6 y 8 bits del mismo modelo.

## Benchmarks y rendimiento

Fidelidad frente al modelo BF16 original, medida el 4 de diciembre de 2026 con los mismos token ids en ambos lados:

| Conjunto de prueba | Posiciones | Concordancia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 76,7% | 0,283 |
| Respuestas de chat (12 prompts) | 451 | 83,8% | 0,353 |

Rendimiento en M5 Max con limite de memoria MLX de 10 GB (datos de la build de 3 bits, no de esta build de 2,5 bits):

| Expertos en memoria | Memoria MLX pico | Top-1 chat vs BF16 | Decodificacion indicativa |
|---|---|---|---|
| 100% | 16,7 GB | 91,1% | ~100 tok/s |
| 25% | 6,8 GB | 90,5% | ~29 tok/s |
| 15% | 5,5 GB | 90,9% | ~24 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 27,8 GB de pesos; con todos los expertos en memoria el pico medido en la build de 3 bits es de 16,7 GB, por lo que esta build de 2,5 bits deberia quedar por debajo.
- Con offload de expertos al 25% el pico baja a 6,8 GB y con el 15% a 5,5 GB, a costa de velocidad (aproximadamente 29 y 24 tok/s respectivamente en la build de 3 bits).
- GPU recomendadas: Apple Silicon de gama alta (M5 Max probado). No hay soporte para CUDA en esta build; para GPU NVIDIA se debe usar la version GGUF del mismo autor.
- Cabe en consumer GPU de Apple con al menos 16 GB de memoria unificada; para Macs mas pequenos se recomienda el offload de la tabla n-gram a SSD y de parte de los expertos.
- Despliegue: oMLX 0.8.5 via Homebrew (runtime Qwen4 incluido), o el runner offline `run_qwen4.py` con decodificacion greedy y una peticion a la vez. `mlx-lm` y `mlx-vlm` estandar todavia no soportan Qwen4.
- Dependencias del runner: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2.
- Latencia y throughput: no disponibles para esta build de 2,5 bits; los valores de la build de 3 bits sirven como cota superior orientativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-2.5bit (esta ficha) | 35B totales, 3B activos | no disponible | 2,5 bits LayerFit, 27,8 GB | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-LayerFit-MLX-3bit | 35B totales, 3B activos | no disponible | 3 bits LayerFit | Apache 2.0 | MLX, Apple Silicon; top-1 chat 91,1% vs BF16 |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | 35B totales, 3B activos | no disponible | 4 bits LayerFit | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-GGUF (IQ2_M a Q8_0) | 35B totales, 3B activos | no disponible | 9 tamanos, con proyector de imagen | Apache 2.0 | llama.cpp, multiplataforma |

La build de 3 bits ofrece mayor fidelidad (91,1% top-1 en chat frente a 83,8% de esta build) a cambio de mas memoria; la de 4 bits sube aun mas la calidad. La version GGUF es la opcion para hardware no Apple.

## Limitaciones y advertencias

- Fidelidad reducida: la concordancia top-1 frente a BF16 es del 76,7% en texto y codigo y del 83,8% en chat, con KL media de 0,283 y 0,353. No es adecuada para tareas donde un error de un token cambie el resultado (por ejemplo, calculo exacto o extraccion de datos criticos).
- Riesgo de alucinacion: inherente al modelo base y amplificado por la cuantizacion agresiva de los expertos enrutados a 2 bits.
- Idiomas soportados no documentados en esta build; no se puede garantizar calidad fuera del ingles sin verificacion previa.
- Longitud de contexto no disponible en la informacion proporcionada; no se debe asumir la del modelo base sin comprobarla.
- Restriccion de plataforma: solo Apple Silicon via MLX. El runtime Qwen4 no esta en `mlx-lm` ni `mlx-vlm` estandar, por lo que se depende de oMLX 0.8.5 o del runner incluido.
- El runner offline usa decodificacion greedy y procesa una peticion a la vez; no es un servidor concurrente.
- El offload de expertos y de la tabla n-gram a SSD reduce la memoria pero tambien el throughput (aproximadamente 24-29 tok/s frente a 100 tok/s con todo en memoria).
- Licencia Apache 2.0 permite uso comercial, pero la build no esta afiliada a Alibaba Group ni al equipo Qwen; la atribucion debe mantenerse segun el BibTeX de la model card.
- Los pesos MTP se actualizaron el 8 de diciembre de 2026; verificar la revision del repositorio antes de desplegar para asegurar consistencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build de 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Version GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
- Commit de los pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
