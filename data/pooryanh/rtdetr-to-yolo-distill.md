# pooryanh/rtdetr-to-yolo-distill

## Resumen

RTDETR-To-YOLO-Distill es un conjunto de pesos publicados por el desarrollador pooryanh (Pourya Hoseini) que acompaña al repositorio del mismo nombre. Se trata de un experimento de destilación de conocimiento en el que un detector RT-DETR-R50vd basado en transformer actúa como profesor y se destila en un estudiante YOLO26n de tipo CNN con 17 veces menos parámetros. El objetivo es la detección de objetos en imágenes aéreas del conjunto VisDrone-DET, un escenario especialmente difícil por la densidad de objetos pequeños y la escasez de etiquetas.

El repositorio no distribuye un modelo único, sino una familia de checkpoints y exportaciones ONNX que cubren distintos regímenes de entrenamiento: profesor supervisado con presupuesto completo de etiquetas, estudiante con un octavo del presupuesto, estudiante entrenado solo con pseudoetiquetas del profesor (sin cajas humanas) y estudiante supervisado con destilación. Además se incluyen exportaciones FP32 e INT8 con cuantización post-entrenamiento controlada por precisión y soporte para construir motores TensorRT.

Su relevancia actual reside en dos frentes: por un lado, demuestra que la destilación desde un transformer hacia una CNN compacta permite reducir drásticamente el coste computacional manteniendo una precisión razonable en detección aérea; por otro, aborda el problema práctico de la escasez de etiquetas combinando aprendizaje semisupervisado con cuantización INT8 que apenas degrada las métricas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Profesor: RT-DETR-R50vd (transformer con backbone ResNet-50vd). Estudiante: YOLO26n (CNN, detector sin NMS) |
| Parámetros totales | No disponible de forma explícita; el estudiante tiene 17 veces menos parámetros que el profesor |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantización | FP32 e INT8 (Q/DQ ONNX, cuantización post-entrenamiento) |
| Idiomas soportados | No aplica (detección de objetos; etiquetas de clase en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pth con pesos EMA), ONNX (opset 17, batch estático 1), TensorRT (generado por el usuario) |

## Arquitectura y entrenamiento

El profesor es un RT-DETR-R50vd, un detector end-to-end basado en transformer con backbone ResNet-50vd que produce 300 consultas de objeto con logits de clase y cajas normalizadas. El estudiante es un YOLO26n, una CNN compacta y sin NMS que emite directamente 300 detecciones en formato `[x1, y1, x2, y2, score, class]`. La destilación combina pérdidas sobre logits suaves y sobre características intermedias (soft logit y feature KD), no solo sobre las salidas finales.

El entrenamiento se realizó sobre VisDrone2019-DET, con un presupuesto completo de 6.471 imágenes etiquetadas y variantes reducidas a un octavo (805 imágenes). Se exploraron cuatro regímenes: profesor supervisado completo, estudiante supervisado con destilación a presupuesto completo, estudiante semisupervisado con destilación a un octavo del presupuesto, y estudiante entrenado únicamente con pseudoetiquetas generadas por el profesor (cero cajas humanas). La innovación destacable es la cuantización INT8 post-entrenamiento con puerta de precisión, en la que el motor TensorRT se construye solo si la pérdida de precisión es aceptable; en el estudiante la cabeza de detección se mantiene en FP32 para preservar la calidad de las cajas.

## Capacidades

- Detección de objetos en imágenes aéreas con 10 clases: peatón, personas, bicicleta, coche, furgoneta, camión, triciclo, triciclo con toldo, autobús y motocicleta.
- Inferencia end-to-end sin NMS en el estudiante YOLO26n, lo que simplifica el postprocesado y reduce latencia.
- Detección con 300 consultas fijas por imagen en ambas arquitecturas.
- Exportación a ONNX (opset 17) con entrada estática `[1, 3, 736, 1280]` y despliegue en ONNX Runtime sin dependencias del repositorio.
- Construcción de motores TensorRT a partir de los ficheros ONNX, incluida la variante INT8 con Q/DQ.
- Aprendizaje semisupervisado y con pseudoetiquetas: el estudiante puede entrenarse sin cajas humanas usando solo las predicciones del profesor.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües; es un detector puro.

## Casos de uso

- Vigilancia aérea con drones: el estudiante YOLO26n, al ser 17 veces más pequeño que el profesor, puede ejecutarse en hardware embebido a bordo de un dron para detectar peatones y vehículos en tiempo real, mientras el profesor se reserva para etiquetado offline.
- Análisis de tráfico urbano: con entrada fija de 736×1280 y salida de 300 detecciones sin NMS, el modelo es adecuado para procesar secuencias de cámaras de tráfico y contar vehículos por clase (coche, furgoneta, camión, autobús).
- Etiquetado automático de nuevos datasets: usar el profesor RT-DETR-R50vd para generar pseudoetiquetas sobre imágenes aéreas no anotadas y entrenar un estudiante con el régimen teacher-only documentado, que alcanza 19,82 mAP@0.5:0.95 sin ninguna caja humana.
- Despliegue en producción con TensorRT INT8: construir el motor a partir del ONNX INT8 y mantener la cabeza en FP32 para preservar la precisión de las cajas, con una caída documentada de solo 0,63 puntos de mAP@0.5:0.95 en el estudiante supervisado.
- Aforo y seguridad en espacios públicos: detección de peatones y personas en imágenes de vigilancia aérea nocturna o con poca luz, escenarios incluidos en las visualizaciones del autor (calles al atardecer y de noche).
- Investigación en destilación transformer a CNN: los checkpoints y el código permiten reproducir los cuatro regímenes de entrenamiento y estudiar el efecto de la destilación de logits y características en detectores aéreos.
- Gestión de aparcamientos: detección de coches y furgonetas en imágenes de parking con sol bajo, uno de los escenarios mostrados en la model card.

## Benchmarks y rendimiento

Resultados sobre VisDrone-DET test-dev (1.610 imágenes), condición limpia, umbral de confianza 0,001.

| Modelo | Entrenamiento | mAP@0.5:0.95 | mAP@0.5 |
|---|---|---:|---:|
| RT-DETR-R50vd (profesor) | Supervisado, 6.471 imágenes | 26,55 | 44,15 |
| RT-DETR-R50vd FP32 ONNX | — | 26,56 | 44,20 |
| RT-DETR-R50vd INT8 ONNX | — | 26,59 | 44,19 |
| YOLO26n estudiante | Semisupervisado + KD, 805 imágenes | 16,34 | 28,72 |
| YOLO26n estudiante | Solo pseudoetiquetas del profesor | 19,82 | 34,34 |
| YOLO26n estudiante | Supervisado + KD, presupuesto completo | 20,04 | 34,04 |
| YOLO26n estudiante FP32 ONNX | — | 20,04 | 34,06 |
| YOLO26n estudiante INT8 ONNX | Cabeza en FP32 | 19,41 | 33,02 |

## Requisitos de hardware

- El estudiante YOLO26n es un modelo CNN compacto (17 veces menos parámetros que el profesor) y cabe holgadamente en GPU de consumo; no se publica el número exacto de parámetros ni la VRAM estimada.
- El profesor RT-DETR-R50vd, con backbone ResNet-50vd y 300 consultas, requiere más memoria; se recomienda una GPU con al menos 8-16 GB para inferencia en FP32 a resolución 736×1280.
- GPU recomendadas: RTX 4090, A100 o H100 para el profesor; cualquier GPU consumer reciente (RTX 3060 en adelante) para el estudiante.
- Despliegue mediante ONNX Runtime (CPU o GPU), TensorRT (motores construidos por el usuario a partir de los ONNX) o PyTorch con los checkpoints `.pth`.
- Los motores TensorRT no se incluyen porque dependen de la versión de TensorRT y de la GPU concreta; deben construirse localmente.
- No se publican cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | mAP@0.5:0.95 (VisDrone test-dev) | Licencia |
|---|---|---|---|---|
| RT-DETR-R50vd (profesor) | No disponible | 736×1280 | 26,55 | AGPL-3.0 (según repo) |
| YOLO26n estudiante supervisado + KD | 17 veces menos que el profesor | 736×1280 | 20,04 | AGPL-3.0 |
| YOLO26n estudiante solo pseudoetiquetas | 17 veces menos que el profesor | 736×1280 | 19,82 | AGPL-3.0 |

No se dispone de datos de otros detectores comparables (por ejemplo, variantes de YOLO de la familia oficial o DETR estándar) en la información proporcionada, por lo que la comparativa se limita a las variantes internas del propio repositorio.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en imágenes aéreas de VisDrone con 10 clases; no es un detector de propósito general y fallará en dominios distintos.
- La resolución de entrada es fija (736×1280) y el preprocesado no preserva la relación de aspecto (resize simple, sin letterbox), lo que puede degradar la detección en imágenes con proporciones muy distintas.
- El estudiante supervisado con destilación pierde aproximadamente 6,5 puntos de mAP@0.5:0.95 respecto al profesor (20,04 frente a 26,55), una brecha considerable que debe tenerse en cuenta en aplicaciones críticas.
- La variante INT8 del estudiante cae 0,63 puntos de mAP@0.5:0.95 y 1,04 puntos de mAP@0.5 respecto a FP32; la cabeza de detección debe mantenerse en FP32 para limitar la degradación.
- Los checkpoints `.pth` no incluyen estado del optimizador ni del scheduler, por lo que no permiten reanudar los entrenamientos originales, solo inferencia o fine-tuning.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el código derivado; conviene revisar las implicaciones antes de desplegar en producción.
- Riesgo de sesgo hacia las condiciones de VisDrone (escenas urbanas diurnas y nocturnas de China); el rendimiento en otras geografías o condiciones meteorológicas no está documentado.
- No se han publicado métricas de calibración, falsos positivos por clase ni comportamiento ante oclusiones extremas.
- El modelo es de 2026 según los metadatos del repositorio; verificar la compatibilidad de los ONNX con la versión de ONNX Runtime y TensorRT utilizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pooryanh/rtdetr-to-yolo-distill
- Repositorio GitHub: https://github.com/pouryahoseini/RTDETR-To-YOLO-Distill
- Dataset VisDrone2019-DET: https://github.com/VisDrone/VisDrone-Dataset
