# ruisv/bcdl-depth-anything-v2

## Resumen

`ruisv/bcdl-depth-anything-v2` es un artefacto compilado (`.hbm`) de Depth Anything V2 Small (ViT-S/14 + DPT) para las placas D-Robotics RDK S100 y S100P, publicado por el usuario ruisv y pensado para ejecutarse en la BPU (unidad de procesamiento neuronal) del SoC con el runtime BCDL. No es un modelo en formato estándar (safetensors, GGUF u ONNX), sino un binario cuantizado listo para cargar, sin necesidad de exportar a ONNX, calibrar ni invocar `hb_compile`.

Resuelve un problema muy concreto de despliegue en borde: llevar un estimador de profundidad monocular de calidad a una placa embebida con acelerador NPU, con latencias de decenas de milisegundos y una licencia permisiva. Según las mediciones del autor en una S100P, el build alcanza 33,7 ms por inferencia (29,7 FPS) con AbsRel 0,024 y δ1 0,994 frente al modelo en coma flotante, aproximadamente tres veces más rápido que el `depth_any.hbm` del zoo del fabricante (103,8 ms, 9,6 FPS).

El interés actual radica en que demuestra una cadena de conversión reproducible (receta pública en `bcdl-model-zoo`) y en que la cadena de licencias se verificó para uso comercial, algo poco habitual en artefactos cuantizados derivados de modelos de profundidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/14 (backbone) + DPT (cabeza de decodificación), Depth Anything V2 Small |
| Parametros totales | no disponible en la información proporcionada (corresponde al tamaño Small de Depth Anything V2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 686x518 RGB) |
| Tipos de cuantizacion | int16 con int8 en las capas lineales del ViT, las entradas de atención y el cuello DPT; int16 en el resto; calibración max |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hbm` (binario compilado para BPU, OpenExplorer 3.7.0, target nash-m); 97,3 MB |

## Arquitectura y entrenamiento

El modelo subyacente es Depth Anything V2 Small, un estimador de profundidad monocular que combina un Vision Transformer ViT-S/14 como encoder con una cabeza DPT que reconstruye el mapa de profundidad a resolución de entrada. La entrada es una imagen RGB de 686x518 normalizada con media y desviación estándar de ImageNet, en formato NCHW float32; la salida es profundidad inversa relativa (valores mayores indican mayor cercanía), definida solo hasta una escala y un desplazamiento desconocidos por imagen.

El artefacto publicado no entrena el modelo: parte de la exportación ONNX de `fabio-sim/Depth-Anything-ONNX` y la compila para la BPU nash-m del S100 con OpenExplorer 3.7.0. Las decisiones de cuantización son destacables: se aplica int8 a las capas lineales del ViT, a las entradas de atención y al cuello DPT, manteniendo int16 en el resto, lo que resulta aproximadamente un cuarto más rápido que un build todo int16 del mismo grafo. La calibración usa max en lugar de percentil porque la calibración por percentil del fabricante recorta el class token (el mayor de 1814 tokens, un attention sink) a una quinta parte de su valor desde el bloque 3, sesgando los mapas de atención. Además, se fuerza entrada int8 en todos los Resize porque OpenExplorer 3.7.0 ejecuta en CPU los Resize int16 grandes; solo el Resize a resolución completa de la cabeza DPT costaría 248 ms en CPU. La calibración se realizó sobre 200 imágenes (130 de nuScenes y KITTI, 70 de Open Images V7 indoor).

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB de 686x518.
- Salida de profundidad inversa relativa normalizable a [0, 1] mediante `DepthEstimator`; el rango crudo queda accesible en `dm.vmin` y `dm.vmax`.
- Ejecución íntegra en BPU (sin fallback a CPU en el grafo), con pre y postprocesado en CPU a cargo del usuario.
- Integración con el runtime BCDL (C++17 con bindings de Python) y utilidad `bcdl.depth_colorize` para visualización.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión.
- No hay modo thinking, visión multimodal ni audio.

## Casos de uso

- Robótica móvil en borde: la RDK S100/S100P es una plataforma de robótica (D-Robotics), y el modelo permite obtener mapas de profundidad a ~30 FPS para evitación de obstáculos o navegación reactiva sin depender de la nube.
- Drones y vehículos autónomos ligeros: con 33,7 ms por frame en BPU, encaja en pipelines de percepción a 30 FPS donde el presupuesto de cómputo del acelerador es limitado y la latencia del `depth_any.hbm` del fabricante (103,8 ms) sería insuficiente.
- Realce de vídeo y efectos en tiempo real: la profundidad relativa por frame permite desenfocar fondos, aplicar bokeh sintético o segmentar primer plano en transmisiones en directo sobre hardware embebido.
- Reconstrucción 3D aproximada y SLAM asistido: los mapas de profundidad relativa alimentan pipelines de odometría visual o generación de nubes de puntos cuando no se requiere escala métrica absoluta.
- Automatización industrial y logística: estimación de distancia relativa de objetos en cintas transportadoras o almacenes con cámaras fijas, usando la placa como unidad de inferencia dedicada.
- Investigación en percepción eficiente: el artefacto y la receta pública en `bcdl-model-zoo` sirven como referencia reproducible para estudiar el impacto de la cuantización int8/int16 en cabezas DPT y comparar recetas de calibración.
- Despliegue comercial en producto: al ser Apache-2.0 en código y pesos del modelo Small, puede integrarse en productos cerrados sin obligaciones de copyleft, siempre que se respete la nota sobre las imágenes de calibración.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una placa S100P (latencia BPU con `hrt_model_exec perf`, un hilo, 200 frames, mínimo de tres rondas; precisión frente al modelo float sobre 250 imágenes no usadas en calibración: 80 nuScenes, 80 KITTI, 90 Open Images V7 indoor, con alineación de escala y desplazamiento por imagen):

| Build | Latencia | Throughput | AbsRel | δ1 |
|---|---|---|---|---|
| Este build (int16 + int8 selectivo) | 33,7 ms | 29,7 FPS | 0,024 | 0,994 |
| `depth_any.hbm` del zoo del fabricante | 103,8 ms | 9,6 FPS | no disponible | no disponible |
| Build todo int16 del mismo grafo (referencia citada) | 47 ms | no disponible | 0,018 | no disponible |

Notas: la latencia es solo tiempo de BPU; el pre y postprocesado en CPU se suma aparte y está documentado en `benchmarks/RESULTS.md` de BCDL. En la imagen más difícil del conjunto de evaluación, el build publicado obtiene δ1 0,71 frente a 0,87 del build todo int16. El build del fabricante procede de otra exportación y otro toolchain (nash-e), por lo que su puntuación de precisión no se compara directamente.

## Requisitos de hardware

- Hardware objetivo: placas D-Robotics RDK S100 y RDK S100P con BPU nash-m; el artefacto `.hbm` no es portable a otras NPU ni ejecutable en GPU convencional.
- VRAM/ memoria: no aplica VRAM de GPU; el binario ocupa 97,3 MB y se carga en la memoria del SoC (HBM/BPU), con el búfer de entrada 686x518x3 float32 y el mapa de salida en CPU.
- GPU recomendadas: no aplica; para ejecutar el modelo original en GPU habría que usar la exportación ONNX o los pesos de Depth Anything V2 Small, no este `.hbm`.
- Cabe en GPU de consumo: no aplica al artefacto publicado; el modelo Small original sí es ligero, pero este binario está atado a la BPU.
- Opciones de despliegue: runtime BCDL (C++17 con bindings de Python), instalable vía `conda install -c https://mirrors.ruis.ai/conda -c conda-forge bcdl py-opencv`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 33,7 ms y 29,7 FPS en S100P (solo BPU); el pre/postprocesado en CPU se añade por encima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Depth Anything V2 Small, `.hbm`) | Small (ViT-S/14 + DPT) | 686x518 RGB | 33,7 ms, 29,7 FPS, AbsRel 0,024, δ1 0,994 en S100P | Apache-2.0 | Hugging Face, runtime BCDL |
| `depth_any.hbm` del zoo del fabricante | no disponible | misma entrada (686x518 RGB) | 103,8 ms, 9,6 FPS en S100P | no disponible | zoo del fabricante D-Robotics |
| Depth Anything V2 Small original (ONNX/PyTorch) | Small (ViT-S/14 + DPT) | 686x518 RGB | no disponible en la información (referencia float de la evaluación) | Apache-2.0 | GitHub DepthAnything, exportación fabio-sim |
| Depth Anything V2 Base/Large/Giant | mayores | 686x518 RGB | no disponible | CC-BY-NC-4.0 | GitHub DepthAnything |

La comparativa relevante es frente al build del fabricante: misma entrada y mismo significado de salida, pero tensores renombrados (`image`/`depth` en lugar de `pixel_values`/`predicted_depth`) y escala cruda distinta, por lo que no es un reemplazo directo sin pasar por la normalización de `DepthEstimator`. Frente al modelo original, este artefacto es una versión cuantizada y compilada para BPU, no una alternativa en GPU.

## Limitaciones y advertencias

- La salida es profundidad inversa relativa, no metros: escala y desplazamiento son desconocidos por imagen y deben alinearse si se necesita una medida consistente.
- No es un reemplazo directo del `depth_any.hbm` del fabricante: cambian los nombres de los tensores y la escala de los valores crudos; el código que no use `DepthEstimator` debe adaptarse.
- Punto débil en escenas interiores de bajo rango dinámico: en la imagen más difícil del conjunto de evaluación, δ1 cae a 0,71 frente a 0,87 del build todo int16; para ese caso existe una receta todo int16 (47 ms, AbsRel 0,018).
- La cuantización int8 selectiva introduce pérdida de precisión medible (AbsRel 0,024 frente a 0,018 del todo int16) a cambio de velocidad.
- Calibración con 130 de 200 imágenes de nuScenes y KITTI, ambas CC BY-NC-SA: solo fijan umbrales de cuantización y ninguna imagen se distribuye ni es recuperable del binario, pero lecturas estrictas de esos términos podrían cuestionar el uso comercial; la receta permite recalibrar con otro conjunto.
- Dependencia total del hardware D-Robotics RDK S100/S100P y del runtime BCDL: no hay ejecución en GPU, CPU genérica ni otras NPU.
- La latencia publicada excluye el pre y postprocesado en CPU, que se suma por encima y depende de la carga de la placa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el artefacto se creó en diciembre de 2026; no hay validación independiente de terceros más allá de las mediciones del autor.
- Al ser un modelo de visión puro, no ofrece ninguna capacidad de lenguaje, agentes ni tool calling; no debe evaluarse con benchmarks de texto.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/bcdl-depth-anything-v2
- Repositorio BCDL: https://github.com/ruisv/bcdl
- Resultados de benchmarks de BCDL: https://github.com/ruisv/bcdl/blob/main/benchmarks/RESULTS.md
- API de Python de BCDL (sección depth): https://github.com/ruisv/bcdl/blob/main/docs/API.md#depth
- API en chino: https://github.com/ruisv/bcdl/blob/main/docs/API.zh.md
- Receta de conversión y calibración: https://github.com/ruisv/bcdl-model-zoo
- Depth Anything V2 (upstream): https://github.com/DepthAnything/Depth-Anything-V2
- Exportación ONNX de referencia: https://github.com/fabio-sim/Depth-Anything-ONNX
