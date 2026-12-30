# turkishai/tr-techtable-ppocrv5-rec

## Resumen

`turkishai/tr-techtable-ppocrv5-rec` es un espejo en formato ONNX del modelo `aebayav/tr-techtable-ppocrv5-rec`, publicado por Turkish AI el 30 de diciembre de 2026. Se trata de un reconocedor OCR de líneas de texto especializado en tablas técnicas, con foco en la lectura de números, unidades y símbolos (por ejemplo, el signo de diámetro «Ø») en documentos en turco e inglés.

El modelo resuelve el reconocimiento de texto a partir de imágenes de líneas recortadas: recibe una imagen RGB de 320 × 48 píxeles con los valores normalizados al rango [−1, 1] y devuelve texto mediante decodificación CTC. Está pensado para pipelines de digitalización documental, no para localización de texto: el modelo lee una línea ya recortada, pero no detecta ni segmenta las celdas de una tabla por sí mismo.

Su relevancia es limitada pero concreta: Turkish AI lo publica como copia con ficha en turco y documentación de una prueba reproducible en CPU con ONNX Runtime. El autor original es `aebayav`; Turkish AI no entrenó el modelo y mantiene los pesos sin modificar. El tamaño del repositorio es de 0,0 GB y las etiquetas lo describen como modelo cuantizado derivado del original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR de líneas tipo PP-OCRv5 con decodificación CTC (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no es MoE |
| Longitud de contexto | no disponible (procesa una línea de texto por imagen) |
| Tipos de cuantizacion | Modelo publicado en ONNX y etiquetado como quantized en Hugging Face; el tipo exacto de cuantización no está detallado |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, el número de parámetros ni el dataset de entrenamiento. Se describe como un modelo de reconocimiento OCR de líneas, identificado como PP-OCRv5, que opera sobre imágenes RGB de 320 × 48 píxeles y decodifica la salida mediante CTC eliminando las repeticiones propias de esta técnica. La inferencia se ha validado con ONNX Runtime en CPU.

No hay información disponible sobre el número de tokens, la composición del corpus, el uso de RLHF o DPO, ni sobre optimizaciones como decodificación especulativa. El único material experimental incluido es una prueba con dos imágenes: «Ø 12,50 mm» y «Ø 12.50 mm». En ambas el modelo preserva correctamente el separador decimal (coma y punto) pero lee el signo de diámetro como el dígito cero, produciendo «0 12,50 mm» y «0 12.50 mm». El propio autor advierte que esta prueba no representa la tasa de éxito general del modelo.

## Capacidades

- Reconocimiento de texto a partir de imágenes de líneas recortadas (image-to-text).
- Lectura de caracteres numéricos y simbología técnica en documentos tabulares.
- Conservación de separadores decimales y unidades en líneas con formato numérico.
- Soporte de los idiomas turco e inglés según la metadata del modelo.
- Inferencia en ONNX Runtime, incluyendo ejecución en CPU.
- No incluye detección ni segmentación de texto: solo reconoce líneas ya recortadas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades de visión generativa, audio o modo de razonamiento: no disponibles.

## Casos de uso

- Digitalización de tablas técnicas: recortar cada línea de una tabla (diámetros, tolerancias, medidas en mm o pulgadas) y pasar las imágenes por el modelo para obtener texto plano. Es adecuado porque está entrenado específicamente para ese dominio de líneas numéricas.
- Extracción de campos de planos y fichas de producto: procesar recursos por lotes con ONXD Runtime en CPU para obtener valores numéricos y unidades antes de aplicar validaciones de formato.
- Preprocesado para bases de datos de ingeniería: convertir catálogos escaneados de componentes mecánicos en líneas normalizadas que luego se parsean a una base de datos estructurada.
- Integración en pipelines de OCR ya existentes: sustituir o comparar un reconocedor de líneas por defecto en un sistema que ya dispone de un detector de texto y necesita mejorar el comportamiento en líneas numéricas técnicas.
- Evaluación con TurkishOCR-Bench: usar el banco de pruebas `moganai/TurkishOCR-Bench` como referencia para medir el reconocimiento en documentos turcos antes de adoptar el modelo.
- Verificación de calidad de impresión: reintentar con variantes de formato (por ejemplo, coma frente a punto decimal) para detectar qué caracteres se leen de forma consistente en un documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única prueba documentada es cualitativa: en las dos imágenes de ejemplo el modeloreconoce los números y el separador decimal, pero confunde el símbolo Ø con el dígito 0.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está en ONNX y las pruebas se han ejecutado en CPU con ONNX Runtime.
- GPU recomendadas: no disponible; por el tamaño del repositorio (0,0 GB) no se espera que requiera aceleración dedicada.
- Ejecución en GPU de consumo: no confirmada, pero el perfil de la prueba y el formato apuntan a que es viable en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se documentan otros runners como llama.cpp, Ollama, vLLM o TGI, que además no son adecuados para un reconocedor OCR.
- Latencia y throughput: no disponibles. Las pruebas se han limitado a dos imágenes individuales de 320 × 48 píxeles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni de características técnicas de modelos comparables de la misma familia PP-OCRv5 u otros reconocedores OCR en turco.

## Limitaciones y advertencias

- Confusión documentada entre el signo de diámetro «Ø» y el dígito «0» en las dos pruebas publicadas; no debe asumirse precisión en simbología técnica especial.
- El modelo no detecta ni segmenta texto: requiere que las líneas se suministren ya recortadas.
- Las lenguas cubiertas son solo turco e inglés; no hay evidencia de soporte para castellano u otros idiomas.
- La prueba incluida por el autor es una muestra anecdótica de dos imágenes y no mide la tasa de error en producción.
- No hay métricas de benchmarks publicadas que permitan estimar el riesgo de alucinación o de error de reconocimiento en escenarios reales.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso de licencia que establece la propia licencia.
- Es un espejo: Turkish AI no ha entrenado el modelo y no ha modificado los pesos; conviene consultar la descripción y limitaciones del repositorio original `aebayav/tr-techtable-ppocrv5-rec`.
- El conjunto de evaluación sugerido (`moganai/TurkishOCR-Bench`) tiene sus propias condiciones de uso, independientes de la licencia del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/tr-techtable-ppocrv5-rec
- Repositorio original: https://huggingface.co/aebayav/tr-techtable-ppocrv5-rec
- README original (versión fijada): https://huggingface.co/aebayav/tr-techtable-ppocrv5-rec/blob/09f58b741fdec1072e45c6e2e5d16158732d7239/README.md
- Licencia: https://huggingface.co/turkishai/tr-techtable-ppocrv5-rec/blob/main/LICENSE
- Dataset de evaluación: https://huggingface.co/datasets/moganai/TurkishOCR-Bench
- Ficha interactiva en el blog: https://turkishai-blog.static.hf.space/kartlar/tr-techtable-ppocrv5-rec.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/belge-ocr-sablon.html
- Índice de modelos: https://turkishai-blog.static.hf.space/modeller.html
