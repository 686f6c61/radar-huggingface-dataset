# shiwano/depth-anything-gguf

## Resumen

`shiwano/depth-anything-gguf` es un repositorio de pesos cuantizados en formato GGUF/GGML que empaqueta los modelos de estimacion de profundidad monocular Depth Anything V2 Small y Depth Anything 3 Small/Base para su ejecucion con `imaging.cpp`, el runtime de inferencia de imagenes del mismo autor. Publicado el 20 de diciembre de 2026, el repositorio permite ejecutar estimacion de profundidad, reconstruccion de camara y reconstruccion de video sin depender de PyTorch ni de CUDA, algo relevante para pipelines ligeros en CPU o entornos embebidos.

Los artefactos disponibles incluyen cinco ficheros: `depth-anything-v2-vits-f16` (48,4 MiB), `depth-anything-3-small-f16` (51,1 MiB), `depth-anything-3-small-video-f32` (99,9 MiB) y `-video-f16` (51,1 MiB), y `depth-anything-3-base-f16` (198,8 MiB). El repositorio declara 103.012.196 parametros totales en los metadatos del Hub, con un tamano total de 0,5 GB.

El valor practico reside en que Depth Anything 3 no solo estima profundidad: produce puntos 3D en espacio de camara, confianza por pixel e intrinsecos de camara, y la variante de video anade extrinsicos world-to-camera y reconstruccion por ventanas. Todo bajo licencia Apache 2.0 y con los checkpoints originales de `depth-anything` documentados con hashes SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de vision tipo transformer para estimacion de profundidad monocular (Depth Anything V2 ViT-S y Depth Anything 3 Small/Base); arquitecturas GGUF declaradas: `depth-anything-v2-vits`, `depth-anything-3-small`, `depth-anything-3-small-video`, `depth-anything-3-base` |
| Parametros totales | 103.012.196 (metadatos del Hub; corresponden a la variante Base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | F16 y F32 exclusivamente (no se distribuyen Q4/Q5/Q8) |
| Idiomas soportados | no disponible (modelo de imagen; no aplica de forma directa) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF / GGML, con `imaging.cpp` como unico runtime documentado |

## Arquitectura y entrenamiento

El repositorio agrupa conversiones de tres checkpoints originales: `depth-anything/Depth-Anything-V2-Small` (fichero `depth_anything_v2_vits.pth`, commit `03876f8`), `depth-anything/DA3-SMALL` y `depth-anything/DA3-BASE` (ambos `model.safetensors`, commits `e08cab6` y `f4a6c9b`). La conversion se realiza mediante los scripts `scripts/convert/depth_anything2.py` y `scripts/convert/depth_anything3.py` del repositorio `imaging.cpp` del autor.

Las comprobaciones de tolerancia son de las conversiones a F16: los pesos lineales y de convolucion se almacenan en F16, mientras que sesgos, parametros de normalizacion y embeddings posicionales permanecen en F32. El fichero F32 de video conserva todos los pesos en F32. Las conversiones de DA3 omiten el codificador de camara y la cabeza de rayos; solo la variante `small-video` conserva las proyecciones de traslacion y rotacion de `CameraDec`.

No se documenta informacion sobre el entrenamiento de los modelos originales en la model card: ni numero de tokens, ni composicion del dataset, ni si hubo alineacion por RLHF/DPO. La model card se limita a referenciar los papers de Depth Anything V2 (arXiv:2406.09414) y Depth Anything 3 (arXiv:2511.10647).

## Capacidades

- **Estimacion de profundidad monocular**: Depth Anything V2 Small predice profundidad inversa relativa (valores mayores implican superficies mas cercanas); DA3 predice profundidad relativa Z (valores mayores implican superficies mas lejanas).
- **Puntos 3D en espacio de camara**: DA3 genera nubes de puntos por pixel con una escala desconocida compartida con la profundidad.
- **Mapas de confianza**: DA3 emite una estimacion de confianza por pixel junto a la profundidad.
- **Intrinsecos de camara**: DA3 estima los parametros intrinsecos a partir de una sola imagen o de una secuencia.
- **Reconstruccion de video**: la variante `depth-anything-3-small-video` procesa secuencias y devuelve, por fotograma, profundidad Z relativa, puntos en coordenadas mundo, intrinsecos y extrinsicos world-to-camera, en ficheros NumPy float32.
- **Marco de referencia del mundo**: la primera camara define el sistema de coordenadas del mundo en la reconstruccion de video.
- **Ejecucion sin GPU obligatoria**: al ser GGUF/GGML sobre `imaging.cpp`, es posible ejecutar en CPU.
- **No soporta**: generacion de texto, tool calling, razonamiento de multiples pasos, agentes ni capacidades conversacionales. No hay modo thinking ni entrada de audio.

## Casos de uso

- **Generacion de mapas de profundidad para postprocesado de imagen**: usar `depth-anything-v2-vits-f16.gguf` con `imaging-cli -m ... -i input.png -o output` para producir un mapa de profundidad inversa que alimente desenfoque de fondo artificial, reiluminacion o composicion. Es adecuado por su tamano reducido (48,4 MiB) y su ejecucion en CPU.
- **Reconstruccion de escena desde un fotograma unico**: emplear `depth-anything-3-base-f16.gguf` para obtener profundidad Z, puntos 3D en espacio de camara e intrinsecos a partir de una imagen, util en fotogrametria rapida o prototipado de escena 3D.
- **Pipelines de video con movimiento de camara**: ejecutar `depth-anything-3-small-video-f32.gguf` con `--reconstruct --window 4` sobre un plano de video para obtener extrinsicos world-to-camera y nubes de puntos alineadas, aprovechables en seguimiento de camara o generacion de vistas.
- **Procesamiento de imagen en entornos embebidos o sin CUDA**: al distribuirse en GGML y ejecutarse con `imaging.cpp`, permite estimacion de profundidad en maquinas sin GPU dedicada o en contenedores ligeros, donde instalar PyTorch resulta excesivo.
- **Previsualizacion rapida en herramientas de arte y VFX**: el modelo de 48-51 MiB se integra en flujos interactivos donde el tiempo de arranque importa mas que la precision maxima; basta un binario `imaging-cli`.
- **Validacion de dependencias de rasterizado y oclusion**: la salida de profundidad Z relativa de DA3 permite calcular oclusiones y ordenar capas en compositores 2D sin un motor 3D completo.
- **Docencia y prototipado de vision por computador**: el repositorio documenta los checkpoints fuente, los commits y los SHA-256, lo que facilita reproducir la conversion y estudiar el flujo completo desde pesos originales hasta un fichero GGUF ejecutable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de profundidad (AbsRel, delta1, RMSE) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no publicada por el autor. Como referencia por tamano de fichero, los modelos F16 de 48-51 MiB son compatibles con cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo Base F16 (198,8 MiB) y la variante de video F32 (99,9 MiB) requieren algo mas, pero el autor no documenta cifras concretas.
- **GPU recomendadas**: no disponible. El runtime `imaging.cpp` es un CLI C/C++ orientado a GGML; la model card no menciona requisitos de GPU ni soporte CUDA explicito.
- **Compatibilidad con GPU de consumo**: por tamano de peso, los artefactos caben ampliamente en cualquier GPU de consumo (por ejemplo, RTX 3060 o superiores), aunque no hay confirmacion de aceleracion por GPU en la documentacion.
- **Opciones de despliegue**: `imaging.cpp` (CLI `imaging-cli`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y estos modelos de vision no encajan con esos runtimes.
- **Latencia y throughput**: no disponibles. La model card solo indica que para video se recomienda F32 y que F16 reduce el tamano de descarga y el uso de memoria, y que el build debe incluir soporte de video DA3, `ffmpeg` y `ffprobe`.
- **Requisitos de video**: `ffmpeg` y `ffprobe` presentes en el sistema, y ejecucion una vez por plano.
- **Memoria en disco**: el repositorio completo ocupa 0,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shiwano/depth-anything-gguf` (este repo) | 103.012.196 (metadatos del Hub, variante Base) | Imagen unica o secuencia de video | Profundidad relativa, puntos 3D, confianza, intrinsecos, extrinsicos (DA3 video) | Apache 2.0 | GGUF/GGML via `imaging.cpp` |
| `depth-anything/Depth-Anything-V2-Small` | no disponible en la informacion | Imagen unica | Profundidad inversa relativa | Apache 2.0 (segun la model card) | `.pth` (PyTorch) |
| `depth-anything/DA3-SMALL` | no disponible en la informacion | Imagen o multi-vista | Profundidad Z, puntos, confianza, intrinsecos | Apache 2.0 (segun la model card) | `model.safetensors` |
| `depth-anything/DA3-BASE` | no disponible en la informacion | Imagen o multi-vista | Profundidad Z, puntos, confianza, intrinsecos | Apache 2.0 (segun la model card) | `model.safetensors` |

No se dispone de benchmarks comparativos ni de datos de parametros de los checkpoints originales en la informacion proporcionada.

## Limitaciones y advertencias

- **Escala de profundidad relativa**: Depth Anything V2 produce profundidad inversa relativa; DA3 produce profundidad Z relativa. La profundidad y los puntos comparten una escala desconocida, por lo que no sirven directamente como medidas metricas absolutas.
- **Deriva de escala en video**: la model card advierte de que la escala es relativa y puede derivar entre ventanas de reconstruccion. El marco del mundo lo fija la primera camara.
- **Componentes omitidos en las conversiones DA3**: se eliminan el codificador de camara y la cabeza de rayos, y solo la variante de video conserva la parte de `CameraDec`. El fichero DA3 de imagen unica no devuelve extrinsicos de camara.
- **Precision reducida en F16**: los pesos lineales y de convolucion pasan a F16 mientras que sesgos, normalizacion y embeddings posicionales se mantienen en F32; para video se recomienda explicitamente F32, lo que induce un posible compromiso entre fidelidad y tamano.
- **Dependencia de un runtime especifico**: la model card solo documenta `imaging.cpp`; no se garantiza compatibilidad con otros motores GGML/GGUF como llama.cpp, y los nombres de arquitectura GGUF son propios (`depth-anything-v2-vits`, `depth-anything-3-base`, etc.).
- **Requisitos externos para video**: especializacion de build con soporte DA3, `ffmpeg` y `ffprobe`, y ejecucion por plano.
- **Sin informacion sobre sesgos**: no se documentan sesgos, dominios de fallo ni comportamiento con imagenes fuera de distribucion.
- **Licencia**: otros parametros y puntos de la model card indican Apache 2.0 sobre los pesos upstream; conviene revisar los `LICENSE` de cada checkpoint `depth-anything` antes de uso comercial.
- **Ausencia de benchmarks**: no hay metricas publicadas que permitan verificar la fidelidad de las conversiones frente a los pesos originales.
- **Riesgo de alucinacion**: no hay modelo generativo de texto, pero la estimacion de profundidad puede producir artefactos plausibles pero incorrectos en superficies reflectantes, transparentes o texturas repetidas; no se documenta comportamiento concreto en estos casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiwano/depth-anything-gguf
- Runtime `imaging.cpp`: https://github.com/shiwano/imaging.cpp
- Build de referencia usado para V2: https://github.com/shiwano/imaging.cpp/tree/04394cdda748569b0c7faf068f4b644b5ac2e570
- Guia de modelo DA3 en `imaging.cpp`: https://github.com/shiwano/imaging.cpp/blob/main/docs/models/depth_anything3.md
- Checkpoint `depth-anything/Depth-Anything-V2-Small` (commit `03876f8`): https://huggingface.co/depth-anything/Depth-Anything-V2-Small/tree/03876f8651c73a60fe4c2c48294e09fcb6838fcf
- Checkpoint `depth-anything/DA3-SMALL` (commit `e08cab6`): https://huggingface.co/depth-anything/DA3-SMALL/tree/e08cab65ca0ec38e7826075418411ab90cab4da3
- Checkpoint `depth-anything/DA3-BASE` (commit `f4a6c9b`): https://huggingface.co/depth-anything/DA3-BASE/tree/f4a6c9b3c95e41c82048423d3493a81ec3fa810e
- `CameraDec` en el repositorio DA3: https://github.com/ByteDance-Seed/Depth-Anything-3/blob/3d835ec1a5802d64a8b8b15f817a1ab54809bfe4/src/depth_anything_3/model/cam_dec.py
- Paper Depth Anything V2: https://arxiv.org/abs/2406.09414
- Paper Depth Anything 3: https://arxiv.org/abs/2511.10647
