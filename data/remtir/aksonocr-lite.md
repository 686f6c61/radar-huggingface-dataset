# Remtir/AksonOCR-Lite

## Resumen

AksonOCR-Lite es un sistema OCR de codigo abierto especializado en documentos tailandeses, desarrollado por Remtir. Combina un modelo de layout documental (PP-DocLayoutV4), reconocimiento de texto con un CTC de clústeres de grafemas y detección de tablas con rejilla TATR para convertir PDFs e imágenes en Markdown, texto plano o JSON estructurado con bloques de layout, orden de lectura, cajas de líneas de texto y tablas en HTML con `rowspan`/`colspan`.

Su propuesta diferencial es el rendimiento en CPU: con 83M de parámetros y unos 330 MB de pesos (≈620 MB con dewarping), el autor reporta aproximadamente 1,5 s por página en CPU y una velocidad 3× superior por página frente a VLMs OCR de 2B parámetros ejecutados en GPU, con una precisión media superior a esos VLMs según su propio benchmark agregado sobre MDPBench-th, ThaiOCRBench Document parsing y SEA-DocBench-th.

Se distribuye como pesos ONNX ejecutables con ONNX Runtime (CPU o GPU NVIDIA), sin requerir PyTorch ni Paddle. La versión 1.1 sustituye PP-DocLayoutV3 por PP-DocLayoutV4 (≈12 % menos tiempo de layout en CPU) y corrige el orden de lectura del texto que el modelo de layout deja sin cubrir. Licencia Apache 2.0 y soporte de tailandés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR: detector de layout PP-DocLayoutV4 + reconocedor de texto CTC por clústeres de grafemas + reconocedor de tablas TATR; ejecución con ONNX Runtime |
| Parametros totales | 83M (cifra global reportada por el autor para el sistema) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión-lenguaje por página, no de contexto textual) |
| Tipos de cuantizacion | Pesos ONNX; no se detallan variantes cuantizadas en la información disponible |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repositorio de 0,8 GB en Hugging Face; ≈330 MB de pesos por defecto, ≈620 MB con dewarping) |

## Arquitectura y entrenamiento

AksonOCR-Lite no es un VLM monolítico, sino un pipeline de tres etapas: análisis de layout con PP-DocLayoutV4 y 25 clases (títulos, párrafos, tablas, figuras, cabeceras/pies, etc.) que produce bloques y orden de lectura; reconocimiento de texto mediante un CTC que predice clústeres de grafemas completos en lugar de caracteres aislados, lo que permite colocar correctamente vocales apiladas y marcas de tono del tailandés; y reconocimiento de tablas con rejilla TATR que genera HTML con celdas combinadas. Incluye además corrección de orientación de página, detección de líneas invertidas y dewarping opcional para páginas fotografiadas o curvadas.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. El autor declara que el reconocedor está entrenado «Thai first» con inglés, y la versión 1.1 incorpora un cambio de comportamiento en el orden de lectura: el texto no cubierto por el modelo de layout se emite como bloque propio en su posición de página en lugar de anexarse al bloque más cercano. No aparece información sobre cuantización de los pesos ONNX más allá de los tamaños de fichero citados.

## Capacidades

- Reconocimiento de texto tailandés e inglés sobre imágenes y PDFs, con salida en Markdown, texto plano o JSON (bloques, líneas, cajas y confidencias).
- Análisis de layout con 25 clases y orden de lectura; la versión 1.1 emite el texto no cubierto por el layout como bloque independiente.
- Reconocimiento de tablas a HTML con spans de fila y columna.
- Procesamiento de fotografías de página: corrección de orientación, detección de líneas invertidas y dewarping opcional.
- Reconocimiento de texto manuscrito (la model card muestra una página manuscrita como ejemplo visual).
- Gestión de PDF multipágina con renderizado vía `pypdfium2` y parámetros de DPI y número máximo de páginas.
- Salida con confidencias por línea de texto (formato JSON).
- Ejecución en CPU sin GPU; GPU NVIDIA opcional.

No se documentan en la información disponible capacidades de tool calling, agentes, modo de razonamiento ni otros dominios (audio, visión general más allá de OCR documental).

## Casos de uso

- Digitalización de expedientes de la administración pública tailandesa: el modelo convierte cartas y formularios oficiales en Markdown con bloques de layout y orden de lectura, lo que permite indexar el contenido en un buscador o RAG interno sin OCR propietario en la nube.
- Extracción de facturas y extractos financieros: la salida JSON con `blocks`, `bbox` y confidencias permite mapear campos por posición y validar la extracción con umbral de confianza antes de pasarla a un ERP.
- Parseo de tablas en informes y estados financieros: el reconocedor TATR con spans de fila/columna genera HTML que puede convertirse a CSV o DataFrame para análisis posterior.
- Procesamiento masivo en CPU sin GPU: con 1,5 s por página en CPU y 1,3 GB de RAM pico, es viable ejecutar lotes nocturnos de miles de páginas en servidores sin acelerador o en máquinas ARM64.
- Digitalización de archivos fotografiados con móvil: la corrección de orientación, la detección de líneas invertidas y el modo `--dewarp` (consumo ≈2,8 GB de RAM y ≈620 MB de pesos) reducen la distorsión de páginas curvadas o inclinadas.
- Pipeline de OCR en entornos con requisitos de privacidad: al ejecutarse con ONNX Runtime, sin PyTorch/Paddle y con pesos descargables una sola vez (`AKSONOCR_WEIGHTS` para máquinas offline), los documentos no salen del entorno.
- Integración como servicio interno vía API Python (`aksonocr_lite.load()` y `convert()`) para preprocesar corpus tailandeses antes de tareas de NLP.

## Benchmarks y rendimiento

Datos publicados por el autor (la mayoría medidos con la versión 1.0, según su propia nota):

| Benchmark | 1.0 | 1.1 |
|---|---:|---:|
| MDPBench-th, overall ↑ (digital / photo) | 79,5 (89,5 / 76,2) | 81,5 (91,3 / 78,2) |
| OpenThaiOCR-Bench v1, character error rate ↓ | 0,169 | 0,161 |
| ThaiOCRBench Document parsing, STEDS ↑ | 0,640 | 0,640 |

Otros datos reportados: MDPBench-th 85,6 con `--dewarp` (medido en 1.0), SEA-DocBench-th text NED 0,058 (medido en 1.0) y 1,5 s por página en CPU (medido en 1.0). El autor indica que `--dewarp`, SEA-DocBench y las mediciones de velocidad no se han vuelto a medir con la versión 1.1. No se han publicado resultados detallados de benchmarks como MMLU, HumanEval o GSM8K en la información disponible (no son aplicables a un modelo OCR).

## Requisitos de hardware

- No requiere GPU; cualquier CPU x86-64 o ARM64 sirve. VRAM estimada: 0 GB en modo CPU.
- RAM: ≈1,3 GB pico por página; ≈2,8 GB con `--dewarp`.
- Disco: ≈330 MB de pesos por defecto, ≈290 MB adicionales para `--dewarp`, en la caché de Hugging Face.
- GPU opcional: build `onnxruntime-gpu` con driver NVIDIA, CUDA 12 y cuDNN 9.
- SO probados: Linux y macOS (Apple Silicon); Windows sin probar.
- Requisitos de software: Python 3.10 o superior (CI en 3.10 y 3.13); dependencias `onnxruntime`, `numpy`, `opencv-python-headless`, `pillow`, `pypdfium2`, `pyclipper`, `shapely`, `huggingface_hub`.
- Opciones de despliegue: CLI `aksonocr`, API Python `aksonocr_lite`, demo web; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (al ser un pipeline OCR en ONNX, no un LLM servible con esos motores).
- Latencia/throughput: 1,5 s por página en CPU (versión 1.0); cifras por lotes no detalladas en la información disponible, aunque la model card incluye gráficas de velocidad batched.

## Comparativa con modelos similares

| Modelo | Parámetros | Entorno de ejecución | Foco | Licencia | Datos comparativos en la fuente |
|---|---|---|---|---|---|
| AksonOCR-Lite | 83M | CPU (ONNX), GPU opcional | OCR tailandés/inglés, layout y tablas | Apache 2.0 | MDPBench-th 81,5; ThaiOCRBench DP 0,640; 1,5 s/página en CPU |
| VLMs OCR de ~2B (no nombrados) | ≈2B | GPU | OCR general | No disponible | El autor afirma 3× más lentos por página y menor precisión media que AksonOCR-Lite |
| Otros 12 sistemas OCR tailandeses (no nombrados) | No disponible | No disponible | OCR tailandés | No disponible | Comparados en las gráficas de precisión del repositorio |
| PP-DocLayoutV3 / V4 | No disponible | Módulo de layout | Detección de layout documental | No disponible | V4 reduce ≈12 % el tiempo de layout en CPU frente a V3 |

Las alternativas concretas y sus cifras individuales no están disponibles en la información proporcionada; la comparativa se limita a las afirmaciones agregadas del autor.

## Limitaciones y advertencias

- Cobertura lingüística restringida a tailandés e inglés; no apto para otros idiomas sin verificación.
- El wchar/benchmark principal es tailandés; la validez en otros dominios documentales está condicionada a ese foco («Thai first»).
- Riesgo de errores en texto manuscrito y en páginas fotografiadas o curvadas sin activar `--dewarp`.
- Parte de los benchmarks y las cifras de velocidad no se han re-measured con la versión 1.1; las comparaciones entre versiones son mixtas.
- No hay datos publicados sobre sesgos, tasa de alucinación ni robustez ante documentos adversarios.
- Windows no ha sido probado; el paquete en PyPI no está publicado todavía (instalación desde GitHub).
- La primera ejecución requiere red para descargar pesos, salvo que se use `AKSONOCR_WEIGHTS` para modo offline.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribución y aviso; no hay restricciones adicionales documentadas.
- El tamaño de fichero del repositorio (0,8 GB) supera a los pesos por defecto (≈330 MB), probablemente por los pesos de dewarping y assets; conviene revisar qué se descarga en cada configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remtir/AksonOCR-Lite
- Repositorio GitHub: https://github.com/Remtir/AksonOCR-Lite
- Demo en vivo: https://aksonocr.com/lite-demo
- Benchmarks del repositorio: https://github.com/Remtir/AksonOCR-Lite/blob/main/BENCHMARKS.md
- Changelog: https://github.com/Remtir/AksonOCR-Lite/blob/main/CHANGELOG.md
- Dataset OpenThaiOCR-Bench v1: https://huggingface.co/datasets/iapp/OpenThaiOCR-Bench-v1
