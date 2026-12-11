# Ouinche/qwen-image-edit-lightning-mflux-q4-full

## Resumen

Qwen-Image Edit Lightning MLX 4-bit Full es una distribución cuantizada a 4 bits del modelo de edición de imágenes Qwen-Image-Edit, empaquetada específicamente para Apple Silicon mediante la librería MLX y la herramienta mflux. El autor, Ouinche, parte del modelo base Qwen/Qwen-Image-Edit de Alibaba y le fusiona directamente en los pesos del transformer el adaptador de destilación de 4 pasos lightx2v/Qwen-Image-Edit-2511-Lightning, de modo que el resultado converge en 4 pasos con guidance 1.0 en lugar de los 20 pasos con CFG 4.0 del modelo original.

La propuesta central es hacer viable la edición de imágenes por difusión en equipos con memoria unificada de 16 GB. El transformer se cuantiza a 4 bits en formato MLX (QuantizedLinear, group_size=64) y el codificador de texto multimodal Qwen 2.5 7B también se reduce a 4 bits, pasando de 14,5 GB en BF16 a 4,25 GB. Con ello, el consumo total se mantiene por debajo de 12 GB, sin swap y con una carga en 1,47 segundos.

El modelo resuelve un problema práctico de despliegue: las distribuciones estándar de Qwen-Image-Edit agotan la memoria de un Mac de 16 GB (42 GB virtuales, 38 GB de swap y terminación por OOM), y las variantes con LoRA dinámico introducen sobrecarga y picos de memoria. Esta versión pre-fusionada elimina ese coste en tiempo de ejecución y ofrece una aceleración de aproximadamente 11,2x frente a la base Q4 en el mismo hardware. La licencia es Apache 2.0 y el pipeline declarado es image-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para edición de imágenes (transformer de difusión con codificador de texto multimodal Qwen 2.5 7B y VAE), cuantizado y adaptado a MLX |
| Parametros totales | No disponible (el transformer se distribuye en 7 shards de ~12,4 GB en 4 bits; el codificador de texto ocupa 4,25 GB en 4 bits) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (QuantizedLinear, group_size=64) en transformer y codificador de texto; VAE en el formato del pipeline mflux |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-Edit es un sistema de difusión para edición de imágenes condicionada por texto e imagen de referencia. Esta distribución conserva esa arquitectura, pero sustituye el proceso de muestreo estándar de 20 pasos con classifier-free guidance 4.0 por el esquema destilado de Lightning: 4 pasos con guidance 1.0. La destilación proviene del adaptador oficial lightx2v/Qwen-Image-Edit-2511-Lightning, que aquí se fusiona directamente en los pesos del transformer antes de cuantizar, en lugar de cargarse como LoRA en tiempo de ejecución.

Técnicamente, el transformer se distribuye en 7 shards en formato MLX 4-bit, con capas QuantizedLinear de group_size 64, lo que permite usar los kernels nativos de multiplicación de matrices cuantizadas (qmm) sobre Metal. El codificador de texto multimodal Qwen 2.5 7B también se cuantiza a 4 bits, y el pipeline incorpora configuraciones de tiling del VAE para gestionar la memoria durante la codificación y decodificación a 768x768. No se documentan en la información disponible los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset) ni detalles sobre RLHF o DPO, ya que se trata de una distribución derivada, no de un entrenamiento nuevo.

## Capacidades

- Edición de imágenes guiada por instrucciones en lenguaje natural: sustitución, modificación y recomposición de elementos de una imagen de referencia (por ejemplo, cambiar unas gafas de sol por gafas de aviador azules brillantes).
- Generación image-to-image con condicionamiento multimodal: acepta una o varias imágenes de referencia junto con el prompt, tal como indica el ejemplo del autor con "Picture 1: ...".
- Generación de texto a imagen, según los tags del repositorio (text-to-image).
- Muestreo rápido destilado: convergencia en 4 pasos con guidance 1.0, lo que reduce el coste computacional frente a los 20 pasos del modelo base.
- Ejecución nativa en Apple Silicon mediante MLX y mflux, con kernels cuantizados de Metal.
- Gestión de memoria mediante tiling del VAE (configurable en tamaño de tile y solapamiento).
- Soporte de semilla fija para reproducibilidad de resultados.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Edición fotográfica asistida en local: un usuario en un Mac con 16 GB puede modificar una fotografía mediante una instrucción de texto sin enviar la imagen a servicios en la nube, gracias a que el consumo se mantiene en torno a 11,5 GB de memoria unificada.
- Prototipado rápido de herramientas de retoque: estudios pequeños pueden iterar sobre variantes de una imagen (cambiar accesorios, colores, elementos) con 4 pasos por generación, lo que permite ciclos de prueba de unos 5 minutos en un M1 de 16 GB.
- Creación de contenido para redes y marketing: generación de variaciones de una imagen de producto o de un personaje manteniendo la referencia original, con seed fija para reproducir resultados aprobados.
- Desarrollo de aplicaciones macOS nativas: integración mediante la API de Python de mflux en una app de escritorio que aproveche MLX y Metal sin depender de GPU dedicadas.
- Investigación en eficiencia de difusión: banco de pruebas para comparar esquemas de cuantización, fusión de LoRA y destilación de pasos en hardware consumer, usando la configuración de tiling y los parámetros de muestreo documentados.
- Automatización de pipelines de edición por lotes: procesamiento desatendido de imágenes con prompts predefinidos, donde el ahorro de 20 a 4 pasos reduce el tiempo total de un lote de horas a decenas de minutos en el mismo equipo.
- Educación y demostraciones: reproducción del ejemplo "oso con traje rojo" incluido por el autor para ilustrar técnicas de cuantización y destilación en entornos con memoria limitada.

## Benchmarks y rendimiento

El autor publica una comparativa medida en un Apple Silicon M1 con 16 GB de memoria unificada, a resolución 768x768 y con el prompt de referencia del oso:

| Implementacion | Pasos y guidance | Memoria y swap | Tiempo total | Latencia por paso | Velocidad relativa |
|---|---|---|---|---|---|
| Base sin cuantizar (HF original) | 20 pasos, CFG 4.0 | 42 GB virtual, 38 GB swap | Terminación por OOM (código 137) | No disponible | No aplica |
| Base Qwen Edit Q4 completo | 20 pasos, CFG 4.0 | ~13 GB RAM, 0 GB swap | 59 min 35 s | ~178 s/paso | 1,0x (referencia) |
| Lightning LoRA con bake_lora=True | 4 pasos, CFG 1.0 | 19,56 GB RAM, 19,75 GB swap | 12 min 14 s | ~178 s/paso | ~5x |
| Lightning LoRA con bake_lora=False | 4 pasos, CFG 1.0 | ~12,5 GB RAM, 0 GB swap | 6 min 17 s | ~83 s/paso | ~9,5x |
| Este modelo (Q4 pre-fusionado) | 4 pasos, CFG 1.0 | ~11,5 GB RAM, 0 GB swap | 5 min 20 s (320 s) | ~75 s/paso | ~11,2x |

No se han publicado resultados en benchmarks estándar de calidad de imagen (FID, CLIP score, etc.) en la información disponible; los datos anteriores miden exclusivamente tiempo y memoria en el hardware indicado.

## Requisitos de hardware

- VRAM o memoria unificada estimada: en torno a 11,5 GB en el escenario medido (768x768, 4 pasos), con el codificador de texto en 4 bits ocupando 4,25 GB y el transformer en 7 shards de ~12,4 GB en disco.
- Hardware objetivo: Apple Silicon con MLX y Metal; el benchmark de referencia usa un M1 con 16 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no se documenta soporte en la información disponible, ya que el formato de pesos es MLX y la librería es específica de Apple Silicon.
- Cabe en GPU consumer: no aplica en el sentido habitual; el equivalente es un Mac con memoria unificada de 16 GB o superior. Con menos de 12 GB el modelo no cabe según los datos del autor.
- Opciones de despliegue: mflux con la clase QwenImageEdit y la API de Python; configuración de tiling del VAE para control de memoria. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: ~75 s por paso, 4 pasos en 320 s totales a 768x768 en M1 de 16 GB; carga del modelo en 1,47 segundos. No se proporcionan datos para otros chips (M2, M3, M4) ni resoluciones distintas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen-Image Edit Lightning MLX Q4) | Transformer en 7 shards de ~12,4 GB en 4 bits; codificador de texto 4,25 GB en 4 bits | No disponible | 4 pasos, ~11,2x más rápido que la base Q4 en M1 16 GB | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen-Image-Edit (base) | No disponible | No disponible | 20 pasos, CFG 4.0; termina por OOM en M1 16 GB sin cuantizar | No disponible en la información | Hugging Face |
| Qwen-Image-Edit con LoRA Lightning dinámico | Igual que la base más 849 MB de adaptador | No disponible | 4 pasos; 6 min 17 s con bake_lora=False en M1 16 GB | No disponible en la información | Hugging Face (lightx2v) |
| Alternativas de edición de imágenes por difusión en hardware consumer | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye comparaciones con otros modelos de edición de imágenes (por ejemplo, familias tipo InstructPix2Pix o variantes de Flux), por lo que la comparativa se limita a las variantes del propio Qwen-Image-Edit documentadas por el autor.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; los prompts en castellano u otros idiomas no están garantizados.
- Plataforma: los pesos están en formato MLX y dependen de mflux; no son directamente utilizables en ecosistemas CUDA, PyTorch estándar o herramientas como vLLM o llama.cpp.
- Memoria: el modelo está ajustado a 16 GB de memoria unificada; con menos memoria o resoluciones superiores a 768x768 puede requerir swap o fallar.
- Calidad tras destilación: la reducción de 20 a 4 pasos puede degradar la fidelidad en ediciones complejas o con múltiples referencias; el autor solo demuestra un caso reproducible.
- Riesgo de alucinación visual: como todo modelo generativo, puede introducir elementos no solicitados o alterar zonas no indicadas de la imagen de referencia.
- Sesgos: no se documentan análisis de sesgos en la información disponible; al heredar el modelo base, es probable que arrastre los sesgos de sus datos de entrenamiento originales.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones del modelo base Qwen/Qwen-Image-Edit y del adaptador Lightning, cuyas licencias no se detallan en la información proporcionada.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que carece de validación comunitaria amplia.
- Reproducibilidad: los benchmarks publicados se limitan a un único hardware (M1 16 GB) y a una única resolución (768x768); no hay datos de otros equipos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ouinche/qwen-image-edit-lightning-mflux-q4-full
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit
- Adaptador de destilación Lightning: https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
- Librería MLX: https://github.com/ml-explore/mlx
- Herramienta mflux: https://github.com/filipstrand/mflux
