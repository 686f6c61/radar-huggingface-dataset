# treoa/turkic-ocr-code

## Resumen

`treoa/turkic-ocr-code` es el repositorio de código (no un modelo de pesos en sí) que acompaña a un sistema de reconocimiento óptico de caracteres (OCR) para texto impreso y manuscrito en nueve lenguas túrquicas: kazajo, kirguís, tártaro, bashkir y sajá en escritura cirílica, y turco, azerbaiyano y turcomano en escritura latina, además de uzbeko en ambos alfabetos. El sistema combina un detector de líneas de texto YOLO11s con un lector de líneas basado en PaddleOCR-VL-1.6 afinado, y se apoya en un generador sintético de páginas (`pagesynth` 0.3.0) para crear datos de entrenamiento con etiquetas exactas de línea.

El problema que aborda es la escasez de datos reales de escritura manuscrita en lenguas túrquicas: según la documentación del proyecto, solo el kazajo dispone de manuscritos reales suficientes para entrenar. Por eso el repositorio incluye un generador que compone frases reales sobre páginas escolares simuladas, junto con un evaluador (CER, WER, intervalos bootstrap, reparación de caracteres visualmente similares) y scripts de entrenamiento y selección de modelo.

El trabajo se describe en el informe de proyecto "A Handwriting Recognition Model for Turkic Languages in Latin and Cyrillic Script" (Nazarbayev University, 2026). El paquete se publica bajo Apache-2.0, salvo la ruta de entrenamiento e inferencia del detector de líneas y el pipeline de página, que son AGPL-3.0; los pesos entrenados están en repositorios con acceso restringido y solo para investigación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector de líneas YOLO11s + lector de líneas PaddleOCR-VL-1.6 afinado (alternativa CTC PP-OCRv6-medium con modelo de lenguaje de caracteres de 6-gramas) |
| Parametros totales | No disponible (depende del lector; los pesos no se incluyen en este repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | kk, ky, uz, tr, az, tt, ba, tk, sah (kazajo, kirguís, uzbeko, turco, azerbaiyano, tártaro, bashkir, turcomano, sajá) |
| Licencia | Apache-2.0 para el paquete; AGPL-3.0 para la ruta de entrenamiento e inferencia del detector de líneas y el pipeline de página (listado en NOTICE) |
| Formato de pesos | No disponible en este repositorio (los pesos se distribuyen en repositorios separados con acceso restringido) |

## Arquitectura y entrenamiento

El sistema sigue un esquema de detección y reconocimiento en dos fases. Primero, un detector YOLO11s localiza las líneas de texto en la página; después, un lector basado en PaddleOCR-VL-1.6 (modelo visión-lenguaje) transcribe cada línea recortada. El repositorio incluye además reconocedores CTC alternativos (PP-OCRv6-medium y otros) y un modelo de lenguaje de caracteres de 6-gramas para la decodificación. También hay una variante comparativa basada en Qwen3-VL-2B.

El entrenamiento se apoya en datos sintéticos generados con `pagesynth` 0.3.0, que simula páginas escolares con fuentes, escritores simulados, diseños, papel, marcas y recortes, produciendo etiquetas exactas de línea. Los datos generados se publican en el dataset `treoa/turkic-ocr-generated-data` (CC BY-SA 4.0) con cuatro configuraciones (`hand`, `typed`, `clutter`, `pages`) y particiones train/validation/test. Para los datos reales se emplean KOHTD (manuscrito kazajo) y HKR (kazajo y ruso), que mantienen sus propias licencias. El repositorio incluye un estudio de aumento de datos (`src/rq2/`, `src/lettersynth/`) que cruza altura de línea (32 o 64 px) con dos políticas de aumento, y un evaluador (`src/r5eval/`) con normalización, CER/WER, reparación de caracteres visualmente similares, intervalos bootstrap y selección de modelo.

## Capacidades

- Reconocimiento de texto impreso y manuscrito en imágenes de documentos.
- Detección de líneas de texto en páginas completas mediante YOLO11s.
- Transcripción línea a línea con lector visión-lenguaje (PaddleOCR-VL-1.6 afinado) o con reconocedor CTC ligero.
- Soporte de nueve lenguas túrquicas en escritura cirílica y latina, incluido el uzbeko en ambos alfabetos.
- Generación de datos sintéticos de páginas y líneas con etiquetas exactas (`pagesynth` 0.3.0).
- Evaluación con CER, WER, intervalos de confianza bootstrap y reparación de caracteres confundibles.
- Estudio de aumento de datos y selección de modelo incluidos en el código.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Digitalización de formularios manuscritos en kazajo: el pipeline detecta las líneas con YOLO11s y transcribe cada una con el lector afinado, aprovechando los datos reales de KOHTD para texto manuscrito kazajo.
- Archivo de documentos históricos en cirílico túrquico (tártaro, bashkir, sajá): el lector cubre cinco lenguas cirílicas y el evaluador permite medir CER/WER por lengua antes de desplegar.
- Procesamiento de documentos administrativos en turco y azerbaiyano: el lector latino afinado con líneas reales (`turkic-ocr-paddleocr-vl-1.6-latin`) está recomendado para texto en escritura latina.
- Generación de datos de entrenamiento para nuevas lenguas túrquicas: `pagesynth` produce páginas sintéticas con etiquetas exactas de línea, útil cuando no hay manuscritos reales disponibles.
- Evaluación comparativa de lectores OCR: el repositorio incluye el evaluador `r5eval` y scripts para comparar PaddleOCR-VL-1.6, Qwen3-VL-2B y PP-OCRv6-medium con métricas normalizadas.
- Investigación en reconocimiento de escritura manuscrita de bajos recursos: el estudio de aumento de datos (altura de línea 32/64 px y políticas de aumento) sirve de base reproducible para experimentos.
- Despliegue ligero en CPU: el reconocedor CTC PP-OCRv6-medium con modelo de lenguaje de 6-gramas permite transcripción de líneas sin GPU, según los requisitos del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona `results/metrics.csv` con las cifras principales del informe de seis páginas y tres figuras, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del lector; PaddleOCR-VL-1.6 y Qwen3-VL-2B son modelos visión-lenguaje y requieren GPU para inferencia práctica).
- GPU recomendadas: no disponible en la documentación; los scripts de entrenamiento se escribieron para un clúster Slurm con entornos PyTorch con CUDA (`environments/venv_vlm.requirements`).
- El reconocedor CTC PP-OCRv6-medium y el generador `pagesynth` pueden ejecutarse en CPU según `requirements.txt`.
- Opciones de despliegue: scripts de inferencia en `release/` para el detector, el pipeline de página y los tres lectores; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `treoa/turkic-ocr-paddleocr-vl-1.6` | Lector visión-lenguaje afinado | 9 lenguas túrquicas | Acceso restringido, solo investigación no comercial | Gated en Hugging Face |
| `treoa/turkic-ocr-qwen3-vl-2b` | Lector visión-lenguaje comparativo | 9 lenguas túrquicas | Acceso restringido, solo investigación no comercial | Gated en Hugging Face |
| `treoa/turkic-ocr-ppocrv6-medium` | Reconocedor CTC ligero | 9 lenguas túrquicas | Acceso restringido, solo investigación no comercial | Gated en Hugging Face |
| `treoa/turkic-line-detector-yolo11s` | Detector de líneas | Independiente del idioma | AGPL-3.0 | Público en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo el kazajo cuenta con manuscritos reales de entrenamiento; el resto de lenguas depende de datos sintéticos generados, lo que puede limitar la generalización a escritura real.
- Los pesos entrenados están en repositorios con acceso restringido y solo se autorizan para investigación no comercial, por las condiciones de los datos de entrenamiento.
- La licencia del paquete es mixta: Apache-2.0 general, pero AGPL-3.0 para el detector de líneas (entrenamiento e inferencia) y el pipeline de página, lo que impone obligaciones de copyleft en esos componentes.
- Los scripts de trabajo contienen rutas absolutas con marcadores de posición y cabeceras Slurm de un clúster concreto; requieren adaptación antes de ejecutarse.
- Muchos scripts leen manifiestos y escriben registros de la ejecución original que no forman parte del paquete.
- Riesgo de alucinación en la transcripción por parte del lector visión-lenguaje: el evaluador incluye reparación de caracteres visualmente similares, pero no se documentan tasas de error concretas.
- No se documentan sesgos específicos ni limitaciones de contexto del lector.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/treoa/turkic-ocr-code
- Datos generados: `treoa/turkic-ocr-generated-data` (CC BY-SA 4.0)
- Pesos del detector: `treoa/turkic-line-detector-yolo11s` (AGPL-3.0)
- Pipeline de página: `treoa/turkic-ocr-page-pipeline` (AGPL-3.0)
- Lector principal: `treoa/turkic-ocr-paddleocr-vl-1.6`
- Lector latino: `treoa/turkic-ocr-paddleocr-vl-1.6-latin`
- Lector comparativo: `treoa/turkic-ocr-qwen3-vl-2b`
- Lector comparativo latino: `treoa/turkic-ocr-qwen3-vl-2b-latin`
- Reconocedor CTC: `treoa/turkic-ocr-ppocrv6-medium`
- Dataset KOHTD: https://github.com/abdoelsayed2016/KOHTD
- Dataset HKR: https://github.com/abdoelsayed2016/HKR_Datase
