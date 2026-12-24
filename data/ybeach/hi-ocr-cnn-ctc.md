# ybeach/hi-ocr-cnn-ctc

## Resumen

HI-OCR CNN-CTC es un modelo experimental de reconocimiento óptico de caracteres (OCR) para texto manuscrito japonés de época premoderna (kuzushiji), desarrollado por el usuario ybeach. Se trata de una red convolucional inicializada aleatoriamente y entrenada con pérdida CTC sobre el dataset `ybeach/hi-ocr-dataset`, compuesto por recortes de caracteres y líneas verticales de documentos históricos japoneses.

El modelo es relevante no por su rendimiento, sino como caso documentado de fallo de entrenamiento reproducible: colapsó a la salida CTC blank en el 100 % de las líneas evaluadas (2.079 líneas de 132 páginas, CER del 100 %). El autor lo publica explícitamente para diagnóstico y reproducción ("Failed training run for reproducibility only. Do not use for transcription."), y no forma parte del sistema de producción HI-OCR v1.0.

La arquitectura es una CNN con pérdida CTC y vocabulario de 5.783 caracteres, distribuida en formato ONNX junto con `vocab.json` para su ejecución con `onnxruntime` en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con pérdida CTC (salida de logits por paso temporal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de altura 96 px y anchura hasta 4.576 px |
| Tipos de cuantizacion | no disponible (se distribuye en float32 para ONNX) |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.onnx` + `vocab.json`, más metadatos `run.json` y `evaluation.json`) |

## Arquitectura y entrenamiento

El modelo es una CNN de inicialización aleatoria entrenada con pérdida CTC, sin pesos preentrenados externos. La entrada es un tensor float32 de forma `[1, 1, 96, W]` (línea vertical recortada, rotada 90 grados, con tinta oscura sobre fondo claro) acompañado de un vector int64 con la anchura. La salida son IDs por paso temporal con el blank en la posición 0, que deben colapsarse antes de eliminar blancos. El vocabulario contiene 5.783 caracteres propios del modelo (sin contar el blank CTC).

Se entrenó durante una única época sobre 537.420 recortes (535.865 caracteres y 1.555 líneas parciales del primer snapshot público del dataset), con semilla 17, optimizador AdamW y tasa de aprendizaje 0,001, en CPU, procesando un elemento a la vez. Para garantizar suficientes pasos temporales para CTC, se estiró la dimensión vertical antes de rotar las líneas; ese estiramiento no está incluido en la CLI estándar. Los sellos y las rúbricas (kaō) quedaron fuera del entrenamiento. El colapso a la salida blank se observó en todos los 226.489 pasos válidos antes de la decodificación y su causa no está establecida.

## Capacidades

- Reconocimiento de texto manuscrito japonés kuzushiji en líneas verticales recortadas (funcionalmente colapsado: produce cadenas vacías en todos los casos evaluados).
- Entrada: imagen en escala de grises de una única línea vertical, altura 96 px, anchura hasta 4.576 px.
- Ejecución sobre ONNX Runtime (CPU).
- No localiza regiones de texto ni detecta sellos o marcas de firma.
- No dispone de tool calling, capacidades de agente, multimodalidad más allá de la imagen de entrada ni modo de razonamiento.

## Casos de uso

- Reproducción de fallos de entrenamiento CTC: sirve para reproducir y diagnosticar el colapso a blank en modelos CTC entrenados sin preentrenamiento, comparando los pesos originales con reentrenamientos controlados.
- Investigación sobre colapso CTC: base para estudiar por qué todos los pasos temporales devuelven el ID blank antes de la decodificación.
- Desarrollo de pipelines de OCR histórico japonés: como referencia negativa frente a la que medir modelos como NDL古典籍OCR, honkoku-ocr o HI-OCR v1.0 E10 sobre los mismos recortes de línea.
- Validación de infraestructura de inferencia ONNX: su interfaz (tensor `[1, 1, 96, W]`, vector de anchuras, colapso de IDs repetidos) sirve para probar el código de decodificación y el servido antes de sustituir los pesos por un modelo funcional.
- Auditoría de conjuntos de datos de manuscritos: permite examinar la composición del dataset `ybeach/hi-ocr-dataset` y las métricas agregadas en `evaluation.json`.
- Docencia sobre evaluación OCR: ilustra cómo se calcula el CER por página con normalización de referencias y por qué un sistema que emite cadenas vacías obtiene un 100 % de CER.
- No es adecuado para transcripción real de documentos, atención al cliente, generación de código ni ninguna tarea productiva.

## Benchmarks y rendimiento

| Material | Páginas | Caracteres de referencia | CNN-CTC | NDL古典籍OCR | honkoku-ocr | HI-OCR v1.0 E10 |
|---|---:|---:|---:|---:|---:|---:|
| Documentos (古文書) | 98 | 17.122 | 100,00 % | 20,10 % | 21,80 % | 13,13 % |
| Diarios y registros (古記録) | 34 | 7.409 | 100,00 % | 33,50 % | 30,09 % | 23,38 % |
| Total | 132 | 24.531 | 100,00 % | 24,15 % | 24,30 % | 16,22 % |

Métrica: tasa de error de caracteres (CER), menor es mejor; los valores por encima del 100 % son posibles con inserciones. Todos los sistemas usaron los mismos recortes de línea y el mismo orden de lectura; se concatenaron predicciones por página y se dividió la suma de distancias de edición de página entre el número total de caracteres normalizados de referencia. Las referencias provienen de alineaciones con bases de datos y pueden contener discrepancias. Se excluyeron los grupos de fuentes identificados en los registros de entrenamiento disponibles; el solapamiento con datos de preentrenamiento de terceros es desconocido. Las tres columnas de comparación usan predicciones archivadas y no miden el rendimiento de sistemas de extremo a extremo. El modelo CNN-CTC produjo 0 caracteres tras la normalización: 2.079 de 2.079 líneas vacías, 0 páginas con menor distancia de edición y 132 páginas con mayor distancia que HI-OCR v1.0 E10.

## Requisitos de hardware

- VRAM: entrenamiento e inferencia se realizaron en CPU; el modelo se sirve con `CPUExecutionProvider` de ONNX Runtime.
- GPU recomendadas: no disponible; no se reportan requisitos de GPU.
- Cabe en cualquier equipo con CPU: el repo ocupa 0,0 GB y el modelo se ejecuta sobre un tensor de una sola línea (`[1, 1, 96, W]`, W hasta 4.576).
- Opciones de despliegue: ONNX Runtime (CPU); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Dependencias de inferencia: `huggingface_hub`, `numpy`, `opencv-python-headless` y `onnxruntime`. SHA-256 del ONNX: `239910270c0f2400c38b93fc3cc5e02d784388efb8adb4662e448ed28d259668`. Deben usarse `model.onnx` y `vocab.json` de la misma revisión.

## Comparativa con modelos similares

| Modelo | Tipo | CER total (mismo conjunto) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| HI-OCR CNN-CTC (este) | CNN + CTC, inicialización aleatoria | 100,00 % | CC BY 4.0 | ONNX en Hugging Face |
| NDL古典籍OCR | OCR de documentos históricos japoneses | 24,15 % | no disponible | predicciones archivadas en la evaluación |
| honkoku-ocr | OCR de documentos históricos japoneses | 24,30 % | no disponible | predicciones archivadas en la evaluación |
| HI-OCR v1.0 E10 | Reconocedor de producción de HI-OCR | 16,22 % | no disponible | no disponible |

Comparación de parámetros, contexto y disponibilidad de los tres sistemas de referencia: no disponible. La comparación de CER corresponde únicamente al reconocimiento de línea sobre los mismos recortes, sin detección de línea ni orden de lectura propios.

## Limitaciones y advertencias

- Fallo total: el modelo emite cadenas vacías en el 100 % de las líneas evaluadas; no debe usarse para transcripción.
- Entrenado durante una sola época en CPU sobre 537.420 recortes; la causa del colapso a blank no está determinada.
- No realiza detección de regiones de texto ni reconoce sellos o rúbricas (kaō), excluidos del entrenamiento.
- El vocabulario es específico de este modelo (5.783 caracteres); mezclar archivos de revisiones distintas produce salidas incorrectas.
- La API espera una línea vertical ya recortada, rotada y redimensionada a altura 96 px con anchura máxima 4.576; el estiramiento vertical usado en entrenamiento no está en la CLI estándar.
- Las métricas de referencia provienen de alineaciones con bases de datos y pueden contener discrepancias; el solapamiento con datos de preentrenamiento de terceros es desconocido.
- Licencia CC BY 4.0 para pesos y vocabulario: exige atribución a ybeach, enlace al modelo y a la licencia, e indicación de cambios. Las imágenes y anotaciones de entrenamiento conservan sus propios términos.
- Sesgos y riesgo de alucinación: no aplica de forma práctica, ya que la salida es siempre vacía; no se documentan sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ybeach/hi-ocr-cnn-ctc
- Dataset de entrenamiento: https://huggingface.co/datasets/ybeach/hi-ocr-dataset
- Snapshot usado en el entrenamiento: https://huggingface.co/datasets/ybeach/hi-ocr-dataset/tree/188c208a4cbb1c0e1d3c6be6b71f2cc8c0108019
- DOI del dataset: https://doi.org/10.57967/hf/12774
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
