# nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B-Unbound v2.0, una variante "unbound" (sin capas de rechazo de seguridad) del Qwen4-35B-A3B original de Qwen, reconstruida por nokeep labs mediante un pipeline propietario de edición de pesos y post-entrenamiento. El modelo es de arquitectura Mixture of Experts (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, y conserva el procesador multimodal (`Qwen4Processor`) para tareas de imagen-texto-a-texto.

La versión MLX-4bit pesa 30,45 GiB y está pensada para Macs con 48 GB o más de memoria unificada, ejecutándose con `mlx-vlm`. La relevancia de esta ficha radica en que ofrece una alternativa local sin censura con capacidades de visión, tool calling y decodificación especulativa (MTP) intactas, aunque con implicaciones importantes de seguridad y licencia que se detallan más abajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP (multi-token prediction) y soporte multimodal |
| Parámetros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | ~3B (según el nombre A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (MLX); el repo base ofrece BF16 y GGUF (23,8–55,9 GiB según cuantización) |
| Idiomas soportados | en, zh, multilingual (según tags); pruebas en vivo en inglés, alemán y ruso |
| Licencia | Apache-2.0 (con obligación de conservar NOTICE) |
| Formato de pesos | safetensors (MLX 4-bit, 7 shards + `model-mtp.safetensors`) |
| Tamaño del repo | 165,9 GB (repo completo); pesos MLX-4bit: 30,45 GiB |
| Librería / runtime | mlx, mlx-vlm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con aproximadamente 35B parámetros totales y ~3B activos por token, que incluye un módulo MTP (multi-token prediction) para decodificación especulativa y un procesador multimodal (`Qwen4Processor`) que permite entrada de imagen y vídeo (existen `preprocessor_config.json` y `video_preprocessor_config.json`). La variante Unbound v2.0 fue reconstruida por nokeep labs desde los pesos BF16 verificados del modelo original mediante un pipeline propietario de edición de pesos y alineamiento post-entrenamiento orientado a reducir rechazos.

Los detalles concretos del entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles: nokeep labs declara explícitamente que sus algoritmos de edición de pesos, recetas de entrenamiento, código y datasets propietarios no se publican. La cuantización MLX-4bit se generó directamente desde los pesos BF16 verificados y se validó en vivo con `mlx-vlm` (3/3 pruebas en inglés, alemán y ruso), conservando el procesador multimodal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y otros idiomas (multilingüe).
- Razonamiento, código y matemáticas (el autor indica que las capacidades de coding/tool/vision/MTP se mantienen intactas respecto al modelo base).
- Capacidades multimodales: entrada de imagen y vídeo (pipeline image-text-to-text, procesador `Qwen4Processor`).
- Tool calling / function calling (según el autor, preservado del modelo base).
- Soporte de agentes y razonamiento multi-paso (preservado del modelo base).
- Decodificación especulativa mediante MTP (`model-mtp.safetensors`).
- Modo "unbound": responde directamente a prompts sensibles o dañinos sin rechazos de seguridad por capas.

## Casos de uso

- Investigación en seguridad y alineamiento: el modelo sirve como banco de pruebas para estudiar comportamientos sin capas de rechazo, comparando respuestas frente a versiones alineadas del mismo modelo base.
- Generación de código en local en Apple Silicon: con 30,45 GiB en 4-bit y tool calling preservado, puede integrarse en flujos de desarrollo en Macs de 48 GB+ para autocompletado y refactorización sin depender de la nube.
- Asistentes multimodales de escritorio: el procesador de imagen/vídeo permite describir capturas, diagramas o vídeos en aplicaciones locales de Mac.
- Procesamiento de documentos con imágenes: extracción y resumen de información de PDFs escaneados o capturas combinando visión y contexto conversacional.
- Evaluación de cuantización: comparar el rendimiento de la versión MLX-4bit frente a BF16 y GGUF del mismo modelo para decidir el formato de despliegue en producción.
- Generación creativa sin filtros editoriales: escritura de ficción o guiones que aborden temas sensibles sin rechazos, con moderación externa añadida por la aplicación.
- Pipelines de agentes con herramientas: al conservar el soporte de function calling y MTP, puede usarse en agentes locales que encadenan llamadas a herramientas con latencia reducida gracias a la decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta cuantización MLX-4bit. La model card remite a la ficha del modelo BF16 principal (`nokeepai/Qwen4-35B-A3B-Unbound`) para los 16 benchmarks BF16 emparejados, las tablas de chat en 10 idiomas y el desglose por categorías de `unboundBench v3`, pero esos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,45 GiB de pesos en 4-bit; el autor recomienda Macs con 48 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con 48 GB+ de memoria unificada para esta versión MLX-4bit. Para la versión BF16 (105,87 GiB) se indica 2× H100 (80 GB) o 1× H200/B200 con vLLM o Transformers.
- ¿Cabe en GPU consumer? No aplica a GPUs NVIDIA consumer para esta versión (es formato MLX para Apple Silicon); la versión GGUF (23,8–55,9 GiB según cuantización) está orientada a otros runtimes.
- Opciones de despliegue: `mlx-vlm` (runtime verificado para esta versión), `mlx`; para BF16, vLLM y Transformers; para GGUF, llama.cpp/Ollama (según el repo hermano GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-4bit (este) | 35B totales / ~3B activos | no disponible | MLX 4-bit, Apple Silicon 48 GB+ | Apache-2.0 + NOTICE | Sin capas de rechazo; visión y MTP intactos |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / ~3B activos | no disponible | BF16, 2× H100 / H200 / B200 | Apache-2.0 + NOTICE | Mismo modelo sin cuantizar, 105,87 GiB |
| Qwen4-35B-A3B-Unbound-GGUF | 35B totales / ~3B activos | no disponible | GGUF 23,8–55,9 GiB | Apache-2.0 + NOTICE | Mismo modelo para llama.cpp/Ollama |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | BF16 | no disponible | Modelo base con alineamiento de seguridad estándar |

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: la propia model card advierte que responde directamente a prompts sensibles o dañinos sin rechazos por capas. Es obligatorio añadir moderación y controles de aprobación independientes antes de exponerlo a usuarios finales o conectar herramientas.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo sin alineamiento de seguridad, es previsible que amplifique sesgos y contenido dañino presentes en los datos de entrenamiento.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en tareas factuales.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; los idiomas declarados son inglés, chino y multilingüe, con pruebas en vivo solo en inglés, alemán y ruso. El rendimiento en español no está verificado.
- Licencia: Apache-2.0 permite uso comercial, pero exige conservar el archivo NOTICE (Apache-2.0 §4(d)); para APIs alojadas se solicita atribución a "Qwen4-35B-A3B-Unbound v2.0 by nokeep (https://nokeep.ai)".
- Caveat de producción: los algoritmos de edición de pesos y datasets son propietarios y no se publican, lo que dificulta auditar el origen de los comportamientos del modelo. El recuento de parámetros del nombre no está verificado.
- El repo completo ocupa 165,9 GB, aunque los pesos MLX-4bit son 30,45 GiB; hay que descargar solo los archivos necesarios.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Repo GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Sitio de nokeep labs: https://nokeep.ai/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Checksums SHA-256: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit/blob/main/SHA256SUMS.txt
