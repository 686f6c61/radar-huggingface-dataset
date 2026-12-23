# pulse-ai/Caspian-OCR-Mini

## Resumen

Caspian OCR Mini es el primer modelo de la familia open-weight Caspian de Pulse Labs, especializado en reconocimiento óptico de caracteres (OCR) y comprensión de documentos. Se distribuye en formato ONNX y está diseñado para ejecutarse en CPU sin necesidad de GPU, con un consumo de memoria inicial de tan solo 12,39 MB (perfil equilibrado) y 40,73 MB cuando están activas las cuatro rutas de reconocimiento.

El modelo combina un clasificador de orientación, un detector de regiones de texto, un router de cuatro clases y cuatro reconocedores especializados (latino con 558 clases, manuscrito con 220 clases, CJK con 6.500 clases y multilingüe con 1.542 clases en 18 sistemas de escritura). Cada reconocedor procesa tiras rectificadas de 48 píxeles de altura mediante atención temporal y decodificación CTC, devolviendo texto, puntuación de confianza y polígono por palabra.

Su relevancia radica en que ocupa el primer puesto en la media de siete tareas OCR evaluadas (73,88 sobre 1.269 unidades), por delante de OCRia-nano (69,64) e Indra 1.2 (69,57), con un coste proyectado de 14,69 USD por millón de páginas en CPU de 16 núcleos, y funcionamiento completamente offline una vez descargados los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR multi-etapa: clasificador de orientación + detector de líneas + router de 4 clases + 4 reconocedores con atención temporal y CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa tiras de 48 píxeles de altura; no es un modelo de contexto textual) |
| Tipos de cuantizacion | Perfiles "balanced" (CPU) y FP32 (CUDA); no se detallan otros esquemas |
| Idiomas soportados | Multilingüe: 18 sistemas de escritura en el reconocedor multilingüe; latino, manuscrito y CJK en reconocedores dedicados |
| Licencia | pulse-open-weights-1.2 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | ONNX (17 ficheros, 116,91 MB en total entre todos los perfiles) |

## Arquitectura y entrenamiento

El sistema se compone de varias redes independientes: un modelo de orientación que evalúa giros de 90 grados, un detector que predice una región central y dos límites de línea, un router de cuatro clases que decide qué reconocedor usar por cada recorte rectificado a 32 píxeles de altura, y cuatro reconocedores que operan sobre tiras de 48 píxeles con atención temporal y decodificación CTC. El lector proyecta después los tramos de caracteres a las coordenadas de la imagen original. La detección es adaptativa: puede revisar una página y las líneas inciertas pueden pasar por un segundo especialista.

El detector, el clasificador de orientación, los reconocedores y el router son modelos propios de Pulse. El estudiante de manuscrito de dos bloques aprende a partir de etiquetas de transcripción y de un profesor de tres bloques. Los reconocedores CJK y multilingüe se entrenaron con líneas renderizadas cuyos vocabularios se construyeron a partir de texto de HPLT. Tanto las redes como el router de escritura partieron de inicialización aleatoria. La calibración de confianza se obtiene mediante un ajuste logístico sobre evidencia de palabras: el error de calibración esperado bajó de 0,1214 a 0,0182 sobre las mismas 11.354 palabras usadas para el ajuste.

## Capacidades

- Reconocimiento de texto impreso y manuscrito con devolución de texto, confianza y polígono por palabra.
- Detección y rectificación de orientación (giros de 90 grados).
- Detección adaptativa de líneas con revisión de página y uso opcional de un segundo especialista en líneas inciertas.
- Reconocimiento multilingüe en 18 sistemas de escritura, además de rutas dedicadas para latino, manuscrito y CJK.
- Procesamiento de PDF con modo OCR (`pdf_mode="ocr"`).
- Ejecución offline tras la descarga.
- Inferencia en CPU y en CUDA (grafos FP32).
- SDK propio (`pulse-caspian-ocr`) con API en Python.

## Casos de uso

- Digitalización masiva de facturas y recibos: el modelo procesa PDFs con `read_file(..., pdf_mode="ocr")` y devuelve texto, polígonos y confianza por palabra, lo que permite extraer campos estructurados con reglas o modelos posteriores. Su coste proyectado de 14,69 USD por millón de páginas en CPU de 16 núcleos lo hace viable para volúmenes altos.
- Archivo histórico de documentos manuscritos: el reconocedor de manuscrito (220 clases) y el estudiante de dos bloques permiten transcribir páginas escaneadas sin GPU, algo útil en instituciones con infraestructura limitada.
- Procesamiento de documentos CJK en entornos sin acelerador: el reconocedor CJK de 6.500 clases cubre alfabetos asiáticos y se ejecuta en CPU con 40,73 MB de ficheros activos.
- Extracción de texto en aplicaciones de escritorio offline: al funcionar sin conexión tras la descarga y con 12,39 MB iniciales, encaja en herramientas locales de gestión documental.
- Enriquecimiento de pipelines RAG sobre PDFs corporativos: el modelo convierte páginas escaneadas en texto con coordenadas, lo que permite indexar y citar fragmentos con su ubicación exacta en la página.
- Verificación de calidad en digitalización: las puntuaciones de confianza calibradas (ECE de 0,0182) permiten marcar automáticamente páginas o palabras dudosas para revisión humana.
- Clasificación previa de orientación en escaneos: el clasificador de cuartos de giro corrige páginas rotadas antes del reconocimiento, reduciendo errores en lotes heterogéneos.

## Benchmarks y rendimiento

| Rank | Sistema OCR | Siete tareas | Seis públicas | Ficheros (MB) | Páginas/s | USD por millón de páginas |
|--:|:--|--:|--:|--:|--:|--:|
| 1 | Caspian OCR Mini | 73,88 | 72,05 | 40,73 | 18,496 | 14,69 |
| 2 | OCRia-nano | 69,64 | 67,86 | 60,22 | 6,09 | 44,59 |
| 3 | Indra 1.2 | 69,57 | 68,29 | 89,06 | 34,66 | 7,84 |
| 4 | PP-OCRv6 Small | 68,70 | 66,04 | 31,19 | 9,16 | 29,65 |
| 5 | docTR | 66,83 | 64,47 | 197,48 | 1,66 | 203,44 |
| 6 | PP-OCRv6 Tiny | 63,78 | 60,67 | 6,30 | 22,12 | 12,28 |
| 7 | Tesseract 5 | 50,83 | 45,68 | 4,11 | 10,32 | 26,32 |

Datos adicionales del informe:

- Sobre 581 páginas reservadas, Caspian acertó texto y localización del 80,66% de 184.676 palabras de referencia con IoU de polígono ≥ 0,50; con umbral 0,75, el recuerdo exacto fue del 44,75%.
- En las cuatro tareas de palabras, la media es 71,12 frente a 69,98 de PP-OCRv6 Small.
- En las tres tareas de contenido documental, la puntuación es 77,55.
- La ventaja sobre las cuatro tareas de palabras es de 1,14 puntos (intervalo pareado del 95%: −0,49 a +2,85).
- Ocupa el primer puesto en las siete comparaciones leave-one-task-out; la menor ventaja es de 0,82 puntos al omitir OmniDocBench.
- El throughput y el coste se midieron en CPU de 16 núcleos con 16 recibos y 16 páginas manuscritas; con 4 núcleos se obtuvo el menor valor proyectado (dato truncado en la información disponible).

## Requisitos de hardware

- VRAM: no aplica en modo CPU; en CUDA se usan grafos FP32 con 20,11 MB iniciales y 79,19 MB con todas las rutas activas (sin contar memoria de trabajo).
- GPU recomendadas: no se especifican modelos concretos; el perfil CUDA está disponible en FP32.
- Cabe en cualquier equipo con CPU: el perfil equilibrado arranca con 12,39 MB y llega a 40,73 MB con las cuatro rutas.
- Despliegue: SDK `pulse-caspian-ocr` (Python) con extra de PDF; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 18,496 páginas/s con 16 workers de CPU sobre 16 recibos y 16 páginas manuscritas; coste proyectado de 14,69 USD por millón de páginas. Con 4 núcleos se reporta el menor valor proyectado (cifra no disponible en el texto).

## Comparativa con modelos similares

| Modelo | Siete tareas | Tamaño ficheros (MB) | Páginas/s (CPU 16 núcleos) | Licencia | Disponibilidad |
|:--|--:|--:|--:|:--|:--|
| Caspian OCR Mini | 73,88 | 40,73 | 18,496 | pulse-open-weights-1.2 | Hugging Face, ONNX |
| OCRia-nano | 69,64 | 60,22 | 6,09 | no disponible | no disponible |
| Indra 1.2 | 69,57 | 89,06 | 34,66 | no disponible | no disponible |
| PP-OCRv6 Small | 68,70 | 31,19 | 9,16 | no disponible | no disponible |
| Tesseract 5 | 50,83 | 4,11 | 10,32 | no disponible | no disponible |

Caspian OCR Mini lidera en precisión media, aunque Indra 1.2 lo supera en throughput (34,66 frente a 18,496 páginas/s) y en coste proyectado (7,84 frente a 14,69 USD por millón de páginas). PP-OCRv6 Tiny y Tesseract 5 son más pequeños en disco (6,30 MB y 4,11 MB), pero con puntuaciones medias muy inferiores.

## Limitaciones y advertencias

- La calibración de confianza se ajustó sobre 11.354 palabras y puede variar en documentos nuevos.
- El recuerdo exacto de palabras con IoU ≥ 0,75 es del 44,75%, lo que implica márgenes de localización imprecisos en umbrales estrictos.
- La media de siete tareas incluye una tarea no pública (documentos de negocio), por lo que la comparativa completa no es totalmente reproducible con datos públicos.
- El throughput y el coste se midieron en un conjunto específico (16 recibos y 16 páginas manuscritas) y no necesariamente se generalizan a otros tipos de documento.
- La licencia pulse-open-weights-1.2 está etiquetada como "other" en Hugging Face; deben revisarse los términos del fichero LICENSE antes de uso comercial.
- No se han publicado datos sobre sesgos, idiomas exactos soportados por ruta ni límites de tamaño de página o resolución.
- La información sobre rendimiento con 4 núcleos está truncada en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/pulse-ai/Caspian-OCR-Mini
- Repositorio fuente: https://github.com/Pulse-Software-Corp/caspian-ocr-mini/tree/main
- Informe técnico (PDF): https://huggingface.co/pulse-ai/Caspian-OCR-Mini/blob/main/caspian_ocr_mini_technical_report.pdf
- Tablas de evaluación y coste: https://huggingface.co/pulse-ai/Caspian-OCR-Mini/blob/main/BENCHMARKS_AND_COST_REPORT.md
- Manifiesto de procedencia: https://huggingface.co/pulse-ai/Caspian-OCR-Mini/blob/main/PROVENANCE_MANIFEST.json
- Manifiesto de ficheros: https://huggingface.co/pulse-ai/Caspian-OCR-Mini/blob/main/MANIFEST.json
- Inventario de ficheros ONNX: https://huggingface.co/pulse-ai/Caspian-OCR-Mini/tree/v1.0.3/onnx
- Changelog: https://github.com/Pulse-Software-Corp/caspian-ocr-mini/blob/v1.0.3/CHANGELOG.md
- Licencia: https://huggingface.co/pulse-ai/Caspian-OCR-Mini/blob/main/LICENSE
- Avisos y créditos: https://huggingface.co/pulse-ai/Caspian-OCR-Mini/blob/main/NOTICE
- Gráfica de precisión, tamaño y throughput: https://huggingface.co/pulse-ai/Caspian-OCR-Mini/blob/main/accuracy.png
