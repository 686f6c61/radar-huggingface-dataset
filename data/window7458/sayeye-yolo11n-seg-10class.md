# window7458/sayeye-yolo11n-seg-10class

## Resumen

SayEye YOLO11n-seg (10 clases) es un modelo de segmentación de instancias basado en la arquitectura YOLO11n-seg de Ultralytics, ajustado por el autor window7458 para el proyecto SayEye, un asistente de movilidad para peatones con discapacidad visual desarrollado como trabajo de fin de grado en la Universidad de Inha (equipo Insight). El modelo detecta y segmenta peligros presentes en aceras y pasos de cebra de Corea del Sur a partir de la cámara de un teléfono móvil.

El modelo cubre diez clases orientadas a la seguridad peatonal: persona, bicicleta, patinete, motocicleta, coche, autobús, otros vehículos, obstáculo, escaleras y semáforo. Se distribuye en dos formatos: pesos nativos de Ultralytics (`.pt`) y una exportación ONNX (opset 12) pensada para ejecutarse en el navegador dentro de la demo del proyecto.

Se trata de un modelo de nicho, con un tamaño de repositorio de 0.0 GB y sin descargas ni valoraciones registradas en el momento de la consulta. Su relevancia radica en el caso de uso: segmentación de instancias en tiempo real sobre hardware limitado (smartphone) para asistencia a personas con discapacidad visual, un escenario donde la latencia y el consumo energético son críticos. La información publicada por el autor es muy escasa en cuanto a datos de entrenamiento, métricas y procedencia del dataset.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11n-seg (Ultralytics), segmentación de instancias |
| Parámetros totales | no disponible (la variante "n" de YOLO11-seg es la más pequeña de la familia; el autor no publica el recuento exacto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (se distribuyen pesos `.pt` y ONNX en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión; las clases están en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (opset 12) |
| Resolución de entrada | 640 px (imgsz 640) |
| Número de clases | 10 |
| Tamaño del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El modelo se basa en YOLO11n-seg, la variante compacta de la familia YOLO11 de Ultralytics para segmentación de instancias. Esta arquitectura combina un backbone convolucional con un cuello de agregación de características y una cabeza que predice simultáneamente cajas delimitadoras, máscaras de instancia y clases, en una sola pasada (diseño de una etapa). La variante "n" (nano) está optimizada para inferencia de baja latencia en dispositivos con recursos limitados, lo que encaja con el despliegue previsto sobre la cámara de un smartphone.

No se han publicado detalles sobre el proceso de entrenamiento: ni el número de imágenes, ni la composición del dataset, ni si se partió de pesos preentrenados en COCO y se hizo fine-tuning, ni las técnicas de aumento de datos empleadas. Tampoco se documenta si hubo validación específica sobre aceras y pasos de cebra coreanos. La model card solo indica que el modelo está ajustado para detectar peligros en esos entornos y proporciona los dos artefactos de pesos. Cualquier afirmación sobre el pipeline de entrenamiento sería especulativa.

## Capacidades

- Segmentación de instancias en imágenes: genera máscaras por objeto además de cajas delimitadoras, para las diez clases definidas.
- Detección de peatones (clase `person`), vehículos de dos ruedas (`bicycle`, `scooter`, `motorcycle`), vehículos de cuatro ruedas (`car`, `bus`, `other_vehicle`).
- Detección de elementos de infraestructura peatonal: `obstacle`, `stairs`, `traffic_light`.
- Inferencia en resolución 640 px, adecuada para tiempo real en dispositivos móviles.
- Exportación ONNX (opset 12) para ejecución en navegador, lo que permite despliegue web sin backend de inferencia.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente perceptivo de visión por computador.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión aumentada ni procesamiento de audio.

## Casos de uso

- Asistencia a peatones con discapacidad visual: el modelo procesa el flujo de la cámara del smartphone y segmenta obstáculos, escaleras y vehículos en tiempo real; la máscara permite estimar la proximidad y la extensión del peligro para generar avisos de audio o vibración.
- Navegación en pasos de cebra: la detección de `traffic_light` y `car`/`bus` permite avisar al usuario del estado del cruce y de la presencia de vehículos en la calzada.
- Detección de escaleras y desniveles: la clase `stairs` con máscara de instancia permite identificar la geometría de la escalera y alertar antes de que el usuario llegue a ella.
- Demo web de accesibilidad: la exportación ONNX (opset 12) permite ejecutar el modelo directamente en el navegador mediante la demo de Hugging Face Spaces, sin necesidad de servidor, útil para validación y divulgación del proyecto.
- Investigación en seguridad peatonal: el modelo sirve como base para estudiar la detección de riesgos en aceras urbanas coreanas y comparar con otros detectores en el mismo dominio.
- Prototipado de aplicaciones de movilidad asistida: al ser un YOLO11n-seg estándar, se integra fácilmente en pipelines de Ultralytics y sirve como punto de partida para fine-tuning con datos locales de otras ciudades.
- Análisis offline de grabaciones: procesamiento por lotes de vídeo de aceras para auditar puntos peligrosos o generar mapas de riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de mAP, IoU de máscaras, latencia ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información publicada. Para una variante nano de segmentación a 640 px, el consumo típico es de pocos cientos de MB, pero el autor no lo documenta.
- GPU recomendadas: no especificadas. El modelo está pensado para ejecutarse en el procesador del smartphone o en el navegador vía ONNX, no en GPU de servidor.
- ¿Cabe en GPU de consumo? No hay datos oficiales; por el tamaño de la variante nano, es previsible que sí en cualquier GPU de consumo moderna, pero no se confirma.
- Opciones de despliegue: Ultralytics (Python, pesos `.pt`), ONNX Runtime (exportación `.onnx`, opset 12) y, en general, cualquier runtime compatible con ONNX. No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SayEye YOLO11n-seg (10 clases) | Segmentación de instancias, 10 clases de seguridad peatonal | no disponible (variante nano) | 640 px | AGPL-3.0 | Hugging Face |
| YOLO11n-seg (Ultralytics, COCO) | Segmentación de instancias, 80 clases generales | no disponible en la información | 640 px | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLOv8n-seg (Ultralytics) | Segmentación de instancias, 80 clases generales | no disponible en la información | 640 px | AGPL-3.0 | Ultralytics / Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La diferencia principal de SayEye frente a los modelos COCO es el conjunto de clases (10 frente a 80), orientado a seguridad peatonal, y el ajuste específico al dominio de aceras coreanas.

## Limitaciones y advertencias

- Dataset y entrenamiento no documentados: se desconoce el número de imágenes, la procedencia y la distribución de clases, lo que impide evaluar la robustez y el posible sesgo geográfico (probablemente limitado a Corea del Sur).
- Sin métricas publicadas: no hay mAP, IoU ni matrices de confusión, por lo que no se puede verificar la calidad del modelo.
- Riesgo de falsos negativos en clases poco representadas (`other_vehicle`, `obstacle`, `stairs`), con implicaciones directas de seguridad para el usuario final.
- Sin descargas ni validación comunitaria: el modelo no ha sido evaluado por terceros.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial o la integración en productos propietarios requiere revisión legal y, en general, liberar el código derivado bajo la misma licencia.
- Uso previsto como asistencia, no como sustituto de ayudas técnicas certificadas: no debe emplearse como único sistema de seguridad para personas con discapacidad visual.
- Sin soporte multilingüe ni de texto: limitado a percepción visual.
- No se documentan limitaciones de contexto porque no aplica; sí aplica la limitación de resolución de entrada (640 px).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/window7458/sayeye-yolo11n-seg-10class
- Demo (Hugging Face Spaces): https://huggingface.co/spaces/window7458/sayeye-hitbox-demo
- Código del proyecto: https://github.com/window7458/sayeye
- Ultralytics (framework base): https://github.com/ultralytics/ultralytics
