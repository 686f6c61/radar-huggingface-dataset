# vanch007/WearAct-480p-MLX

## Resumen

WearAct-480p-MLX es una conversión a MLX (bfloat16) del modelo WearAct-480p de TaobaoTmall-AlgorithmProducts, orientado a virtual try-on de vídeo en streaming. Está construido sobre Wan2.2-TI2V-5B de Wan-AI y ha sido portado por vanch007 para ejecutarse íntegramente en Apple Silicon sin PyTorch en tiempo de inferencia, con todos los pesos de convolución pretranspuestos al layout nativo de Metal NTHWC.

El modelo resuelve una tarea concreta: sustituir la prenda de una persona en un vídeo de entrada por una prenda de referencia, preservando la identidad, el movimiento y el fondo del sujeto. Su arquitectura es un DiT (Diffusion Transformer) causal de 30 capas y 5.000 millones de parámetros, acompañado de un codificador de texto UMT5-XXL y un VAE 3D causal de 48 canales, lo que permite generar vídeo de forma autorregresiva por chunks.

Es relevante ahora porque demuestra que un pipeline de vídeo generativo de 5B parámetros puede ejecutarse en un portátil Apple Silicon con 128 GB de memoria unificada, generando 15 segundos de vídeo a 832×480 en unos 6 minutos y medio, lo que abre la puerta a prototipado local de aplicaciones de probador virtual sin depender de GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT causal de 30 capas (CausalWan22Model TokenCat) + VAE 3D causal de 48 canales + codificador de texto UMT5-XXL |
| Parametros totales | 5B (DiT) + UMT5-XXL (codificador de texto) + VAE |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (conversion MLX; no se documentan otras precisiones) |
| Idiomas soportados | no disponible (el prompt de ejemplo esta en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, bfloat16); tokenizer SentencePiece (`google/umt5-xxl`) |

## Arquitectura y entrenamiento

El componente principal es un Diffusion Transformer causal de 30 capas con 5.000 millones de parámetros (`dit.safetensors`, 9,31 GB en bfloat16), derivado de Wan2.2-TI2V-5B y adaptado por TaobaoTmall-AlgorithmProducts para la tarea de virtual try-on. El pipeline se completa con un codificador de texto UMT5-XXL (10,58 GB en bfloat16), un VAE 3D causal de 48 canales en layout channels-last (1,31 GB) y el tokenizer SentencePiece de `google/umt5-xxl`.

La conversión a MLX elimina PyTorch en tiempo de inferencia: todos los pesos de `Conv2d` y `Conv3d` están pretranspuestos al layout nativo NTHWC de Metal. El modelo genera vídeo de forma autorregresiva por chunks de 8 fotogramas, lo que habilita el modo streaming (42 chunks para 330 fotogramas a 22 FPS). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de vídeo image-to-video condicionada por una imagen de referencia de prenda y un prompt de texto.
- Virtual try-on de vídeo en streaming: sustitución de la prenda superior de una persona preservando identidad, movimiento y fondo.
- Generación autorregresiva por chunks de 8 fotogramas, apta para flujos de vídeo largos (hasta 330 fotogramas, 15 s a 22 FPS).
- Condicionamiento multimodal: vídeo de entrada + imagen de prenda + prompt textual.
- Ejecución nativa en Apple Silicon mediante MLX, sin dependencia de PyTorch en inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del inglés en el prompt de ejemplo.

## Casos de uso

- Probador virtual en comercio electrónico: el modelo recibe un vídeo del cliente y una imagen de la prenda y devuelve el vídeo con la prenda puesta, preservando identidad y movimiento, lo que permite previsualizar ajustes antes de la compra.
- Creación de contenido para redes sociales: generación de clips de moda de hasta 15 s a 832×480 a partir de una foto de prenda y un vídeo base, sin necesidad de sesión de rodaje.
- Prototipado local en Mac: desarrolladores que quieran iterar sobre pipelines de try-on sin GPU NVIDIA pueden ejecutar el modelo en un M3 Max con 128 GB de memoria unificada (31,3 GiB de pico).
- Integración en pipelines de streaming: la generación por chunks de 8 fotogramas permite procesar vídeo de forma incremental, adecuada para demos interactivas o previsualizaciones casi en tiempo real.
- Evaluación de modelos de difusión de vídeo: sirve como referencia reproducible para comparar conversiones MLX frente a implementaciones PyTorch de Wan2.2 en tareas de edición condicionada.
- Investigación en virtual try-on: base para experimentos de fine-tuning o ablations sobre condicionamiento por imagen de prenda en un entorno Apple Silicon de bajo coste.

## Benchmarks y rendimiento

Datos publicados por el autor en Apple M3 Max 128 GB, resolución 832×480:

| Metrica | Valor |
|---|---|
| Vídeo de 15 s (330 fotogramas a 22 FPS, 42 chunks) | 6 min 33 s |
| Tiempo por chunk de 8 fotogramas | 7,0–8,5 s |
| Pico de memoria | 31,3 GiB (con descarga de UMT5-XXL tras la codificación; 25,1 GiB RSS) |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 31,3 GiB de pico en inferencia con bfloat16 (25,1 GiB RSS), medido en Apple M3 Max de 128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el benchmark de referencia usa un M3 Max de 128 GB. No se documentan GPUs NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere Apple Silicon con al menos ~32 GB de memoria unificada para el pipeline completo.
- Opciones de despliegue: librería MLX mediante el repositorio `vanch007/mlx-wearact` (`pip install -e .`) y descarga de pesos con `huggingface-cli`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 7,0–8,5 s por chunk de 8 fotogramas; 6 min 33 s para 330 fotogramas (15 s de vídeo a 22 FPS).
- Tamaño del repositorio: 22,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WearAct-480p-MLX (este) | 5B (DiT) + UMT5-XXL + VAE | no disponible | 6 min 33 s para 15 s de vídeo a 832×480 en M3 Max 128 GB | apache-2.0 | Hugging Face (MLX) |
| TaobaoTmall-AlgorithmProducts/WearAct-480p | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Wan-AI/Wan2.2-TI2V-5B | 5B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base en la información proporcionada, por lo que la comparativa se limita a la relación de derivación y al formato de ejecución.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en virtual try-on de prenda superior sobre vídeo; no es un modelo de propósito general.
- Solo se documenta un prompt de ejemplo en inglés; no hay información sobre soporte multilingüe.
- Riesgo de alucinación visual y artefactos propios de modelos de difusión de vídeo: posibles inconsistencias temporales entre chunks, deformaciones de la prenda o pérdida de identidad en movimientos rápidos.
- La generación por chunks de 8 fotogramas puede introducir discontinuidades en las transiciones entre chunks.
- Requiere Apple Silicon con memoria unificada amplia (~32 GB); no es desplegable en GPUs NVIDIA con el pipeline MLX documentado.
- Licencia apache-2.0 en el repositorio de conversión; deben verificarse las licencias de los modelos base (WearAct-480p y Wan2.2-TI2V-5B) antes de uso comercial en producción.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/WearAct-480p-MLX
- Repositorio de código e inferencia: https://github.com/vanch007/mlx-wearact
- Modelo base WearAct-480p: https://huggingface.co/TaobaoTmall-AlgorithmProducts/WearAct-480p
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Tokenizer UMT5-XXL: https://huggingface.co/google/umt5-xxl
