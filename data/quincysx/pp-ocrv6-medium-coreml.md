# QuincySx/pp-ocrv6-medium-coreml

## Resumen
pp-ocrv6-medium-coreml es una conversión a Core ML de los grafos oficiales de detección y reconocimiento de texto de PP-OCRv6 (variante Medium) de PaddleOCR. Lo publica el usuario QuincySx y su objetivo es ejecutar la tubería completa de OCR —detector de cajas de texto y reconocedor de líneas— de forma local en dispositivos Apple (macOS 14 y iOS 17 o superior), sin dependencias de PaddlePaddle ni de PyTorch en tiempo de inferencia.

El paquete incluye dos variantes de precisión: FP16 (69,60 MB compilado, 46,41 MB en archivo comprimido) e INT8 simétrico por canal con activaciones en FP16 (35,47 MB compilado, 20,44 MB en archivo comprimido). Ambas comparten un diccionario de 18.708 entradas y admiten chino, inglés y japonés, con decodificación CTC voraz y salida de logits ya normalizados por softmax.

Su relevancia actual es de índole práctica: permite integrar OCR multilingüe en aplicaciones macOS e iOS o en scripts locales sobre Apple Silicon con un consumo de almacenamiento inferior a 70 MB, sin servicio en la nube y sin GPU dedicada. El repositorio se publicó el 29 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DBNet (probabilidad de mapa) más reconocedor CRNN con CTC; grafos PaddleOCR PP-OCRv6 Medium convertidos a Core ML MIL y compilados como ML Programs |
| Parametros totales | No disponible (el repositorio ocupa 0,2 GB; los tamaños por bundle no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); resolución de entrada del detector limitada a 1152×864, 864×1152 o 960×960, y reconocedor con altura fija de 48 px y anchos de 160, 320, 640, 960 o 1536 px |
| Tipos de cuantizacion | FP16 (pesos y cómputo) e INT8 simétrico por canal con activaciones FP16 (umbral de pesos 512 en detector y 16.384 en reconocedor) |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundles Core ML compilados (`.mlmodelc`) empaquetados en `.tar.gz`; los grafos fuente son ONNX |

## Arquitectura y entrenamiento
El modelo replica la arquitectura de dos etapas de PP-OCRv6 Medium. El detector es una red de segmentación de texto tipo DBNet que produce un mapa de probabilidad (`prob_map`, forma 1×1×H×W) a partir de entradas NCHW en orden de canales BGR, normalizadas con media [0,485, 0,456, 0,406] y desviación [0,229, 0,224, 0,225], con relleno de ceros. Sobre ese mapa se aplica el postprocesado estándar de DBNet con umbral binario 0,20, umbral de caja 0,45 y ratio de unclip 1,4.

El reconocedor recibe cada línea recortada a 48 px de altura, normalizada con `pixel / 127,5 - 1` y rellenada a la derecha hasta el ancho de bucket más pequeño que encaje. Su salida son logits con forma 1×T×18.710 (10.000 caracteres del diccionario más índices especiales), que se decodifican con CTC voraz: argmax, colapso de duplicados consecutivos y eliminación del índice en blanco 0. El alfabeto se define como `[""] + caracteres + [" "]`, con el espacio en el índice 18.709.

La conversión no utiliza PyTorch: se descargan los grafos ONNX fijados por revisión de los repositorios `PaddlePaddle/PP-OCRv6_medium_det_onnx` y `PaddlePaddle/PP-OCRv6_medium_rec_onnx`, se verifica su SHA-256 y se baja el grafo ONNX a MIL de Core ML con coremltools 9.0. Una modificación técnica destacable es la sustitución de una expansión dinámica de reshape de ONNX por una expansión equivalente de eje singleton, necesaria para conservar las predicciones correctas en CPU. No se proporcionan datos de entrenamiento, número de tokens ni uso de RLHF o DPO, ya que se trata de una conversión directa de modelos preentrenados.

## Capacidades
- Detección de regiones de texto en imágenes (mapa de probabilidad con cajas delimitadoras medidas en píxeles de la imagen original, desde la esquina superior izquierda).
- Reconocimiento de líneas de texto con puntuación de confianza media por token.
- OCR multilingüe limitado a chino, inglés y japonés con un único diccionario de 18.708 entradas.
- Ejecución local en macOS 14+ e iOS 17+ mediante ML Programs precompilados.
- Selección automática de dispositivo en Core ML o ejecución forzada solo en CPU.
- Dos niveles de fidelidad y tamaño (FP16 e INT8) para ajustar el compromiso entre precisión y almacenamiento.
- No incluye clasificación de orientación, clasificación de contenido sensible ni detección de caras; para documentos rotados es necesario un postprocesador de detector con cuadriláteros y rectificación previa de cada recorte.

## Casos de uso
- Digitalización de capturas de pantalla en macOS: el script `recognize.py` incluido implementa un pipeline horizontal completo con OpenCV, NumPy y Core ML que devuelve texto, confianza y cajas; es adecuado para indexar o extraer texto de capturas de forma local sin subir imágenes a un servicio externo.
- Extracción de texto en aplicaciones Swift para macOS e iOS: los bundles `PPOCRv6Det.mlmodelc` y `PPOCRv6Rec.mlmodelc` se cargan directamente con Core ML y se alimentan con un multi-array Float32 llamado `x`, por lo que encajan en apps nativas que necesitan OCR sin red.
- Archivado y búsqueda de documentos escaneados en entornos sin conexión: con menos de 70 MB de modelo compilado y ejecución en Apple Silicon, se puede procesar lotes de imágenes en un portátil sin GPU, manteniendo los datos en el propio equipo.
- Procesamiento de documentos en japonés y chino en flujos de trabajo locales: el diccionario compartido de 18.708 caracteres cubre zh, en y ja, lo que permite OCR de material multilingüe con un único paquete y sin modelos adicionales.
- Integración en pipelines de automatización de escritorio: un script de línea de comandos basado en el ejemplo puede extraer texto de capturas antes de aplicar reglas o enviar los resultados a un índice local, con verificación de integridad SHA-256 del archivo descargado.
- Despliegue en iOS con presupuesto de almacenamiento reducido: la variante INT8 ocupa 20,44 MB en archivo comprimido y 35,47 MB compilada, adecuada para apps móviles que necesitan OCR básico y pueden tolerar cambios en mayúsculas y espacios en las predicciones.
- Prototipado rápido de evaluaciones de OCR: el script `validate-coreml.py` permite comparar las salidas de Core ML con los grafos ONNX fijados, útil para equipos que quieran certificar la fidelidad de la conversión antes de integrarla.
- Test de regresión sobre documentos estructurados: los mismos grafos sirven como referencia frente a cambios en el pipeline de visión de una aplicación, gracias a la conversión reproducible con revisiones fijadas de los ONNX.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta verificaciones de fidelidad frente a los grafos ONNX de referencia en Apple M4 Pro (macOS 27.2.1, Xcode 27.2):

| Comprobacion | FP16 | INT8 |
|---|---|---|
| Texto decodificado identico en cinco anchos y dos configuraciones de computo | 10 / 10 | 10 / 10 |
| IoU minimo de la mascara del detector en tres formas y dos configuraciones | 0,9944 | 0,9854 |
| Fragmentos de referencia acertados en 32 capturas sinteticas zh/en (608 fragmentos, sensible a mayusculas) | 601 / 608 | 601 / 608 |

Los siete fallos en ambos casos corresponden a instancias de la cadena "OpenAI". El conjunto es una regresión estrecha con frases repetidas, ocho tamaños de fuente y fondos claros y oscuros, y no estima la precisión general de OCR. No se han medido latencia ni throughput.

## Requisitos de hardware
- Almacenamiento: 46,41 MB (FP16) o 20,44 MB (INT8) en archivo comprimido; 69,60 MB (FP16) o 35,47 MB (INT8) una vez compilado y descomprimido.
- VRAM estimada: no aplica como VRAM de GPU dedicada; el modelo usa memoria unificada en Apple Silicon y ejecuta CPU o Neural Engine/GPU según la selección automática de Core ML.
- Hardware probado: Apple M4 Pro con macOS 27.2.1 y Xcode 27.2.
- Compatibilidad declarada: macOS 14+ e iOS 17+; los Intel Mac y los dispositivos iOS no se incluyeron en la evaluación, por lo que deben validarse por separado.
- GPU recomendadas: no procede; el despliegue está orientado a Apple Silicon y a CPU de Apple.
- Cabe en GPU de consumo convencional: no aplica (no hay runtime CUDA ni paquete GGUF en este repositorio).
- Opciones de despliegue: Core ML (Swift), coremltools 9.0 para inspección y conversión, el script Python `recognize.py` con OpenCV y NumPy, y el validador `validate-coreml.py` con onnxruntime para comparar con ONNX. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| QuincySx/pp-ocrv6-medium-coreml | Core ML (detector DBNet + reconocedor CTC), FP16/INT8 | 69,60 MB FP16 / 35,47 MB INT8 compilado | zh, en, ja | Apache 2.0 | Disponible (publicado el 29/12/2026, 0 descargas) |
| QuincySx/pp-ocrv6-small-coreml | Core ML, conversion pequena de la misma familia | No disponible | No disponible | No disponible | Disponible, referenciado por el autor |
| PaddlePaddle/PP-OCRv6_medium_det_onnx | ONNX del detector original | No disponible | No aplica (es detector) | No disponible | Modelo base fijado por revision |
| PaddlePaddle/PP-OCRv6_medium_rec_onnx | ONNX del reconocedor original | No disponible | No disponible | No disponible | Modelo base fijado por revision |

## Limitaciones y advertencias
- Sesgos: no se documenta ninguna evaluación de sesgo; el rendimiento en idiomas distintos de zh, en y ja no está soportado.
- Alucinacion y errores de reconocimiento: la variante INT8 puede alterar predicciones de texto, incluido el uso de mayúsculas y los espacios, frente a FP16; el propio autor lo advierte.
- Evaluación limitada: la validación se hizo con 32 capturas sintéticas y no estima la precisión general de OCR; Intel Mac e iOS no fueron probados.
- Orientación de página: no hay clasificador de orientación; los documentos rotados requieren un postprocesador con cuadriláteros y rectificación previa de cada recorte.
- Líneas largas: el reconocedor usa anchos fijos (160 a 1536 px); las líneas anormalmente largas deben dividirse.
- Contenido sensible: el modelo no clasifica contenido sensible ni detecta caras; no es apto para moderación de contenido.
- Cuantización: Core ML Tools 9 puede emitir avisos de escalas cero durante la cuantización; hay que verificar la salida compilada antes de desplegar.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el aviso y la licencia incluidos en el archivo comprimido.
- Producción: no hay métricas de latencia, throughput ni evaluación en hardware distinto del M4 Pro; la variable de entorno o configuración de dispositivo (automático frente a solo CPU) afecta a la reproducibilidad de las salidas.

## Enlaces
- Hugging Face: https://huggingface.co/QuincySx/pp-ocrv6-medium-coreml
- Variante FP16: https://huggingface.co/QuincySx/pp-ocrv6-medium-coreml/resolve/main/ppocrv6-medium-coreml-fp16.tar.gz
- Variante INT8: https://huggingface.co/QuincySx/pp-ocrv6-medium-coreml/resolve/main/ppocrv6-medium-coreml-int8.tar.gz
- Version pequeña de la misma familia: https://huggingface.co/QuincySx/pp-ocrv6-small-coreml
- Detector ONNX base: PaddlePaddle/PP-OCRv6_medium_det_onnx, revision 61323801669c338b7891481ec7bac61ce31b576a
- Reconocedor ONNX base: PaddlePaddle/PP-OCRv6_medium_rec_onnx, revision 50c7eacafc52fa7bcf4194e8cd08e46f8558504b
- Scripts incluidos en el repositorio: `recognize.py`, `validate-coreml.py`, `convert-ppocr-coreml.py`, `SHA256SUMS.txt`
- Paper, blog o demo adicionales: no disponible
