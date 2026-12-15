# taylor-geospatial/earthinr-zoo

## Resumen

NeuralFTW Model Zoo (`taylor-geospatial/earthinr-zoo`) es un repositorio que empaqueta 29 codificadores de localizacion (location encoders) geoespaciales en formato `safetensors` y grafos ONNX con batch dinamico, listos para usarse con la libreria `neuralftw`. El autor es `taylor-geospatial` y su proposito es ofrecer una coleccion unificada de modelos que transforman coordenadas geograficas `(lon, lat)` en WGS84 (`EPSG:4326`) a embeddings vectoriales, sin dependencias de `transformers`, `timm`, `open_clip_torch`, `geoclip` ni `rshf`.

El repositorio elimina todos los componentes que no son el codificador de localizacion (encoders de satelite, vision, audio y texto, cabezas de clasificacion, decoders de tarea y wrappers legacy `.pth`/`.ckpt`), de modo que cada modelo carga directamente en PyTorch puro o se ejecuta en `onnxruntime`. Incluye 27 modelos espaciales con variantes cuantizadas (FP16, INT8 e INT4) y exportaciones ONNX verificadas frente a PyTorch para tamanos de batch `B = 1, 7, 32`. El repositorio ocupa 16,1 GB.

La relevancia actual radica en que los location encoders son la base de tareas de observacion de la Tierra, retrieval geografico y modelos de especies o clima; este zoo agrupa implementaciones de SatCLIP, GeoCLIP, SINR, SLED y MIND bajo una interfaz comun de coordenadas, con licencias mixtas por modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificadores de localizacion: `satclip` (6 modelos), `geoclip` (4 modelos), `sinr`, `MIND` y otros (29 modelos en total) |
| Parametros totales | No disponible de forma agregada; por modelo, los `.safetensors` van de 1,70 MiB a 216,5 MiB (MIND fp16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija `(batch, 2)` de coordenadas) |
| Tipos de cuantizacion | FP32, FP16 (hidden-only), INT8 (`MatMulNBits`, `block_size=128`), INT4 (`MatMulNBits`, `block_size=32`) |
| Idiomas soportados | No disponible (modelo numerico geoespacial, sin procesamiento de lenguaje) |
| Licencia | Mixta por modelo (`mixed-per-model-licenses`): MIT, Apache-2.0 y otros; ver tabla del repositorio |
| Formato de pesos | `safetensors`, ONNX (opset 17/18) y sidecar `.onnx.data` para modelos > 2 GiB |

Dimensiones de embedding por modelo: `satclip-*` = 256; `geoclip` y `taxabind` = 512; `sled-*` = 768; `sinr` = 256; `MIND` = 3072 (pooled) / 64 (head).

## Arquitectura y entrenamiento

El zoo agrupa codificadores de localizacion de tipo implicit neural representation (INR) y redes de coordenadas. Cada modelo recibe coordenadas `(lon, lat)` en grados WGS84 con forma `(batch, 2)` en float32 y devuelve un embedding de dimension fija. Los modelos `satclip` derivan de SatCLIP (Microsoft), los `geoclip` y `taxabind` de GeoCLIP (MVRL), `sinr` de SINR (MVRL) y `sled-*` de SLED (geohai); MIND se aloja en su repositorio canonico `taylor-geospatial/MIND` con `embed_dim=3072` pooled y cabeza de 64.

No se dispone de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada. La innovacion tecnica destacable del repositorio es el reempaquetado: exportacion reproducible a ONNX con batch dinamico (`scripts/export_onnx.py`), cuantizacion FP16/INT8/INT4, verificacion numerica frente a PyTorch en `B = 1, 7, 32` y eliminacion de dependencias pesadas para despliegue ligero.

## Capacidades

- Codificacion de coordenadas geograficas `(lon, lat)` en embeddings vectoriales de dimension 256, 512, 768 o 3072 segun modelo.
- Manejo interno de intercambio de orden `(lat, lon)` a `(lon, lat)` segun la convencion nativa de cada modelo.
- Inferencia con batch dinamico en ONNX (`B = 1, 7, 32` verificados).
- Ejecucion en PyTorch puro con `safetensors` o en `onnxruntime` sin dependencias de `transformers`, `timm`, `open_clip_torch`, `geoclip` ni `rshf`.
- Variantes cuantizadas INT8 e INT4 para despliegue con menor huella de memoria.
- Demo interactiva en navegador con WebGPU.
- No soporta generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes: es un codificador numerico geoespacial.

## Casos de uso

- Retrieval geografico de imagenes de satelite: se codifica la ubicacion de cada imagen con un modelo `satclip` o `geoclip` y se compara el embedding de una consulta contra una base de datos vectorial para recuperar las ubicaciones mas similares.
- Clasificacion de especies por ubicacion: los modelos `taxabind`, `sinr` y `geoclip` producen embeddings de coordenadas que alimentan cabezas de clasificacion de especies o habitats en pipelines de biodiversidad.
- Modelado climatico y ambiental: los embeddings de localizacion sirven como features de entrada para modelos de temperatura, precipitacion o cobertura vegetal en funcion de la posicion.
- Integracion en pipelines de observacion de la Tierra: al ejecutarse en `onnxruntime` con batch dinamico, el codificador se inserta como capa previa a decoders de tarea en sistemas de produccion sin arrastrar dependencias de vision.
- Despliegue en el navegador: la demo WebGPU y los grafos ONNX permiten codificar coordenadas en cliente para aplicaciones interactivas de mapas y analisis geoespacial.
- Sistemas de recomendacion basados en ubicacion: los embeddings de 256 a 3072 dimensiones permiten calcular similitud entre puntos geograficos para sugerir lugares, rutas o recursos cercanos.
- Investigacion reproducible: el zoo unifica 29 implementaciones bajo una interfaz comun de coordenadas, lo que facilita comparativas entre arquitecturas (SatCLIP, GeoCLIP, SINR, SLED, MIND) sobre el mismo dataset CoordBench.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor enlaza un leaderboard interactivo CoordBench (60 datasets x 40 configuraciones x 12 splits) en `https://research.taylorgeospatial.org/neuralftw/`, pero no se incluyen cifras concretas en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos `.safetensors` van de 1,70 MiB a 216,5 MiB (MIND fp16), y las variantes ONNX cuantizadas de MIND ocupan 69,46 MiB (INT4) y 112,49 MiB (INT8). Cualquier GPU consumer moderna es suficiente.
- GPU recomendadas: no se requieren GPU de datacenter; funcionan en CPU via `onnxruntime` y en GPUs consumer (RTX 3060, RTX 4090, etc.).
- Cabe en consumer GPU: si, con amplio margen; incluso en CPU.
- Opciones de despliegue: PyTorch + `safetensors`, `onnxruntime` (CPU/GPU), WebGPU en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Embedding | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralFTW Zoo (`earthinr-zoo`) | Zoo de 29 location encoders | 256-3072 | safetensors, ONNX | Mixta por modelo | Hugging Face |
| `microsoft/SatCLIP-ViT16-L40` | Location encoder SatCLIP | 256 | safetensors | MIT | Hugging Face |
| `MVRL/geoclip-location-encoder` | Location encoder GeoCLIP | 512 | safetensors | MIT | Hugging Face |
| `taylor-geospatial/MIND` | Location encoder MIND | 3072 | safetensors, ONNX | MIT | Hugging Face |

La ventaja del zoo frente a los repositorios individuales es la interfaz unificada de coordenadas WGS84, las exportaciones ONNX con batch dinamico y las variantes cuantizadas; los modelos originales ofrecen pesos sin cuantizar y con dependencias especificas de cada autor.

## Limitaciones y advertencias

- Licencias mixtas por modelo: es necesario revisar la licencia de cada checkpoint antes de uso comercial; `CSP` (`csp-inat`, `csp-fmow`) no tiene archivo de licencia en su repositorio upstream (`gengchenmai/csp`).
- `RANGE` y `RANGE+` estan excluidos del zoo por ser bases de datos de retrieval y no codificadores de localizacion independientes.
- Los modelos solo procesan coordenadas; no incluyen encoders de imagen, texto o audio, por lo que no sirven para tareas de vision o lenguaje por si solos.
- Los modelos MIND en precision completa permanecen en su repositorio canonico; en este zoo solo estan las exportaciones cuantizadas.
- Riesgo de sesgo geografico: los location encoders heredan los sesgos de sus datos de entrenamiento (distribucion de imagenes de satelite, cobertura desigual de regiones).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los embeddings pueden producir similitudes poco fiables en regiones con poca cobertura de entrenamiento.
- Los modelos `nerf-earth-n10` en FP32/FP16 requieren sidecar `.onnx.data` por el limite de 2 GiB de protobuf; las variantes INT8/INT4 son archivos unicos.
- No se proporcionan datos de entrenamiento ni benchmarks en la model card; la evaluacion debe hacerse con el leaderboard CoordBench enlazado.

## Enlaces

- Hugging Face: https://huggingface.co/taylor-geospatial/earthinr-zoo
- GitHub: https://github.com/taylor-geospatial/neuralftw
- PyPI: https://pypi.org/project/neuralftw/
- Leaderboard CoordBench: https://research.taylorgeospatial.org/neuralftw/
- Demo WebGPU: https://research.taylorgeospatial.org/neuralftw/demo.html
- Dataset CoordBench: https://huggingface.co/datasets/taylor-geospatial/CoordBench
- Repositorio MIND: https://huggingface.co/taylor-geospatial/MIND
- SatCLIP: https://huggingface.co/microsoft/SatCLIP-ViT16-L40
- GeoCLIP: https://huggingface.co/MVRL/geoclip-location-encoder
- SLED: https://huggingface.co/geohai/sled-s1-s2-ls
- SINR: https://huggingface.co/MVRL/sinr-location-encoder-1000-cls
