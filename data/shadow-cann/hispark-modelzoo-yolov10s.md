# shadow-cann/hispark-modelzoo-yolov10s

## Resumen
YOLOv10s es un modelo de deteccion de objetos en tiempo real de la familia YOLOv10, desarrollado originalmente por el grupo THU-MIG (Tsinghua University, MIG). Esta ficha corresponde al espejo `shadow-cann/hispark-modelzoo-yolov10s`, una compilacion del modelo para acceleradores NPU HiSilicon dentro del ecosistema HiSpark/OpenHarmony, no al modelo original en PyTorch.

El modelo resuelve la deteccion de objetos en tiempo real eliminando la necesidad de Non-Maximum Suppression (NMS) en la inferencia y optimizando componentes de arquitectura, lo que reduce la sobrecarga de computo respecto a versiones anteriores de YOLO. Segun la model card, el checkpoint tiene 7.291 millones de parametros, 24.073 GFLOPs y entrada de 640x640. Ademas del modelo base se proporcionan tres artefactos `.om` compilados para distintos chips HiSilicon y precisiones (A16W8, FP16 y A8W8).

Es relevante ahora para desarrolladores que despliegan vision por computador en dispositivos HiSilicon/OpenHarmony, ya que ofrece un modelo de deteccion ya compilado y cuantizado listo para evaluar en NPU, aunque con restricciones de licencia para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10s (detector CNN de una etapa, libre de NMS) |
| Parametros totales | 7.291 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 640x640) |
| Tipos de cuantizacion | A16W8, FP16, A8W8 (artefactos `.om` compilados) |
| Idiomas soportados | zh (etiqueta de la model card); el modelo no procesa lenguaje natural |
| Licencia | no disponible en el repo; la card remite a la licencia de YOLOv10 v1.1 y prohibe uso comercial sin autorizacion del autor original |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon); tags indican onnx y pytorch como base |

## Arquitectura y entrenamiento
YOLOv10s es un detector de objetos CNN de una sola etapa. La innovacion principal de la familia YOLOv10 es la prediccion consistente con doble asignacion (dual labels assignment) y la head de deteccion libre de NMS, que permite obtener las cajas finales sin postprocesado NMS clasico, reduciendo la latencia end-to-end. La arquitectura de YOLOv10s se optimiza para menor coste computacional con un backbone y neck compactos; en este checkpoint se reportan 7.291 M de parametros y 24.073 GFLOPs con entrada 640x640.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens o imagenes, ni del proceso de alineacion (RLHF/DPO no aplica a vision). Los artefactos en el repo son modelos compilados para acelerador: `yolov10s_Hi3403_SVPNNN` en A16W8, `yolov10s_Hi3403_NNN` en FP16 y `yolov10s_610_svp_nnn` en A8W8, dirigidos a Hi3403V100 (con y sin SVP_NNN) y Hi3516CV610.

## Capacidades
- Deteccion de objetos en tiempo real sobre imagenes de entrada de 640x640.
- Salida de cajas envolventes y clases sin postprocesado NMS (beneficio central de YOLOv10).
- Inferencia compilada para NPU HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610).
- Ejecucion en OpenHarmony y Linux.
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling, agentes ni multimodalidad conversacional.
- No hay modo thinking, audio ni vision-lenguaje en esta ficha.

## Casos de uso
- Vigilancia y analitica de video en dispositivos HiSilicon: el modelo `.om` FP16 o A16W8 se despliega en NPU de Hi3403V100 para deteccion de objetos por fotograma sin coste de NMS, adecuado para edge computing con presupuesto de latencia bajo.
- Camaras IP con Hi3516CV610: el artefacto A8W8 esta orientado a chips de camara de bajo consumo, permitiendo deteccion local de intrusion o presencia sin enviar video a la nube.
- Automatizacion industrial en OpenHarmony: inspeccion de piezas o deteccion de defectos visuales en linea, usando la entrada 640x640 y las cuantizaciones int8 para reducir consumo energetico.
- Sistemas de conteo y analitica de trafico en edge: deteccion de vehiculos o peatones en dispositivos Linux con NPU, aprovechando la salida libre de NMS para pipelines en tiempo real.
- Control de accionamientos y robots: deteccion de obstaculos o marcadores en tiempo real en plataformas embebidas HiSilicon con inferencia local a baja latencia.
- Prototipado y evaluacion academica: los `.om` incluyen en el nombre el aviso de que son solo para aprendizaje/evaluacion, por lo que encajan en proyectos de investigacion o pruebas de concepto antes de licenciar la solucion comercial.
- Punto de partida para fine-tuning: al estar disponibles los tags pytorch y onnx y el upstream de HiSpark/modelzoo, un equipo puede reentrenar sobre su propio dataset de clases antes de compilar para NPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: no disponible de forma explicita; con 7.291 M de parametros el modelo es muy ligero (del orden de decenas de MB en FP16, y menos en int8). No obstante, el despliegue objetivo no es GPU sino NPU HiSilicon mediante `.om`.
- GPU recomendadas: no aplica para los artefactos `.om`; para el modelo base en PyTorch/ONNX puede ejecutarse en GPU consumer, aunque no se proporcionan requisitos oficiales.
- Cabe en GPU consumer: si, en principio por tamano (7.291 M de parametros), aunque no hay mediciones oficiales en la informacion.
- Chips de destino: Hi3403V100 SVP_NNN (A16W8), Hi3403V100 NNN (FP16), Hi3516CV610 (A8W8).
- Opciones de despliegue: runtime HiSilicon/OpenHarmony para los `.om`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| YOLOv10s (esta ficha, espejo HiSpark) | 7.291 M | Entrada 640x640 | No disponible; remite a YOLOv10 v1.1 y prohibe comercial sin autorizacion | Repo HF `shadow-cann/hispark-modelzoo-yolov10s`, upstream HiSpark/modelzoo | Compilado para NPU HiSilicon; artefactos `.om` |
| YOLOv10 (THU-MIG, original) | Familia YOLOv10 (varios tamanos) | Entrada 640x640 | GPL-3.0 (referencia `yolov10 v1.1 LICENSE`) | Repo `THU-MIG/yolov10` | Version PyTorch/ONNX de referencia; uso comercial sujeto a licencia y autorizacion |
| YOLOv8s (Ultralytics, referencia orientativa) | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | Alternativa de la misma categoria; datos no verificados en esta ficha |

No se dispone en la informacion de una comparativa con mediciones de rendimiento (mAP, latencia) entre estos modelos.

## Limitaciones y advertencias
- La model card indica explicitamente que el modelo es solo para aprendizaje y evaluacion; la integracion en producto requiere contactar al autor original para obtener licencia comercial.
- La licencia del repo no esta declarada como campo formal; se referencia la licencia de YOLOv10 v1.1 en GitHub, lo que introduce incertidumbre juridica para uso comercial.
- Los artefactos `.om` estan ligados a chips concretos (Hi3403V100, Hi3516CV610) y no son portables a otras plataformas sin recompilacion.
- El modelo solo hace deteccion de objetos; no procesa lenguaje natural, no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existen limitaciones tipicas de deteccion: objetos pequenos u ocluidos, condiciones de iluminacion adversas y clases no presentes en el entrenamiento.
- No se han publicado metricas de precision (mAP) en la informacion disponible, por lo que no se puede validar su rendimiento frente a la alternativa original sin evaluacion propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; el ecosistema de soporte y mantenimiento es limitado.
- El tag de idioma `zh` refleja la documentacion del autor original; el modelo no tiene capacidad multilingue.

## Enlaces
- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-yolov10s
- Portal card: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lojd1s5kv000
- Repositorio upstream HiSpark/modelzoo: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/samples_GPL/built-in/yolov10s
- Licencia de referencia YOLOv10 v1.1: https://github.com/THU-MIG/yolov10/blob/v1.1/LICENSE
