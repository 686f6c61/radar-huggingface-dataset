# tadad/qwen3.5-0.8b-sanskrit-ocr

## Resumen

MIDF Sanskrit OCR v1.2 es un pipeline de reconocimiento óptico de caracteres (OCR) especializado en manuscritos sánscritos en escritura devanagari, desarrollado por el usuario tadad. A pesar del identificador del repositorio (`qwen3.5-0.8b-sanskrit-ocr`), la model card describe un sistema compuesto por dos componentes: un segmentador de líneas basado en Kraken BLLA v1.2 y un reconocedor de líneas PP-OCRv6 v1.0. El modelo base declarado en los metadatos es Qwen/Qwen3.5-0.8B, pero la documentación técnica no detalla cómo se integra dicho modelo en el pipeline final.

El sistema resuelve un problema concreto: la transcripción automática de manuscritos sánscritos digitalizados, una tarea con escasez de herramientas de alta precisión. El pipeline completo alcanza un 3,45 % de CER (tasa de error de caracteres) en el panel de test M00638 de 220 páginas, frente al 3,66 % de la versión anterior, y detecta el número exacto de líneas en 228 de 229 páginas de test.

La relevancia actual reside en que supera a sistemas generalistas como Gemini 3.1 Pro (9,86 % CER en el mismo panel) en esta tarea especializada, y en que incluye un mecanismo de triaje de revisión sin referencia que permite priorizar páginas para revisión humana a escala de archivo. El repositorio ocupa 0,1 GB y se distribuye con licencia no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline compuesto: segmentador Kraken BLLA v1.2 + trazado de polígonos Kraken + reconocedor de líneas PP-OCRv6 v1.0; modelo base declarado Qwen/Qwen3.5-0.8B |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sánscrito (sa) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería kraken) |

## Arquitectura y entrenamiento

El pipeline combina tres etapas: segmentación de líneas con Kraken BLLA v1.2, trazado de polígonos con Kraken y reconocimiento de líneas con PP-OCRv6 v1.0. El segmentador BLLA v1.2 incorpora entrenamiento en inclinación y curvatura, y opera con ajustes de inferencia afinados: entrada a 1.200 píxeles de altura y descarte de toplines inferiores al 20 % de la mediana de la página, lo que elimina caracteres marginales aislados y fragmentos sueltos. Kraken normaliza la página a 1.000 píxeles de altura para el trazado de polígonos (`scale=[1000, 0]`, `topline=true`) y devuelve polígonos en coordenadas de la imagen original. PP-OCRv6 recibe recortes de la página a resolución completa y los normaliza a su altura de entrada guardada de 96 píxeles.

Ambos modelos se entrenaron sobre 1.916 páginas revisadas y 18.990 líneas del dataset v1.1 (`tadad/midf-egangotri-sanskrit`). El segmentador BLLA v1.2 detecta el número exacto de líneas en 228 de 229 páginas de test, frente a 142 con la v1.0. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es el módulo de triaje de revisión sin referencia, que combina la confianza por carácter de PP-OCRv6 con señales observables de fallo (fragmentos de línea diminutos, polígonos anormalmente finos, fallos de poligonización, salida dispersa o inesperada, repetición y páginas con texto sin líneas detectadas) para producir una puntuación de riesgo de 0 a 100.

## Capacidades

- Reconocimiento de texto manuscrito en escritura devanagari sobre imágenes de páginas de manuscritos sánscritos.
- Segmentación automática de líneas de texto con detección precisa del número de líneas (228 de 229 páginas de test con recuento exacto).
- Trazado de polígonos de línea en coordenadas de la imagen original, con soporte de orientación EXIF.
- Salida en texto plano y JSON estructurado con límites detectados, toplines, orden de lectura, texto reconocido, resúmenes compactos de confianza por línea y evaluación de riesgo de revisión sin referencia.
- Triaje de revisión a escala de archivo: puntuación `review.risk_score` (0–100), `quality_confidence`, `review_priority` inverso y razones legibles por humanos.
- Ejecución local en CPU por defecto, con selección de acelerador mediante `--device cuda` o `--device mps`.
- Evaluación integrada del pipeline sobre paneles de referencia mediante script de evaluación.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Digitalización de archivos de manuscritos sánscritos: el pipeline procesa páginas completas y genera transcripciones con un CER del 3,45 % en el panel M00638, adecuado para producción asistida por revisión humana en colecciones de tamaño medio.
- Triaje de revisión a escala de archivo: ordenar páginas por `review_priority` y `risk_score` para enviar primero a revisión humana las de mayor riesgo, y auditar una muestra aleatoria de páginas de alta confianza para detectar falsos negativos.
- Investigación filológica asistida: generar transcripciones preliminares de manuscritos devanagari que los investigadores pueden corregir, reduciendo el tiempo de transcripción manual.
- Preservación digital de patrimonio documental: procesar lotes de imágenes de manuscritos en CPU sin necesidad de GPU, lo que facilita el despliegue en instituciones con infraestructura limitada.
- Control de calidad de transcripciones existentes: comparar la salida del OCR con transcripciones académicas previas y usar las señales de confianza por línea para localizar discrepancias.
- Calibración de umbrales de revisión: conservar las señales de componentes y las razones del triaje para que las páginas corregidas permitan recalibrar umbrales sin repetir el OCR.
- Evaluación comparativa de sistemas OCR: el script de evaluación sobre el panel legacy de nueve páginas permite medir el pipeline frente a alternativas con las mismas referencias y normalización.

## Benchmarks y rendimiento

Evaluación del pipeline completo (CER de página, texto concatenado tras normalización NFC y eliminación de espacios Unicode, agrupado sobre todos los caracteres de referencia):

| Panel retenido | Páginas | CER v1.0 | CER v1.2 | Recuento exacto de líneas v1.2 |
|---|---:|---:|---:|---:|
| Panel de test M00638 | 220 | 3,66 % | 3,45 % | 220 de 220 |
| Adaptación M00626/M00664 | 9 | 8,98 % | 9,49 % | 8 de 9 |
| Conjunto de test combinado | 229 | 3,83 % | 3,64 % | 228 de 229 |

Evaluación publicada de la v1.0 en una ejecución anterior de las mismas referencias:

| Panel retenido | Páginas | CER | Precisión de caracteres |
|---|---:|---:|---:|
| Panel de test M00638 | 220 | 3,55 % | 96,45 % |
| Adaptación M00626/M00664 | 9 | 8,88 % | 91,12 % |
| Conjunto de test combinado | 229 | 3,71 % | 96,29 % |

Comparación con Gemini 3.1 Pro en las mismas 220 páginas y con las mismas referencias y normalización: Gemini 3.1 Pro obtiene un 9,86 % CER, frente al 3,55 % de la v1.0, lo que supone un 64 % menos de errores de carácter para el pipeline. El autor advierte que la exposición del segmentador a ejemplos de M00638 durante el entrenamiento limita la interpretación de esta comparación.

Evaluación del reconocedor sobre geometría de línea revisada (métricas diagnósticas de recorte de línea, no CER de página completa):

| Panel | CER anterior | CER PP-OCRv6 v1.0 |
|---|---:|---:|
| 9.514 líneas de validación | 10,28 % | 6,53 % |
| 2.620 líneas M00638 no vistas por el reconocedor | 29,70 % | 18,27 % |
| 91 líneas de adaptación M00626/M00664 | 19,21 % | 7,36 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el pipeline declara ejecución local en CPU por defecto.
- GPU recomendadas: no se especifican modelos concretos; el runner admite `--device cuda` y `--device mps`.
- Compatibilidad con GPU de consumo: no se detalla, pero al ejecutarse en CPU por defecto y ocupar el repositorio 0,1 GB, es plausible que quepa en GPU de consumo; no confirmado en la documentación.
- Opciones de despliegue: descarga vía `huggingface-hub` y ejecución con `uv` mediante `ocr.py`; evaluación con `evaluation/evaluate.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | CER en panel M00638 (220 páginas) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| MIDF Sanskrit OCR v1.2 | Pipeline Kraken + PP-OCRv6 | sa | 3,45 % | no disponible | Hugging Face (9 descargas) |
| MIDF Sanskrit OCR v1.0 | Pipeline Kraken + PP-OCRv6 | sa | 3,66 % | no disponible | Versión anterior del mismo autor |
| Gemini 3.1 Pro | Modelo generalista multimodal | Multilingüe | 9,86 % | Propietaria | API de Google |

No se dispone de información sobre otros sistemas OCR especializados en sánscrito con los que comparar parámetros, contexto o licencia.

## Limitaciones y advertencias

- El panel M00638 contiene un único estilo de manuscrito y no establece el rendimiento del OCR en manuscritos sánscritos sin restricciones.
- El segmentador hereda pesos anteriores que vieron ejemplos de M00638, por lo que el resultado del pipeline no es completamente ajeno al manuscrito evaluado.
- El panel de adaptación M00626/M00664 tiene solo nueve páginas, por lo que su variación está dentro del ruido entre páginas.
- La puntuación de riesgo de revisión es una heurística de ordenación, no una probabilidad de que el texto sea correcto.
- La evaluación a nivel de línea penaliza el texto asignado a un recorte adyacente; no equivale al CER de página completa.
- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial.
- Solo se declara soporte de sánscrito; no se documentan otros idiomas.
- No se especifican sesgos conocidos, riesgo de alucinación ni limitaciones de contexto en la información disponible.
- El identificador del repositorio sugiere un modelo Qwen3.5-0.8B, pero la documentación técnica describe un pipeline Kraken/PP-OCRv6; la relación exacta entre ambos no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadad/qwen3.5-0.8b-sanskrit-ocr
- Dataset de entrenamiento: https://huggingface.co/datasets/tadad/midf-egangotri-sanskrit
- Nota de investigación (PDF): paper/manuscript.pdf (incluido en el repositorio)
- Fuente LaTeX del paper: paper/manuscript.tex (incluido en el repositorio)
- Bibliografía: paper/references.bib (incluido en el repositorio)
- Notas de segmentación: segmentation/README.md (incluido en el repositorio)
- Métricas agregadas de evaluación: evaluation/README.md (incluido en el repositorio)
- Evaluación comparativa con Gemini: evaluation/gemini-m00638/README.md (incluido en el repositorio)
- Muestra de riesgo de revisión: evaluation/review-risk-sample.json (incluido en el repositorio)
- Repositorio alternativo del pipeline: https://huggingface.co/tadad/midf-sanskrit-ocr (referenciado en las instrucciones de uso)
