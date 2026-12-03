# robbyant/lingbot-map

## Resumen

LingBot-Map es un modelo fundacional de reconstruccion 3D en streaming desarrollado por el equipo Robbyant. Su proposito es estimar la geometria y la trayectoria de la camara a partir de una secuencia de imagenes de forma feed-forward, es decir, sin optimizacion iterativa por escena, lo que lo diferencia de enfoques clasicos como SLAM o Structure-from-Motion basados en bundle adjustment. El modelo se publica bajo licencia Apache 2.0 y esta disponible en Hugging Face con el identificador `robbyant/lingbot-map`.

La pieza central es el Geometric Context Transformer (GCT), una arquitectura que unifica en un unico marco de streaming tres elementos: el anclaje de coordenadas (coordinate grounding), las senales geometricas densas y la correccion de deriva de largo alcance. Para ello emplea tres mecanismos: contexto de ancla (anchor context), ventana de referencia de pose (pose-reference window) y memoria de trayectoria (trajectory memory). El resultado es un modelo que mantiene coherencia geometrica sobre secuencias muy largas.

La relevancia actual del modelo radica en su eficiencia: gracias a una arquitectura feed-forward con atencion de cache KV paginada (paged KV cache), alcanza aproximadamente 20 FPS a resolucion 518x378 sobre secuencias que superan las 10.000 imagenes. El repositorio ocupa 33 GB y el modelo se distribuye con pesos en formato ONNX, orientado a inferencia en produccion. No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto en tokens ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Geometric Context Transformer (GCT), feed-forward con atencion de cache KV paginada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en tokens; soporta secuencias de mas de 10.000 frames y ejemplos de ~25.000 frames |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (tag del repositorio); tamano del repo 33,0 GB |

## Arquitectura y entrenamiento

LingBot-Map se basa en el Geometric Context Transformer, un transformer disenado especificamente para reconstruccion 3D en streaming. A diferencia de los pipelines tradicionales que optimizan la geometria de cada escena de forma iterativa, este modelo es feed-forward: procesa la secuencia de imagenes y produce directamente la estimacion de pose y la reconstruccion densa. La innovacion arquitectonica clave es la integracion de tres mecanismos de contexto: el anchor context, que fija un sistema de coordenadas de referencia estable; la pose-reference window, que mantiene coherencia local entre frames proximos; y la trajectory memory, que corrige la deriva acumulada a lo largo de secuencias largas.

El modelo incorpora atencion con cache KV paginada, lo que permite un streaming eficiente y estable sobre secuencias muy largas sin recalcular el pasado. Soporta dos backends de atencion: FlashInfer (recomendado para maximo rendimiento) y SDPA (tras la correccion de un bug de cache KV en junio de 2026). El equipo publico scripts de evaluacion para multiples benchmarks (KITTI, Oxford Spires, VBR, Droid-W, TUM-D, 7-scenes, ETH3D, Tanks and Temples y NRGBD), lo que sugiere un entrenamiento y validacion orientados a generalizacion entre dominios (interior, exterior, aereo). No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconstruccion 3D en streaming a partir de secuencias de imagenes, con estimacion de pose de camara y geometria densa.
- Procesamiento feed-forward sin optimizacion iterativa por escena, lo que reduce la latencia frente a metodos clasicos.
- Inferencia estable a aproximadamente 20 FPS a resolucion 518x378 sobre secuencias de mas de 10.000 frames.
- Correccion de deriva de largo alcance mediante memoria de trayectoria, adecuada para recorridos extensos.
- Soporte de inferencia por ventanas (windowed inference) para secuencias muy largas (mas de 3.000 frames).
- Soporte de intervalo de keyframes y enmascaramiento de cielo (sky masking) para mejorar la calidad en escenas exteriores.
- Backends de atencion seleccionables: FlashInfer y SDPA.
- Capacidad de compilacion (`--compile`) para acelerar la inferencia.
- Renderizado offline mediante un pipeline por lotes (`demo_render/batch_demo.py`), con soporte de NVIDIA Kaolin.
- No se documentan capacidades de lenguaje, tool calling, agentes ni audio; es un modelo puramente de vision y geometria.

## Casos de uso

- Digitalizacion de interiores: recorridos de video de viviendas o edificios se procesan en streaming para generar mapas 3D y trayectorias de camara, aprovechando la memoria de trayectoria para mantener coherencia en recorridos largos de decenas de miles de frames.
- Robotica movil y navegacion: el modelo puede alimentar la odometria visual de un robot que necesita estimar su posicion en tiempo real a ~20 FPS, con correccion de deriva en trayectos extensos.
- Vehiculos autonomos y ADAS: reconstruccion del entorno a partir de camaras de a bordo, con evaluacion ya preparada sobre KITTI, lo que facilita la integracion en pipelines de percepcion existentes.
- Mapeo aereo con drones: el equipo publico un demo de video aereo largo, lo que respalda el uso en fotogrametria y levantamiento topografico a partir de secuencias de vuelo.
- Gemelos digitales y arquitectura: generacion de mallas y nubes de puntos de espacios reales para visualizacion, planificacion o documentacion de patrimonio, usando el pipeline de renderizado offline.
- Realidad aumentada y virtual: reconstruccion en streaming del entorno para anclar objetos virtuales de forma geometricamente consistente, gracias a la ventana de referencia de pose.
- Analisis de video de vigilancia o inspeccion: reconstruccion de escenas a partir de grabaciones largas con inferencia por ventanas, util para inspeccion de infraestructuras o monitorizacion.

## Benchmarks y rendimiento

El equipo publico scripts de evaluacion para KITTI, Oxford Spires, VBR, Droid-W, TUM-D, 7-scenes, ETH3D, Tanks and Temples y NRGBD, y afirma un rendimiento superior al estado del arte frente a enfoques de streaming y de optimizacion iterativa. Sin embargo, en la informacion disponible no se incluyen las cifras concretas de dichos benchmarks.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 33 GB y el modelo se distribuye en ONNX, por lo que se requiere una GPU con memoria suficiente para cargar los pesos.
- GPU recomendadas: no se especifican modelos concretos; el entorno oficial asume CUDA 12.8 y PyTorch 2.8.0, y recomienda FlashInfer para maximo rendimiento.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: paquete Python `lingbot-map` instalable con `pip install -e .`, con demo interactivo (`demo.py`) y pipeline de renderizado offline (`demo_render/batch_demo.py`). Soporta backends FlashInfer y SDPA, y compilacion con `--compile`.
- Latencia y throughput: aproximadamente 20 FPS a 518x378 sobre secuencias de mas de 10.000 frames; se recomienda inferencia por ventanas para secuencias de mas de 3.000 frames.
- Dependencias destacadas: PyTorch 2.8.0, torchvision 0.23.0, CUDA 12.8, FlashInfer (opcional pero recomendado) y NVIDIA Kaolin para el renderizado por lotes.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cifrada con alternativas concretas (parametros, contexto, rendimiento o licencia de otros modelos). La model card afirma superioridad frente a enfoques de streaming y de optimizacion iterativa, pero sin cifras publicadas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingBot-Map | no disponible | secuencias >10.000 frames | ~20 FPS a 518x378; superior al SOTA segun el autor (sin cifras) | Apache 2.0 | Hugging Face, ModelScope |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo; al ser un modelo geometrico, los sesgos potenciales estarian ligados a la distribucion de los datasets de entrenamiento (escenas, condiciones de iluminacion, sensores).
- Riesgo de alucinacion geometrica: como todo modelo feed-forward, puede generar geometria plausible pero incorrecta en regiones con poca textura, oclusiones o movimientos rapidos.
- Deriva acumulada: aunque el modelo incorpora memoria de trayectoria para corregirla, en secuencias extremadamente largas puede persistir cierto error; se recomienda inferencia por ventanas para secuencias de mas de 3.000 frames.
- Limitaciones de idioma: no aplica, ya que no es un modelo de lenguaje; no se documentan capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE.txt del repositorio y las licencias de las dependencias (FlashInfer, Kaolin, PyTorch).
- Caveats de produccion: se han corregido bugs de cache KV en FlashInfer y SDPA (abril y junio de 2026); es recomendable usar la version mas reciente de `main`. El renderizado por lotes exige PyTorch 2.8.0 por compatibilidad con Kaolin.
- Requisitos de hardware no documentados: no se especifica la VRAM minima, lo que complica el dimensionamiento previo del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robbyant/lingbot-map
- Modelo en ModelScope: https://www.modelscope.cn/models/Robbyant/lingbot-map
- Paper (arXiv): https://arxiv.org/abs/2604.14141
- PDF del paper: lingbot-map_paper.pdf (referenciado en la model card)
- Web del proyecto: https://technology.robbyant.com/lingbot-map
- Licencia: LICENSE.txt (en el repositorio)
- Scripts de evaluacion: benchmark/ (en el repositorio)
- Preprocesado Oxford Spires: preprocess/oxford.py (en el repositorio)
- Demo interactivo: demo.py
- Pipeline de renderizado offline: demo_render/batch_demo.py
- Perfilado de rendimiento: gct_profile.py
- FlashInfer: https://flashinfer.ai/whl/cu128/flashinfer-jit-cache/
- PyTorch Get Started: https://pytorch.org/get-started/locally/
