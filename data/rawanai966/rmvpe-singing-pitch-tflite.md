# rawanai966/RMVPE-singing-pitch-TFLite

## Resumen

RMVPE es un estimador de tono fundamental (f0) diseñado para voz cantada y música polifónica, publicado originalmente en Interspeech 2023 por Haojie Wei, Xueke Cao, Tangpeng Dan y Yueguo Chen. El modelo combina una U-Net profunda sobre espectrogramas log-mel con una GRU bidireccional que modela la evolución temporal del contorno de tono. El repositorio `rawanai966/RMVPE-singing-pitch-TFLite` distribuye una conversión a TFLite de los pesos originales, sin reentrenamiento ni cuantización, pensada para ejecución en dispositivos con kernels estándar de TensorFlow Lite y LiteRT sin operaciones personalizadas.

La relevancia de esta build reside en su portabilidad: el grafo convertido emplea únicamente operadores nativos (124 `CONV_2D`, 5 `TRANSPOSE_CONV`, 3.841 `BATCH_MATMUL`, entre otros) y reproduce el grafo ONNX float32 de referencia con una diferencia mediana de 0,0002 cents en el contorno de f0. La contrapartida es una limitación estructural: la forma de entrada está fijada a exactamente 320 tramas mel (3,2 s a 10 ms de hop), por lo que el uso en producción exige trocear el audio en ventanas de 320 tramas y recomponer los mapas de saliencia.

El modelo tiene 90.423.165 parámetros en float32 y un archivo principal de 364.088.508 bytes. No soporta idiomas ni texto: es un modelo de audio a audio cuya salida es un mapa de saliencia de 360 bins por trama del que se deriva el contorno de f0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepU-Net (E2E(4, 1, (2, 2))) con Conv2d(16,3), GRU bidireccional (384 a 256), Linear(512 a 360) y sigmoide |
| Parametros totales | 90.423.165 (float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 320 tramas mel (3,2 s a 10 ms de hop) |
| Tipos de cuantizacion | solo float32; el autor indica que no se aplico cuantizacion |
| Idiomas soportados | no disponible (modelo de audio, sin componente textual) |
| Licencia | MIT (Copyright (c) 2023 liujing04, 源文雨, Ftps, proyecto RVC); el repositorio de codigo de los autores es Apache-2.0 |
| Formato de pesos | TFLite float32 (`rmvpe_float32_320frames.tflite`, 364.088.508 bytes) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura E2E de RMVPE: un encoder/decoder DeepU-Net que opera sobre el espectrograma log-mel de entrada y extrae representaciones locales, seguido de una GRU bidireccional de 384 a 256 unidades que captura dependencias temporales largas, una capa lineal de 512 a 360 y una activación sigmoide que produce el mapa de saliencia sobre 360 bins de frecuencia. La salida se decodifica a f0 mediante un promedio ponderado local sobre 9 bins con umbral 0,03.

Esta build TFLite no ha sido reentrenada ni ajustada: los pesos son idénticos a los del checkpoint `rmvpe.pt` distribuido en `lj1995/VoiceConversionWebUI` (181.184.272 bytes, SHA-256 `6d62215f4306e3ca278246188607209f09af3dc77ed4232efdd069798c4ec193`). La conversión se realizó con onnx2tf 2.6.9 (backend `flatbuffer_direct`), TensorFlow 2.21.0, onnx 1.20.1, onnxsim y ai-edge-litert sobre Python 3.12. El único cambio estructural del grafo fue fijar el eje de tramas a 320 y plegar todas las formas con onnxsim; con el número de tramas fijo, onnx2tf desenrolla la GRU bidireccional en operaciones primitivas (12 `BATCH_MATMUL` por trama, 3.841 en total), lo que hace que el grafo convertido dependa del tamaño de ventana. El grafo resultante contiene 124 `CONV_2D`, 5 `TRANSPOSE_CONV`, 5 `AVERAGE_POOL_2D`, 3.841 `BATCH_MATMUL`, 1.281 `LOGISTIC`, 640 `TANH`, 640 `SUB`, 640 `SLICE`, 1.921 `MUL`, 5.183 `ADD`, 1.288 `RESHAPE`, 8 `CONCATENATION`, 4 `TRANSPOSE`, 5 `STRIDED_SLICE` y 1 `SPLIT`, sin operaciones custom ni Flex.

## Capacidades

- Estimación de tono fundamental (f0) sobre voz cantada y música polifónica a partir de espectrogramas log-mel.
- Generación de mapas de saliencia de 360 bins por trama, decodificables a un contorno de f0 continuo.
- Procesamiento por ventanas fijas de 320 tramas (3,2 s a 10 ms de hop) con capacidad de concatenar saliencias entre ventanas.
- Ejecución en kernels estándar de TFLite/LiteRT, sin operaciones personalizadas, lo que facilita el despliegue en dispositivos móviles y entornos embebidos.
- Uso como componente en pipelines de conversión de voz (voice conversion) y separación/transcripción de voz cantada.
- No dispone de tool calling, capacidades de agente, razonamiento textual, visión ni procesamiento multilingüe de texto.

## Casos de uso

- Conversión de voz (voice conversion): el contorno de f0 extraído por RMVPE se emplea como condición de tono en sistemas RVC y similares, donde la precisión del f0 determina la naturalidad de la voz convertida; esta build permite ejecutar la extracción en dispositivos sin soporte de ONNX Runtime.
- Corrección de afinación en producción musical: integración en plugins o servicios de mastering que extraen el f0 de pistas vocales para detectar desviaciones en cents y aplicar correcciones quirúrgicas ventana a ventana.
- Transcripción de voz cantada a notación: a partir del contorno de f0 y la segmentación por ventanas, derivar alturas y melodía para herramientas de transcripción automática a MIDI o partitura.
- Análisis de entonación para educación vocal: medir desviaciones de afinación en grabaciones de estudiantes con precisión de cents verificada frente al grafo de referencia (0,0002 cents de mediana).
- Detección de voz cantada frente a habla en pipelines de audio: el modelo robusto en música polifónica permite clasificar segmentos y activar rutas de procesamiento específicas.
- Despliegue en dispositivos móviles y embebidos: aplicaciones de karaoke, afinadores o procesadores de audio en tiempo casi real que requieren un runtime ligero (TFLite/LiteRT) sin dependencias de operadores exóticos.
- Generación de datasets de f0 para entrenamiento de modelos de síntesis: extracción masiva de contornos de tono sobre corpus de canto y habla.

## Benchmarks y rendimiento

Se publican mediciones de verificación frente al grafo ONNX de referencia bajo onnxruntime 1.26.0, en el mismo kernel, con un solo hilo de CPU, tramas de 10 ms, comparando la saliencia elemento a elemento y decodificando f0 con el decodificador del autor (promedio ponderado local sobre 9 bins, umbral 0,03).

| Audio | Tramas | Diferencia max abs de saliencia | Coseno de saliencia | f0 mediana |
|---|---|---|---|---|
| 75,0 s de canto solista en seco (VocalSet, 10 clips) | no disponible en el extracto | no disponible | no disponible | 0,0002 cents |
| 51,78 s de habla de LibriSpeech test-clean (10 hablantes) | no disponible en el extracto | no disponible | no disponible | no disponible |

El extracto proporcionado no incluye los valores completos de la tabla (percentil 95 de f0 ni porcentaje dentro de 50 cents). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 364 MB en float32; con activaciones y buffers de trabajo, se recomienda al menos 1 GB de memoria disponible.
- GPU recomendadas: no se publican mediciones en GPU; el autor verificó el modelo en una CPU de Kaggle con 16 GB de RAM.
- Cabe en GPU consumer: sí, cualquier GPU con al menos 2 GB de VRAM puede alojar el modelo, aunque no hay datos de latencia publicados.
- Opciones de despliegue: LiteRT / TensorFlow Lite (ai-edge-litert), intérprete Python de TFLite; también se dispone del grafo ONNX de referencia en `rawanai966/RMVPE-singing-pitch-ONNX` para onnxruntime.
- Latencia y throughput estimados: no disponibles. Las mediciones publicadas se limitan a la fidelidad numérica frente al grafo ONNX, no a tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RMVPE TFLite (este) | 90,4 M | 320 tramas mel fijas | MIT | TFLite | Build portable sin ops custom |
| RMVPE ONNX (referencia) | 90,4 M | dinamica | MIT | ONNX | Grafo del que deriva esta build |
| FCPE TFLite (mencionado en la card) | no disponible | no disponible | no disponible | TFLite | Misma metodologia de evaluacion; sin datos comparativos en el extracto |

No se dispone de datos de rendimiento ni de especificaciones de los modelos alternativos en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Entrada de forma fija: el grafo solo acepta exactamente 320 tramas mel (3,2 s a 10 ms de hop). Es obligatorio trocear y recomponer las saliencias; entradas de otra longitud fallan.
- El cambio de ventana obliga a recompilar el grafo: al desenrollar la GRU en operaciones primitivas, el número de `BATCH_MATMUL` escala con las tramas (3.841 a 320 tramas), por lo que no es posible reutilizar el archivo para otras duraciones.
- Discrepancia de licencias sin reconciliar: el repositorio de pesos declara MIT, mientras que el repositorio de código de los autores (Dream-High/RMVPE) es Apache-2.0; nada upstream documenta cuál gobierna el checkpoint, por lo que conviene revisar ambos textos antes de uso comercial.
- Sin datos de sesgo: no se han publicado análisis de sesgos por tipo de voz, idioma, rango vocal o género en la información disponible.
- Riesgo de errores en material denso: aunque el modelo está diseñado para música polifónica, no se documentan tasas de acierto ni umbrales de confianza para mezclas complejas en este extracto.
- Sin cuantización: el archivo es float32, lo que limita su uso en dispositivos con restricciones estrictas de memoria; no se ofrecen variantes int8.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rawanai966/RMVPE-singing-pitch-TFLite
- Versión ONNX de referencia: https://huggingface.co/rawanai966/RMVPE-singing-pitch-ONNX
- Paper original (Interspeech 2023): https://arxiv.org/abs/2306.15412
- Pesos originales (RVC WebUI): https://huggingface.co/lj1995/VoiceConversionWebUI
- Código que ejecuta estos pesos: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- Repositorio de código de los autores: https://github.com/Dream-High/RMVPE
- Licencia MIT del proyecto RVC: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/blob/main/LICENSE
