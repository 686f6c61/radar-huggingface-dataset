# ph99/rapidocr-ppocrv4-mobile

## Resumen

`ph99/rapidocr-ppocrv4-mobile` es un repositorio espejo no oficial de los modelos ONNX de detección y reconocimiento de texto en chino de PP-OCRv4 (familia "mobile"), publicados originalmente por RapidOCR y basados en PaddleOCR. El autor, `ph99`, lo mantiene como copia sin modificar para uso interno de MarginGloss, con licencia Apache 2.0 y verificación mediante fichero `SHA256SUMS.txt`.

No se trata de un modelo generativo ni de un LLM: es un pipeline OCR clásico compuesto por dos redes (detección de cajas de texto y reconocimiento de caracteres) más un diccionario de etiquetas (`ppocr_keys_v1.txt`, versión `release/2.7` de PaddleOCR). Su relevancia radica en que ofrece una alternativa ligera, ejecutable en CPU y con formato ONNX portable, para tareas de extracción de texto en imágenes en entornos donde no es viable desplegar modelos de visión-lenguaje grandes.

El repositorio no incluye información sobre arquitectura interna, número de parámetros, datos de entrenamiento ni benchmarks en la model card. El tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que la metadata no se ha actualizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos ONNX de deteccion y reconocimiento de texto, familia PP-OCRv4 mobile de PaddleOCR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo OCR, no secuencial) |
| Tipos de cuantizacion | no disponible (los ficheros se distribuyen en ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | chino (los ficheros llevan el prefijo `ch_` de PaddleOCR) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`ch_PP-OCRv4_det_infer.onnx`, `ch_PP-OCRv4_rec_infer.onnx`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de las redes. Por el origen declarado (PP-OCRv4 de PaddleOCR, variante mobile), se trata de dos modelos especializados: un detector de regiones de texto y un reconocedor de secuencias de caracteres, ambos exportados a ONNX. El reconocedor requiere el diccionario `ppocr_keys_v1.txt` de PaddleOCR `release/2.7` para mapear las salidas a caracteres.

No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, técnicas de ajuste (RLHF, DPO) ni innovaciones técnicas concretas. El autor indica explícitamente que los ficheros se han espejado sin modificación desde el repositorio `SWHL/RapidOCR` y desde el CDN de PaddleOCR, y que la integridad se puede verificar con `SHA256SUMS.txt`.

## Capacidades

- Detección de regiones de texto en imágenes (modelo `det`).
- Reconocimiento de texto en chino a partir de las regiones detectadas (modelo `rec`).
- Ejecución en formato ONNX, compatible con runtimes como ONNX Runtime, sin dependencia de PaddlePaddle en inferencia.
- Diseño "mobile", orientado a dispositivos con recursos limitados y ejecución en CPU.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo "thinking".
- Capacidades multilingües: no disponibles; los ficheros están etiquetados para chino (`ch_`).

## Casos de uso

- Digitalización de documentos en chino: el pipeline `det` + `rec` permite extraer texto de facturas, formularios o escaneos en aplicaciones de back office, ejecutándose en CPU con ONNX Runtime y sin GPU.
- Procesamiento en el borde (edge): al ser modelos "mobile" en ONNX, se pueden integrar en aplicaciones de escritorio o móviles para OCR local sin enviar imágenes a la nube.
- Indexación de archivos escaneados: extracción de texto para alimentar motores de búsqueda o sistemas de gestión documental en entornos con requisitos de privacidad.
- Automatización de extracción de datos estructurados: combinando la salida del OCR con reglas o parsers posteriores para poblar bases de datos a partir de documentos en papel.
- Preprocesado para pipelines de visión-lenguaje: usar el OCR como etapa previa para obtener texto de imágenes antes de pasarlo a un LLM, reduciendo coste frente a modelos multimodales grandes.
- Verificación de integridad en despliegues: el repositorio incluye `SHA256SUMS.txt`, lo que permite validar los pesos antes de desplegarlos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser modelos "mobile" en ONNX, es razonable esperar ejecución en CPU sin GPU, pero no se proporcionan cifras de memoria.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí (modelos "mobile"), aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime (el formato distribuido es ONNX); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ph99/rapidocr-ppocrv4-mobile` | OCR (det + rec) | chino | ONNX | Apache 2.0 | Espejo no oficial en HF |
| `SWHL/RapidOCR` (origen) | OCR (det + rec) | chino y otros | ONNX | no disponible en la información proporcionada | Repositorio original en HF |
| PP-OCRv4 (PaddleOCR upstream) | OCR (det + rec) | chino y multilingüe | Paddle / exportable a ONNX | Apache 2.0 (según PaddleOCR) | Repositorio PaddlePaddle/PaddleOCR |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un espejo no oficial: el autor no es el desarrollador original de los modelos; la fuente de verdad es `SWHL/RapidOCR` y PaddleOCR.
- Los modelos están orientados a chino (`ch_`); no se declaran otros idiomas soportados.
- El reconocedor depende del diccionario `ppocr_keys_v1.txt` de PaddleOCR `release/2.7`; usar otra versión puede producir errores de mapeo de caracteres.
- El tamaño del repositorio figura como 0.0 GB, por lo que conviene verificar que los ficheros ONNX están realmente presentes antes de usarlo.
- No hay información sobre sesgos, tasa de alucinación (no aplica a un OCR clásico, pero sí errores de reconocimiento) ni métricas de precisión.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los ficheros `NOTICE-RapidOCR-models.md` y las licencias incluidas en el repositorio.
- No apto para tareas generativas, razonamiento, código ni visión general.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ph99/rapidocr-ppocrv4-mobile
- Origen de los modelos (RapidOCR): https://huggingface.co/SWHL/RapidOCR
- Modelo de detección original: https://huggingface.co/SWHL/RapidOCR/resolve/main/PP-OCRv4/ch_PP-OCRv4_det_infer.onnx
- Modelo de reconocimiento original: https://huggingface.co/SWHL/RapidOCR/resolve/main/PP-OCRv4/ch_PP-OCRv4_rec_infer.onnx
- Diccionario de caracteres: https://cdn.jsdelivr.net/gh/PaddlePaddle/PaddleOCR@release/2.7/ppocr/utils/ppocr_keys_v1.txt
- PaddleOCR (proyecto upstream): https://github.com/PaddlePaddle/PaddleOCR
- Sitio del autor del espejo: https://margingloss.com/
