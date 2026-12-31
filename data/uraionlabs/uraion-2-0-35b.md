# UraionLabs/Uraion-2.0-35B

## Resumen

Uraion-2.0-35B es un ajuste fino (post-entrenamiento) del modelo Qwen4-35B-A3B publicado por Uraion Labs con pesos abiertos en BF16 safetensors. Se trata de un modelo de mezcla de expertos (MoE) dispersa de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token (configuración 35B-A3B), con 256 expertos y 8 activos, construido sobre 40 capas híbridas que combinan DeltaNet (atención lineal) y GQA (atención con query agrupada), y con una ventana de contexto nativa de 1 millón de tokens.

El modelo está orientado a generación de código a nivel de repositorio, agentes de tool calling, razonamiento adaptativo y eficiencia en tokens por turno, con soporte declarado para Python, JavaScript, TypeScript, Rust, Go, Bash y entornos CLI/terminal. La model card lo presenta como un lanzamiento experimental de Uraion Labs, con receta de entrenamiento propietaria y sin detallar el dataset ni el proceso de ajuste.

Su relevancia ahora radica en que combina un coste de inferencia bajo (3B parámetros activos), contexto de 1M tokens y pesos abiertos bajo licencia Apache 2.0, lo que permite autohospedaje privado y despliegue en GPU de gama media como una NVIDIA L4 de 24 GB, según la configuración de evaluación reportada por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE dispersa híbrida: 40 capas DeltaNet (atención lineal) + GQA, 256 expertos con 8 activos |
| Parámetros totales | ~35B |
| Parámetros activos | ~3B |
| Longitud de contexto | 1M tokens nativos (tag 1m-context) |
| Tipos de cuantización | BF16 (pesos publicados), FP8; builds GGUF de 1 a 16 bits en repositorio separado |
| Idiomas soportados | Inglés (en); no se declaran otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en UraionLabs/Uraion-2.0-35B-GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer de mezcla de expertos dispersa con 256 expertos y 8 activos por token, sobre 40 capas que alternan DeltaNet (atención lineal, con estado recurrente) y GQA (atención clásica con query agrupada). Esta combinación híbrida busca reducir el coste de atención en secuencias largas y permitir el contexto nativo de 1M tokens con una huella de memoria menor que una atención cuadrática pura. El repositorio incluye además mecanismos de decodificación especulativa con draft MTP (multi-token prediction), usados en la configuración de evaluación del autor.

El ajuste consiste en un post-entrenamiento sobre el modelo base Qwen/Qwen4-35B-A3B (relación finetune). La model card indica que la receta es propietaria y no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineamiento. El autor publica un delta en float32 aplicado sobre el modelo base y describe la release como experimental. Tampoco se documentan innovaciones de entrenamiento más allá de la arquitectura heredada.

## Capacidades

- Generación de texto conversacional e instruct, con modo chat.
- Generación de código en Python, JavaScript, TypeScript, Rust, Go y Bash, con foco declarado en ingeniería de software: depuración, corrección de bugs, refactorización, generación de parches y reparación de programas.
- Codificación a nivel de repositorio (repo-level coding) y tareas SWE con múltiples ficheros.
- Uso de herramientas y function calling, con salida estructurada en JSON y recuperación ante errores de herramienta.
- Comportamiento agéntico y razonamiento multi-paso, con soporte declarado para agentes de codificación tipo SWE-agent y entornos CLI/terminal.
- Razonamiento con modo pensamiento (etiquetas think), razonamiento adaptativo y modo conciso orientado a ahorro de tokens.
- Razonamiento matemático, STEM y científico (evaluado en GPQA Diamond).
- Contexto largo de 1M tokens para documentos extensos y repositorios completos.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Agentes de codificación en repositorios: el modelo puede recibir un repositorio completo o varios ficheros en un contexto de 1M tokens, planificar cambios en múltiples pasos y emitir parches; el rendimiento reportado de 76,2% en tareas SWE de repositorio en Docker lo hace adecuado para automatización de corrección de bugs.
- Integración en pipelines de CI/CD: con function calling y salida JSON estructurada, puede invocar comandos de terminal y herramientas de build para diagnosticar fallos y proponer parches dentro de un flujo automatizado.
- Asistentes de programación autohospedados: al ser un MoE de 3B activos con pesos Apache 2.0, puede ejecutarse en una sola NVIDIA L4 de 24 GB con cuantización GGUF IQ4_XS, lo que permite ofrecer autocompletado y chat de código con datos privados.
- Atención al cliente técnica multi-turno: la ventana de 1M tokens permite mantener historiales largos de incidencias y documentación de producto en el mismo contexto sin truncar.
- Automatización de tareas de refactorización y reparación de programas: las capacidades declaradas de refactoring, bug-fixing y program repair encajan con procesos batch sobre bases de código medianas.
- Evaluación y razonamiento científico: con 76,26% en GPQA Diamond a 8.192 tokens de salida, puede emplearse como asistente de razonamiento STEM en entornos internos de I+D.
- Agentes de terminal y CLI: el soporte de Bash y de tool calling permite construir agentes que ejecutan y supervisan comandos en máquinas locales o contenedores.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). La configuración de evaluación usa llama.cpp b13733 sobre una NVIDIA L4 de 24 GB con cuantización UD-IQ4_XS, contexto de 65.536 tokens, temperature 0,0 y reasoning_effort high.

Suite propia de 500 tareas retenidas (multi-dominio, ejecutadas):

| Dimensión | Ítems | Uraion-2.0-35B | Qwen4-35B-A3B | Δ (pp) |
|---|---:|---:|---:|---:|
| Tasa de aprobado global | 500 | 85,2% (426/500) | 80,8% (404/500) | +4,40 |
| Compuesto ponderado (0-100) | 500 | 81,14 | 74,65 | +6,49 |
| SWE de repositorio (Docker) | 80 | 76,2% (61/80) | 53,8% (43/80) | +22,5 |

Otras métricas reportadas por el autor:

| Benchmark | Métrica | Valor |
|---|---|---|
| Uraion 500-Task Held-Out | Fiabilidad y recuperación de herramientas | 99,0% (99/100) |
| Uraion 500-Task Held-Out | Codificación independiente (Docker) | 74,17% (89/120) |
| Uraion 500-Task Held-Out | Seguimiento de instrucciones | 91,25% (73/80) |
| Uraion 500-Task Held-Out | Razonamiento general | 92,5% (74/80) |
| GPQA Diamond (max_tokens=8192) | Accuracy | 76,26% (151/198) |
| GPQA Diamond (max_tokens=4096) | Accuracy | 67,17% (133/198) |
| HumanEval (Docker) | pass@1 | 96,95% (159/164) |

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 70 GB para los ~35B parámetros totales, lo que requiere dos GPU de 48 GB o una de 80 GB (A100 80 GB, H100 80 GB).
- Con cuantización GGUF IQ4_XS: el autor ejecuta la evaluación en una NVIDIA L4 de 24 GB con contexto de 65.536 tokens, cuatro slots y decodificación especulativa MTP.
- GPU recomendadas: NVIDIA L4 24 GB (configuración validada por el autor), A100 40/80 GB, H100 80 GB; en consumer, RTX 4090 24 GB con cuantizaciones bajas y contexto reducido.
- Opciones de despliegue: llama.cpp (configuración usada en la evaluación), vLLM (etiqueta vllm), SGLang (etiqueta sglang) y Transformers con safetensors.
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo indica la configuración de servicio (6 hilos de CPU, `--spec-draft-n-max 2`, `--spec-type draft-mtp`) y timeouts de evaluación (240 s por ítem single-turn, 360 s y 20 turnos en tareas de repositorio).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uraion-2.0-35B | ~35B totales / ~3B activos (MoE) | 1M tokens | 85,2% suite propia; 76,26% GPQA-D; 96,95% HumanEval | Apache 2.0 | Hugging Face (BF16 safetensors + GGUF) |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos (MoE) | 1M tokens (heredado) | 80,8% en la suite del autor; 53,8% SWE repositorio | Apache 2.0 (según base) | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | ~35B (cuantizado) | 1M tokens | Usado como referencia de cuantización en la evaluación del autor | Apache 2.0 | Hugging Face |
| Otros modelos de 30-40B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Etiqueta experimental: el autor clasifica la release como experimental; no hay resultados de benchmarks verificados de forma independiente.
- Receta de entrenamiento propietaria: no se documentan dataset, tokens vistos ni técnicas de alineamiento (RLHF/DPO), lo que dificulta evaluar riesgos de contaminación o sesgos heredados.
- Sesgos heredados del modelo base Qwen4-35B-A3B: no se han publicado análisis específicos de sesgo en la información disponible.
- Riesgo de alucinación: no se reportan tasas de alucinación; el modo razonamiento adaptativo y conciso puede aumentar el riesgo de pasos omitidos si no se supervisa.
- Idioma: solo inglés declarado; el rendimiento en otros idiomas no está garantizado.
- Estado del repositorio: la model card advierte de que la subida de pesos BF16 safetensors está en progreso; el tamaño del repositorio figura como 0.0 GB en la información disponible, por lo que debe verificarse la integridad de los ficheros antes de descargar.
- Contexto de 1M tokens: aunque es nativo, la evaluación del autor se realizó con 65.536 tokens de contexto en una L4, por lo que el comportamiento a 1M no está validado en esta ficha y exige memoria que no cabe en GPU consumer.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen4-35B-A3B deben consultarse las obligaciones de atribución del modelo base y del repositorio de licencias equivalente.
- Los benchmarks del autor comparan contra el propio modelo base Qwen4-35B-A3B y no frente a modelos de terceros, por lo que no son directamente comparables con referencias externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/Uraion-2.0-35B
- Cuantizaciones GGUF: https://huggingface.co/UraionLabs/Uraion-2.0-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de referencia usada en la evaluación: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Licencia: https://huggingface.co/UraionLabs/Uraion-2.0-35B/blob/main/LICENSE
- Blog del autor: https://uraionlabs.com/
- Datasets de evaluación citados: GPQA (Idavidrein/gpqa) y HumanEval (openai/openai_humaneval) en Hugging Face.
