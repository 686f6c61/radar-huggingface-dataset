# SomeSong/Madior-1-GGUF

## Resumen
Madior-1-GGUF es la version cuantizada en formato GGUF del modelo SomeSong/Madior-1, un modelo denso de 7.771 millones de parametros derivado de `infly/OpenCoder-8B-Instruct`, con arquitectura Llama de 32 capas y ventana de contexto nativa de 8.192 tokens. El autor, SomeSong, publica esta variante en cuantizacion Q4_K_M (mezcla de Q4_K y Q6_K) con el objetivo de permitir su ejecucion en hardware de consumo mediante llama.cpp.

El modelo base esta orientado a generacion de codigo y texto conversacional, con enfasis declarado en escenas Three.js, y fue afinado mediante SFT y QLoRA segun documenta el repositorio principal de Madior-1. Esta ficha describe la variante cuantizada publicada el 1 de enero de 2027, con un tamano de repositorio de 4,7 GB y 0 descargas en el momento de la publicacion.

La relevancia de esta ficha es limitada y debe evaluarse con cautela: el modelo no es original, los datos de entrenamiento se refieren al modelo base, y la propia variant cuantizada carece de evaluaciones publicadas. La licencia es la `inf-technology-model-license`, que restringe el uso comercial y debe revisarse antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer denso), 32 capas, 4096 hidden, 14336 FFN, 32Q / 8KV heads |
| Parametros totales | 7.771.262.976 (7,77 B) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens nativos |
| Tipos de cuantizacion | Q4_K_M (Q4_K en matrices del transformer y Q6_K en embeddings y output head) |
| Idiomas soportados | No disponible (no se declara en la model card) |
| Licencia | `inf-technology-model-license` |
| Formato de pesos | GGUF v3; el modelo base en bf16 safetensors |
| Tamano del archivo | 4,71 GB (4,39 GiB) |
| Token EOS de chat | `<|im_end|>` (ID 96539) |
| Modelo base | SomeSong/Madior-1 (derivado de infly/OpenCoder-8B-Instruct) |

## Arquitectura y entrenamiento
La variante GGUF emplea una arquitectura transformer densa equivalente a Llama: 32 capas, dimension oculta de 4096, capas feed-forward de 14336 y 32 cabezas de atencion con 8 cabezas KV (GQA). La cuantizacion se aplico directamente desde los pesos bf16 mediante `ggml_quantize_chunk`, sin pasar por un fichero intermedio en f16, con Q6_K para embeddings y output head y Q4_K para las matrices del transformer.

El modelo base SomeSong/Madior-1, del que procede esta cuantizacion, fue ajustado sobre `infly/OpenCoder-8B-Instruct` mediante SFT y QLoRA sobre un corpus de cuatro datasets, segun la documentacion del repositorio principal. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron etapas de RLHF o DPO.

## Capacidades
- Generacion de texto y codigo, con foco declarado en escenas Three.js y JavaScript.
- Formato de chat con token EOS `<|im_end|>` (ID 96539), compatible con endpoints de tipo vLLM.
- Adecuado para tareas de generacion de codigo de un solo archivo (por ejemplo, escenas Three.js en un solo fichero).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues no disponibles.
- No se documenta thinking mode, vision ni audio.
- Capacidad de contexto limitada a 8.192 tokens nativos; llamadas a `create_chat_completion` con `n_ctx` inferior reducen la ventana efectiva.

## Casos de uso
- Generacion de escenas Three.js en un solo archivo: el ejemplo de la model card pide una escena de ciudad neón en un fichero unico, tarea para la que el modelo fue ajustado explicitamente.
- Prototipado de demos graficas en el navegador: el modelo genera codigo JavaScript/Three.js directamente consumible por un desarrollador que quiera validar una idea sin escribir la escena desde cero.
- Generacion de codigo de apoyo en un entorno local: al ejecutarse en llama.cpp con 4,71 GB, el modelo puede correr en una estacion de trabajo sin GPU dedicada.
- Integracion en pipelines de generacion de contenido web: el modelo puede producir fragmentos JavaScript para incrustar en una pagina, con temperatura baja (0,2 segun el ejemplo) para reducir variabilidad.
- Chat conversacional local sobre codigo: el formato de chat y el token `<|im_end|>` permiten su uso como asistente en herramientas que hablen el formato OpenAI-compatible.
- Evaluacion comparativa de modelos de codigo de 7-8 B: util como punto de partida para contrastar cuantizaciones Q4_K_M frente a versiones bf16 del mismo modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, y el repositorio cuantizado solo aporta datos de arquitectura, tamano y cuantizacion.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4,39 GiB de pesos en Q4_K_M; con KV cache y overhead de llama.cpp, se recomienda reservar entre 6 y 8 GB de VRAM para un contexto de 8.192 tokens.
- GPU recomendadas: A100 40GB o H100 para despliegue de produccion con vLLM; RTX 4090 o RTX 3090 para servidor local; GPUs de 8 GB (RTX 3070, RTX 4060) para ejecucion ajustada con contexto corto.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas de VRAM, con `n_ctx` reducido. Con 4 GB de VRAM solo seria posible con cuantizaciones de menor tamano no incluidas en este repo.
- Opciones de despliegue: llama.cpp, llama-cpp-python, y cualquier runtime compatible con GGUF (Ollama, LM Studio). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo vLLM/OpenAI, aunque no se detalla en la model card.
- Latencia y throughput estimados: no disponible. No se proporcionan mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SomeSong/Madior-1-GGUF | 7,77 B densos | 8.192 | inf-technology-model-license | GGUF Q4_K_M | Hub (0 descargas) |
| infly/OpenCoder-8B-Instruct | ~8 B densos | No disponible en esta ficha | inf-technology-model-license | safetensors | Hub |
| SomeSong/Madior-1 | 7,77 B densos | 8.192 | inf-technology-model-license | safetensors | Hub |

No se dispone de datos de rendimiento comparado entre estas variantes: no hay benchmarks publicados en la informacion proporcionada. La comparativa relevante es de trazabilidad: Madior-1 es un ajuste de OpenCoder-8B-Instruct, y Madior-1-GGUF es la cuantizacion Q4_K_M de Madior-1. Otros modelos del mismo tamano (por ejemplo, la familia Qwen o Llama 3 de 7-8 B) no se incluyen porque no hay datos en la informacion disponible para contrastarlos.

## Limitaciones y advertencias
- El modelo no es original: es una cuantizacion de un ajuste QLoRA/SFT sobre OpenCoder-8B-Instruct. Los benchmarks y evaluaciones de seguridad de un modelo de esta cadena pueden no transferirse al ajuste.
- Licencia `inf-technology-model-license`: es una licencia restrictiva; hay que revisar el enlace de licencia antes de cualquier uso comercial. No se ha verificado en esta ficha el contenido exacto de las condiciones.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen este riesgo; al ser un modelo de codigo, es especialmente relevante en APIs no verificadas.
- Ventana de contexto limitada a 8.192 tokens y posible perdida de calidad en la cuantizacion Q4_K_M respecto a bf16, sin mediciones que lo confirmen.
- Idiomas soportados no declarados; no se garantiza un buen rendimiento en castellano.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no debe asumirse que el modelo las soporte.
- Disponibilidad muy baja: 0 descargas y 0 likes en el momento de la ficha; no hay comunidad ni soporte documentado.
- El token EOS `<|im_end|>` con ID 96539 esta vinculado a un vocabulario concreto; los pipelines deben respetarlo o configurar el stop token correcto.
- No se documenta el dataset de entrenamiento ni su procedencia, lo que dificulta evaluar sesgos y riesgos de memorizacion.

## Enlaces
- Repositorio GGUF: https://huggingface.co/SomeSong/Madior-1-GGUF
- Modelo base (Madior-1): https://huggingface.co/SomeSong/Madior-1
- Modelo de origen (OpenCoder-8B-Instruct): https://huggingface.co/infly/OpenCoder-8B-Instruct
- Enlace de licencia referenciado en la model card: https://huggingface.co/infly/OpenCoder-8B-Instruct/blob/main/LICENSE
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
