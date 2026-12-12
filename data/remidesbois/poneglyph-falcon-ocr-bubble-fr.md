# Remidesbois/poneglyph-falcon-ocr-bubble-fr

## Resumen

Poneglyph · Falcon-OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en bocadillos de manga en francés. Lo desarrolla Remidesbois como parte del proyecto Poneglyph y se obtiene mediante ajuste fino completo (full fine-tuning) del modelo base tiiuae/Falcon-OCR, un modelo multimodal de tipo causal con arquitectura Falcon adaptada para image-to-text. Su tarea es concreta: recibe un bocadillo de manga ya recortado y devuelve el texto transcrito, sin detección de layout ni segmentación de página.

El modelo resuelve un problema muy específico y difícil: el OCR genérico falla estrepitosamente con tipografías de cómic, globos de texto curvados, ruido de tramado y onomatopeyas. El autor reporta una tasa de error de caracteres (CER) de 0,5261 % sobre 1501 bocadillos de test reservados, frente al 74,57 % del modelo base sin ajustar. Esa diferencia de dos órdenes de magnitud justifica el interés del modelo para pipelines de traducción o digitalización de manga francófono.

Con 269,9 millones de parámetros, un contexto máximo de 8192 tokens y licencia Apache 2.0, es un modelo pequeño y desplegable en hardware modesto. El repositorio incluye pesos en safetensors, una exportación ONNX para Chrome/WebGPU y todos los artefactos de procedencia del entrenamiento. El checkpoint raíz se reentrenó sobre el 100 % del corpus, por lo que carece de métrica independiente de held-out; las cifras publicadas corresponden al checkpoint `evaluated/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Falcon causal multimodal (FalconOCRForCausalLM), transformer decoder con GQA |
| Parametros totales | 269.944.416 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens de secuencia máxima |
| Tipos de cuantizacion | no disponible (pesos almacenados en float32; exportación ONNX incluida) |
| Idiomas soportados | francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (exportación WebGPU) |
| Capas / dimensión / FFN | 22 / 768 / 2304 |
| Cabezas / cabezas KV / dim de cabeza | 16 / 8 / 64 (GQA) |
| Vocabulario | 65536 |
| RoPE theta / norm eps | 10000 / 1e-5 |
| Patch size | 16 espacial, 1 temporal, 3 canales |
| Dtype almacenado | float32 |
| Tamaño del repositorio | 3,9 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Falcon-OCR sin modificaciones estructurales: un decoder causal tipo Falcon con 22 capas, dimensión 768, FFN de 2304, 16 cabezas de atención con 8 cabezas KV (GQA) y dimensión de cabeza 64. El modelo procesa la imagen del bocadillo mediante parches de 16×16 píxeles con 3 canales y genera el texto como una secuencia causal. El código remoto está fijado a la revisión upstream `42ec56b72a23984ac059e7c8a6d397a8529423fe`. Durante el entrenamiento, la implementación MLP Triton de solo inferencia se sustituye por una versión diferenciable en PyTorch para permitir el ajuste completo.

El ajuste fino es de parámetros completos: pesos maestros en FP32, estados AdamW en FP32, autocast BF16, SDPA con attention sinks diferenciables, gradient checkpointing, schedule coseno con warmup y clipping de gradiente. Se entrenó en una RTX 5090 (compute capability 12.0) con PyTorch 2.11 y CUDA 13, con micro-batch y batch efectivo de 32. Solo se supervisa el texto objetivo y su token de parada; imágenes y prompts quedan enmascarados. La pérdida se promedia por bocadillo y se aplica augmentación fotométrica conservadora solo en entrenamiento. La duración seleccionada fue de 6 épocas, elegida por CER de validación con early stopping.

El corpus son 9707 bocadillos con anotaciones Poneglyph validadas (`source_status` "Validé"), divididos 70/15/15 por hash estable con semilla 42 a nivel de página; los duplicados exactos comparten split. El checkpoint evaluado usó 1457 bocadillos de validación (163 páginas) y 1501 de test (172 páginas). No hay datos publicados sobre número de tokens de entrenamiento ni sobre fases de RLHF o DPO.

## Capacidades

- Transcripción de texto en bocadillos de manga francés ya recortados, con preservación de acentos, puntuación y mayúsculas.
- Generación image-to-text condicionada por imagen, con salida de texto plano y token de parada.
- Manejo de tipografías de cómic, texto curvado y ruido de tramado propios del manga.
- Normalización NFC y colapso de espacios en la evaluación, lo que indica robustez frente a variaciones de espaciado.
- Exportación ONNX para ejecución en navegador con WebGPU.
- No soporta tool calling ni function calling: es un modelo OCR puro.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No incluye detección de layout ni segmentación de página; requiere recortes previos.
- Capacidad monolingüe: solo francés.

## Casos de uso

- Digitalización de manga francófono: el modelo transcribe cada bocadillo recortado por un detector de layout externo, y su CER de 0,5261 % sobre test permite generar subtítulos o texto buscable con corrección humana mínima.
- Traducción automática de manga: integrado como primer eslabón de un pipeline OCR → traducción, la baja tasa de error evita propagar fallos al traductor y es adecuado por su especialización en tipografía de cómic.
- Escaneo y archivado de colecciones: con 269,9 M de parámetros y pesos en float32, se puede ejecutar en una GPU consumer para procesar lotes de páginas escaneadas sin depender de servicios en la nube.
- Aplicación web de lectura asistida: la exportación ONNX con WebGPU permite transcribir bocadillos directamente en el navegador del usuario, sin enviar imágenes a un servidor, lo que es relevante para privacidad y latencia.
- Accesibilidad para lectores con discapacidad visual: el texto transcrito puede alimentar un sintetizador de voz o un lector de pantalla, aprovechando que el modelo preserva puntuación y acentos.
- Investigación en OCR de cómic: el repositorio incluye artefactos completos de procedencia (`run_summary.json`, `run_config.json`, `dataset_report.json`, `environment.txt`, código de entrenamiento) que permiten reproducir o auditar el ajuste fino.
- Control de calidad editorial: comparar la transcripción automática con el texto original de una edición permite detectar erratas o diferencias entre reediciones de forma semiautomática.

## Benchmarks y rendimiento

Todas las cifras corresponden al checkpoint `evaluated/`, no al modelo raíz reentrenado sobre el 100 % del corpus. El test consta de 1501 bocadillos reservados (172 páginas). La CER se calcula como distancia de edición de corpus dividida por la longitud de referencia del corpus, no como media por muestra.

| Metrica | Checkpoint evaluado | Modelo base sin ajustar |
|---|---|---|
| CER en test (1501 bocadillos) | 0,5261 % | 74,57 % |
| CER en validación (1457 bocadillos) | 0,5451 % | 0,7302 % |

El archivo `benchmark_test.json` incluye un intervalo bootstrap del 95 % remuestreando páginas completas, cortes por longitud y forma, predicciones por bocadillo y tiempo de generación medido. La generación usa un límite exacto de 256 tokens. No se han publicado resultados comparativos con otros modelos OCR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,1 GB solo para pesos (269,9 M de parámetros × 4 bytes), más activaciones y memoria del codificador de imagen; un presupuesto realista de 3-4 GB es suficiente.
- Cabe en GPU consumer: RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con 6 GB o más de VRAM.
- GPU de datacenter recomendadas para alto throughput: A100, H100, L40S.
- Entrenamiento documentado en una única RTX 5090 con FP32 maestro, BF16 autocast y gradient checkpointing.
- Despliegue: transformers con código remoto (revisar la revisión fijada antes de usar), exportación ONNX para WebGPU en navegador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el benchmark incluye tiempos de generación medidos pero no se detallan en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph Falcon-OCR bubble fr | 269,9 M | 8192 | 0,5261 % | Apache 2.0 | Hugging Face, ONNX |
| Poneglyph Surya OCR 2 bubble fr | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Poneglyph LightOnOCR-2 1B bubble fr | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Poneglyph LightOnOCR-3 bubble fr | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Poneglyph Indra OCR bubble fr | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los modelos comparables son las otras variantes del mismo proyecto Poneglyph, todas especializadas en bocadillos de manga francés. No se dispone de sus especificaciones ni métricas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo raíz se reentrenó sobre el 100 % del corpus exportado y no tiene puntuación independiente de held-out; las métricas publicadas describen solo el checkpoint `evaluated/`. No hay garantía de que el reentrenamiento con todos los datos supere al checkpoint evaluado.
- No realiza detección de layout ni segmentación: requiere bocadillos ya recortados. Para páginas completas hay que usar un modelo aparte (poneglyph-surya-ocr2-page-fr).
- Solo soporta francés; no se ha evaluado en otros idiomas.
- La evaluación no mide generalización a series completamente nuevas: los escaneos de near-duplicados y páginas de la misma serie pueden compartir relaciones, y el split es por página pero no por serie.
- Riesgo de alucinación inherente a los modelos generativos: puede producir texto plausible que no aparece en la imagen, especialmente en bocadillos con ruido extremo o tipografías atípicas.
- Sesgos: no documentados; el corpus procede de anotaciones Poneglyph y puede sobrerrepresentar ciertos estilos, editoriales o épocas del manga francófono.
- Licencia Apache 2.0 permite uso comercial, pero el código remoto de Falcon-OCR debe revisarse antes de usarlo y su licencia upstream debe respetarse.
- Pesos en float32 y repositorio de 3,9 GB: la descarga y el almacenamiento son más pesados que una versión cuantizada, que no está disponible en el repositorio.
- El uso de código remoto con `trust_remote_code` implica ejecutar código de terceros; la revisión está fijada a una revisión concreta, pero conviene auditarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr
- Modelo base Falcon-OCR: https://huggingface.co/tiiuae/Falcon-OCR
- Exportación ONNX: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr/tree/main/onnx
- Checkpoint evaluado: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr/tree/main/evaluated
- Configuración: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr/blob/main/config.json
- Resumen de ejecución: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr/blob/main/run_summary.json
- Configuración de ejecución: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr/blob/main/run_config.json
- Informe del dataset: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr/blob/main/dataset_report.json
- Entorno de entrenamiento: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr/blob/main/environment.txt
- Código de entrenamiento: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr/tree/main/training_code
- Avisos de terceros: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr/blob/main/training_code/THIRD_PARTY_NOTICES.md
- Benchmark de test: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr/blob/main/benchmark_test.json
- Benchmark base de test: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr/blob/main/benchmark_base_test.json
- Benchmark de validación: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr/blob/main/benchmark_validation.json
- Benchmark base de validación: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr/blob/main/benchmark_base_validation.json
- Modelo de páginas completas: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-page-fr
- Variante Surya OCR 2: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-bubble-fr
- Variante LightOnOCR-2 1B: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-bubble-fr
- Variante LightOnOCR-3: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-bubble-fr
- Variante Indra OCR: https://huggingface.co/Remidesbois/poneglyph-indra-ocr-bubble-fr
