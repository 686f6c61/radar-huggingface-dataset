# shiwano/depth-anything-gguf

## Resumen

`shiwano/depth-anything-gguf` es una conversión a formato GGUF de Depth Anything V2 Small, un modelo de estimación de profundidad relativa a partir de una sola imagen (monocular depth estimation). Lo publica el usuario `shiwano` como parte del ecosistema de `imaging.cpp`, una implementación en C++/GGML orientada a inferencia local de modelos de imagen, y deriva directamente del checkpoint oficial `depth-anything/Depth-Anything-V2-Small` de Depth Anything (arXiv:2406.09414).

El modelo resuelve el problema de recuperar un mapa de profundidad denso (por píxel) desde una única fotografía RGB, sin necesidad de calibración ni de pares estéreo. Es relevante porque permite ejecutar estimación de profundidad en CPU o en hardware modesto mediante GGUF/GGML, integrándose en pipelines de visión por computador sin depender de PyTorch ni de GPU dedicada.

Con 24.785.095 parámetros (~24,8 M) y un único archivo F16 de 48,4 MiB, es un modelo muy ligero pensado para despliegue en el borde y para aplicaciones que requieren procesamiento de imagen en tiempo real o en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Small (Vision Transformer) con cabezal de estimación de profundidad; familia `depth-anything-v2-vits` |
| Parametros totales | 24.785.095 (~24,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto; entrada de imagen de resolución variable) |
| Tipos de cuantizacion | F16 (única variante publicada en este repo) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (GGML), un archivo `depth-anything-v2-vits-f16.gguf` de 48,4 MiB |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tamaño Small (ViT-S) adaptado a estimación de profundidad monocular, según la arquitectura Depth Anything V2. La conversión a GGUF redondea a F16 los pesos de capas lineales y convolucionales, mientras que los sesgos, parámetros de normalización y embeddings posicionales se mantienen en F32. El archivo GGUF incluye tanto los pesos como la configuración necesaria para la familia `depth_anything` de `imaging.cpp`.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de datos sintéticos o pseudoetiquetados, técnicas de destilación) no están disponibles en la información proporcionada; corresponden al paper original de Depth Anything V2 (arXiv:2406.09414). La conversión se realizó desde el checkpoint `depth_anything_v2_vits.pth` del repositorio oficial `depth-anything/Depth-Anything-V2-Small` (commit `03876f8`), con SHA-256 verificado. No se aplicó cuantización más agresiva que F16 ni fine-tuning adicional.

## Capacidades

- Estimación de profundidad relativa densa (mapa por píxel) a partir de una sola imagen RGB.
- Procesamiento de imágenes de resolución variable (sin contexto de texto asociado).
- Inferencia local en CPU o GPU mediante `imaging.cpp` (GGML), sin dependencias de PyTorch.
- Integración como herramienta de imagen en `ggen` (`depth_anything/image.estimate`), usando este GGUF como pesos por defecto.
- No dispone de capacidades de generación de texto, razonamiento, código ni tool calling.
- No dispone de capacidades multilingües ni de visión general (clasificación, detección, VQA); su única tarea es profundidad.

## Casos de uso

- Reconstrucción 3D aproximada en pipelines de fotogrametría: a partir de un mapa de profundidad relativa por imagen se pueden generar nubes de puntos o mallas preliminares para previsualización, usando el modelo por su ligereza (48,4 MiB) y su ejecución en CPU.
- Efecto bokeh o desenfoque selectivo en edición de imagen: el mapa de profundidad permite separar primer plano y fondo para aplicar desenfoque sintético en aplicaciones de retoque fotográfico.
- Realce de escenas en visión por computador para robótica móvil de bajo coste: estimar obstáculos cercanos en tiempo real en dispositivos embebidos sin GPU, gracias a la inferencia GGML en CPU.
- Generación de mapas de disparidad para gafas de realidad aumentada o visores estereoscópicos de gama baja: conversión de una imagen 2D a par estéreo aproximado usando la profundidad estimada.
- Control de profundidad en pipelines de generación de imagen (ControlNet-style): usar el mapa de profundidad como condicional para modelos de difusión, ejecutando la estimación en local con `imaging.cpp`.
- Segmentación por profundidad en aplicaciones de videoconferencia o fondos virtuales: separar sujeto y fondo en tiempo real en equipos sin aceleración gráfica dedicada.
- Análisis de escenas en agricultura o inspección industrial: estimar distancias relativas de objetos en imágenes capturadas por cámaras fijas para tareas de monitorización con hardware de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16 (el archivo de pesos ocupa 48,4 MiB; el pico de memoria depende de la resolución de la imagen de entrada y de los mapas intermedios del ViT-S, típicamente unos cientos de MB).
- GPU recomendadas: cualquier GPU con soporte GGML/CUDA, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100; el modelo es tan pequeño que la GPU no es un cuello de botella.
- Cabe holgadamente en GPU de consumo (incluso en iGPU y en CPU sin GPU), al tratarse de un ViT-S de ~24,8 M de parámetros.
- Opciones de despliegue: `imaging.cpp` (CLI `imaging-cli`), `ggen` (que lo usa como pesos por defecto de `depth_anything/image.estimate`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen de la resolución de entrada, del backend (CPU/GPU) y de la implementación de `imaging.cpp`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shiwano/depth-anything-gguf` (este) | ~24,8 M | imagen de resolución variable | profundidad relativa monocular | Apache 2.0 | GGUF para `imaging.cpp` |
| `depth-anything/Depth-Anything-V2-Small` (upstream) | ~24,8 M | imagen de resolución variable | profundidad relativa monocular | Apache 2.0 | PyTorch (`.pth`) |
| Depth Anything V2 Base / Large | no disponible en la información | imagen de resolución variable | profundidad relativa monocular | Apache 2.0 (según upstream) | PyTorch (`.pth`) |
| MiDaS / DPT (referencias habituales de la tarea) | no disponible en la información | imagen de resolución variable | profundidad relativa monocular | no disponible | PyTorch |

La comparativa se limita a la familia Depth Anything V2 y a referencias generales de la tarea; no se dispone de datos de benchmarks ni de parámetros de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de profundidad relativa, hereda los sesgos de los datos de entrenamiento del upstream (Depth Anything V2), no documentados aquí.
- Riesgo de alucinación: en el contexto de profundidad, puede producir mapas inconsistentes en escenas fuera de distribución (texturas repetitivas, superficies transparentes o reflectantes, iluminación extrema).
- Limitaciones de contexto o idioma: no aplica idioma (modelo de imagen); la resolución de entrada y el rango de profundidad relativa están limitados por la arquitectura ViT-S y por la configuración incluida en el GGUF.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con obligación de atribución y de incluir el aviso de licencia. Se debe conservar la atribución al paper de Depth Anything V2 y al autor de la conversión.
- Caveats para producción: solo se publica una variante F16 (no hay Q4/Q8 ni otras cuantizaciones en este repo); el modelo está acoplado a `imaging.cpp` y `ggen`, por lo que no es directamente usable con llama.cpp u otros runtimes GGUF genéricos; el repo tiene 0 descargas y 0 likes, lo que indica un proyecto reciente y sin validación comunitaria extensa; el SHA-256 del archivo está documentado y conviene verificarlo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/shiwano/depth-anything-gguf
- Modelo base (upstream): https://huggingface.co/depth-anything/Depth-Anything-V2-Small
- Repositorio Depth Anything V2: https://github.com/DepthAnything/Depth-Anything-V2
- Paper Depth Anything V2 (arXiv:2406.09414): https://arxiv.org/abs/2406.09414
- `imaging.cpp`: https://github.com/shiwano/imaging.cpp
- `ggen`: https://github.com/shiwano/ggen
