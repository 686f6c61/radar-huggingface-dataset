# QuincySx/pp-ocrv6-medium-go

## Resumen
SmallPin Go OCR Medium es una conversión comunitaria del detector y el reconocedor PP-OCRv6 Medium de PaddleOCR, empaquetada para el motor de inferencia en CPU en Go de SmallPin. La publica QuincySx como un único archivo ZIP de 20,34 MB que funciona sin cambios en macOS, Windows y Linux, tanto en ARM64 como en x86-64, y que incluye los pesos cuantizados en INT8, el diccionario de 18.708 entradas y los avisos de licencia. No requiere GPU ni runtime de inferencia adicional: la aplicación proporciona el ejecutable `smallpin-ocr`.

El modelo resuelve OCR de texto horizontal en capturas de pantalla, con salida de texto UTF-8 o de líneas con coordenadas en píxeles. Cubre chino, inglés y japonés (incluido kana), por lo que es relevante para pipelines locales de extracción de texto en escritorio, entornos sin red y aplicaciones de privacidad donde no interesa enviar imágenes a servicios en la nube. Su tamaño reducido (detector de 6,1 MB y reconocedor de 14,8 MB tras cuantización) lo hace apto para CPU y dispositivos de recursos limitados.

Se trata de una conversión de inferencia, no de un modelo entrenado desde cero: el autor indica explícitamente que no hubo entrenamiento adicional y que la cuantización puede alterar las predicciones respecto a los grafos originales en coma flotante. El repo de Hugging Face no contiene los archivos directamente (tamaño 0,0 GB); los pesos se descargan desde el ZIP enlazado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos convolucionales: detector de texto y reconocedor de texto (PP-OCRv6 Medium, origen PaddleOCR) |
| Parametros totales | No disponible (pesos cuantizados: detector 6.125.400 bytes, reconocedor 14.830.049 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el reconocedor usa un diccionario de 18.708 entradas) |
| Tipos de cuantizacion | INT8 con escalas por canal en coma flotante; formato SPQ Q2 con compresión sin pérdida |
| Idiomas soportados | Chino, inglés, japonés (incluye kana) |
| Licencia | Apache 2.0 |
| Formato de pesos | SPQ (SmallPin Quantized, formato propietario del motor Go); ZIP con `det.spq`, `rec.spq` y `characters.json` |

## Arquitectura y entrenamiento
La conversión combina dos grafos exportados a ONNX desde PaddleOCR: `PP-OCRv6_medium_det_onnx` para la detección de regiones de texto y `PP-OCRv6_medium_rec_onnx` para el reconocimiento. El pipeline es el habitual en PP-OCR: una etapa detecta las cajas de texto y una segunda etapa las recorta y transcribe. SmallPin convierte los grafos originales a su formato SPQ, empaqueta las grandes convoluciones y matrices como enteros con signo de 8 bits con escalas por canal de salida y aplica después una compresión sin pérdida con el formato SPQ Q2.

El autor no aporta detalles del entrenamiento de los modelos base (volumen de tokens o datos, composición del dataset, uso de RLHF/DPO) más allá de la referencia a los repositorios oficiales de PaddlePaddle. Tampoco hubo ajuste fino en esta conversión: los cambios se limitan al formato y a la cuantización. El diccionario de caracteres se extrajo de la lista `PostProcess.character_dict` de la configuración del reconocedor y contiene 18.708 entradas.

## Capacidades
- Detección de regiones de texto en una imagen PNG de entrada.
- Reconocimiento de texto horizontal en capturas de pantalla, con salida de texto UTF-8.
- Modo `--regions` que devuelve líneas de texto separadas por tabuladores junto con coordenadas en píxeles relativas a la esquina superior izquierda de la imagen.
- Reconocimiento de mezclas chino-inglés y de japonés (incluido kana).
- Ejecución completamente local en CPU, sin GPU ni runtime adicional; compatible con ARM64 y x86-64 en macOS, Windows y Linux.
- Comando de verificación `--check` que valida los dos modelos y el diccionario antes de activarlos.
- No incluye detección de caras, detección de códigos QR ni traducción.

## Casos de uso
- Extracción de texto de capturas de pantalla en escritorio: el modelo procesa un PNG y devuelve UTF-8, de modo que una aplicación local puede indexar o copiar texto sin enviar imágenes a la nube, algo útil en entornos con requisitos de privacidad o sin conexión.
- Digitalización de documentación en chino, inglés y japonés: con 18.708 entradas de diccionario y soporte de kana, permite transcribir apuntes, manuales o documentación técnica multilingüe escaneada en horizontal.
- Anonimización y revisión de datos sensibles: el modo `--regions` devuelve coordenadas en píxeles, lo que permite aplicar cajas o redacciones sobre zonas detectadas; el autor advierte de revisar manualmente los rangos sugeridos.
- Automatización de extracción en pipelines de backoffice: la ejecución en CPU con un binario Go, sin dependencias de runtime, facilita su integración en contenedores o equipos sin GPU para extraer campos de formularios y capturas.
- Procesamiento por lotes en dispositivos de recursos limitados: los 20,34 MB del archivo y el formato INT8 lo hacen viable en equipos ARM64 y mini-PC, con ejecución offline mediante la importación del ZIP.
- Uso como primera etapa en sistemas de búsqueda o accesibilidad: la salida de texto con coordenadas puede alimentar un índice de búsqueda sobre imágenes o servir para construir capas de texto seleccionable sobre capturas.
- Despliegue en aplicaciones SmallPin: la instalación se hace desde ajustes de reconocimiento de texto o importando el ZIP, y el motor Go queda integrado en la aplicación de escritorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM: no aplica; el modelo está diseñado para inferencia en CPU.
- GPU recomendadas: no se requiere GPU; el autor indica explícitamente que no hace falta ninguna.
- Compatibilidad consumer: funciona en CPU ARM64 y x86-64 en macOS, Windows y Linux.
- Opciones de despliegue: ejecutable `smallpin-ocr` (el worker Go de SmallPin) para CLI o integración con la aplicación; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: ZIP de 20,34 MB, con detector de 6.125.400 bytes, reconocedor de 14.830.049 bytes y diccionario de 112.366 bytes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / peso | Idiomas | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuincySx/pp-ocrv6-medium-go | No disponible; ZIP de 20,34 MB | zh, en, ja | INT8 + SPQ Q2 | Apache 2.0 | Hugging Face (ZIP) |
| PaddlePaddle/PP-OCRv6_medium_det_onnx | No disponible | no disponible | Original en coma flotante | Apache 2.0 | Hugging Face |
| PaddlePaddle/PP-OCRv6_medium_rec_onnx | No disponible | zh, en, ja (según diccionario) | Original en coma flotante | Apache 2.0 | Hugging Face |
| QuincySx/pp-ocrv6-medium-coreml | No disponible | zh, en, ja | Conversión Core ML | Apache 2.0 (según los modelos base) | Hugging Face |

La conversión Go se diferencia de los modelos base por el motor de ejecución y por la cuantización; la conversión Core ML es la alternativa para Apple, según indica la model card.

## Limitaciones y advertencias
- Optimizado para texto horizontal en capturas de pantalla; el texto inclinado o vertical, el orden de lectura complejo, los cuerpos pequeños y las escrituras poco familiares pueden dar resultados pobres.
- La cuantización INT8 puede cambiar las predicciones respecto a los grafos originales en coma flotante; no hubo entrenamiento adicional para compensarlo.
- Requiere un worker Go de SmallPin compatible con el formato SPQ; no es un modelo utilizable directamente con otros runtimes.
- El repo en Hugging Face ocupa 0,0 GB: los pesos deben descargarse del ZIP; el ejecutable no se incluye en el archivo.
- Riesgo de errores en caracteres ambiguos o visualmente parecidos; el autor recomienda revisar con cuidado los caracteres dudosos y todas las redacciones sugeridas.
- No incorpora detector de caras, detector de códigos QR ni modelo de traducción.
- Puede presentar sesgos propios de los datos de entrenamiento de los modelos base; no se documentan análisis de sesgo.
- Uso comercial permitido por la licencia Apache 2.0, siempre que se respeten las notas de licencia y los créditos de terceros incluidos en el archivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/QuincySx/pp-ocrv6-medium-go
- Descarga del ZIP: https://huggingface.co/QuincySx/pp-ocrv6-medium-go/resolve/main/SmallPin-GoOCR-Medium.zip
- Checksums SHA-256: https://huggingface.co/QuincySx/pp-ocrv6-medium-go/blob/main/SHA256SUMS.txt
- Modelo base de detección: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det_onnx/tree/61323801669c338b7891481ec7bac61ce31b576a
- Modelo base de reconocimiento: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_onnx/tree/50c7eacafc52fa7bcf4194e8cd08e46f8558504b
- Conversión Core ML alternativa: https://huggingface.co/QuincySx/pp-ocrv6-medium-coreml
- Licencia Apache 2.0: https://huggingface.co/QuincySx/pp-ocrv6-medium-go/blob/main/LICENSE-PaddleOCR.txt
- Notas de conversión y créditos: https://huggingface.co/QuincySx/pp-ocrv6-medium-go/blob/main/NOTICE.txt
