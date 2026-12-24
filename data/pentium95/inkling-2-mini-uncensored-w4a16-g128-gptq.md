# Pentium95/Inkling-2-Mini-Uncensored-W4A16-g128-gptq

## Resumen

Inkling-2-Mini-Uncensored-W4A16-g128-gptq es una recuantización en INT4 GPTQ de los expertos enrutados del modelo OpenUncensored/Inkling-2-Mini-Uncensored, publicado por el usuario Pentium95. El modelo original procede de Thinking Machines Lab (Inkling 2 Mini, licencia Apache-2.0) y fue sometido a un proceso de abliteración por OpenUncensored que elimina los rechazos editando únicamente las 20 proyecciones de salida de atención. Esta variante reduce el peso en disco de unos 20 GB a 17 GB para que quepa en una tarjeta Ampere de 24 GB (RTX 3090 o 3090 Ti).

La recuantización sustituye los expertos enrutados originales (NVFP4 en las capas 0-19 y MXFP8 en las capas 20-23) por INT4 con grupo de 128, asimétrico y calibrado mediante GPTQ, dejando en bf16 la atención (con las proyecciones abliteradas), la LM head y los embeddings de tokens. El modelo mantiene la arquitectura MoE con torre de visión y drafter especulativo, y está pensado para servirse exclusivamente con el proyecto HyperInkling, ya que el vLLM estándar no reconoce el formato de expertos.

Su relevancia radica en demostrar que es posible servir un modelo MoE multimodal con más de 370k tokens de contexto en una única GPU consumer de 24 GB, con una degradación medible y pequeña frente al modelo fuente (KL mediana de 0,0025 y 92,8 % de acuerdo top-1 en 22 transcripciones de retención). Es un proyecto personal sin garantía de soporte, orientado a propietarios de RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con torre de visión, routers, loop controllers y drafter especulativo (DSpark / DFlash2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | ~374k tokens con DFlash2, 8 peticiones y la torre de visión en GPU |
| Tipos de cuantizacion | Expertos enrutados en INT4 grupo 128 asimétrico GPTQ (empaquetado AWQ, para Marlin); atención, LM head y embeddings en bf16; HyperInkling convierte atención/head/embeddings a INT8 g128 y KV a FP8 en carga |
| Idiomas soportados | no disponible (la calibración incluye textos en inglés e italiano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (17,2 GB en repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Inkling 2 Mini de Thinking Machines Lab: un transformer MoE con capas 0-23, torre de visión, routers, normas, controladores de bucle y un drafter especulativo DSpark. Los 24 niveles de expertos enrutados se distribuyen en dos formatos en el modelo fuente (NVFP4 en capas 0-19 y MXFP8 en capas 20-23), que aquí se unifican en INT4 grupo 128 asimétrico tras descomprimir los pesos originales.

La calibración GPTQ se ejecutó sobre los pesos descomprimidos, tomando como referencia el propio modelo fuente, con 338k tokens en dos rondas procedentes de NousResearch/hermes-function-calling-v1, pixparse/docvqa-single-page-questions, ise-uiuc/Magicoder-Evol-Instruct-110K, wikimedia/wikipedia 20231101.it y HuggingFaceH4/ultrachat_200k. Las respuestas se generaron con el modelo sin censura y se capturaron las entradas y el enrutamiento del MoE antes de aplicar GPTQ por experto con el script prepare/ de HyperInkling. La abliteración del modelo base edita solo las 20 proyecciones de salida de atención.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de contexto de hasta ~374k tokens.
- Comprensión de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión conservada.
- Razonamiento con parser específico (--reasoning-parser inkling) y etiquetas think propias del modelo.
- Llamada a herramientas y funciones con parser dedicado (--tool-call-parser inkling).
- Generación de código y matemáticas, con datos de calibración que incluyen Magicoder y funciones estructuradas.
- Escritura en italiano e inglés en los datos de calibración (no se declara la lista oficial de idiomas).
- Decodificación especulativa con drafter DSpark/DFlash2 para acelerar la generación.
- Comportamiento sin rechazos por abliteración, lo que permite respuestas a peticiones que el modelo original rechazaría.

## Casos de uso

- Atención al cliente automatizada: con ~374k tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos, usando el servidor OpenAI-compatible de HyperInkling (/v1, modelo inkling-2-mini).
- Procesado de documentos con imágenes: el pipeline image-text-to-text permite extraer información de facturas, formularios o capturas sin un componente OCR separado.
- Generación de código asistida por agente: soporta tool calling y reasoning, encajando en pipelines de CI/CD que necesitan invocar funciones y razonar sobre resultados.
- Investigación sobre modelos sin censura: útil para estudiar el comportamiento de modelos abliterados y comparar con el original en tareas sensibles.
- Despliegue en estación de trabajo con una RTX 3090: permite servir un MoE multimodal de gran contexto en 24 GB, ideal para equipos con Ampere consumer.
- Razonamiento multi-paso con herramientas: el parser de razonamiento y el soporte de imágenes facilitan agentes que alternan lectura de capturas y llamadas a funciones.
- Aplicaciones en italiano: los datos de calibración en italiano (Wikipedia 20231101.it) permiten tareas de generación y resumen en ese idioma en entornos de una sola GPU.

## Benchmarks y rendimiento

| Metrica | INT4 GPTQ expertos | + INT8 atención/head/embeddings, FP8 KV |
|---|---|---|
| KL mediana frente al modelo fuente | 0,0025 | 0,0027 |
| KL media | 0,111 | 0,115 |
| Acuerdo top-1 | 92,8 % | 92,6 % |

Evaluación teacher-forced sobre 22 transcripciones de retención (imágenes, tool calls, código, italiano, chat), una petición a la vez. El ruido medido del servidor era de 0,0003 / 0,060. Una ronda de calibración de 166k tokens dio KL mediana 0,0026, sin cambios medibles al duplicarla. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,2 GB en disk; el modelo está diseñado para caber en una tarjeta Ampere de 24 GB (RTX 3090 / 3090 Ti) con ~374k tokens de contexto, 8 peticiones concurrentes y la torre de visión en GPU.
- GPU recomendadas: exclusivamente RTX 3090 o RTX 3090 Ti (Ampere, 24 GB). El autor indica que no hay soporte para otras generaciones ni para multi-GPU.
- Cabe en consumer GPU: únicamente en Ampere de 24 GB según el autor.
- Opciones de despliegue: HyperInkling con Docker (scripts/wizard.py y docker compose up -d) y su parche propio de vLLM. El vLLM estándar no reconoce el formato de expertos. La receta de despliegue es OpenAI-compatible en /v1 con modelo inkling-2-mini.
- Latencia y throughput: no disponibles; el autor indica que la velocidad es la misma que el checkpoint original servido por HyperInkling.

## Comparativa con modelos similares

| Modelo | Formato de expertos | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Este checkpoint (Pentium95) | INT4 g128 GPTQ | Apache-2.0 | Hugging Face + HyperInkling | 17,2 GB en disco, ~374k de contexto, solo RTX 3090 |
| Pentium95/Inkling-2-Mini-W4A16-g128-gptq | W4A16 g128 GPTQ | Apache-2.0 | Hugging Face + HyperInkling | Misma receta sin cuantizar los expertos NVFP4/MXFP8; misma velocidad y contexto |
| OpenUncensored/Inkling-2-Mini-Uncensored | NVFP4 (capas 0-19) y MXFP8 (20-23) | Apache-2.0 | Hugging Face | Modelo fuente abliterado, ~20 GB en disco |
| thinkingmachines/Inkling-2-Mini | no disponible | Apache-2.0 | Hugging Face | Modelo original sin abliterar de Thinking Machines Lab |

## Limitaciones y advertencias

- Requiere el parche de HyperInkling para cargar: el vLLM estándar no soporta el formato de expertos de este checkpoint.
- Soporte limitado a una RTX 3090 o 3090 Ti; no hay soporte para otras generaciones de GPU ni multi-GPU, y el autor no ofrece garantía de soporte.
- Riesgo de alucinación propio de un modelo abliterado: el autor advierte de bucles prolongados de razonamiento en el modelo base, por lo que recomienda limitar max_tokens y el número de turnos del agente.
- La temperatura por defecto es 1.0, como en el modelo base.
- La abliteración solo edita 20 proyecciones de salida de atención, por lo que el modelo puede conservar sesgos del entrenamiento original.
- La lista oficial de idiomas no está disponible; los datos de calibración solo cubren inglés e italiano.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento sin rechazos traslada al operador la responsabilidad sobre el contenido generado.
- La cuantización introduce una degradación pequeña pero medible (KL mediana 0,0025, acuerdo top-1 del 92,8 %), con posiciones puntuales en las que un cambio de experto domina la media.

## Enlaces

- Hugging Face: https://huggingface.co/Pentium95/Inkling-2-Mini-Uncensored-W4A16-g128-gptq
- Modelo base abliterado: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint hermano W4A16: https://huggingface.co/Pentium95/Inkling-2-Mini-W4A16-g128-gptq
- Proyecto HyperInkling: https://github.com/Pento95/HyperInkling
- OpenUncensored: https://openuncensored.com
- PR de vLLM #69028: https://github.com/vllm-project/vllm/pull/69028
- PR de vLLM #69165: https://github.com/vllm-project/vllm/pull/69165
- PR de vLLM #70581: https://github.com/vllm-project/vllm/pull/70581
- HyperQwen (referencia de porting): https://github.com/syv-ai/HyperQwen
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
