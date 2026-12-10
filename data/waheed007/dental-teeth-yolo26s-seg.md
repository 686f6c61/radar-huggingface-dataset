# Waheed007/dental-teeth-yolo26s-seg

## Resumen

dental-teeth-yolo26s-seg es un modelo de segmentación de instancias basado en YOLO26s-seg, desarrollado por Waheed Iqbal (usuario Waheed007 en Hugging Face), especializado en la detección, contorneado y numeración FDI de piezas dentales en radiografías panorámicas. El modelo resuelve una tarea concreta de imagen médica: localizar cada diente en una ortopantomografía, generar su máscara de segmentación y asignarle su número FDI (del 11 al 48), lo que facilita el trabajo de odontólogos y sistemas de gestión clínica.

Se trata de un modelo de visión por computador puramente de segmentación, sin capacidades de generación de texto ni procesamiento del lenguaje. Su relevancia radica en que combina detección, segmentación y clasificación en una única pasada de inferencia a 1024 píxeles, con un rendimiento declarado de 0,940 de mAP@50 en máscaras y un 98,2 % de recall sobre un conjunto de test de 92 radiografías y 2.403 dientes.

El modelo se distribuye en dos formatos (pesos Ultralytics `.pt` y ONNX con entrada fija `[1,3,512,1024]`) y está pensado como proyecto de investigación, no como dispositivo médico certificado. Su licencia AGPL-3.0 deriva del uso del framework Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s-seg (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32 vía `.pt` y ONNX; cuantización no documentada) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de clase son números FDI) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (Ultralytics) y `.onnx` (entrada `[1,3,512,1024]`) |
| Resolución de entrada | 1024 px (entrenamiento e inferencia de referencia) |
| Número de clases | 32 (numeración FDI 11-48) |
| Dataset de entrenamiento | humansintheloop/teeth-segmentation-on-dental-x-ray-images (598 radiografías) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26s-seg de Ultralytics, una red de segmentación de instancias de una sola etapa que predice simultáneamente cajas delimitadoras, máscaras por instancia y la clase asociada. La clase predicha corresponde directamente al número FDI del diente, de modo que la clasificación y la segmentación se resuelven en la misma pasada. El índice de clase `i` se mapea al número dental universal `i+1`, y el atributo `names` del modelo expone las etiquetas FDI.

El entrenamiento se realizó sobre 598 radiografías panorámicas del dataset Humans in the Loop, con anotaciones CC0 e imágenes procedentes de la Panoramic radiography database de López et al. (CC BY 4.0). La partición fue 70/15/15 mediante hash determinista de los nombres de fichero. Se entrenó a 1024 px, con volteos horizontales desactivados de forma explícita porque el espejado intercambiaría los números dentales izquierda-derecha, hasta 120 épocas con parada temprana, en 41 minutos sobre una única GPU T4. No se documenta uso de RLHF ni de técnicas de alineación, algo esperable en un modelo de visión supervisado.

## Capacidades

- Detección de todas las piezas dentales presentes en una radiografía panorámica.
- Segmentación de instancias: genera la máscara de cada diente individual.
- Clasificación con numeración FDI (11-48) por diente detectado.
- Salida con puntuación de confianza por detección, útil para umbralizar en producción.
- Inferencia en navegador mediante ONNX Runtime Web (demo pública disponible).
- Ejecución en GPU y CPU a través de Ultralytics y ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.
- No dispone de capacidades multimodales más allá de la imagen de entrada.

## Casos de uso

- **Preprocesado en sistemas de gestión odontológica**: el modelo puede segmentar y numerar automáticamente los dientes de una ortopantomografía para rellenar el odontograma del paciente, reduciendo la introducción manual de datos.
- **Asistencia al diagnóstico radiográfico**: las máscaras por diente permiten aislar cada pieza para mediciones (longitud, área) o para alimentar modelos posteriores de detección de caries o pérdida ósea.
- **Herramienta educativa en odontología**: la demo web en el navegador permite a estudiantes practicar la identificación de la numeración FDI sobre radiografías reales con retroalimentación inmediata.
- **Triaje y control de calidad de datasets**: el modelo puede usarse para verificar la completitud de anotaciones en nuevos conjuntos de radiografías panorámicas, detectando dientes no etiquetados o etiquetas erróneas.
- **Investigación en imagen médica dental**: sirve como línea base reproducible (pesos, notebook y evaluación públicos) para comparar nuevas arquitecturas de segmentación dental.
- **Integración en pipelines de análisis por lotes**: con el formato ONNX de entrada fija `[1,3,512,1024]` puede desplegarse en servidores con ONNX Runtime para procesar lotes de radiografías de forma desatendida.
- **Aplicaciones cliente ligeras**: la exportación ONNX permite ejecutar la inferencia en el navegador sin enviar imágenes médicas a un servidor, lo que ayuda a cumplir requisitos de privacidad.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test reservado (92 radiografías, 2.403 dientes):

| Métrica | Valor |
|---|---|
| mAP@50 (máscaras) | 0,940 |
| mAP@50-95 (máscaras) | 0,601 |
| Recall (dientes encontrados) | 98,2 % |
| Precisión de detección | 89,7 % |
| Exactitud de numeración (sobre dientes encontrados) | 89,5 % |
| Dice medio | 0,895 |
| Velocidad (T4, 1024 px) | 72 ms/imagen |

El autor indica que entre el 96 % y el 98 % de los errores de numeración son desviaciones de una posición dentro de la misma arcada, y que no se observaron errores de espejo izquierda-derecha. Modelos mayores (YOLO26m-seg, YOLO11m-seg) quedaron a menos de un punto en todas las métricas, lo que sugiere que el tamaño `s` es suficiente para esta tarea. No se han publicado comparaciones con otros modelos de segmentación dental fuera de los citados.

## Requisitos de hardware

- Entrenamiento de referencia: una GPU NVIDIA T4 (41 minutos, 120 épocas máximas con parada temprana).
- Inferencia a 1024 px: 72 ms por imagen en T4, lo que equivale a unos 14 imágenes por segundo en esa GPU.
- VRAM estimada: no disponible de forma explícita; por el tamaño del modelo `s` de YOLO26-seg y la resolución de entrada, es previsible que quepa holgadamente en GPUs de consumo, aunque el dato no está publicado.
- GPUs recomendadas: T4 (validada por el autor), así como A100, H100 o RTX 4090 para mayor throughput; cualquier GPU consumer reciente debería ser suficiente para inferencia individual.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 o superiores, aunque no se documenta una medición concreta.
- Opciones de despliegue: Ultralytics (Python), ONNX Runtime, ONNX Runtime Web (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 72 ms/imagen en T4 a 1024 px; el throughput en otras GPUs no está publicado.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto/resolución | Rendimiento | Licencia |
|---|---|---|---|---|---|
| dental-teeth-yolo26s-seg | Segmentación y numeración FDI dental | no disponible | 1024 px | mAP@50 0,940; Dice 0,895 | AGPL-3.0 |
| YOLO26m-seg (variante mayor) | Segmentación de instancias genérica | no disponible | 1024 px | dentro de ~1 punto en todas las métricas (según el autor) | AGPL-3.0 |
| YOLO11m-seg | Segmentación de instancias genérica | no disponible | 1024 px | dentro de ~1 punto en todas las métricas (según el autor) | AGPL-3.0 |

No se dispone de datos publicados que comparen este modelo con otros sistemas específicos de segmentación dental, por lo que la comparativa se limita a las variantes de YOLO citadas por el propio autor.

## Limitaciones y advertencias

- Proyecto de investigación: no es un dispositivo médico y no debe usarse para diagnóstico clínico sin validación regulatoria.
- Entrenado con imágenes de una única fuente; el rendimiento en radiografías de otras máquinas no se ha medido.
- La numeración se degrada cuando faltan varias piezas dentales en la arcada.
- La precisión de detección (89,7 %) implica falsos positivos que deben filtrarse con umbrales de confianza en producción.
- Cerca del 10 % de los dientes detectados reciben una numeración incorrecta, mayoritariamente desviada una posición.
- Licencia AGPL-3.0: el uso comercial en servicios de red obliga a liberar el código fuente derivado; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- No procesa texto ni otros idiomas; las etiquetas de salida son exclusivamente numéricas (FDI).
- Los volteos horizontales están desactivados en entrenamiento por coherencia anatómica, lo que puede reducir la robustez ante imágenes con orientación atípica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Waheed007/dental-teeth-yolo26s-seg
- Demo en navegador: https://waheediqbal-developer.github.io/dental-xray-segmentation/
- Código, notebook de entrenamiento y evaluación: https://github.com/Waheediqbal-developer/dental-xray-segmentation
- Dataset de entrenamiento: https://huggingface.co/datasets/humansintheloop/teeth-segmentation-on-dental-x-ray-images
- Perfil del autor: https://waheediqbal-developer.github.io
- Framework Ultralytics: https://github.com/ultralytics/ultralytics
