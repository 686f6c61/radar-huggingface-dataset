# VCLab-PolyU/WorldGround3D-2B-MLX

## Resumen

WorldGround3D-2B-MLX es un paquete de despliegue en formato MLX del modelo WorldGround3D-2B, desarrollado por el VCLab de la Hong Kong Polytechnic University (VCLab-PolyU). El modelo resuelve la tarea de *grounding* 3D monocular: a partir de una única imagen RGB y un prompt (una categoria de vocabulario abierto, una expresion de referencia libre o prompts visuales 2D como puntos o cajas), predice todos los objetos coincidentes como cajas delimitadoras 3D metricas en el sistema de coordenadas de la camara OpenCV, junto con sus cajas 2D.

La arquitectura se construye sobre el backbone vision-language Qwen3.5-2B (2.000 millones de parametros) y anade un decodificador DETR 3D de 6 capas que consume los estados ocultos de multiples capas del LLM (capas 1, 6, 11, 16 y 21). Un aspecto destacable es que no realiza generacion autorregresiva de texto: ejecuta un unico *forward pass* y extrae caracteristicas para el decodificador. Ademas, incorpora una cabeza de camara que estima los parametros intrinsecos `K` directamente de la imagen cuando no se proporcionan.

Esta variante MLX es relevante porque empaqueta los pesos convertidos y cuantizados (perfil mixto Q4-V8) para ejecucion offline en Apple Silicon (macOS) e iPhone (iOS), con un tamano de bundle de aproximadamente 2,08 GB por plataforma. Esto permite desplegar deteccion 3D monocular en dispositivos de consumo sin conexion a red ni GPU de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3.5-2B) con decodificador DETR 3D de 6 capas y cabeza de camara |
| Parametros totales | 2.000 millones (backbone Qwen3.5-2B); total del sistema no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixta Q4-V8 (4-bit / 8-bit, `group_size=32`) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (shards por capa) + grafos MLX serializados (`.mlxfn`) |
| Tamano del bundle | ~2,08 GB (1,93 GiB), 31 archivos por plataforma |
| Version de MLX de exportacion | 0.32.4 |
| Modelo base | VCLab-PolyU/WorldGround3D-2B (revision `cce30de26dc11ccf1eaa38f4dc4f9d2bdcfa71ea`) |
| Plataformas objetivo | Apple Silicon Mac (macOS) e iPhone (iOS) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de *grounding* 3D monocular de una sola pasada. El backbone Qwen3.5-2B procesa la imagen y el prompt, y de sus capas del LLM `[1, 6, 11, 16, 21]` se extraen estados ocultos multicapa que una etapa de fusion (`fusion.mlxfn`) proyecta a una memoria de 1024 dimensiones (5 x 2048 -> 1024). Esa memoria alimenta un decodificador DETR 3D de 6 capas (`head.mlxfn`, con `detector_ffn_bits=8`, `head_lengths: [1152, 4096]`, `memory_length: 4096`) que produce las cajas 3D y 2D. Una cabeza independiente (`camera.mlxfn`, 1,1 MB) estima los intrinsecos `K` cuando no se facilitan. No hay generacion de texto autorregresiva: es un unico *forward pass*.

El proceso de exportacion a MLX implica varios pasos: fusionar los adaptadores LoRA en las torres de vision y lenguaje de Qwen3.5-2B antes de cuantizar, podar las capas no utilizadas (capas 22-23 del LLM, la normalizacion final, `lm_head` y las capas MTP), manteniendo las capas 0-21, y fragmentar el backbone de lenguaje capa por capa (`language-0.safetensors` a `language-22.safetensors`) para reducir el pico de memoria en dispositivo. La cuantizacion es sensible a la precision: el codificador visual (98 modulos lineales, 24 bloques ViT mas el merger) va a 8-bit; los embeddings de tokens a 4-bit; de las capas 0-21 del LLM, 13 van a 8-bit (incluyendo todas las capas de atencion completa y las cinco capas de extraccion de caracteristicas) y 9 a 4-bit. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset en la informacion proporcionada.

## Capacidades

- *Grounding* 3D monocular: prediccion de cajas delimitadoras 3D metricas en el marco de camara OpenCV a partir de una imagen RGB.
- Deteccion con vocabulario abierto: acepta categorias arbitrarias como prompt.
- Expresiones de referencia libres: soporta descripciones en lenguaje natural y razonamiento sobre la escena.
- Prompts visuales 2D: puntos y cajas como entrada para localizar objetos.
- Salida dual: cajas 3D metricas y cajas 2D asociadas.
- Estimacion de intrinsecos de camara: cabeza dedicada que infiere `K` de la imagen cuando no se proporciona.
- Ejecucion offline en dispositivo: disenado para Apple Silicon e iPhone sin conexion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de *thinking*, vision o audio adicionales no disponibles.

## Casos de uso

- Robotica movil y navegacion: el modelo estima posiciones 3D metricas de objetos a partir de una sola camara monocular, lo que permite a un robot localizar obstaculos o puntos de interes sin calibracion explicita, usando la cabeza de camara para inferir `K`.
- Realidad aumentada en iPhone: al ejecutarse en iOS con un bundle de 2,08 GB, permite anclar objetos virtuales sobre objetos reales detectados y localizados en 3D, todo offline y en el propio dispositivo.
- Asistencia a personas con discapacidad visual: dado un prompt como "la taza sobre la mesa", el modelo devuelve la posicion 3D del objeto, util para generar indicaciones espaciales precisas.
- Inventario y manipulacion en almacenes: con prompts de categoria de vocabulario abierto, se detectan y localizan en 3D los productos de una estanteria desde una unica imagen, facilitando el calculo de poses de agarre.
- Automocion y ADAS de bajo coste: deteccion 3D de peatones y vehiculos con una sola camara, sin necesidad de LiDAR, aprovechando la estimacion de intrinsecos para camaras no calibradas.
- Analisis de escenas en macOS: procesamiento por lotes de imagenes en un Mac con Apple Silicon para extraer cajas 3D de objetos descritos por expresiones de referencia, integrable en flujos de trabajo de investigacion.
- Interaccion por voz y gestos en dispositivos: combinado con prompts visuales de puntos o cajas, permite seleccionar y localizar en 3D el objeto senalado por el usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio en disco: el bundle ocupa ~2,08 GB por plataforma (1,93 GiB, 31 archivos); el pico de memoria en ejecucion no esta disponible en la informacion proporcionada.
- GPU recomendadas: Apple Silicon (Mac con chip M-series) e iPhone; no se mencionan GPU NVIDIA ni CUDA en esta variante.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no aplica a GPU NVIDIA en esta variante MLX.
- Opciones de despliegue: runtime MLX 0.32.4 mediante la aplicacion WorldGround3D para Apple; no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de despliegue: el repositorio es una *private preview*; requiere autenticacion (`hf auth login`) y descarga del directorio de runtime correspondiente (`mac-runtime/` o `phone-runtime/`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldGround3D-2B-MLX | 2.000 M (backbone) | no disponible | Grounding 3D monocular | Apache-2.0 | MLX, Apple Silicon/iOS (private preview) |
| WorldGround3D-2B | 2.000 M (backbone) | no disponible | Grounding 3D monocular | Apache-2.0 | PyTorch BF16 |
| Qwen3.5-2B | 2.000 M | no disponible | Vision-language general | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse sobre datos visuales, puede heredar sesgos de representacion del dataset, que no se detalla.
- Riesgo de alucinacion: al ser un modelo de deteccion con vocabulario abierto, puede predecir cajas para categorias o expresiones que no correspondan a objetos reales en la imagen; requiere validacion en produccion.
- Limitacion de idioma: solo soporta ingles; las expresiones de referencia en otros idiomas no estan garantizadas.
- Limitacion de modalidad: solo acepta una unica imagen RGB; no soporta video ni multiples vistas de forma nativa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B y de los pesos originales.
- Estado del repositorio: es una *private preview* con 0 descargas y 0 likes; la disponibilidad publica y la estabilidad de la API no estan garantizadas.
- Dependencia de plataforma: el paquete MLX esta atado a Apple Silicon e iOS; no es portable a otros *hardware* sin reconversion.
- Precuantizado: los pesos vienen en perfil Q4-V8 fijo; no se documentan otras opciones de cuantizacion para esta variante.
- Rendimiento y precision numerica: la cuantizacion mixta 4-bit/8-bit puede degradar la precision de las cajas 3D frente al modelo original en BF16; no se aportan metricas que lo cuantifiquen.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/VCLab-PolyU/WorldGround3D-2B-MLX
- Modelo base (PyTorch BF16): https://huggingface.co/VCLab-PolyU/WorldGround3D-2B
- Pagina del proyecto: https://polyu-vclab.github.io/WorldGround3D-page/
- Demo online: https://huggingface.co/spaces/VCLab-PolyU/WorldGround3D
- Benchmark: https://huggingface.co/datasets/VCLab-PolyU/WorldGround3D-Bench
- Backbone VLM base: https://huggingface.co/Qwen/Qwen3.5-2B
- README en chino: https://huggingface.co/VCLab-PolyU/WorldGround3D-2B-MLX/blob/main/README_zh.md
