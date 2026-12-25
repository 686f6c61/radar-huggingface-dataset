# tuxracer/las-vegas-metro-rfdetr-small

## Resumen

`tuxracer/las-vegas-metro-rfdetr-small` es un modelo de deteccion de objetos basado en la arquitectura RF-DETR (variante Small), desarrollado por el usuario tuxracer y publicado bajo licencia Apache 2.0. Su tarea concreta es detectar vehiculos del Departamento de Policia Metropolitana de Las Vegas (LVMPD) en video tipo dashcam, y fue creado como componente del proyecto dashradar.app.

El modelo se distribuye en formato ONNX (fp16 y fp32) y como checkpoint PyTorch (`weights.pt`), con una entrada fija de 512x512 y una unica clase entrenada (indice 1, "police"). Su tamano reducido (unos 57 MB en fp16) y su orientacion a inferencia en tiempo real lo hacen apto para ejecucion en navegador via onnxruntime-web con WebGPU o en dispositivos moviles.

La relevancia practica es acotada: no es un modelo generalista, sino un detector especializado en una flota y librea concretas, con un contrato de entrada/salida bien documentado y una calibracion de umbrales que cambia entre versiones. Es un ejemplo de modelo de vision pequeno, desplegable en el borde, orientado a un caso de uso muy especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (familia DETR, deteccion end-to-end sin NMS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 512x512) |
| Tipos de cuantizacion | fp16 (mixed precision, con 3 nodos GridSample en fp32), fp32; int8 discontinuado desde v3.3 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp16 ~57 MB, fp32 ~114 MB) y PyTorch (`weights.pt`, ~127 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RF-DETR en su variante Small, una familia de detectores basados en transformer (DETR) disenada para inferencia en tiempo real. La salida es end-to-end: emite consultas (queries) con cajas y logits de clase sin necesidad de NMS posterior. La entrada es un tensor fijo `[1, 3, 512, 512]` en formato NCHW normalizado con media y desviacion estandar de ImageNet. La salida consta de `dets` (`[1, N, 4]`, cajas en cxcywh normalizadas 0..1) y `labels` (`[1, N, 2]`, logits crudos a los que hay que aplicar sigmoid). El numero de consultas varia entre versiones (100 en versiones hasta v3.5, 300 en releases posteriores), por lo que conviene derivarlo de la longitud del tensor.

No se dispone de datos sobre el numero de tokens, composicion del dataset, ni si hubo tecnicas de refinamiento como RLHF o DPO; al tratarse de un modelo de vision, esos conceptos no aplican directamente. El modelo fue entrenado sobre imagenes recortadas al cuadrado central, lo que condiciona el preprocesado en inferencia (recorte cuadrado centrado antes del resize). La build fp16 mantiene tres nodos GridSample en fp32 por un fallo conocido del shader fp16 de GridSample en onnxruntime-web sobre WebGPU. Cada build ONNX incluye metadatos (`metadata_props`) con el mapa de etiquetas, el contrato de entrada, el id del modelo fuente y la etiqueta de release.

## Capacidades

- Deteccion de objetos en imagen: detecta vehiculos policiales del LVMPD como clase unica (indice 1) con puntuaciones de confianza por caja.
- Inferencia en tiempo real: disenado para ejecucion en navegador (WebGPU via onnxruntime-web) y en telefono.
- Salida end-to-end sin NMS: las consultas del decoder se decodifican con top-k sobre logits sigmoidizados.
- Contrato de E/S fijo y documentado: misma firma de entrada/salida para las builds fp16 y fp32, con diferencias de confianza inferiores a 0.001 en la misma caja.
- Metadatos embebidos en ONNX: mapa de etiquetas, contrato de entrada, id de modelo y tag de release consultables via `get_modelmeta().custom_metadata_map` o Netron.
- Sin capacidades de texto, razonamiento, codigo, tool calling, agentes ni multilingues: es exclusivamente un detector de vision.

## Casos de uso

- Deteccion de patrullas en video dashcam: el modelo procesa fotogramas recortados al cuadrado central y devuelve cajas con confianza para vehiculos policiales del LVMPD, integrandose en el pipeline de dashradar.app para etiquetar clips.
- Analisis en navegador sin servidor: al distribuirse en ONNX fp16 (~57 MB) y funcionar con onnxruntime-web sobre WebGPU, permite ejecutar la deteccion en el cliente sin enviar video a un backend.
- Procesado en dispositivo movil: la build fp16 rinde en telefono en menos de un segundo por fotograma con WebGPU, apta para grabacion y analisis en directo desde una app movil.
- Filtrado previo en archivos de video largos: al ser un detector ligero, puede ejecutarse sobre fotogramas muestreados para localizar segmentos con presencia policial antes de un analisis mas costoso.
- Etiquetado asistido de datasets: las detecciones con umbral alto pueden usarse como preetiquetas para construir un dataset de vehiculos policiales y reentrenar o afinar el detector.
- Integracion en pipelines de vision con ONNX Runtime: la firma fija y los metadatos embebidos facilitan el despliegue en servicios con CPUExecutionProvider o en entornos con aceleracion WebGPU.
- Monitorizacion de flotas o zonas concretas: en escenarios donde solo interesa la librea del LVMPD, el detector especializado reduce falsos positivos frente a detectores genericos de "vehiculo".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las cifras de mAP, curva PR y umbral optimo por F1 se encuentran en el CHANGELOG de cada release, pero esos valores no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de pesos, la build fp16 (~57 MB) y la fp32 (~114 MB) caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo esta orientado a ejecucion en WebGPU (navegador) y en telefono, y puede correr en CPU con ONNX Runtime.
- Compatibilidad con GPU consumer: si, cualquier GPU con soporte WebGPU o CUDA puede ejecutarlo; el cuello de botella es la resolucion fija 512x512 y el preprocesado, no la memoria.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, WebGPU via onnxruntime-web), PyTorch con `weights.pt`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: la model card indica que la build fp16 con WebGPU tarda "bastante menos de un segundo" por fotograma en telefono; la build int8 discontinuada media mas de 10 s por fotograma en telefono. No se dan cifras exactas de throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia cualitativa de categoria, el modelo pertenece a la familia RF-DETR (Roboflow), que compite con detectores en tiempo real como YOLO (Ultralytics) y DETR clasico; sin embargo, no hay cifras de rendimiento en la informacion disponible para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| las-vegas-metro-rfdetr-small | no disponible | 512x512 fijo | no disponible | Apache 2.0 | Hugging Face (ONNX + PyTorch) |
| RF-DETR Small (base) | no disponible | no disponible | no disponible | no disponible | GitHub roboflow/rf-detr |
| YOLO (Ultralytics) | no disponible | variable | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especializacion estrecha: entrenado sobre una flota y librea concretas (LVMPD); puede no generalizar a otras agencias, regiones o vehiculos sin rotular.
- No apto para decisiones criticas de seguridad: la model card lo advierte explicitamente.
- Perdida de campo de vision: el preprocesado recorta al cuadrado central, lo que en un fotograma 16:9 descarta aproximadamente el 44% del ancho.
- Confianza dependiente del tamano aparente: el mismo vehiculo puntua por encima de 0.9 en un recorte a resolucion nativa y por debajo de 0.4 cuando el fotograma completo se reduce a 512x512; para vehiculos lejanos conviene un recorte mas ajustado en lugar de bajar el umbral.
- Umbrales no transferibles entre versiones: cada release recalibra la distribucion de puntuaciones y el corte optimo por F1 ha oscilado entre 0.07 y 0.77; hay que leer el CHANGELOG de la revision fijada y reajustar al actualizar.
- Numero de consultas variable: versiones hasta v3.5 emiten 100 consultas y releases posteriores 300; conviene derivar el numero de la longitud del tensor en lugar de fijarlo.
- Metadatos incompletos en versiones antiguas: builds anteriores a v3.7 tienen el mapa de metadatos vacio; v3.7 codifico `names` como JSON, por lo que las claves se leen como cadenas.
- Build int8 discontinuada: rendia mas de 10 s por fotograma en telefono; solo disponible fijando `revision="v3.3"`.
- Sin NMS integrado: el postprocesado corre a cargo del usuario.
- Riesgo de alucinacion en deteccion: como cualquier detector, puede producir falsos positivos en imagenes con patrones de color o forma similares a la librea; no se documentan sesgos especificos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/tuxracer/las-vegas-metro-rfdetr-small
- Repositorio RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
- Proyecto dashradar.app: https://github.com/tuxracer/dashradar-app
- CHANGELOG del modelo (referenciado en la model card): CHANGELOG.md en el repositorio de Hugging Face
