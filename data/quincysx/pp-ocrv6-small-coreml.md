# QuincySx/pp-ocrv6-small-coreml

## Resumen

`pp-ocrv6-small-coreml` es una conversión nativa a Apple Core ML (formato `MLProgram`, requiere iOS 17+ / macOS 14+) de los modelos de detección y reconocimiento de texto de PaddlePaddle PP-OCRv6 Small, realizada por el usuario QuincySx a partir de los pesos ONNX oficiales. El paquete incluye dos artefactos: un detector de regiones de texto (`PPOCRv6Det`) y un reconocedor CTC (`PPOCRv6Rec`), ambos con formas estáticas enumeradas (`EnumeratedShapes`) para aprovechar el Apple Neural Engine y la GPU Metal sin dependencias de runtime C++ de terceros.

La propuesta de valor es el despliegue en dispositivo: el pipeline completo ocupa 14,9 MB desempaquetado en FP16 y 7,9 MB en INT8 con cuantización simétrica por canal solo de pesos (W8A16), lo que permite ejecutar OCR multilingüe (chino, inglés y japonés) en iPhone, iPad y Mac Apple Silicon con latencias de página completa en torno a 157-159 ms. Es relevante ahora porque elimina la necesidad de servir un backend de OCR en la nube para casos de digitalización de menús, etiquetas, documentos y cartelería en aplicaciones móviles.

El modelo no es un LLM ni un modelo generativo: es un pipeline OCR de dos etapas (detección basada en DB + reconocimiento CTC) con un diccionario de 18.708 tokens y 18.710 clases de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas: detector de texto basado en DB (Differentiable Binarization) + reconocedor CTC; grafo Core ML MIL (`MLProgram`) con formas estáticas enumeradas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen, no texto) |
| Tipos de cuantizacion | FP16 y INT8 peso-solo simétrico por canal (W8A16, activaciones en FP16) |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mlmodelc` precompilado (Core ML), empaquetado en `.tar.gz`; conversión desde ONNX |
| Tamano del repositorio | 0.0 GB (según metadatos de Hugging Face) |
| Tamano de artefactos | FP16: 14,9 MB desempaquetado (4,9 MB det + 10,0 MB rec) / 12,58 MB tarball; INT8: 7,9 MB desempaquetado (2,6 MB det + 5,3 MB rec) / 6,20 MB tarball |
| Entrada del detector | `x`: `(1, 3, H, W)`, Float32 BGR normalizado ImageNet (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`), relleno de ceros |
| Salida del detector | `prob_map`: `(1, 1, H, W)` |
| Buckets del detector | `1152×864` (vertical), `864×1152` (horizontal), `960×960` (cuadrado) |
| Entrada del reconocedor | `x`: `(1, 3, 48, W)`, BGR normalizado a `[-1, 1]` (`px / 127.5 - 1`), relleno de ceros a la derecha |
| Salida del reconocedor | `logits`: `(1, T, 18710)` probabilidades softmax |
| Buckets del reconocedor | `W ∈ {160, 320, 640, 960, 1536}` |
| Diccionario | 18.708 tokens en `characters.json`; añadir `""` en el índice 0 (blank CTC) y `" "` en el índice 18709 para 18.710 clases |
| Requisitos de plataforma | iOS 17+ / macOS 14+ |

## Arquitectura y entrenamiento

El pipeline sigue el diseño clásico de PP-OCR: primero un detector DB que produce un mapa de probabilidad de texto, del que se extraen cajas orientadas mediante post-procesado (umbral `0.2`, puntuación media de caja `0.45`, `unclip ratio` `1.4` y caja orientada de área mínima remapeada desde la región escalada activa a las coordenadas de origen). Después, cada recorte se redimensiona a altura 48 y se pasa por el reconocedor CTC, que decodifica con argmax voraz sobre 18.710 clases, colapsa duplicados consecutivos y descarta el índice blank 0.

La conversión se hizo directamente desde los ONNX oficiales de PaddlePaddle (`PP-OCRv6_small_det_onnx` y `PP-OCRv6_small_rec_onnx`) a Core ML MIL mediante un script reproducible sin PyTorch (`convert-ppocr-coreml.py`). La innovación técnica principal es el uso de `EnumeratedShapes` estáticas: en lugar de formas dinámicas, el grafo declara un conjunto fijo de resoluciones (tres para el detector, cinco anchos para el reconocedor), lo que permite compilar el modelo a `.mlmodelc` y ejecutarlo en ANE/GPU Metal con baja sobrecarga. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino o RLHF en el modelo original de PaddlePaddle.

## Capacidades

- Detección de regiones de texto en imágenes con cajas orientadas (soporta texto inclinado y vertical).
- Reconocimiento de texto impreso y manuscrito, según los benchmarks del autor sobre menús, envases, pizarras y carteles.
- Soporte multilingüe limitado a chino, inglés y japonés (el diccionario de 18.708 tokens incluye glifos CJK y latinos).
- Ejecución completamente en dispositivo en iOS 17+ y macOS 14+ mediante Core ML (`MLComputeUnits.all`), con aceleración en Apple Neural Engine y GPU Metal.
- Dos variantes de precisión intercambiables: FP16 (máxima fidelidad) e INT8 (menor huella en disco).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni generación de texto libre: es un modelo de visión de propósito específico.

## Casos de uso

- Digitalización de menús de restaurante en apps de iOS: el pipeline detecta y reconoce texto en fotos de menús en chino, inglés o japonés con una latencia de página completa de ~157 ms en Apple Silicon, lo que permite ofrecer traducción o búsqueda de platos sin enviar la imagen a un servidor.
- Escaneo de etiquetas y envases en comercio electrónico: el reconocedor CTC con buckets de ancho hasta 1536 procesa líneas largas de ingredientes o códigos de producto; la variante INT8 (7,9 MB) es adecuada para apps con restricciones estrictas de tamaño de bundle.
- Accesibilidad en iOS: lectura en voz alta de carteles, pizarras o documentos capturados con la cámara, ejecutando el modelo en el ANE sin conexión a red.
- Extracción de datos en logística y almacén: lectura de etiquetas de envío y códigos impresos en dispositivo, con el detector configurado en buckets vertical/horizontal/cuadrado para adaptarse a la orientación de la captura.
- Digitalización de documentos y notas manuscritas: el autor reporta buen rendimiento en pizarras y menús manuscritos; útil para apps de notas que convierten fotos de apuntes en texto indexable.
- Procesamiento por lotes en macOS Apple Silicon: integración en herramientas de escritorio que digitalizan archivos de imágenes localmente, aprovechando la compilación `.mlmodelc` y la ausencia de dependencias C++ de terceros.
- Preprocesado para pipelines de RAG sobre documentos escaneados: el OCR en dispositivo alimenta un índice local antes de pasar el texto a un LLM, reduciendo la exposición de datos sensibles.

## Benchmarks y rendimiento

Evaluación del autor sobre 16 fotos reales de menús y envases multilingües con 43 frases de referencia CJK/latinas, más 16 menús manuscritos, de pizarra, densos o inclinados, usando `MLComputeUnits.all` en Apple Silicon:

| Variante | Tamano desempaquetado (det + rec) | Tarball | Recall de frases de referencia (43) | Lineas en 40 fotos / confianza media | `det` medio | Pagina completa media |
|---|---:|---:|---:|---:|---:|---:|
| FP16 | 14,9 MB (4,9 + 10,0 MB) | 12,58 MB | 39 / 43 (90,7%) | 1.496 lineas / 0,9537 | 25,6 ms | 157,4 ms |
| INT8 (W8A16) | 7,9 MB (2,6 + 5,3 MB) | 6,20 MB | 39 / 43 (90,7%) | 1.486 lineas (-0,67%) / 0,9529 | 24,8 ms | 158,9 ms |

Notas del autor: la cuantización INT8 reduce la huella en disco ~47% sin ganancia de velocidad apreciable; se observan pequeñas pérdidas en casos límite (aproximadamente 0,7% menos de líneas en pizarras muy densas o texto vertical y derivas puntuales de diacríticos en manuscrito borroso). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- Huella en disco: 14,9 MB (FP16) o 7,9 MB (INT8) desempaquetados; 12,58 MB y 6,20 MB respectivamente en tarball.
- Plataforma mínima: iOS 17+ o macOS 14+ con Core ML `MLProgram`.
- Aceleración: Apple Neural Engine y GPU Metal; el autor evaluó con `MLComputeUnits.all`.
- Cabe holgadamente en cualquier iPhone o iPad compatible con iOS 17 y en cualquier Mac Apple Silicon; no está pensado para GPU NVIDIA ni para servidores x86.
- Despliegue: Core ML nativo (`.mlmodelc`); no se ofrecen variantes GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida por el autor: ~25 ms de detección y ~157-159 ms de página completa en Apple Silicon; no se reporta throughput en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|
| pp-ocrv6-small-coreml (este) | OCR detección + reconocimiento, Core ML | 14,9 MB FP16 / 7,9 MB INT8 | zh, en, ja | Apache-2.0 | iOS 17+ / macOS 14+ (ANE/Metal) |
| PaddlePaddle PP-OCRv6 Small ONNX (origen) | OCR detección + reconocimiento, ONNX | no disponible en la información proporcionada | zh, en, ja | Apache-2.0 | Multiplataforma con runtime ONNX |
| Apple Vision (VNRecognizeTextRequest) | OCR integrado del sistema | no disponible | variable según versión de iOS | Propietaria de Apple | iOS / macOS |
| Tesseract OCR | OCR clásico | no disponible | amplio conjunto de idiomas | Apache-2.0 | Multiplataforma (CPU) |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los únicos datos de rendimiento son los del propio autor frente a las variantes FP16 e INT8 del mismo pipeline.

## Limitaciones y advertencias

- Cobertura lingüística restringida a chino, inglés y japonés; no hay soporte declarado para español ni otras lenguas latinas con diacríticos, más allá de lo que cubra el diccionario CJK/latino.
- El reconocedor puede sufrir derivas en diacríticos sobre manuscrito borroso, según las notas del autor.
- El detector usa solo tres resoluciones estáticas (`1152×864`, `864×1152`, `960×960`); imágenes con relaciones de aspecto muy alejadas requerirán redimensionado y relleno, con posible pérdida de precisión en texto pequeño.
- El reconocedor tiene cinco anchos fijos (160, 320, 640, 960, 1536); líneas extremadamente largas deben partirse o escalarse.
- La cuantización INT8 reduce ligeramente el recall en pizarras densas y texto vertical (~0,7% menos de líneas).
- Riesgo de alucinación de texto: como todo OCR CTC, puede producir caracteres espurios en regiones de bajo contraste o ruido; la confianza media reportada (0,95) no elimina este riesgo en producción.
- Dependencia de plataforma: requiere iOS 17+ / macOS 14+; no es ejecutable en Android, Linux ni Windows sin reconversión.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse `LICENSE-PaddleOCR.txt` y `NOTICE.txt` del proyecto upstream.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; es una conversión de terceros, no un lanzamiento oficial de PaddlePaddle.

## Enlaces

- Hugging Face: https://huggingface.co/QuincySx/pp-ocrv6-small-coreml
- Modelo base (detector): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- Modelo base (reconocedor): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Repositorio PaddleOCR: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
