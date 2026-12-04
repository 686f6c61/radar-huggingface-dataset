# netprojects/Inkling-2-Mini-MLX-2.5bit

## Resumen

Inkling-2-Mini-MLX-2.5bit es una cuantizacion de 2,5 bits del modelo Inkling 2 Mini de Thinking Machines, preparada por NetProjects para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un transformer de mezcla de expertos (MoE) con 26.400 millones de parametros totales y aproximadamente 3.400 millones activos por token, disenado para entrada de texto e imagen con una ventana de contexto de hasta 1 millon de tokens. Esta version cuantizada ocupa 10,8 GB (mas 0,64 GB del borrador de decodificacion especulativa DSpark) y esta pensada para equipos Mac con 24 GB de memoria unificada.

La relevancia de esta ficha radica en que ejemplifica una tendencia practica: llevar modelos MoE grandes a hardware de consumo mediante recetas de cuantizacion por capas (LayerFit) que preservan la fidelidad respecto al modelo original mejor que una cuantizacion uniforme. Segun la model card, esta compilacion alcanza un 91,0% de coincidencia en el siguiente token con la implementacion de referencia de Thinking Machines y una divergencia KL de 0,0656, frente al 0,1899 de la version plana de 2,5 bits del mismo tamano.

El modelo conserva el codificador de vision (cuantizado a 2 bits), el borrador de decodificacion especulativa y soporte para tool calling estilo OpenAI a traves de la libreria inkling2-mlx. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas repetidas (looped MoE); 24 capas, las doce centrales se ejecutan tres veces (48 pasadas de capa por token) |
| Parametros totales | 26.388.641.280 (~26,4B) |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | MLX affine quantization con receta LayerFit por capa: expertos enrutados 3-bit (grupo 128) en capas 0-17 y 20-23, 2-bit (grupo 128) en capas 18-19; atencion 6-bit (grupo 64) en capas 6-8 y 12, 5-bit (grupo 64) en capas 0-17, 4-bit (grupo 128) en capas 18-23; embeddings 3-bit (grupo 128); capa de salida 4-bit (grupo 64); codificador de vision 2-bit (grupo 128) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) + mtp.safetensors (borrador DSpark) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura de mezcla de expertos con capas intermedias repetidas: de las 24 capas, las doce centrales se ejecutan tres veces, lo que resulta en 48 pasadas de capa por token. Con 26,4B parametros totales y solo ~3,4B activos por token, el modelo busca un equilibrio entre capacidad y coste de inferencia. Incluye un codificador de vision para entrada image-text-to-text y un modulo de decodificacion especulativa DSpark (borrador mtp.safetensors) que acelera la generacion.

Esta version concreta no entrena el modelo, sino que lo cuantiza. La receta LayerFit mide el impacto de distintas opciones de bits y tamano de grupo sobre cada capa y asigna los bits donde mas importan, partiendo de los pesos originales en NVFP4/MXFP8. El resultado es una compilacion estandar de MLX que carga en mlx-vlm sin runtime personalizado. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento y resolucion de problemas matematicos (evaluado con GSM8K en la model card).
- Entrada de imagen (image-text-to-text) mediante codificador de vision incluido, aunque a 2 bits la precision en detalles visuales finos se reduce.
- Tool calling / function calling con formato OpenAI a traves de inkling2-mlx.
- Decodificacion especulativa integrada (DSpark) para acelerar la inferencia.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo gestiona dialogos multi-turno con contexto largo gracias a su ventana de hasta 1M tokens, adecuado para usuarios que quieren privacidad sin depender de la nube.
- Analisis de documentos extensos: con 1M tokens de contexto puede procesar informes o libros completos en una sola pasada, resumiendo o extrayendo informacion.
- Generacion de codigo asistida en el escritorio: el soporte de tool calling permite integrarlo en editores o pipelines locales que invocan funciones y APIs.
- Automatizacion de tareas con agentes: la combinacion de tool calling y decodificacion especulativa permite flujos multi-paso en local con latencia reducida.
- Prototipado de aplicaciones multimodal: al aceptar imagen y texto, sirve para demos de descripcion de imagenes o respuesta a preguntas visuales, aceptando menor exactitud en detalles finos por la cuantizacion del codificador.
- Evaluacion e investigacion en hardware de consumo: permite estudiar el comportamiento de un MoE de 26B en un Mac de 24 GB, comparando recetas de cuantizacion (2, 2,5, 3 y 4 bits) con la implementacion de referencia.
- Uso educativo y experimentacion con MLX: al cargar en mlx-vlm estandar, es util para aprender a desplegar modelos cuantizados en Apple Silicon.

## Benchmarks y rendimiento

Datos publicados en la model card de esta compilacion (no del modelo base):

| Metrica | Este build (2,5-bit) | Referencia (codigo de Thinking Machines) |
|---|---|---|
| Coincidencia en siguiente token | 91,0% | 100% (referencia) |
| Divergencia KL vs codigo original | 0,0656 | 0 |
| GSM8K (50 preguntas) | 46/50 | No disponible |
| Memoria pico con prompt de 8K tokens | 18,25 GB | No disponible |

Comparativa interna de compilaciones LayerFit del mismo modelo:

| Build | Tamano | Coincidencia siguiente token | KL | GSM8K |
|---|---|---|---|---|
| 4/8-bit | 19,5 GB | 98,4% | 0,0018 | 47/50 |
| 3-bit | 14,1 GB | 95,9% | 0,0157 | 48/50 |
| 2,5-bit (este) | 10,8 GB | 91,0% | 0,0656 | 46/50 |
| 2-bit | 9,5 GB | 90,2% | 0,1066 | 47/50 |
| 4-bit | 16,5 GB | 98,6% | 0,0023 | 48/50 |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,8 GB de pesos + 0,64 GB del borrador DSpark; memoria pico de 18,25 GB con prompt de 8K tokens.
- Equipo objetivo: Mac con 24 GB de memoria unificada (la model card lo situa como build para 24 GB).
- En Mac de 16 GB existe una build de 2 bits (9,5 GB) como opcion "stretch", con menor margen.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable directamente, ya que el formato es MLX para Apple Silicon; no se documenta despliegue en CUDA.
- Opciones de despliegue: mlx-vlm (version main o siguiente release), LM Studio, y la libreria inkling2-mlx para tool calling.
- Latencia y throughput: no disponibles de forma numerica; la decodificacion especulativa DSpark esta incluida para reducirlos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-MLX-2.5bit (este) | 26,4B totales / ~3,4B activos | 1M | Apache 2.0 | MLX, Apple Silicon |
| Inkling-2-Mini-MLX-4bit (misma familia) | 26,4B totales / ~3,4B activos | 1M | Apache 2.0 | MLX, 16,5 GB, mayor fidelidad |
| Inkling-2-Mini (modelo base) | 26,4B totales / ~3,4B activos | 1M | Apache 2.0 | Pesos originales para Transformers |
| Qwen3.8-27B LayerFit (NetProjects) | ~27B | No disponible | No disponible | MLX, referencia cruzada de la model card |

La model card menciona Qwen3.8-27B LayerFit como otro modelo de NetProjects, pero no aporta datos de rendimiento comparables. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits introduce degradacion: solo el 91,0% de coincidencia en el siguiente token y KL de 0,0656 frente al modelo original; puede afectar a tareas de precision.
- El codificador de vision esta cuantizado a 2 bits, por lo que las respuestas sobre imagenes son menos exactas (la model card reporta errores en detalles como formas geometricas).
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base.
- Depende de MLX y Apple Silicon; no es portable a CUDA sin reconversion.
- La model card advierte que los archivos fueron reemplazados el 22 de noviembre de 2026; conviene verificar la revision descargada.
- El uso en 24 GB exige margen para macOS y prompts largos; prompts muy extensos pueden agotar la memoria.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-2.5bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Libreria inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Build 2-bit (16 GB): https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Build 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build 4/8-bit: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Qwen3.8-27B LayerFit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Perfil del autor: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
