# tahadhiab/aravision-yolo11n-doc-seg-ncnn

## Resumen

AraVision YOLO11n Document Segmentation NCNN es un modelo de segmentación de instancias de una sola clase (`0: document`) derivado de `ultralytics/yolo11n-seg` y exportado a NCNN en precisión FP16 con entrada fija de 320x320 RGB. Lo publica el usuario `tahadhiab` como componente de segmentación de documentos para la aplicación AraVision AI, orientada a escaneo en dispositivos Android.

Su función concreta es localizar y segmentar la silueta de un documento en una fotografía, devolviendo una máscara que permite después aplicar corrección de perspectiva (rectificación) antes del OCR. La versión v1.1.0 corrige el problema de cajas delimitadoras holgadas en escenarios sim-to-real detectado en v1.0.0, entrenando con un corpus mixto de datos reales y sintéticos y evaluando sobre documentos fotografiados reales, donde obtiene mAP50 de máscara 0.9901 y un Mean Quad IoU de 0.9654.

El modelo gana relevancia por su orientación a despliegue en el borde: al estar exportado a NCNN FP16 con entrada de 320x320 y un backbone YOLO11n de escala nano, está pensado para inferencia en CPU/GPU móvil sin depender de la nube, en un contexto de privacidad de documentos de identidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-seg (detector de instancias con rama de máscaras, escala nano), exportado a NCNN FP16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 320x320 RGB) |
| Tipos de cuantizacion | FP16 (exportación NCNN); el repo incluye además artefactos ONNX |
| Idiomas soportados | ar, en (etiquetas del repo; el modelo no procesa texto, solo imagen) |
| Licencia | AGPL-3.0 |
| Formato de pesos | NCNN (`.param` / `.bin`, FP16) y ONNX |

## Arquitectura y entrenamiento

Se trata de una red YOLO11n-seg, es decir, un detector de una etapa con cabeza de segmentación de instancias añadida a la detección de cajas, en la variante nano de la familia YOLO11 de Ultralytics. El despliegue se hace sobre el runtime NCNN, con un contrato de inferencia explícito: `in0` como entrada 320x320 RGB normalizada en el rango [0, 1], `out0` de forma [37, 2100] y `out1` de forma [32, 80, 80], correspondientes a las salidas de detección/máscara y a los prototipos de máscara a resolución reducida. El modelo es de clase única: `document`.

El entrenamiento combina datos del mundo real y sintéticos. La model card atribuye los datos a `aginjoseph/document-segmentation-dataset`, `shregar/doc-midv500-id` (documentos de identidad del conjunto MIDV-500) y `tahadhiab/aravision-harddoc-synth-2.4k`, un conjunto sintético del propio autor. En validación mixta se reporta mAP50 (máscara) de 0.9999 y mAP50-95 (máscara) de 0.9788; en el conjunto de test de documentos fotografiados reales, mAP50 de 0.9901, mAP50-95 de 0.9793 y Mean Quad IoU de 0.9654. No se detalla el número de épocas, la composición exacta del corpus ni si hubo fases de ajuste fino adicionales.

## Capacidades

- Segmentación de instancias de una sola clase (`document`) sobre imágenes RGB.
- Localización y extracción de la silueta del documento, apta para estimación de cuadrilátero y corrección de perspectiva posterior (Mean Quad IoU de 0.9654 en test real).
- Detección robusta con dominios mixtos: documentos de identidad, documentos sintéticos y fotografías reales (el autor reporta mejora frente a v1.0.0 en el escenario sim-to-real).
- Ejecución en el dispositivo mediante NCNN, con entrada fija de 320x320 y pesos FP16.
- No soporta tool calling, ni generación de texto, ni agentes: es un componente puramente visual de segmentación.
- No dispone de modo de razonamiento ni etiquetas think; no hay procesamiento de audio.

## Casos de uso

- Escaneo de documentos en aplicaciones Android: el modelo se integra como paso previo al OCR para detectar el documento en la escena, recortarlo y rectificarlo; su formato NCNN FP16 con entrada 320x320 está pensado para ejecutarse localmente en el dispositivo.
- Digitalización de documentos de identidad (DNI, pasaporte, tarjetas): los datos de entrenamiento incluyen MIDV-500, por lo que la segmentación de documentos de identidad en fotografías es un escenario directo.
- Corrección de perspectiva en capturas fotográficas: la máscara y el cuadrilátero derivado (Mean Quad IoU 0.9654) permiten pasar de una foto tomada en ángulo a una imagen plana lista para procesamiento.
- Escaneo con privacidad local: al no requerir subida a la nube, encaja en aplicaciones de gestión documental que no pueden enviar documentos de identidad a servicios externos.
- Preprocesado en pipelines de OCR con cámara: detectar el documento antes de aplicar binarización o enderezado mejora la tasa de acierto del OCR posterior en aplicaciones móviles.
- Componente embebido en una app de gestión de archivos y recibos: detección automática del papel en la imagen para recortar y comprimir antes de almacenar.
- Prototipado rápido en entornos no móviles: con los artefactos ONNX del repo se puede validar el pipeline de segmentación en servidor antes de portarlo a NCNN.

## Benchmarks y rendimiento

| Split | mAP50 (mascara) | mAP50-95 (mascara) | Mean Quad IoU |
|---|---:|---:|---:|
| Mixed Val | 0.9999 | 0.9788 | no disponible |
| Real-World Test | 0.9901 | 0.9793 | 0.9654 |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval o similares no aplican a este tipo de modelo de segmentación).

## Requisitos de hardware

- Modelo de escala nano y entrada fija de 320x320, con pesos exportados en FP16: el coste de memoria es reducido y cabe con holgura en GPUs de consumo e incluso en CPU móvil.
- El tamaño del repo es de 0,6 GB, que incluye tanto los artefactos NCNN como los ONNX; el peso de inferencia individual es menor que el conjunto del repositorio.
- No se proporcionan cifras de VRAM ni de rendimiento (FPS, latencia, throughput) en la información disponible.
- Despliegue: runtime NCNN (Android y plataformas con soporte NCNN); los artefactos ONNX permiten usar ONNX Runtime, aunque no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de visión de este tipo.
- No se detallan GPU concretas (H100, A100, RTX 4090 ni otras) recomendadas.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AraVision YOLO11n doc-seg NCNN | Segmentación de documentos (clase única) | no disponible (escala nano) | 320x320 RGB | AGPL-3.0 | Repo de Hugging Face del autor |
| ultralytics/yolo11n-seg | Segmentación de instancias genérica | no disponible en esta informacion | no disponible | no disponible en esta informacion | Modelo base declarado por el autor |
| Otros segmentadores de documentos | Segmentación de documentos | no disponible | no disponible | no disponible | no disponible |

No hay en la información proporcionada datos de modelos de terceros con los que comparar métricas numéricas; la única comparación disponible es frente a la versión anterior v1.0.0 del propio modelo, que presentaba el problema sim-to-real de cajas holgadas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar a aplicaciones comerciales que integren el modelo, especialmente si se distribuye software que lo enlaza. Verificar con asesoría legal antes de uso comercial.
- Modelo de clase única: solo detecta `document`; no distingue tipos de documento ni segmenta partes internas (fotografía, texto, firmas).
- No se han publicado análisis de sesgo, robustez ante condiciones de iluminación adversas, rotaciones severas ni documentos parcialmente ocluidos.
- Riesgo de alucinación de máscara: al ser una red de segmentación, puede producir máscaras espurias en escenas con objetos rectangulares similares a papel; no se documenta umbral de confianza recomendado.
- Las métricas de validación son muy altas (mAP50 de 0.9999 en validación mixta), lo que sugiere cercanía al conjunto de entrenamiento; el test real, con 0.9901, es la referencia más fiable, pero solo está reportada por el autor sin verificación independiente.
- El repo tiene 0 descargas y 2 likes y fue creado en diciembre de 2026: el ecosistema y la documentación son incipientes, sin garantías de mantenimiento.
- No se especifica el esquema detallado de postprocesado (NMS, umbrales) necesario para reproducir las métricas.
- El campo de idiomas (ar, en) describe etiquetas del repositorio, no capacidades lingüísticas: el modelo no procesa texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tahadhiab/aravision-yolo11n-doc-seg-ncnn
- Modelo base: https://huggingface.co/ultralytics/yolo11n-seg (referencia declarada; enlace construido, no verificado en la búsqueda web)
- Dataset citado: https://huggingface.co/datasets/aginjoseph/document-segmentation-dataset (referencia en la model card)
- Dataset citado: https://huggingface.co/datasets/shregar/doc-midv500-id (referencia en la model card)
- Dataset sintético del autor: https://huggingface.co/datasets/tahadhiab/aravision-harddoc-synth-2.4k (referencia en la model card)
- No se han encontrado en la información disponible enlaces a papers, blogs, repos de código ni demos adicionales.
