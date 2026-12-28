# ybeach/hi-ocr-b265

## Resumen

HI-OCR B265 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en transcripción de texto manuscrito vertical en japonés medieval, desarrollado por el usuario ybeach y publicado en Hugging Face bajo el identificador `ybeach/hi-ocr-b265`. Su tarea principal es generar transcripciones preliminares (翻刻案) de documentos históricos japoneses y registros antiguos escritos a mano, un dominio donde los OCR convencionales fallan por la variabilidad caligráfica, la escritura cursiva y la disposición vertical.

El modelo se distribuye con sus propios pesos y vocabulario, sin dependencia de Sumi-OCR, y se acompaña de un script Python (`hiocr265.py`) que permite inferencia local en CPU sin enviar imágenes a servicios externos. El repositorio ocupa aproximadamente 0,2 GB y está etiquetado como versión beta (β版). Su relevancia actual radica en que ofrece una alternativa ejecutable localmente para digitalización de archivos históricos japoneses, con licencia permisiva para uso comercial y redistribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no se especifica en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 (pesos, vocabulario, configuración y estadísticas); Apache 2.0 (código original); CC BY 4.0 (documentación y resultados de evaluación) |
| Formato de pesos | no disponible (repositorio de 0,2 GB con archivos verificables mediante SHA256SUMS; framework PyTorch) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de red, número de capas, mecanismo de atención ni parámetros). Se indica únicamente que utiliza pesos y vocabulario propios, sin dependencia de Sumi-OCR, y que el pipeline es `image-to-text` con framework PyTorch. El modelo opera sobre imágenes de columnas verticales de texto manuscrito y compara formas de carácter entre las imágenes de entrada, por lo que el resultado puede variar según la agrupación y el orden de las columnas proporcionadas.

El entrenamiento se realizó sobre el dataset `ybeach/hi-ocr-dataset`, que no se describe en detalle en la información disponible. La evaluación se llevó a cabo sobre documentos del Tōji Hyakugō Monjo (東寺百合文書) y sobre cinco fuentes de desarrollo. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito vertical en japonés medieval (kuzushiji y escritura cursiva histórica).
- Generación de transcripciones preliminares (翻刻案) a partir de imágenes de columnas individuales o de páginas completas.
- Modo de transcripción por línea (`line`): procesa una o varias columnas recortadas, leídas de arriba abajo y en orden de derecha a izquierda, y compara formas de carácter entre las imágenes proporcionadas.
- Modo de página completa (`page`, experimental): detecta columnas automáticamente y devuelve coordenadas de bounding box junto con el texto propuesto; admite salida en JSON.
- Modo heredado `narrow` para imágenes de columna de exactamente 48 píxeles de ancho.
- Inferencia local en CPU mediante script Python incluido, sin envío de imágenes a servicios externos.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos históricos japoneses: el modelo genera transcripciones preliminares de documentos medievales que después un investigador revisa contra la imagen original, reduciendo el tiempo de transcripción manual en fondos como el Tōji Hyakugō Monjo.
- Investigación en historia japonesa medieval: permite procesar colecciones de documentos manuscritos y obtener texto buscable para análisis filológico, con la advertencia de verificar nombres, fechas y cantidades contra el original.
- Edición crítica de fuentes primarias: el flujo recomendado (recortar cada columna y usar el modo `line`) produce menos errores que el procesamiento de página completa (CER de 16,79 % frente a 27,10 % en el mismo conjunto de seis documentos), lo que lo hace adecuado para trabajo editorial asistido.
- Procesamiento por lotes en infraestructura propia: al ejecutarse en CPU con un script Python y no requerir envío externo de imágenes, encaja en entornos con requisitos de confidencialidad o sin acceso a servicios en la nube.
- Integración en pipelines de humanidades digitales: la salida JSON del modo `page` (con bounding boxes y texto por columna) permite alimentar visores de documentos, bases de datos de transcripciones o herramientas de anotación.
- Educación y formación en paleografía japonesa: sirve como apoyo para estudiantes que necesitan una primera lectura de documentos difíciles, siempre con revisión humana posterior.
- Evaluación comparativa de sistemas OCR para kuzushiji: sus métricas CER publicadas sobre conjuntos concretos permiten usarlo como línea base frente a otros sistemas.

## Benchmarks y rendimiento

La model card publica resultados de tasa de error de carácter (CER) sobre cuatro conjuntos de evaluación:

| Conjunto de evaluación | Caracteres de referencia | Errores | CER |
|---|---:|---:|---:|
| Tōji Hyakugō Monjo, 64 columnas seleccionadas manualmente de 6 documentos | 679 | 114 | 16,79 % |
| Mismos 6 documentos, páginas completas | 679 | 184 | 27,10 % |
| Tōji Hyakugō Monjo, 14 documentos, páginas completas | 1.811 | 596 | 32,91 % |
| 1.163 fragmentos de columna de 5 fuentes usadas en desarrollo | 7.456 | 2.206 | 29,59 % |

En el mismo conjunto de seis documentos, la selección manual de columnas produjo 70 errores menos que el procesamiento automático de página completa. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el script incluido `hiocr265.py` está diseñado para ejecutarse localmente en CPU, según la model card.
- VRAM estimada: no disponible (el repositorio ocupa 0,2 GB, pero no se especifica el consumo de memoria en inferencia).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: script Python propio con entorno virtual (Python 3.10 en Linux), dependencias instaladas vía `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisito de entrada en modo página: imágenes de al menos 128 píxeles de ancho y alto.

## Comparativa con modelos similares

No se han publicado en la información disponible datos comparativos con otros modelos de OCR para kuzushiji o manuscritos japoneses. La model card menciona Sumi-OCR únicamente para indicar que HI-OCR B265 no depende de él, sin ofrecer comparación de rendimiento.

| Modelo | Parámetros | Contexto | CER publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HI-OCR B265 | no disponible | no disponible | 16,79 %–32,91 % según conjunto | CC BY-SA 4.0 (pesos) | Hugging Face |
| Sumi-OCR | no disponible | no disponible | no disponible | no disponible | mencionado, sin datos |
| Otros modelos de OCR kuzushiji | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El procesamiento automático de página completa puede omitir varias columnas de texto; se recomienda comparar los bounding boxes detectados con la imagen original y reprocesar las columnas perdidas con el modo `line`.
- La detección de columnas excluye aproximadamente el 2,5 % superior, el 7 % inferior y el 2 % de cada lado de la imagen; esto afecta a imágenes con márgenes estrechos, tinta tenue, notas interlineales, firmas estilizadas (kaō) y columnas muy juntas.
- Los nombres, fechas y cantidades deben verificarse siempre contra la imagen original.
- Los documentos del Tōji Hyakugō Monjo ya se usaron en evaluaciones previas y las transcripciones de referencia pueden contener errores; el rendimiento en manuscritos no vistos puede diferir.
- El resultado puede variar según la agrupación y el orden de las imágenes de columna proporcionadas, porque el modelo compara formas de carácter entre las entradas.
- Es una versión beta (β版), lo que implica que la API y el comportamiento pueden cambiar.
- La licencia CC BY-SA 4.0 sobre los pesos exige atribución, indicación de cambios y condiciones ShareAlike al compartir modelos adaptados; los materiales de terceros conservan sus propios términos.
- No se documentan sesgos específicos ni tasas de alucinación más allá de las limitaciones de transcripción descritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ybeach/hi-ocr-b265
- Dataset de entrenamiento: https://huggingface.co/datasets/ybeach/hi-ocr-dataset
- Informe de evaluación (japonés, archivo REPORT265.md en el repositorio): https://huggingface.co/ybeach/hi-ocr-b265/blob/main/REPORT265.md
- Resultados por documento (CSV, archivo comparison265.csv en el repositorio): https://huggingface.co/ybeach/hi-ocr-b265/blob/main/comparison265.csv
- Historial de desarrollo (japonés, archivo HISTORY.md en el repositorio): https://huggingface.co/ybeach/hi-ocr-b265/blob/main/HISTORY.md
- Condiciones por archivo y ejemplos de atribución (RIGHTS.md): https://huggingface.co/ybeach/hi-ocr-b265/blob/main/RIGHTS.md
- Licencia CC BY-SA 4.0: https://huggingface.co/ybeach/hi-ocr-b265/blob/main/LICENSES/CC-BY-SA-4.0.txt
- Licencia Apache 2.0: https://huggingface.co/ybeach/hi-ocr-b265/blob/main/LICENSES/Apache-2.0.txt
- Licencia CC BY 4.0: https://huggingface.co/ybeach/hi-ocr-b265/blob/main/LICENSES/CC-BY-4.0.txt
