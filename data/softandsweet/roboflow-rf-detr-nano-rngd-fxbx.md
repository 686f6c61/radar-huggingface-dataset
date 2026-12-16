# softandsweet/roboflow-rf-detr-nano-rngd-fxbx

## Resumen

`softandsweet/roboflow-rf-detr-nano-rngd-fxbx` es un paquete de despliegue del modelo de deteccion de objetos RF-DETR Nano de Roboflow, adaptado para ejecutarse sobre la NPU Furiosa RNGD mediante el compilador fxbX 0.10.2 y el SDK de Furiosa 2026.4.0. No es un modelo entrenado desde cero: se trata de un fine-tune o reempaquetado del checkpoint base `Roboflow/rf-detr-nano`, con pesos compilados para el acelerador RNGD y un pipeline de inferencia en formato FP32 a resolucion 384x384.

Su relevancia es de infraestructura mas que de investigacion: demuestra que un detector DETR ligero puede compilarse y ejecutarse en hardware NPU dedicado con latencias de inferencia en torno a 208 ms por imagen, tras reducir el tiempo mediano de 920,4 ms a 226,2 ms en comparacion con ejecuciones repetidas sobre la misma entrada. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

El modelo esta pensado para quienes ya trabajan con el SDK de Furiosa y quieren desplegar deteccion de objetos en RNGD sin recompilar manualmente los kernels. La model card esta escrita mayoritariamente en coreano y documenta el proceso de compilacion y los tiempos medidos, no las caracteristicas del detector en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion de objetos tipo DETR (RF-DETR Nano, base `Roboflow/rf-detr-nano`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 (unico formato documentado en la model card) |
| Idiomas soportados | No disponible (tarea de vision; sin idiomas declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (salida de `fxbx run ... -o result.safetensors`); paquete compilado para Furiosa RNGD |
| Resolucion de entrada | 384x384 |
| Hardware objetivo | NPU Furiosa RNGD |
| SDK / compilador | Furiosa SDK 2026.4.0, fxbX 0.10.2 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es RF-DETR Nano de Roboflow, un detector basado en transformer (familia DETR) disenado para ser ligero y rapido en inferencia. El repositorio no documenta el numero de parametros, la composicion del dataset de entrenamiento ni si hubo fases de ajuste fino supervisado o preferencias; toda esa informacion pertenece al modelo base `Roboflow/rf-detr-nano` y no se reproduce aqui.

La innovacion tecnica de este repositorio concreto es la compilacion para la NPU Furiosa RNGD: segun la model card, se compilaron conjuntamente varios TCL que usan el mismo checkpoint, divididos por rangos de capas, y los pesos originales se verifican en Hugging Face con una revision fijada. El resultado es un paquete ejecutable con `fxbx` que reduce la latencia mediana de inferencia repetida de 920,4 ms a 226,2 ms, y que en dos ejecuciones independientes del nuevo fichero midio 208,6 ms y 208,7 ms por imagen. Esos tiempos excluyen la carga del modelo, el preprocesado y postprocesado de la imagen y la escritura del fichero de salida.

## Capacidades

- Deteccion de objetos en imagenes a 384x384 con salida en formato safetensors.
- Inferencia en FP32 sobre NPU Furiosa RNGD mediante el compilador fxbX.
- Ejecucion de un solo comando mediante `fxbx run Roboflow/rf-detr-nano --sample -o result.safetensors`.
- Reutilizacion de un mismo checkpoint compilado en varios TCL agrupados por rangos de capas.
- Verificacion de integridad de pesos contra una revision fijada de Hugging Face.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision multimodal ni audio: el pipeline declarado es exclusivamente `object-detection`.

## Casos de uso

- Deteccion de objetos en produccion sobre NPU Furiosa RNGD: el paquete permite desplegar el detector con `fxbx` sin compilar kernels manualmente, con latencias de aproximadamente 208 ms por imagen en FP32 a 384x384.
- Inspeccion visual en linea de fabricacion: con 208 ms por imagen se pueden procesar entre 4 y 5 imagenes por segundo por dispositivo, suficiente para cintas de inspeccion de baja o media cadencia donde se detectan defectos o piezas.
- Conteo y localizacion de objetos en camaras fijas: el modelo devuelve cajas y clases sobre imagenes de 384x384, util para aforos, inventario en estanterias o control de presencia.
- Prototipado de pipelines de vision en entornos Furiosa: sirve como referencia reproducible para validar el SDK 2026.4.0 y fxbX 0.10.2 antes de portar detectores propios.
- Benchmarking de hardware NPU: los tiempos de la model card (920,4 ms frente a 226,2 ms en inferencia repetida) permiten comparar configuraciones de compilacion y agrupacion de capas.
- Analisis de imagenes aereas o de satelite de baja resolucion: la entrada de 384x384 y la naturaleza ligera del detector encajan en tareas de deteccion de vehiculos, edificaciones o cambios de superficie en lotes grandes.
- Integracion en sistemas embebidos con acelerador dedicado: al no requerir GPU y ejecutarse sobre RNGD con un unico comando, es adecuado para despliegues en el borde con restricciones de consumo.

## Benchmarks y rendimiento

La model card solo publica mediciones de latencia, no metricas de precision (mAP, IoU u otras). Los datos disponibles son:

| Metrica | Valor |
|---|---|
| Latencia mediana, inferencia repetida antes | 920,4 ms |
| Latencia mediana, inferencia repetida despues | 226,2 ms |
| Latencia, ejecucion independiente 1 | 208,6 ms |
| Latencia, ejecucion independiente 2 | 208,7 ms |
| Condiciones excluidas del tiempo | Carga del modelo, preprocesado y postprocesado de la imagen, escritura del fichero |
| Precision de entrada | FP32 |
| Resolucion | 384x384 |

No se han publicado resultados de benchmarks de precision (COCO mAP u otros) en la informacion disponible.

## Requisitos de hardware

- Acelerador obligatorio: NPU Furiosa RNGD; el paquete esta compilado especificamente para ese hardware y no se documenta ejecucion en GPU.
- Software: Furiosa SDK 2026.4.0 y fxbX 0.10.2 (instalable con `python -m pip install --upgrade fxbx`).
- VRAM: no aplica; el modelo se ejecuta en la memoria de la NPU RNGD. No se especifica el consumo de memoria del dispositivo.
- GPU consumer: no disponible; no hay soporte documentado para RTX 4090, A100, H100 ni similares en este repositorio.
- Opciones de despliegue: `fxbx run` como unica via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un detector de objetos.
- Latencia estimada: 208,6-208,7 ms por imagen en ejecuciones independientes y 226,2 ms de mediana en inferencia repetida, en FP32 a 384x384, sin contar carga de modelo ni pre/postprocesado.
- Throughput estimado: aproximadamente 4,4 imagenes por segundo por dispositivo, derivado de la latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `softandsweet/roboflow-rf-detr-nano-rngd-fxbx` | No disponible | 384x384 (vision) | 208,6-226,2 ms por imagen en RNGD; sin mAP publicado | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `Roboflow/rf-detr-nano` (modelo base) | No disponible | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (referenciado como base) |
| Otros detectores DETR ligeros (p. ej. variantes Nano de DETR) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas queda limitada porque la informacion proporcionada solo describe el paquete compilado y su modelo base; no hay datos de precision ni de latencia de otros detectores para contrastar.

## Limitaciones y advertencias

- El repositorio no publica metricas de precision (mAP, recall, IoU); no se puede evaluar su calidad de deteccion solo con la model card.
- La ejecucion esta ligada a hardware Furiosa RNGD y a versiones concretas de software (SDK 2026.4.0, fxbX 0.10.2); cambios de version pueden invalidar los artefactos compilados.
- Los tiempos publicados excluyen carga del modelo, preprocesado, postprocesado y escritura de fichero, por lo que la latencia extremo a extremo en produccion sera mayor.
- La resolucion de entrada documentada es fija en 384x384 en FP32; no se describe soporte para otras resoluciones ni para cuantizacion INT8.
- La model card esta en coreano y no detalla sesgos, dominios de entrenamiento ni clases detectadas; esa informacion debe consultarse en el modelo base `Roboflow/rf-detr-nano`.
- El repositorio tiene 0 descargas y 0 likes, sin historial de uso ni validacion externa; conviene tratarlo como artefacto experimental.
- Aunque la licencia es Apache 2.0, el uso comercial requiere verificar tambien las condiciones del modelo base y de las dependencias del SDK de Furiosa.
- No hay soporte documentado para texto, agentes, tool calling ni tareas multimodales; usarlo fuera de deteccion de objetos no esta respaldado por la documentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/softandsweet/roboflow-rf-detr-nano-rngd-fxbx
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Documentacion de uso del paquete: `USAGE.md` (en el repositorio)
- Validacion en NPU: `VALIDATION.json` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
- Procedencia y atribucion: `NOTICE.md` (en el repositorio)
