# Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16

## Resumen

Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16 es una cuantizacion de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Waffuru. Se trata de una conversion al formato MLX (Apple Silicon) mediante cuantizacion afin de 4 bits con escalas y sesgos en FP16, pensada especificamente para hardware Apple que emula BF16 (chips M1 a M3, familias Apple7 y Apple8) y que, por tanto, no puede cargar pesos BF16 de forma nativa sin una conversion costosa en tiempo de carga.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con vision, disenado para tareas de image-text-to-text. El repositorio ocupa unos 32,2 GB repartidos en 8 shards de safetensors y declara 55.964.573.296 parametros totales en el checkpoint (cifra que incluye las tablas de embeddings n-gram por capa y el torre de vision, y que no debe confundirse con los "35B" del nombre comercial del modelo base). La licencia es Apache 2.0.

Su relevancia es practica: permite ejecutar un modelo MoE multimodal de gran tamano en equipos Apple Silicon con memoria unificada, sin conversion BF16 a FP16 en el momento de la carga, manteniendo el router de MoE, las normalizaciones y el torre de vision en FP16 para preservar la estabilidad numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con hiper-conexiones, indexador QSA y embeddings n-gram por capa (PLE); pesos en MLX |
| Parametros totales | 55.964.573.296 (segun safetensors del checkpoint cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afin, group_size=64, escalas y sesgos en FP16; router MoE, RMSNorm, conv1d GDN/PLE, A_log/dt_bias y torre de vision en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 shards, ~32,15 GB), libreria MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal. La model card de esta cuantizacion menciona componentes concretos de la arquitectura: expertos enrutados (`switch_mlp`), expertos compartidos, proyecciones de hiper-conexion, proyecciones del indexador QSA y 16 tablas de Per-Layer N-gram Embedding (PLE) por cabeza. Tambien incluye un torre de vision (`model.vision_tower.*`) y capas GDN (probablemente atencion lineal o estado recurrente) con pesos conv1d, `A_log` y `dt_bias`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de esta publicacion no esta en el entrenamiento, sino en la cuantizacion: se cuantizan a 4 bits las proyecciones lineales del decodificador de texto, los embeddings, el `lm_head`, los expertos MoE enrutados y compartidos, las proyecciones de hiper-conexion, el indexador QSA y las tablas PLE. Se mantienen en FP16 el router de MoE, los pesos RMSNorm (con `1 + w` plegado), las conv1d de GDN/PLE, `A_log`/`dt_bias` y el torre de vision completo. El autor verifica que los 1.942 tensores flotantes son finitos (sin overflow, Inf ni NaN). El objetivo es la carga zero-copy en FP16 en hardware Apple que emula BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento de imagenes y texto combinados (torre de vision incluida en FP16).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen4-35B-A3B.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas no esta cumplimentado.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: cargar el modelo en un Mac con M1/M2/M3 y memoria unificada suficiente para ejecutar un MoE multimodal sin conversion BF16 a FP16 en tiempo de carga, gracias a las escalas y sesgos en FP16.
- Prototipado de asistentes multimodales: usar el pipeline image-text-to-text para describir imagenes, responder preguntas sobre capturas de pantalla o extraer informacion de documentos escaneados en un entorno de desarrollo local.
- Evaluacion de calidad de cuantizacion: comparar las salidas de esta version de 4 bits con el modelo base Qwen4-35B-A3B para medir la degradacion introducida por la cuantizacion afin en tareas de texto y vision.
- Chat conversacional de contexto medio: desplegar un asistente de conversacion en una estacion de trabajo Apple para tareas de redaccion, resumen y analisis de documentos, aprovechando el caracter conversacional del modelo.
- Investigacion sobre arquitecturas MoE: inspeccionar los pesos cuantizados (expertos enrutados, router en FP16, tablas PLE) para estudiar el comportamiento del enrutamiento y las hiper-conexiones en un modelo de gran tamano.
- Desarrollo de herramientas con MLX: integrar el modelo en scripts y utilidades basadas en la libreria MLX (por ejemplo, el comando `wbutter generate`) para flujos de generacion de texto e imagen-texto en macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa ~32,15 GB en safetensors; en memoria unificada se necesita espacio adicional para el contexto y los estados de activacion. Se recomienda un minimo de 48 GB de memoria unificada y, para contextos largos o uso comodo, 64 GB o mas.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M1 Max/Ultra, M2 Max/Ultra, M3 Max/Ultra). El autor indica que esta version esta pensada para M1-M3 (Apple7-Apple8, emulacion BF16); para M4/M5 y NVIDIA Ampere o superior recomienda la variante bf16.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB (RTX 4090); el tamano del checkpoint supera esa cifra. En Apple Silicon, los chips con 32 GB unificados quedan muy justos y los de 64 GB o mas son el objetivo realista.
- Opciones de despliegue: libreria MLX y la herramienta `wbutter` (comando `wbutter generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16 | 55.964.573.296 (checkpoint) | no disponible | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | safetensors originales | Apache 2.0 | Hugging Face |
| Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-bf16 | no disponible | no disponible | MLX safetensors 4 bits, BF16 | Apache 2.0 | Hugging Face |

Las tres variantes comparten arquitectura y licencia; la diferencia principal es el formato de las escalas y pesos no cuantizados (FP16 frente a BF16) y el hardware objetivo (Apple M1-M3 frente a M4/M5 y NVIDIA Ampere+). No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El repositorio no declara idiomas soportados, por lo que no se puede garantizar un comportamiento multilingue homogeneo.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos especificos de este checkpoint.
- No se dispone de informacion sobre sesgos del modelo base ni sobre mitigaciones aplicadas.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir correctamente al modelo base Qwen/Qwen4-35B-A3B.
- El modelo esta empaquetado para MLX y hardware Apple; no es directamente utilizable en ecosistemas CUDA sin reconversion.
- La longitud de contexto no esta documentada en esta ficha; conviene consultar la model card del modelo base antes de usarlo en produccion con contextos largos.
- El autor advierte de que esta variante es para hardware que emula BF16; en M4/M5 o NVIDIA conviene usar la variante bf16 para evitar problemas de precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16: https://huggingface.co/Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-bf16
- Revision del modelo base citada: c06f0c19d9411aba77f8d5948f69ae825c7161cb
