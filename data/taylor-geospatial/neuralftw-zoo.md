# taylor-geospatial/neuralftw-zoo

## Resumen

NeuralFTW Model Zoo es un repositorio de 29 codificadores de localización geográfica (location encoders) empaquetados para la librería NeuralFTW, desarrollada por taylor-geospatial. No es un modelo de lenguaje generativo, sino una colección de modelos que transforman coordenadas geográficas `(lon, lat)` en WGS84 en vectores de embedding de dimensión variable (256, 512, 768 o 3072), útiles como componente de entrada en pipelines de observación de la Tierra, visión por satélite y clasificación de especies.

El repositorio reempaqueta pesos procedentes de fuentes como SatCLIP (Microsoft), GeoCLIP (MVRL), SLED (geohai), SINR, MIND, CSP y NeRF-Earth, eliminando todos los componentes no relacionados con la localización (encoders de visión, audio, texto, cabezas de clasificación y wrappers legacy). Cada modelo se distribuye en `safetensors` y en grafos ONNX dinámicos con variantes cuantizadas FP16, INT8 e INT4, lo que permite ejecución standalone en `onnxruntime` sin dependencias de `transformers`, `timm` ni `open_clip_torch`.

Su relevancia radica en que unifica 29 modelos geospaciales bajo una interfaz común de coordenadas y ofrece una benchmark propia, CoordBench (60 datasets × 40 configuraciones × 12 splits), además de una demo WebGPU en navegador. El tamaño total del repositorio es de 16,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diversas: `satclip`, `geoclip`, `sinr`, `csp`, `mind`, `nerf-earth` (codificadores de localización, no transformers generativos) |
| Parametros totales | No disponible de forma agregada; los checkpoints individuales oscilan entre 1,70 MiB y ~216,5 MiB (MIND fp16) |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No aplica (entrada: tensor `(batch, 2)` de coordenadas) |
| Tipos de cuantizacion | FP32, FP16 (hidden-only mixto), INT8 (`MatMulNBits`, `block_size=128`), INT4 (`MatMulNBits`, `block_size=32`) |
| Idiomas soportados | No disponible (modelos geoespaciales, no linguisticos) |
| Licencia | Mixta por modelo (`mixed-per-model-licenses`): MIT, Apache-2.0 y modelos sin licencia explícita (CSP) |
| Formato de pesos | `safetensors`, ONNX (opset 17/18), con sidecar `.onnx.data` en modelos > 2 GiB |
| Dimension de embedding | 256, 512, 768 o 3072 según modelo |
| Entrada espacial | `(lon, lat)` en grados WGS84 (`EPSG:4326`, orden GeoJSON), float32 |
| Entrada temporal | Time-invariant en todos los modelos listados |
| Tamano del repositorio | 16,1 GB |
| Numero de modelos | 29 |

## Arquitectura y entrenamiento

Los modelos del zoo no comparten una única arquitectura: cada uno proviene de un repositorio upstream distinto y conserva su diseño original. Los grupos identificables son `satclip` (6 variantes ViT16/ResNet18/ResNet50 con dos niveles de longitud de entrenamiento, L10 y L40), `geoclip` (GeoCLIP, TaxaBind, SLED S1-S2-LS y SLED S2-LS), `sinr`, `csp` (CSP-iNat y CSP-FMoW), `mind` y `nerf-earth-n10`. Todos son codificadores de localización que proyectan coordenadas a un espacio de embedding; no incluyen decodificadores ni cabezas de tarea.

El reempaquetado elimina encoders de satélite/visión, audio, texto, cabezas de clasificación de especies, decodificadores de tarea y wrappers legacy en pickle (`.pth`/`.ckpt`). Los grafos ONNX se verifican frente a PyTorch con `onnxruntime` en lotes `B = 1, 7, 32`, y las variantes cuantizadas usan `MatMulNBits` para INT8 e INT4. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no son aplicables ni están disponibles para estos modelos. Los papers de referencia citados en las etiquetas son arXiv:2311.17179, 2309.16020, 2306.02564, 2504.05089, 2503.16683, 2608.06612, 2607.29527, 2305.01118, 2606.08046, 2410.10931, 2507.10473 y 2507.10403.

## Capacidades

- Codificación de coordenadas geográficas `(lon, lat)` a embeddings de dimensión fija (256, 512, 768 o 3072).
- Manejo interno de intercambio de orden `(lat, lon)` nativo cuando el modelo upstream lo requiere.
- Inferencia con lotes dinámicos en ONNX (`B = 1, 7, 32` verificados).
- Ejecución standalone en `onnxruntime` sin dependencias de `transformers`, `timm`, `open_clip_torch`, `geoclip` ni `rshf`.
- Carga directa en PyTorch puro mediante `safetensors`.
- Variantes cuantizadas FP16, INT8 e INT4 para despliegue con menor huella de memoria.
- Demo interactiva en navegador con WebGPU.
- Evaluación reproducible mediante CoordBench (60 datasets, 40 configuraciones, 12 splits).
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües: es un componente de representación espacial.

## Casos de uso

- Emparejamiento de imágenes satelitales con ubicación: usar los embeddings de SatCLIP o GeoCLIP como vector de consulta para recuperar la coordenada probable de una imagen o, inversamente, recuperar imágenes candidatas dada una coordenada, integrándolo en un índice vectorial.
- Clasificación de especies con contexto geográfico: combinar el embedding de localización de TaxaBind o CSP con características visuales para mejorar la predicción de especies en modelos de biodiversidad.
- Modelado de variables ambientales por ubicación: alimentar un modelo posterior (clima, cobertura vegetal, riesgo de incendio) con el embedding de coordenadas como feature adicional en lugar de usar latitud y longitud crudas.
- Enriquecimiento de datasets tabulares geoespaciales: añadir columnas de embedding de localización a registros con coordenadas para tareas de regresión o clustering espacial.
- Despliegue en edge o navegador: exportar las variantes ONNX INT8/INT4 (por ejemplo, `mind/model_int4_bs32.onnx`, 69,46 MiB) para inferencia de baja latencia en dispositivos con recursos limitados o en WebGPU.
- Evaluación comparativa de codificadores de localización: emplear CoordBench para seleccionar el codificador adecuado por tarea y resolución antes de integrarlo en producción.
- Sistemas de geolocalización asistida: usar el embedding de coordenadas como señal auxiliar en pipelines de georreferenciación de imágenes o metadatos.
- Investigación en representaciones implícitas neuronales: los modelos `nerf-earth-n10` permiten experimentar con representaciones de la Tierra basadas en coordenadas con grafos ONNX listos para usar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de CoordBench (60 datasets × 40 configuraciones × 12 splits) y un leaderboard interactivo, pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: muy baja para los checkpoints individuales; los `safetensors` oscilan entre 1,70 MiB y ~216,5 MiB (MIND fp16), y los ONNX entre 2,04 MiB y ~453 MB (MIND fp32). Las variantes INT4/INT8 reducen aún más la huella (por ejemplo, MIND INT4: 69,46 MiB; INT8: 112,49 MiB).
- GPU recomendadas: cualquier GPU con soporte de `onnxruntime` o PyTorch; no se requiere A100 ni H100. Una GPU consumer (RTX 4090, RTX 3060 o incluso iGPU) es suficiente para todos los modelos del zoo.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU y en navegador vía WebGPU.
- Opciones de despliegue: `onnxruntime` (recomendado para los grafos ONNX), PyTorch puro con `safetensors`, y la librería `neuralftw` (`pip install neuralftw`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de embedding | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `satclip-vit16-l40` (en este zoo) | SatCLIP | 256 | `(lon, lat)` | MIT | Incluido en el zoo y en `microsoft/SatCLIP-ViT16-L40` |
| `satclip-vit16-l10` (en este zoo) | SatCLIP | 256 | `(lon, lat)` | MIT | Incluido en el zoo y en `microsoft/SatCLIP-ViT16-L10` |
| `geoclip` (en este zoo) | GeoCLIP | 512 | `(lon, lat)` | MIT | Incluido en el zoo y en `MVRL/geoclip-location-encoder` |
| `sinr` (en este zoo) | SINR | 256 | `(lon, lat)` | No disponible | Incluido en el zoo y en `MVRL/sinr-location-encoder-1000-cls` |
| `mind` | MIND | 3072 (pooled) / 64 (head) | `(lon, lat)` | MIT | `taylor-geospatial/MIND` (fp16 216,5 MiB) y variantes ONNX en este zoo |
| `sled-s1-s2-ls` (en este zoo) | GeoCLIP/SLED | 768 | `(lon, lat)` | Apache-2.0 | Incluido en el zoo y en `geohai/sled-s1-s2-ls` |

La comparativa entre modelos del mismo zoo se reduce a dimensión de embedding, tamaño de checkpoint y licencia; no hay datos de rendimiento comparativo disponibles en la información proporcionada. Frente a modelos de lenguaje de tamaño similar, estos codificadores no son comparables en tarea ni en métricas.

## Limitaciones y advertencias

- Licencias mixtas por modelo: aunque la mayoría son MIT o Apache-2.0, los modelos CSP (`csp-inat`, `csp-fmow`) no tienen archivo de licencia en su repositorio upstream (`gengchenmai/csp`), lo que introduce incertidumbre para uso comercial.
- Los modelos RANGE y RANGE+ están excluidos del zoo porque son bases de datos de recuperación, no codificadores de localización standalone.
- Los modelos son time-invariant: no capturan variación temporal, lo que limita su uso en tareas que dependan de la fecha.
- La entrada debe ser `(lon, lat)` en WGS84 (`EPSG:4326`, orden GeoJSON); un orden incorrecto o un sistema de coordenadas distinto produce embeddings inválidos sin aviso.
- No son modelos generativos: no producen texto, código ni respuestas; no soportan tool calling ni agentes.
- Los grafos ONNX con pesos > 2 GiB requieren sidecar `.onnx.data` (limitación de protobuf), lo que complica el empaquetado en algunos entornos.
- No se dispone de cifras de benchmarks en la información proporcionada, por lo que la selección entre modelos del zoo debe basarse en CoordBench o en evaluación propia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- El tamaño total de 16,1 GB implica que descargar el zoo completo no es práctico para la mayoría de despliegues; conviene descargar solo los modelos necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taylor-geospatial/neuralftw-zoo
- GitHub: https://github.com/taylor-geospatial/neuralftw
- PyPI: https://pypi.org/project/neuralftw/
- Leaderboard CoordBench: https://research.taylorgeospatial.org/neuralftw/
- Demo WebGPU: https://research.taylorgeospatial.org/neuralftw/demo.html
- Dataset CoordBench: https://huggingface.co/datasets/taylor-geospatial/CoordBench
- MIND (repo canónico): https://huggingface.co/taylor-geospatial/MIND
- SatCLIP ViT16-L40: https://huggingface.co/microsoft/SatCLIP-ViT16-L40
- SatCLIP ViT16-L10: https://huggingface.co/microsoft/SatCLIP-ViT16-L10
- SatCLIP ResNet18-L40: https://huggingface.co/microsoft/SatCLIP-ResNet18-L40
- SatCLIP ResNet18-L10: https://huggingface.co/microsoft/SatCLIP-ResNet18-L10
- SatCLIP ResNet50-L40: https://huggingface.co/microsoft/SatCLIP-ResNet50-L40
- SatCLIP ResNet50-L10: https://huggingface.co/microsoft/SatCLIP-ResNet50-L10
- GeoCLIP location encoder: https://huggingface.co/MVRL/geoclip-location-encoder
- TaxaBind / ecogeo: https://huggingface.co/MVRL/ecogeo
- SLED S1-S2-LS: https://huggingface.co/geohai/sled-s1-s2-ls
- SLED S2-LS: https://huggingface.co/geohai/sled-s2-ls
- SINR location encoder: https://huggingface.co/MVRL/sinr-location-encoder-1000-cls
- CSP (upstream sin licencia): https://github.com/gengchenmai/csp
- Papers citados en etiquetas: arXiv:2311.17179, arXiv:2309.16020, arXiv:2306.02564, arXiv:2504.05089, arXiv:2503.16683, arXiv:2608.06612, arXiv:2607.29527, arXiv:2305.01118, arXiv:2606.08046, arXiv:2410.10931, arXiv:2507.10473, arXiv:2507.10403
