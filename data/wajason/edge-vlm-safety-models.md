# wajason/edge-vlm-safety-models

## Resumen

`wajason/edge-vlm-safety-models` es un repositorio de pesos para deteccion de objetos orientado a monitorizacion de seguridad laboral en el borde. Contiene `v8n_base.onnx`, un detector YOLOv8n de 12,8 MB entrenado sobre el dataset SHWD (Safety Helmet Wearing Dataset) para localizar cabezas y cascos de proteccion. El autor lo presenta como el front-end de alta tasa de fotogramas de un sistema mayor llamado Edge-VLM-Safety, cuyo backend de verificacion combina un VLM de 2B parametros (`lfm3-vl:2b`) en cascada hibrida.

El modelo resuelve un problema concreto de vision en produccion: detectar incumplimientos de uso de casco en tiempo real sobre hardware embebido con recursos limitados, en particular una Jetson Orin Nano de 8 GB. La relevancia practica esta en que el ONNX compila a un motor TensorRT FP16 de 8,68 MB y alcanza 27,4 ms de latencia media en modo solo, con 92,5% de exactitud sobre una muestra estratificada de 200 imagenes de SHWD; en cascada con el VLM sube a 94,5% de exactitud y 90,0% de recall de infracciones, a costa de 0,74 s por inferencia.

Conviene precisar que, pese al nombre del repositorio ("VLM"), los pesos publicados aqui no son un modelo de lenguaje multimodal, sino un detector YOLOv8n en formato ONNX. El componente VLM se menciona como parte de la arquitectura de referencia del proyecto, no como artefacto incluido en este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de tipo CNN, single-stage) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 (motor TensorRT); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`v8n_base.onnx`, 12,8 MB); motor TensorRT FP16 derivado (8,68 MB) |

## Arquitectura y entrenamiento

La arquitectura es YOLOv8n, la variante nano de la familia YOLOv8 de Ultralytics, un detector single-stage con backbone y neck convolucionales y cabeza de deteccion anclada libre. El modelo se distribuye en ONNX, lo que permite compilarlo a un motor TensorRT FP16 con `trtexec` sobre JetPack 6 en Jetson Orin Nano. El artefacto incluye un archivo `SHA256SUMS.txt` para verificacion de integridad tras la descarga.

El entrenamiento se realizo sobre SHWD (datos de cascos de seguridad, con clases de cabeza y casco), segun indica la model card. No se documentan el numero de imagenes, el numero de epocas, la resolucion de entrada, el esquema de aumento de datos ni si hubo fases de ajuste adicionales. El componente de verificacion hibrida que aparece en la evaluacion de la cascada (un VLM `lfm3-vl:2b`) no se proporciona en este repositorio; la model card lo situa en el proyecto GitHub Edge-VLM-Safety, donde se describe un coordinador multi-agente con log-verosimilitud bayesiana (LLR) bajo licencia MIT.

## Capacidades

- Deteccion de objetos centrada en seguridad laboral: localizacion de cabezas y cascos de proteccion (PPE detection) en imagenes, con salida de cajas y clases propia de YOLOv8.
- Procesamiento de video en tiempo real en el borde: latencia media de 27,4 ms en Jetson Orin Nano 8 GB con `MAXN_SUPER` y TensorRT FP16 en modo solo.
- Modo cascada hibrida: el detector actua como filtro de alta tasa de fotogramas y delega la verificacion en un VLM (`lfm3-vl:2b`) del sistema Edge-VLM-Safety, con 0,74 s de latencia media total.
- Exportacion y despliegue en TensorRT: compilacion directa desde ONNX con precision FP16 mediante `trtexec`.
- Integracion en pipelines de monitorizacion: salida compatible con el gateway MIT del proyecto de referencia.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingue, al tratarse de un detector de vision.

## Casos de uso

- Monitorizacion de casco en obra: el detector procesa fotogramas de camaras fijas o corporales y señala personas sin casco; su latencia de 27,4 ms en Jetson Orin Nano permite alertas casi en tiempo real sin depender de la nube.
- Control de acceso a zonas de riesgo: integracion con tornos o barreras que consultan el resultado de deteccion antes de autorizar el paso, usando el modo solo para baja latencia y la cascada para decisiones con menos falsos positivos (1 falso positivo frente a 2 en la evaluacion del autor).
- Auditoria retrospectiva de turnos: ejecucion por lotes sobre grabaciones para generar informes de cumplimiento, apoyandose en el recall de infracciones del 90,0% en modo cascada.
- Filtro previo en arquitecturas edge-cloud: usar `v8n_base` como etapa de criba y enviar solo los fotogramas candidatos al VLM de verificacion, reduciendo coste de computo y ancho de banda.
- Robotica movil y drones de inspeccion: deteccion embebida en plataformas con presupuesto de potencia limitado, donde un motor de 8,68 MB y un modelo de 12,8 MB encajan en memoria reducida.
- Prototipado academico de seguridad industrial: base reproducible con dataset publico (SHWD) y pesos ONNX para comparar heuristicas de cascada frente a deteccion pura.
- Investigacion en verificacion hibrida deteccion-VLM: punto de partida para medir la ganancia de exactitud (92,5% a 94,5%) y el coste de latencia (27,4 ms a 0,74 s) al anadir un VLM de 2B.

## Benchmarks y rendimiento

Datos facilitados por el autor sobre Jetson Orin Nano 8 GB en modo `MAXN_SUPER`, evaluados con `n=200` imagenes estratificadas de SHWD:

| Modo de despliegue | Exactitud | Recall de infracciones | Falsos positivos | Latencia media |
|---|---:|---:|---:|---:|
| `v8n_base` TensorRT FP16 (solo) | 92,5% | 87,0% | 2 | 27,4 ms |
| Cascada hibrida (`v8n_base` TRT + `lfm3-vl:2b`) | 94,5% | 90,0% | 1 | 0,74 s |

No se han publicado en la informacion disponible resultados de benchmarks estandar (COCO mAP, MMLU, HumanEval, GSM8K u otros) ni comparaciones con otros detectores.

## Requisitos de hardware

- VRAM/memoria: el ONNX ocupa 12,8 MB en disco y el motor TensorRT FP16 8,68 MB; no se indica el consumo de memoria en inferencia. Con esos tamanos de artefacto, el modelo cabe con holgura en cualquier GPU consumer actual y en aceleradores embebidos.
- GPU validadas: Jetson Orin Nano 8 GB con JetPack 6 y TensorRT, en modo de potencia `MAXN_SUPER` (unico entorno con cifras publicadas).
- GPU consumer: no se documentan pruebas en RTX 4090, RTX 3090 u otras; por tamano del modelo es esperable que quepa en cualquier GPU con soporte TensorRT o CUDA, pero no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime y TensorRT (`trtexec --onnx=v8n_base.onnx --saveEngine=v8n_base_fp16.engine --fp16`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector ONNX.
- Latencia y throughput: 27,4 ms por inferencia en modo solo y 0,74 s en cascada hibrida sobre Jetson Orin Nano 8 GB; no se publica throughput agregado en FPS ni latencias en otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `wajason/edge-vlm-safety-models` (`v8n_base.onnx`) | Detector YOLOv8n para PPE/cascos | no disponible | no aplica | 92,5% exactitud, 27,4 ms en Jetson Orin Nano (n=200 SHWD) | AGPL-3.0 | Hugging Face, 0 descargas, 0 likes |
| `lfm3-vl:2b` (componente de la cascada) | VLM de 2B parametros | 2B (segun denominacion) | no disponible | 94,5% exactitud en cascada con el detector | no disponible en esta ficha | referenciado en el proyecto GitHub, no incluido en este repo |
| Otros detectores YOLOv8n de SHWD | Detector YOLOv8n | no disponible | no aplica | no disponible | variable (AGPL-3.0 en la cadena Ultralytics) | multiples en Hugging Face y GitHub |

No se dispone de datos suficientes para comparar metricas estandar (mAP sobre COCO, latencias en GPU de escritorio) con alternativas concretas.

## Limitaciones y advertencias

- Ambiguedad de nomenclatura: el repositorio se llama "edge-vlm-safety-models" y los tags incluyen deteccion, pero los unicos pesos publicados son un detector YOLOv8n en ONNX; no hay VLM en el paquete.
- Licencia AGPL-3.0: impuesta por el uso de Ultralytics YOLOv8n. El uso en servicios en red puede obligar a liberar el codigo fuente del sistema completo; para productos propietarios conviene revisar con asesoria legal o valorar una licencia comercial de Ultralytics.
- Evaluacion limitada: las cifras (92,5% y 94,5%) provienen de una muestra de 200 imagenes de SHWD, un dataset con condiciones de iluminacion, angulos y resolucion acotados; no hay validacion en dominios distintos ni en video real.
- Riesgo de falsos negativos y positivos: 2 falsos positivos y 87,0% de recall de infracciones en modo solo implican infracciones no detectadas; en un contexto de seguridad laboral esto puede derivar en sanciones erroneas o en incumplimientos no registrados.
- Sesgos: no se documenta composicion demografica del dataset SHWD ni diversidad de tipos de casco, colores, EPIs adicionales o condiciones nocturnas; el detector puede degradarse con cascos distintos a los del entrenamiento.
- Sin informacion de parametros, resolucion de entrada ni clases exactas: la model card no detalla la lista de clases ni los umbrales de confianza recomendados.
- Repositorio sin traccion: 0 descargas y 0 likes, creado y actualizado el mismo dia; no hay evidencia de mantenimiento ni de soporte de la comunidad.
- Despliegue: las unicas cifras de latencia corresponden a Jetson Orin Nano 8 GB con TensorRT FP16; extrapolar a otras plataformas sin medir es arriesgado.
- El coordinador multi-agente con LLR bayesiano y el gateway se anuncian bajo MIT, pero residen en otro repositorio y no se han verificado en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wajason/edge-vlm-safety-models
- Proyecto Edge-VLM-Safety en GitHub: https://github.com/wajason/edge-vlm-safety
- Dataset SHWD (referenciado por el autor): no se proporciona enlace en la informacion disponible
- Paper o blog del modelo: no disponible
