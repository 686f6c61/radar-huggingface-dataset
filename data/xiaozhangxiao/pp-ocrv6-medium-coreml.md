# xiaozhangxiao/pp-ocrv6-medium-coreml

## Resumen

PP-OCRv6 Medium Core ML es una conversión a Core ML en FP16 de los modelos de detección y reconocimiento de texto PP-OCRv6 Medium de PaddlePaddle, publicada por el usuario xiaozhangxiao. No es un modelo generativo, sino un pipeline OCR de dos etapas (detección de regiones de texto y reconocimiento por CTC) empaquetado como artefactos `.mlmodelc` para ejecutarse en iOS 17 o superior mediante el runtime de Core ML de Apple.

El paquete incluye dos modelos: un detector que recibe un tensor BGR de 1 x 3 x 1280 x 1280 y produce un mapa de probabilidad de texto, y un reconocedor que recibe recortes de 48 píxeles de alto (con anchos de 320 a 3200) y devuelve probabilidades de caracteres CTC. Los pesos y el cómputo interno están en FP16, y el runtime selecciona el dispositivo de cómputo disponible (`MLComputeUnits.all`).

Su relevancia radica en que permite ejecutar OCR en local en dispositivos Apple sin depender de servicios en la nube, con una licencia Apache-2.0 heredada de los modelos originales. El repositorio ocupa 0,2 GB e incluye un manifiesto `model-files.json` con tamaños, checksums SHA-256 y ajustes de OCR para verificar la integridad de los artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas: detector convolucional (mapa de probabilidad de texto) y reconocedor con decodificacion CTC; pesos y computo interno en FP16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (pesos y computo interno); no se documentan otras precisiones |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`PPOCRv6MediumDetSplit.mlmodelc`, `PPOCRv6MediumRec.mlmodelc`); artefactos transferidos con compresion LZFSE o shuffle16Lzfse |

## Arquitectura y entrenamiento

El pipeline consta de dos redes convolucionales independientes convertidas desde los modelos safetensors de PaddlePaddle (`PP-OCRv6_medium_det_safetensors` y `PP-OCRv6_medium_rec_safetensors`), con revisiones fijadas en el repositorio upstream. El detector procesa una imagen redimensionada con el lado mayor a 1280 píxeles, normalizada en canales BGR con media `[0.485, 0.456, 0.406]` y desviación estándar `[0.229, 0.224, 0.225]`, y rellenada con ceros hasta 1280 x 1280; su salida es un mapa de probabilidad de texto. El reconocedor toma recortes de líneas de texto de 48 píxeles de alto, normalizados a `[-1, 1]` en BGR y rellenados hasta una de las anchuras soportadas (320, 640, 960, 1280, 1920, 2560 o 3200), y emite probabilidades CTC que se decodifican con `characters.json`, índice en blanco 0 y colapso de tokens repetidos.

La conversión se realizó con PyTorch 2.7.0, Transformers 5.20.2, coremltools 9.0 y el compilador de Core ML de Apple. Como innovación técnica de la conversión, las convoluciones 9 x 9 del detector se representan mediante cuatro teselas espaciales del kernel seguidas de una suma, preservando la convolución matemática aunque el redondeo en FP16 puede alterar las probabilidades. No se documentan en la información disponible los datos de entrenamiento, el número de tokens ni el uso de RLHF o DPO, ya que se trata de una conversión de modelos existentes y no de un entrenamiento nuevo.

## Capacidades

- Detección de regiones de texto en imágenes mediante mapa de probabilidad.
- Reconocimiento de texto en líneas recortadas mediante decodificación CTC.
- Soporte de texto en chino e inglés.
- Procesamiento en local en dispositivos Apple con Core ML (iOS 17 o superior).
- Ejecución con selección automática de dispositivo de cómputo (`MLComputeUnits.all`).
- Verificación de integridad de artefactos mediante SHA-256 y compresión LZFSE/shuffle16Lzfse.
- No dispone de generación de texto, razonamiento, tool calling, agentes ni capacidades multimodales más allá del OCR.

## Casos de uso

- Digitalización de documentos en apps iOS: el detector localiza líneas de texto en una foto y el reconocedor las transcribe, todo en el dispositivo sin enviar imágenes a la nube, lo que resulta adecuado para documentos sensibles.
- Escaneo de recibos y facturas: el pipeline OCR extrae el texto de tickets fotografiados y lo entrega a una capa de parseo para estructurar importes y fechas, aprovechando la ejecución local en iPhone.
- Extracción de texto de carteles y señales: la detección a resolución 1280 con preservación de aspecto permite localizar texto en escenas reales y reconocerlo en chino o inglés.
- Accesibilidad para personas con discapacidad visual: una app puede capturar la cámara, detectar y leer en voz alta el texto encontrado mediante el reconocedor CTC, con latencia dependiente del dispositivo.
- Archivado y búsqueda de documentos escaneados: procesar lotes de imágenes en un Mac con Core ML para generar índices de texto buscables sin coste de API.
- Traducción asistida de cartas y menús: reconocer texto en chino o inglés en la imagen y pasar la transcripción a un traductor, manteniendo el OCR aislado en el dispositivo.
- Validación de formularios en campo: apps de logística o inspección que verifican que un formulario contiene los campos esperados extrayendo el texto de la foto en tiempo de captura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB y los recursos restaurados suman 82.748.750 bytes, lo que da una cota superior del espacio en disco necesario.
- GPU recomendadas: no aplica en el sentido de GPU de escritorio; el modelo está orientado a Core ML en Apple Silicon y dispositivos iOS 17 o superior, con selección automática de dispositivo (`MLComputeUnits.all`).
- Cabe en hardware consumer: sí, en dispositivos Apple compatibles con Core ML (iPhone, iPad y Mac con Apple Silicon); no se documenta compatibilidad con GPU NVIDIA.
- Opciones de despliegue: runtime de Core ML en iOS 17+ y macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles; la model card indica que el emplazamiento en dispositivo y la latencia dependen del dispositivo y del sistema operativo.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6 Medium Core ML (este) | OCR deteccion + reconocimiento, FP16 | zh, en | Core ML (`.mlmodelc`) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| PaddlePaddle/PP-OCRv6_medium_det_safetensors | Detector upstream | zh, en | safetensors | Apache-2.0 | Hugging Face |
| PaddlePaddle/PP-OCRv6_medium_rec_safetensors | Reconocedor upstream | zh, en | safetensors | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada; la comparación se limita a los modelos upstream de los que deriva esta conversión.

## Limitaciones y advertencias

- Solo soporta chino e inglés; otros idiomas no están cubiertos.
- El redondeo en FP16 puede alterar las probabilidades de salida respecto a los modelos originales, según advierte la model card.
- Requiere iOS 17 o superior y el runtime de Core ML; no es portable a entornos Linux o Windows sin reconversión.
- El pipeline exige seguir exactamente el preprocesamiento documentado (redimensionado a 1280, normalización BGR con media y desviación específicas, relleno con ceros, recortes de 48 píxeles de alto y anchuras soportadas); desviarse degrada el reconocimiento.
- La decodificación CTC debe usar `characters.json`, índice en blanco 0 y colapso de tokens repetidos; un decodificador incorrecto produce texto erróneo.
- Es un modelo OCR, no un modelo de lenguaje: no genera texto libre, no razona y no soporta tool calling ni agentes.
- Licencia Apache-2.0 heredada de PaddlePaddle, incluida como `models/PaddleOCR-LICENSE.txt`; se debe conservar el aviso de licencia en redistribuciones.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- La latencia y el rendimiento reales dependen del dispositivo y del sistema operativo y no están cuantificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xiaozhangxiao/pp-ocrv6-medium-coreml
- Modelo upstream de detección: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det_safetensors
- Modelo upstream de reconocimiento: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_safetensors
