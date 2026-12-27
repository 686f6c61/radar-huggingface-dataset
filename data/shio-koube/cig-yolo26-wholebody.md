# Shio-Koube/CIG-YOLO26-WholeBody

## Resumen

CIG-YOLO26-WholeBody es un paquete de modelos de estimacion de pose de cuerpo completo (whole-body pose estimation) con 133 keypoints COCO-WholeBody, desarrollado por el usuario Shio-Koube. Combina un backbone YOLO26 truncado a su ultima capa P5 (eliminando el cuello PAN/FPN), un modulo CIG estatico (CIGPose: FastCIM + FastHGNN sobre el esqueleto anatomico y un hipergrafo de 6 partes) y una cabeza SimCC de clasificacion de coordenadas 1D. Resuelve la estimacion de pose top-down en entornos con recursos muy limitados, ofreciendo exportaciones ONNX opset 17 listas para ONNXRuntime, TensorRT o despliegue W4A8 en dispositivos edge como Jetson Nano.

Se distribuyen dos variantes: `YOLO26s-P5-DWSep + CIG + VisHead` (6,36M parametros, 3,48 GFLOPs a batch 1) destilada del profesor RTMW-x (70,2 AP) e incorporando una cabeza de visibilidad sin FLOPs que suprime falsos positivos en cara y manos no visibles; y `YOLO26l-P5 + CIG` (19,05M parametros, 14,72 GFLOPs), entrenada solo con COCO-WholeBody. Ambas operan sobre recortes top-down de 384x288. La relevancia inmediata reside en la eficiencia: con YOLO26n@512 como detector de personas, el pipeline completo de 4 personas corre en 31,8 ms (31,4 FPS) sobre CPU de 4 hilos, con 3,07x menos FLOPs que CIGPose-l.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone YOLO26 truncado en P5 (capas 0..10, C2PSA stride-32) + modulo CIG estatico (FastCIM + FastHGNN, GAU) + 2x SimCC 1D (576 bins X, 768 bins Y) + cabeza de visibilidad en variante s |
| Parametros totales | 6,36M (variante s, DWSep) / 19,05M (variante l) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (vision: recorte de entrada 384x288) |
| Tipos de cuantizacion | W4A8 mencionado como disponible para despliegue edge; resto no disponible |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX opset 17 (bs=1 y bs=4, paridad < 2e-6) |

## Arquitectura y entrenamiento

La arquitectura es una red top-down de estimacion de pose que sustituye el cuello PAN/FPN habitual por la salida P5 directamente. Sobre esa salida se intercala un modulo CIG estatico compuesto por `FastCIM` (estilo Eq. 8 de CIGPose) y `FastHGNN`, que modela relaciones sobre el esqueleto anatomico de 133 keypoints (`G_p`) y un hipergrafo de 6 partes (`G_h`) sin sincronizaciones de host ni `index_add_`, ademas de una unidad GAU con ReLU al cuadrado. La prediccion de coordenadas usa dos cabezas SimCC de clasificacion 1D con 576 bins en X y 768 bins en Y a la resolucion de 384x288. La variante s incorpora una cabeza de visibilidad sin FLOPs (`vis_logits`, entrenada con BCEWithLogitsLoss) y una perdida de consistencia contrafactual exacta Eq. (6) de CIGPose (`L_cf`) sobre las distribuciones SimCC.

El entrenamiento se realizo durante 400 epocas sobre COCO-WholeBody en las dos variantes. La variante s se destilo a partir del profesor `akore/rtmw-x-384x288`, mientras que la variante l se entreno sin destilacion. No se detalla el numero de tokens ni la composicion del dataset (es un modelo de vision) ni si hubo etapas de RLHF/DPO; 400 epocas es toda la informacion proporcionada.

## Capacidades

- Estimacion de pose de cuerpo completo con 133 keypoints: cuerpo, pies, cara y manos segun las 5 partes de COCO-WholeBody.
- Deteccion por coordenadas mediante SimCC 1D (clasificacion por bins, no regresion directa).
- Prediccion de visibilidad en la variante s (cabeza sin FLOPs) para reducir falsos positivos en cara y manos ocultas.
- Soporte de inferencia top-down y pipeline end-to-end acoplado con un detector de personas (YOLO26n@512).
- Exportacion a ONNX opset 17 en batch 1 y batch 4 con paridad numerica < 2e-6.
- Soporte de flip-test horizontal para incrementar la precision (flip_idx involutivo definido).
- Inferencia en CPU (4 hilos) y en aceleradores edge; compatible con ONNXRuntime y TensorRT.
- No dispone de capacidades de generacion de texto, codigo, matematicas, tool calling ni agentes.

## Casos de uso

- Analisis de videos de gimnasio en CPU: el modelo procesa recortes de personas a 384x288 con 161,8 FPS en CPU de 4 hilos (variante s), lo que permite estimar la postura en tiempo real o near-real-time sin GPU.
- Seguimiento de personas en camaras de seguridad con recursos limitados: el pipeline completo con YOLO26n@512 como detector corre a 31,4 FPS para 4 personas en CPU, adecuado para dispositivos embebidos sin aceleracion dedicada.
- Despliegue en Jetson Nano: las exportaciones ONNX opset 17 y la opcion W4A8 mencionada encajan con la memoria y el presupuesto de computo de esta clase de dispositivos, con inferencia por recorte.
- Extraccion de keypoints de manos y cara para interfaces gestuales: la cabeza de visibilidad de la variante s y la puntuacion combinada `simcc_prob * vis_prob` reducen falsos positivos en partes ocultas, relevantes para sistemas de reconocimiento de gestos.
- Aplicaciones de ergonomia o reeducacion fisica: los 133 keypoints permiten medir angulos articulares del cuerpo y los pies; el flip-test aporta precision extra en protocolos GT boxes (61,22 AP en variante s).
- Procesamiento por lotes en servidores sin GPU: el batch de 4 en CPU (48,4 FPS en variante s) permite anadir capacidad de pose estimation a flujos de video existentes sin provisionar hardware de aceleracion.

## Benchmarks y rendimiento

Resultados sobre COCO-WholeBody v1.0 val (5 partes oficiales, `person_area` completo, protocolo OKS):

| Variante | Protocolo | WB AP / AR | Body AP | Foot AP | Face AP | Hand AP |
|---|---|---|---|---|---|---|
| YOLO26s-P5-DWSep + CIG + VisHead | GT Boxes + Flip-Test | 61,22 / 67,44 | 71,01 | 65,44 | 76,21 | 50,12 |
| YOLO26s-P5-DWSep + CIG + VisHead | GT Boxes + No-Flip | 59,67 / 66,22 | 69,94 | 63,87 | 74,95 | 48,13 |
| YOLO26s-P5-DWSep + CIG + VisHead | E2E YOLO26n@512 + Top-Down (No-Flip) | 56,94 / 63,49 | 66,52 | 61,62 | 72,03 | 47,56 |
| YOLO26s-P5-DWSep + CIG + VisHead | E2E YOLO26n@512 + Top-Down (Flip-Test) | 58,25 / 64,58 | 67,17 | 63,18 | 73,03 | 49,59 |
| YOLO26l-P5 + CIG | GT Boxes + Flip-Test | 63,01 / 69,12 | 72,69 | 64,46 | 70,29 | 46,48 |
| YOLO26l-P5 + CIG | GT Boxes + No-Flip | 59,45 / 68,33 | 70,96 | 63,73 | 62,34 | 46,26 |
| YOLO26l-P5 + CIG | E2E YOLO26n@512 + Top-Down (No-Flip) | 57,78 / 65,28 | 67,30 | 62,76 | 56,02 | 46,99 |
| YOLO26l-P5 + CIG | E2E YOLO26n@512 + Top-Down (Flip-Test) | 58,95 / 66,02 | 68,11 | 63,52 | 58,12 | 48,44 |

| Metrica de eficiencia | YOLO26s-P5-DWSep (bs=1 / bs=4) | YOLO26l-P5 (bs=1 / bs=4) |
|---|---|---|
| Parametros | 6,36M | 19,05M |
| GFLOPs | 3,48 / 13,91 | 14,72 / 58,87 |
| Latencia CPU 4 hilos | 6,18 ms (161,8 FPS) / 20,65 ms (48,4 FPS) | 22,60 ms (44,2 FPS) / 69,14 ms (14,5 FPS) |

## Requisitos de hardware

- VRAM: no disponible de forma explicita. Con 6,36M parametros (variante s) en FP32 los pesos ocupan aproximadamente 25 MB, y con 19,05M (variante l) unos 76 MB; la memoria de activaciones es reducida para recortes 384x288.
- GPU recomendadas: no se especifican; la model card enfatiza despliegue en CPU y edge (Jetson Nano) y exportacion a TensorRT.
- Cabe en GPU consumer: si, con amplio margen en cualquier GPU actual dado el tamano de los pesos; no hay cifras de latencia en GPU en la informacion disponible.
- Opciones de despliegue: ONNXRuntime, TensorRT y despliegue W4A8 edge; exportaciones ONNX opset 17 con batches 1 y 4.
- Latencia y throughput en CPU de 4 hilos: variante s 6,18 ms (161,8 FPS) a bs=1 y 20,65 ms (48,4 FPS) a bs=4; variante l 22,60 ms (44,2 FPS) y 69,14 ms (14,5 FPS). Pipeline completo con YOLO26n@512 y 4 personas en variante s-CIG: 31,8 ms (31,4 FPS) total, 17,3 GFLOPs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIG-YOLO26-WholeBody (s, DWSep) | 6,36M | Recorte 384x288 | 61,22 AP (GT + Flip-Test) | Apache-2.0 | Hugging Face, ONNX |
| CIG-YOLO26-WholeBody (l) | 19,05M | Recorte 384x288 | 63,01 AP (GT + Flip-Test) | Apache-2.0 | Hugging Face, ONNX |
| RTMW-x-384x288 (profesor, `akore/`) | No disponible | 384x288 | 70,2 AP | No disponible | Hugging Face |
| CIGPose-l (referencia de la model card) | No disponible | No disponible | No disponible en detalle; se cita 10,7 GFLOPs/persona | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados dependen del recorte top-down; en modo E2E el AP cae entorno a 2-4 puntos respecto a GT boxes (p. ej., 58,25 vs 61,22 en variante s), por lo que el detector de personas condiciona el rendimiento final.
- La variante s pierde aproximadamente 1,8 puntos de WB AP frente a la variante l en el protocolo GT + Flip-Test (61,22 vs 63,01), por lo que la eleccion implica un compromiso precision/eficiencia.
- Los pies y las manos son las partes con peor rendimiento (48-50 AP en manos), lo que puede limitar aplicaciones que dependan de esos keypoints.
- La precision en cara y manos depende del uso de la cabeza de visibilidad y de la puntuacion combinada; usar `simcc_prob` sin visibilidad puede sobreestimar partes ocultas.
- No se reporta evaluacion en dominios distintos de COCO-WholeBody; el sesgo y la generalizacion a escenas no canonicas no estan documentados.
- No hay informacion sobre tamaño de dataset de entrenamiento, composicion ni datos de sesgo demografico.
- Riesgo de alucinacion no aplicable al tratarse de un modelo discriminativo, pero si existe riesgo de predicciones erroneas (clasificacion de bins incorrecta) en partes ocultas o recortes de baja calidad.
- Licencia Apache-2.0 permite uso comercial con atribucion; no se detallan restricciones adicionales por el profesor RTMW-x usedo en destilacion, cuyo licenciamiento no aparece en la informacion disponible.
- El repositorio se creo y actualizo el 2026-12-27 con 0 descargas y 0 likes; no existe evidencia de validacion por terceros ni de mantenimiento continuado.

## Enlaces

- Pagina del modelo: https://huggingface.co/Shio-Koube/CIG-YOLO26-WholeBody
- Paper CIGPose (citado en la model card): arXiv:2603.09418v2
- Profesor RTMW-x-384x288: https://huggingface.co/akore/rtmw-x-384x288
- MMPose (OpenMMLab RTMPose/RTMW): no disponible en la informacion proporcionada
- Ultralytics YOLO26: no disponible en la informacion proporcionada
- Archivos de codigo incluidos en el repo: `code/cig_yolo26.py`, `code/topdown_yolo26_simcc.py`, `code/eval_topdown_wholebody.py`, `code/prepare_yolo_wholebody.py`
