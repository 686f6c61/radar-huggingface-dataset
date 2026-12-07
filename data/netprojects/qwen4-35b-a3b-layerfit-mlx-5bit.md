# netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-5bit es una cuantizacion de 5 bits del modelo Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba Group, empaquetada por NetProjects para su ejecucion en Apple Silicon mediante MLX. El modelo original es un mixture-of-experts (MoE) multimodal de tipo vision-lenguaje con 35B parametros totales y 3B activos por token, acompanado de una tabla de embeddings n-gram de 20B parametros y una cabeza MTP (multi-token prediction) nativa. Esta build concreta ocupa 41,9 GB de pesos distribuidos en 9 shards y conserva texto, entrada de imagen, tool calling y la cabeza MTP.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo de Apple (Mac con chip M-series), algo que las versiones BF16 no permiten. La cuantizacion LayerFit aplica 8 bits a las rutas criticas (proyecciones de atencion y atencion lineal, expertos compartidos, mixers de hyper-connection, proyecciones n-gram, tabla de embeddings y cabeza de salida) y 5 bits a los expertos enrutados, que concentran la mayor parte de los parametros pero solo activan 8 de 256 por token. El resultado mantiene una fidelidad alta respecto al modelo BF16 original.

El modelo base se distribuye bajo licencia Apache 2.0, y esta build conserva dicha licencia. Es relevante para desarrolladores que quieran desplegar un VLM MoE con capacidades de agente y tool calling en local sobre macOS, sin depender de GPUs NVIDIA ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) vision-lenguaje con atencion lineal, hyper-connections y cabeza MTP; runtime MLX |
| Parametros totales | 56.823.261.843 (incluye 35B del MoE base + ~20B de embeddings n-gram; 3B activos por token en el MoE) |
| Parametros activos | 3B (8 de 256 expertos enrutados por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit 5-bit (rutas criticas a 8-bit, expertos enrutados a 5-bit grupo 64, tabla n-gram affine 5-bit grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 shards, 41,9 GB), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts multimodal con 35B parametros totales y 3B activos, disenado para procesar texto e imagenes (pipeline image-text-to-text). Incorpora atencion lineal junto a atencion estandar, mecanismos de hyper-connection para mezclar representaciones entre capas, una tabla de embeddings n-gram de 20B parametros (15,4 GB) y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa nativa. El enrutamiento activa 8 de 256 expertos por token, lo que reduce el coste computacional por token pese al tamano total.

El proceso de cuantizacion LayerFit, realizado por NetProjects sobre los pesos BF16 originales (revision upstream `849378c8db0d4537b7c6731738147378729d8920`), utiliza una matriz de importancia calculada con 1.024 muestras de calibracion de 512 tokens, capa a capa. Las rutas siempre activas se mantienen a 8 bits y los expertos enrutados a 5 bits con grupo 64, aplicando redondeo guiado por la matriz de importancia. La herramienta empleada es oMLX 0.8.5 (`oq`, modo enhanced, calibracion en streaming). No se dispone de informacion sobre el dataset de entrenamiento original ni sobre si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural.
- Procesamiento de imagenes (image-text-to-text): responde preguntas sobre el contenido visual.
- Tool calling / function calling estructurado (probado con xgrammar y salida estructurada).
- Uso de resultados de herramientas en flujos multi-paso (el paquete paso una prueba de llamada a herramienta y uso de su resultado).
- Razonamiento multi-paso y comportamiento de agente.
- Cabeza MTP para decodificacion multi-token (incluida en los pesos).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac para preguntas sobre imagenes: el modelo acepta una imagen y un prompt de texto y responde de forma directa; util para clasificacion visual, descripcion de capturas o extraccion de datos de documentos escaneados sin enviar datos a la nube.
- Agente con tool calling en escritorio: gracias a la salida estructurada (xgrammar) y al uso de resultados de herramientas, se puede integrar en flujos que consultan APIs locales o del sistema y encadenan pasos.
- Automatizacion de tareas de oficina en macOS: procesamiento de imagenes y texto en local para resumir capturas, transcribir formularios o clasificar contenido visual, manteniendo los datos en el equipo.
- Prototipado de aplicaciones VLM sin GPU NVIDIA: desarrolladores que trabajan en Apple Silicon pueden validar prompts, formatos de tool calling y flujos multimodales antes de desplegar en servidores.
- Investigacion sobre cuantizacion: la build incluye datos de fidelidad (acuerdo top-1 y KL) frente al BF16, lo que la hace util como referencia para estudiar el impacto de LayerFit en modelos MoE multimodales.
- Despliegue con offload en Macs de menor memoria: mediante las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX se puede mantener la tabla n-gram en SSD y solo una fraccion de expertos en memoria, a costa de velocidad.
- Generacion de codigo y texto asistida: el modelo conserva texto y codigo con un 92,1% de acuerdo top-1 frente al BF16, adecuado para autocompletado y asistencia en el editor en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona unicamente metricas de fidelidad de la cuantizacion frente al modelo BF16 original, medidas el 4 de diciembre de 2026 con los mismos token ids:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7.488 | 92,1% | 0,027 |
| Respuestas de chat (12 prompts) | 451 | 95,6% | 0,054 |

Ademas, se reporta que en la build hermana de 3 bits (M5 Max, limite de memoria MLX de 10 GB) con 25% de residencia de expertos se alcanzo un pico de 6,8 GB con calidad sin cambios; para esta build de 5 bits se indica que necesita mas memoria, sin cifra concreta.

## Requisitos de hardware

- Pesos: 41,9 GB en 9 shards; se recomienda un Mac con al menos 48-64 GB de memoria unificada para cargar el modelo completo con margen para el contexto.
- GPU: Apple Silicon (M-series) con MLX; no soportado en GPUs NVIDIA ni en el runtime estandar de `mlx-lm`/`mlx-vlm` (requiere el runtime Qwen4 de oMLX 0.8.5).
- Macs de menor memoria: usar `qwen4_ple_ssd_offload: true` (tabla n-gram de 15,4 GB en SSD, mapeable en memoria) y `moe_expert_offload_enabled: true` con `moe_expert_offload_resident_fraction: 0.25` para mantener solo el 25% de los expertos enrutados en memoria; el intercambio es velocidad, no calidad.
- Despliegue: oMLX 0.8.5 (instalacion via Homebrew, probada) o el runner offline incluido `run_qwen4.py` (decodificacion greedy, una peticion a la vez). Dependencias del procesador: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2.
- Existen builds GGUF para llama.cpp (9 tamanos de IQ2_M a Q8_0 con proyector de imagen) y variantes MLX de 2,5, 3, 4, 6 y 8 bits.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen4-35B-A3B en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales de las builds de la misma familia.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-5bit (esta build) | 56,8B totales / 3B activos | no disponible | 5-bit LayerFit | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | mismos | no disponible | 4-bit LayerFit | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-LayerFit-MLX-8bit | mismos | no disponible | 8-bit LayerFit | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-GGUF | mismos | no disponible | IQ2_M a Q8_0 | Apache 2.0 | llama.cpp |

Comparativa con modelos de otras familias: no disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: 92,1% de acuerdo top-1 en texto y codigo y 95,6% en chat, con KL media de 0,027 y 0,054 respectivamente. No es equivalente al BF16 para tareas de alta precision.
- El runtime Qwen4 no esta en `mlx-lm` ni `mlx-vlm` estandar; depende de oMLX 0.8.5, lo que limita la portabilidad y obliga a fijar versiones de dependencias (transformers 5.25.1, torch 2.15.0, etc.).
- El runner offline incluido solo hace decodificacion greedy y una peticion a la vez; no es adecuado para produccion concurrente sin oMLX u otro servidor.
- El offload de expertos y de la tabla n-gram reduce la memoria pero degrada la velocidad; no se especifica el throughput resultante.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingue o ventanas largas sin validacion propia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo base de Qwen, se aplican los riesgos habituales de los LLM, no mitigados en esta build.
- Licencia Apache 2.0 permite uso comercial, pero NetProjects no esta afiliado a Alibaba ni al equipo Qwen; la atribucion al modelo base es responsabilidad del usuario.
- El paquete no ha sido validado mas alla de las pruebas descritas (generacion de texto, pregunta sobre imagen, tool call estructurado y uso del resultado); no hay garantias de calidad en otros flujos.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build MLX 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Build MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build MLX 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Builds GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil de NetProjects en Hugging Face: https://huggingface.co/netprojects
- Sitio de NetProjects: https://netprojects.com
