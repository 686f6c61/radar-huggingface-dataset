# ziska/SeaRaV

## Resumen
SeaRaV es un modelo de detección de objetos para el ambito maritimo desarrollado por el autor de Hugging Face `ziska` (el paper lo firman Kun Zuo, Shihong Liu, Ziao Li, Tingxuan Gu y Chenqiang Gao). Detecta embarcaciones a partir de una imagen radar de tipo PPI (plan position indicator) y cuatro vistas de camara sincronizadas, inicializando las object queries desde caracteristicas del radar y usando la geometria radar-camara para localizar las caracteristicas visuales correspondientes. Las detecciones que comparten un mismo query ID se refieren a la misma embarcacion predicha dentro de un frame, lo que permite fusionar informacion de sensores heterogeneos.

Su interes actual es doble: por un lado, es un ejemplo de integracion radar-vision para deteccion multi-vista; por otro, publica a la vez un benchmark de 22.744 muestras sincronizadas procedentes de 30 secuencias simuladas, lo que da una referencia concreta para evaluar fusion de sensores en entornos maritimos. Los pesos se distribuyen como un unico `searav.pt` de aproximadamente 328,7 MB (repo de 0,3 GB) bajo `pipeline_tag: object-detection`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (framework de fusion radar-vision con object queries inicializadas desde features de radar) |
| Parametros totales | No disponible (el peso `searav.pt` ocupa 328.711.956 bytes) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no aplica como modelo de lenguaje; trabaja por frame con 1 imagen radar PPI y 4 vistas de camara) |
| Tipos de cuantizacion | No disponible (solo se publica el estado en PyTorch, sin versiones GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | No disponibles (no es un modelo de texto) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `state_dict` (`searav.pt`, ~328,7 MB), SHA-256 `508e17329032918b61eca9804cc78fd320300022c538504f9ae77da1c5b37c4a` |

## Arquitectura y entrenamiento
SeaRaV es un sistema de deteccion de embarcaciones con fusion radar-vision: recibe una imagen radar PPI y cuatro vistas de camara sincronizadas, inicializa las object queries a partir de las caracteristicas extraidas del radar y utiliza la geometria calibrada entre radar y camara para proyectar y localizar las caracteristicas visuales correspondientes. El resultado son detecciones con un identificador de query compartido: las detecciones visuales y las radar que tienen el mismo query ID representan la misma embarcacion dentro del frame. Este diseno es coherente con un transformer de deteccion con object queries (estilo DETR) en el que el sesgo radar sustituye o precede a la inicializacion estandar de queries. No se detalla en la informacion disponible si el backbone es una CNN, un ViT o una combinacion de ambos.

No se dispone de datos sobre el numero de tokens, composicion del dataset de entrenamiento, regimen de ajuste (supervisado, RLHF/DPO no aplicables) ni innovaciones adicionales (decodificacion especulativa, atencion lineal, etc.). Lo unico publicado es que el benchmark de evaluacion contiene 22.744 muestras sincronizadas de 30 secuencias simuladas, que el dataset y el codigo fuente estan "currently private", y que el rendimiento depende del rendering radar, la calibracion de camaras y la sincronizacion.

## Capacidades
- Deteccion de embarcaciones en imagenes radar maritimo PPI.
- Fusion de sensores: una imagen radar y cuatro vistas de camara sincronizadas en una misma inferencia.
- Asociacion de detecciones por identidad de query ID (mismo ID = misma embarcacion predicha en el frame).
- Deteccion multi-vista con localizacion de features visuales guiada por geometria radar-camara.
- Salida compatible con el pipeline `object-detection` de Hugging Face (cajas/objetos sobre imagen).
- Capacidad de generacion de texto, razonamiento, codigo, matematicas, vision generica, tool calling, agentes y multilingue: no disponibles (modelo de deteccion, no un LM multimodal).
- Modos especiales (thinking, audio, etc.): no disponibles.

## Casos de uso
- Vigilancia costera y control de trafico maritimo: el modelo detecta embarcaciones en radar PPI y cruza la deteccion con cuatro camaras sincronizadas para confirmar visualmente cada blanco radar, reduciendo falsos positivos por ecos espurios o clutter.
- Asistencia a la navegacion (AR/display de puente): la asociacion por query ID permite superponer en cada vista de camara la etiqueta de la embarcacion que el radar ya ha detectado, generando una capa de fusion radar-vision para el operador.
- Sistemas anti-colision y alerta temprana: al cruzar el alcance radar (que detecta a mayor distancia y en condiciones de baja visibilidad) con la confirmacion visual, el modelo sirve como primera etapa de un pipeline de priorizacion de blancos en cubierta.
- Investigacion en fusion de sensores: el benchmark de 22.744 muestras y 30 secuencias simuladas permite comparar frameworks de deteccion radar-vision y reproducir el protocolo de evaluacion del paper (arXiv:2612.28132) para detectar regresiones de calibracion.
- Simulacion y entrenamiento de operadores: integrado en entornos simulados genera detecciones etiquetadas y consistentes entre sensor y camaras, utiles para construir pipelines de formacion o validacion de operadores de radar.
- Auditoria de pipelines existentes de deteccion visual: como las detecciones compartidas se agrupan por query ID, se puede usar el modelo como referencia para medir la tasa de asociacion correcta entre camaras y radar en un sistema ya desplegado.
- Prototipado de capacidades maritimas con calibracion conocida: puesto que el propio modelo advierte que el rendimiento depende del rendering y de la calibracion, es adecuado para pilotos en simulacion controlada antes de comprometer un despliegue real.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el benchmark de 22.744 muestras y 30 secuencias simuladas como base de evaluacion, pero no incluye metricas numericas (mAP, precisión, recall) en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El `state_dict` pesa 328.711.956 bytes; en `float32` el estado ocupa ~329 MB y en `float16/bfloat16` ~164 MB, a lo que hay que sumar activaciones de radar + 4 vistas de camara (no cuantificadas en la informacion disponible).
- GPU recomendadas: no disponible. No se especifican modelos concretos.
- Cabe en consumer GPU: probablemente si, por el tamano del checkpoin (~0,3 GB), pero no hay confirmacion del autor sobre VRAM minima ni sobre la resolucion de las cinco imagenes de entrada.
- Opciones de despliegue: el modelo se publica como `inference: false` en la model card y solo como PyTorch (`library_name: pytorch`), por lo que el despliegue requiere cargar `searav.pt` en PyTorch. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de deteccion maritima radar-vision con parametros, contexto y licencia publicados. Las categorias habituales (detectores genericos tipo DETR o YOLO, o frameworks radar-vision) no cuentan con datos en la informacion disponible para una comparativa rigurosa.

## Limitaciones y advertencias
- Licencia no disponible en el repositorio ni en la model card: no hay garantia explicita de uso comercial, redistribucion ni obligaciones de atribucion. Conviene contactar al autor antes de un uso productivo.
- El modelo se marco como `inference: false` en la model card: no se garantiza una configuracion lista para inferencia; el codigo y el dataset estan actualmente en privado.
- Rendimiento sensible al dominio: el autor advierte que el rendimiento en una nueva embarcacion o configuracion de sensor depende del rendering radar, la calibracion de camaras y la sincronizacion. No hay datos de robustez fuera del benchmark simulado.
- Evaluacion solo sobre datos simulados (30 secuencias): no se reporta desempeño en condiciones reales de mar, lo que es un riesgo relevante de alucinacion de detecciones o de deriva de dominio.
- No hay datos de sesgos demograficos ni linguisticos por ser un modelo de deteccion de imagenes, pero tampoco hay informacion sobre sesgos de dominio (tipos de buque, condiciones meteorologicas, zonas geograficas).
- No se publican metricas de rendimiento, por lo que no se puede validar la calidad de la fusion radar-vision sin reproducir el benchmark.
- Al no estar disponible la arquitectura detallada ni el procedimiento de exportacion, no hay una via documentada de despliegue en entornos sin PyTorch.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ziska/SeaRaV
- Pesos (`searav.pt`): https://huggingface.co/ziska/SeaRaV/resolve/main/searav.pt
- Paper (arXiv:2612.28132): https://arxiv.org/abs/2612.28132
- Repositorio del proyecto: https://github.com/ziskazuo/SeaRaV
- Otros resultados de busqueda encontrados (sin relacion con el modelo): https://www.ziskapharma.com/ y https://www.ziskapharma.com/verify/
