# openEuler/yolox_x_640

## Resumen

YOLOX-X 640 (IB-Robot) es un paquete de despliegue del detector de objetos YOLOX-X de Megvii, preentrenado sobre COCO a resolución 640×640, distribuido por el proyecto openEuler para el framework de robótica IB-Robot. No es un modelo nuevo: los pesos son el checkpoint oficial `yolox_x.pth` de la release 0.1.1rc0, sin modificar, y lo que aporta el repositorio es el empaquetado con artefactos compilados para hardware de borde Ascend 310P1 y Houmo xh2, junto con un manifiesto de despliegue y contratos de preprocesado y postprocesado documentados.

Su función dentro de la cadena de percepción HRI (interacción humano-robot) es detectar personas y entregar sus cajas delimitadoras a `openEuler/pear_parameter_network`, que se encarga de la regresión de parámetros humanos 3D. El modelo se ejecuta cada cinco fotogramas en la tubería validada, manteniendo la caja anterior en los fotogramas sin detección.

Es relevante para desarrolladores que necesiten un detector de personas con despliegue verificado en aceleradores de borde propietarios, con evidencia de validación numérica frente a PyTorch y ONNX Runtime (IoU mínimo de 0,998 y latencia media de ~19 ms en Ascend 310P1). La arquitectura es una CNN tipo YOLOX con head desacoplada y sin anchors, y el repositorio ocupa 1,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-X (CNN detectora, head desacoplada, anchor-free) |
| Parametros totales | no disponible (checkpoint de 793.463.373 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640×640×3) |
| Tipos de cuantizacion | no disponible (artefactos OM para Ascend 310P1 y HMM para Houmo xh2; el HMM usa bindings float16 en runtime) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pth`, ONNX (intermedio), Ascend `.om`, Houmo `.hmm` |

## Arquitectura y entrenamiento

YOLOX-X es un detector de objetos de una etapa basado en CNN, con cabeza desacoplada (clasificación y regresión en ramas separadas) y predicción anchor-free. La entrada es una imagen RGB float32 de forma [1, 3, 640, 640] en formato NCHW. La salida del grafo exportado es la salida cruda de la cabeza, con forma [1, 8400, 85]: cuatro canales de caja (cx, cy, w, h en unidades de rejilla sin decodificar), un canal de objectness y 80 puntuaciones de clase COCO. El grafo termina en la operación `Transpose` de la cabeza y no incluye decodificación de rejilla ni `Exp`, por lo que el consumidor debe aplicar el decode por nivel de anchor con strides 8/16/32.

Los pesos provienen del checkpoint oficial de Megvii YOLOX-X entrenado sobre COCO (51,1 mAP en val, 51,5 mAP en test según la model card). No hay reentrenamiento ni ajuste fino: la conversión a Ascend OM se hizo vía ONNX con ATC `--soc_version=Ascend310P1`, y la variante Houmo xh2 mantiene el mismo contrato semántico con bindings float16. El preprocesado documentado es letterbox a 640×640 con relleno de valor 114 pegado en la esquina superior izquierda (sin centrado), y el postprocesado requiere conversión cxcywh a xyxy, puntuación como objectness × confianza de clase, NMS agnóstico de clase con `conf_thre=0.01` y `nms_thre=0.65`, y filtrado de la clase COCO `person` (class_id=0).

## Capacidades

- Detección de objetos sobre las 80 clases de COCO, con énfasis en la clase `person`.
- Salida de cajas delimitadoras en coordenadas de la imagen original tras aplicar la inversa del letterbox.
- Inferencia en dos backends de borde: Ascend 310P1 (runtime ACL) y Houmo LQ50/M50 xh2 (runtime TCIM native 2.5.0).
- Contrato de inferencia fijo con batch 1 y entrada 640×640.
- Integración con el runtime unificado de IB-Robot mediante `inference_manifest.json` (schema v3) y adaptador `yolox_person` / `detect`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Percepción de personas en robots de servicio: el detector alimenta la cadena HRI entregando cajas que se pasan a `pear_parameter_network` para la regresión de parámetros humanos 3D, con detección cada cinco fotogramas y persistencia de la caja anterior en los intermedios.
- Seguimiento multi-persona en tiempo real: combinado con propagación de cajas por Kalman o flujo óptico (trabajo de runtime fuera del bundle), permite mantener identidades estables a 30 FPS con una latencia de modelo de ~19 ms.
- Despliegue en dispositivos de borde con NPU Ascend 310P1: el artefacto OM ya compilado evita la conversión en producción y ofrece un contrato de entrada y salida verificado frente a PyTorch y ONNX Runtime.
- Despliegue en hardware Houmo xh2 (LQ50/M50): la variante HMM con bindings float16 cubre plataformas alternativas de bajo consumo con el mismo contrato semántico.
- Control de aforo y presencia en espacios industriales o comerciales: al filtrar únicamente la clase `person` con NMS ajustado (conf 0,01 y NMS 0,65), el modelo sirve como contador de personas en cámaras fijas.
- Validación de pipelines de conversión de modelos: el repositorio incluye digests sha256 de pesos, ONNX y OM, lo que permite auditar la trazabilidad de una conversión a NPU en entornos regulados.
- Prototipado de robótica con IB-Robot: el manifiesto de despliegue y el adaptador permiten cargar el bundle como modelo externo sin modificar el repositorio Git del framework.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| COCO mAP val (pesos fuente Megvii) | 51,1 |
| COCO mAP test (pesos fuente Megvii) | 51,5 |
| Detecciones finales PyTorch / ONNX Runtime / ACL | 4 personas, idénticas |
| IoU mínimo frente a referencia | 0,998113 |
| Diferencia máxima de puntuación | 0,001894 |
| Diferencia máxima de bbox | 0,225 px |
| Latencia etapa de modelo (Ascend 310P1) | media ~19,000 ms, P95 ~19,667 ms, máx ~20,064 ms |

La latencia corresponde solo a la etapa de modelo; el letterbox, el decode y el NMS son coste adicional en host y deben presupuestarse por separado. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint PyTorch ocupa 793.463.373 bytes (~757 MB) y el repositorio completo 1,3 GB.
- GPU de referencia para la ruta PyTorch/ONNX: no especificada en la documentación; el despliegue validado es en NPU, no en GPU.
- Aceleradores soportados: Ascend 310P1 (SoC verificado con `npu-smi info`; Ascend310P3 no es un objetivo válido para este dispositivo) y Houmo LQ50/M50 (xh2).
- Cabe en GPU de consumo: no disponible (no se documenta ruta CUDA validada).
- Opciones de despliegue: runtime ACL para Ascend, TCIM native 2.5.0 para Houmo, y runtime unificado de IB-Robot mediante `load_inference_manifest("models/yolox_x_640", "ascend_310p")`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector CNN).
- Latencia y throughput: ~19 ms por inferencia en Ascend 310P1 (etapa de modelo, batch 1); en la tubería validada se ejecuta cada 5.º fotograma de un clip de 368 fotogramas a 30 FPS (74 invocaciones).

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia de categoría, el propio bundle declara que los pesos son idénticos al YOLOX-X oficial de Megvii, por lo que su precisión coincide con la del checkpoint upstream (51,1 mAP val). No hay datos en la información proporcionada para comparar con otros detectores como YOLOv8, YOLOv11 o RT-DETR.

## Limitaciones y advertencias

- La salida es la cabeza sin decodificar: el consumidor debe aplicar el decode por stride (8/16/32) y el NMS; no debe decodificarse dos veces, ya que en la ruta PyTorch `decode_in_outputs` se ejecuta dentro de `model(x)` con `decode_in_inference=True`.
- El letterbox no tiene desplazamiento de centrado: las cajas se remapean dividiendo solo por el ratio y recortando al marco.
- Solo se valida batch 1 y entrada 640×640; no hay datos sobre otros tamaños o lotes.
- La latencia reportada excluye preprocesado, decode y NMS en host, que deben presupuestarse aparte.
- El bundle no incluye propagación de cajas por Kalman o flujo óptico, reidentificación ni redetección por calidad; son trabajo de runtime externo.
- El modelo está entrenado sobre COCO y orientado a detección de personas; no hay información sobre sesgos demográficos, condiciones de iluminación adversas ni rendimiento en dominios distintos de COCO.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí hay riesgo de falsos positivos y falsos negativos propios de un detector con umbral de confianza bajo (0,01) compensado por NMS (0,65).
- Licencia Apache-2.0 tanto para el código y empaquetado como para los pesos upstream de Megvii; no se indican restricciones adicionales de uso comercial.
- El artefacto Ascend está compilado específicamente para Ascend 310P1; no es portable a Ascend310P3 ni a otras NPU sin reconversión.
- No hay información sobre idiomas ni capacidades lingüísticas porque el modelo no las tiene.

## Enlaces

- Hugging Face: https://huggingface.co/openEuler/yolox_x_640
- Modelo relacionado (regresión de parámetros humanos 3D): https://huggingface.co/openEuler/pear_parameter_network
- Framework IB-Robot: https://atomgit.com/openeuler/IB_Robot
- Repositorio YOLOX (Megvii): https://github.com/Megvii-BaseDetection/YOLOX
- Pesos originales `yolox_x.pth`: https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_x.pth
- Paper YOLOX (arXiv:2107.08430): https://arxiv.org/abs/2107.08430
