# worv-ai/WoRV-0-9B-Base

## Resumen

WoRV-0-9B-Base es un modelo de vision-lenguaje para razonamiento encarnado (embodied reasoning) y espacial, desarrollado por worv-ai como ajuste fino completo de Qwen3.5-9B (clase `Qwen3_5ForConditionalGeneration`). Resuelve tareas de grounding visual, preguntas espaciales, video, movimiento y multiples vistas, produciendo como salida texto con coordenadas sobre una rejilla 0-1000 relativa a la imagen (por ejemplo, `<point>689, 704</point>`).

Es relevante porque actua como punto de partida del modelo WoRV-0-9B, que anade control de robots, y porque mejora de forma sustancial el rendimiento del modelo base en benchmarks de razonamiento encarnado sin cambiar la arquitectura. Con el modo de razonamiento desactivado, la precision media en ocho benchmarks sube de 66,5% (Qwen3.5-9B) a 74,9%. Se entreno con 1.100 millones de tokens curados de unos 30 origenes y se distribuye bajo licencia Apache 2.0 con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`), ajuste fino completo de todos los parametros |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan pesos en safetensors; no se detallan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y conserva su arquitectura de transformer multimodal (`image-text-to-text`), con un ajuste fino completo de todos los parametros. La salida es exclusivamente texto; las localizaciones espaciales se expresan como coordenadas x, y sobre una rejilla 0-1000 relativa a la imagen, mediante etiquetas de punto del tipo `<point>689, 704</point>`. El modelo soporta un modo de razonamiento que puede activarse o desactivarse en la generacion (`enable_thinking`), aunque la informacion disponible no detalla el mecanismo interno de dicho modo.

El entrenamiento empleo 1.100 millones de tokens curados de aproximadamente 30 fuentes de datos de razonamiento encarnado, orientadas a grounding, preguntas espaciales, video, movimiento y multiples vistas. No se especifican en la informacion disponible tecnicas de alineacion como RLHF o DPO, ni la composicion exacta del dataset mas alla del numero de fuentes y tokens.

## Capacidades

- Grounding visual: localizacion de objetos y puntos en imagenes mediante coordenadas sobre rejilla 0-1000.
- Razonamiento espacial: preguntas sobre relaciones y posiciones entre objetos.
- Razonamiento encarnado (embodied reasoning): interpretacion de escenas orientada a agentes y robotica.
- Video y movimiento: procesamiento de secuencias y analisis de movimiento segun las tareas de entrenamiento.
- Multiples vistas: razonamiento sobre escenas observadas desde mas de un punto de vista.
- Generacion de texto conversacional (etiqueta `conversational`).
- Modo de razonamiento activable o desactivable mediante `enable_thinking`.
- Compatibilidad con `transformers` y vLLM, con endpoints compatibles segun los metadatos del Hub.
- Soporte de tool calling, function calling o capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Localizacion de objetos en imagenes para interfaces de robtica: el modelo devuelve coordenadas sobre rejilla 0-1000 que pueden convertirse directamente en puntos objetivo para manipulacion o navegacion.
- Preguntas espaciales sobre escenas: "que hay a la izquierda de la taza" o "a que distancia relativa estan estos objetos", aprovechando las capacidades de razonamiento espacial entrenadas.
- Analisis de video y movimiento: identificar trayectorias o cambios en secuencias de video para tareas de percepcion en robotica.
- Razonamiento multi-vista: fusionar informacion de varias camaras o fotografias de una misma escena para inferir la posicion de objetos en 3D.
- Punto de partida para desarrollo de agentes robotizados: cargar WoRV-0-9B-Base y ajustarlo o combinarlo con el modelo WoRV-0-9B para control nativo de robots.
- Evaluacion e investigacion en benchmarks de razonamiento encarnado: el modelo sirve como baseline entrenado especificamente en tareas como Point-Bench, RefSpatial, RoboSpatial o Where2Place.
- Asistencia en automatizacion industrial con vision: verificacion de posiciones de piezas o componentes en imagenes de camara con salida en coordenadas.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo de razonamiento desactivado):

| Modelo | Avg. | Point-Bench | RefSpatial | RoboSpatial | Where2Place | ERQA | EmbSpatial | SAT | BLINK |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Qwen3.5-9B | 66,5 | 68,8 | 51,7 | 68,3 | 65,0 | 45,0 | 76,4 | 69,7 | 87,1 |
| WoRV-0-9B-Base | 74,9 | 73,0 | 64,0 | 77,4 | 78,1 | 51,2 | 83,0 | 77,0 | 95,2 |

La mejora media es de 8,4 puntos, con el mayor incremento en RefSpatial (+12,3) y Where2Place (+13,1).

## Requisitos de hardware

- El modelo tiene 9.409.813.744 parametros (aproximadamente 9,4 mil millones).
- VRAM estimada en inferencia: no se proporciona cifra oficial. Como referencia orientativa, con pesos en BF16 (unos 18,8 GB, coincidente con el tamano del repo) harian falta alrededor de 19 GB de VRAM mas memoria para el cache de KV; la cuantizacion a 8 bits o 4 bits reduciria el requisito, pero no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponibles en la informacion. Dado el tamano, encaja en GPUs de 24 GB o superiores (por ejemplo, series A100/H100 en entornos profesionales o RTX 4090 en consumer) si se cuantiza o se cuenta con suficiente memoria; no hay datos especificos verificados.
- Capaz de ejecutarse en consumer GPU: no confirmado en la documentacion; por tamano, las GPUs de 24 GB son el minimo practico habitual para pesos BF16.
- Opciones de despliegue: `transformers` (con `AutoModelForImageTextToText` y `AutoProcessor`) y vLLM, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg. benchmark (8 tareas) | Licencia |
|:--|:--|:--|--:|:--|
| Qwen3.5-9B (base) | no disponible | no disponible | 66,5 | no disponible |
| WoRV-0-9B-Base | 9,4B | no disponible | 74,9 | apache-2.0 |
| WoRV-0-9B | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base Qwen3.5-9B, sobre el que se obtiene una mejora de 8,4 puntos medios. No se proporcionan datos de benchmarks ni especificaciones de otros modelos de razonamiento encarnado para una comparativa externa.

## Limitaciones y advertencias

- El modelo produce coordenadas sobre rejilla 0-1000, no pixeles absolutos; cualquier integracion debe convertir esas coordenadas al tamano real de la imagen.
- Salida exclusivamente de texto: no genera imagenes ni acciones de control directamente (para eso esta WoRV-0-9B).
- Riesgo de alucinacion en tareas de grounding y razonamiento espacial, propio de los modelos de vision-lenguaje; conviene validar las coordenadas antes de usarlas en sistemas roboticos.
- Limitaciones de idioma: los idiomas soportados no estan documentados, por lo que no puede garantizarse el rendimiento en castellano u otros idiomas.
- La longitud de contexto y las cuantizaciones oficiales no estan disponibles, lo cual dificulta la planificacion de despliegues en produccion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estandar de atribucion y aviso de licencia; las condiciones de los datos de entrenamiento subyacentes no se detallan.
- Modelo reciente (creado el 30 de diciembre de 2026) con muy pocas descargas (30) y 6 likes: existe poca evidencia externa de uso en produccion.
- Se mencionan benchmarks propios del autor; no se ha verificado de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/worv-ai/WoRV-0-9B-Base
- Modelo WoRV-0-9B: https://huggingface.co/worv-ai/WoRV-0-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv:2612.47164): https://arxiv.org/abs/2612.47164
- Codigo: https://github.com/worv-ai/WoRV-0
- Pagina del proyecto: https://worv-ai.github.io/worv-0/
