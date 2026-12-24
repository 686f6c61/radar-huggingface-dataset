# Pentium95/Inkling-2-Mini-W4A16-g128-gptq

## Resumen

Inkling-2-Mini-W4A16-g128-gptq es una recuantizacion en INT4 con GPTQ de los expertos enrutados del modelo multimodal thinkingmachines/Inkling-2-Mini (Apache-2.0), publicada por el usuario Pentium95. El objetivo es conseguir que el modelo quepa en una unica tarjeta Ampere de 24 GB (RTX 3090 o 3090 Ti): los expertos pasan de NVFP4/MXFP8 a INT4 con grupo de 128 y cuantizacion asimetrica, mientras que atencion, LM head, embeddings, torre de vision y el drafter DSpark permanecen en bf16. El repositorio ocupa 17,2 GB en disco frente a los aproximadamente 20 GB del checkpoint original.

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) y controladores de bucle, con pipeline image-text-to-text y soporte de razonamiento y llamadas a herramientas. Esta recuantizacion no es un lanzamiento oficial de Thinking Machines Lab: es un proyecto personal pensado para servirse con HyperInkling, un fork de vLLM con un parche que anade el formato de expertos INT4 (empaquetado AWQ compatible con Marlin). vLLM estandar no puede cargar este checkpoint sin ese parche.

Su relevancia practica es que permite ejecutar un modelo multimodal de contexto muy largo (hasta 516k tokens en configuracion text-only segun el autor) en hardware de consumo de gama alta de segunda mano, con perdidas de calidad medidas y acotadas (KL mediana de 0,0030 y 92,5 % de coincidencia top-1 frente al original en 22 transcripciones retenidas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), bucle (loop) y torre de vision; cuantizacion GPTQ INT4 en expertos enrutados |
| Parametros totales | no disponible (el recuento del hub no esta verificado; no se infiere a partir del tamano de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 516k tokens en servidor HyperInkling (text-only, sin especulacion, async off y chunk 1024); 374k por defecto con torre de vision en GPU, 8 peticiones concurrentes, KV en FP8 E4M3 |
| Tipos de cuantizacion | Expertos enrutados: INT4 grupo 128 asimetrico con GPTQ (empaquetado AWQ para Marlin). Atencion, LM head y embeddings: bf16 en el checkpoint, convertibles a INT8 g128 al cargar. Torre de vision y proyector: bf16. Drafter DSpark: bf16 (INT4 al cargar en HyperInkling). KV cache: FP8 E4M3 |
| Idiomas soportados | no disponibles (la calibracion incluye textos en italiano y el checkpoint base es multilingue, pero no se publica lista oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere el parche de expertos de HyperInkling en vLLM) |

## Arquitectura y entrenamiento

El modelo base, Inkling-2-Mini, presenta un diseno MoE con expertos enrutados mas controladores de bucle, una torre de vision con proyector para entrada de imagen, y un drafter especulativo DSpark incluido en el propio checkpoint. En la version original, los expertos de las capas 0 a 19 estaban en NVFP4 y los de las capas 20 a 23 en MXFP8; esta recuantizacion los unifica a INT4 con grupo de 128 y calibracion GPTQ, reduciendo el peso en disco de unos 20 GB a 17,2 GB.

La calibracion se realizo con 166k tokens procedentes de conjuntos publicos (NousResearch/hermes-function-calling-v1, pixparse/docvqa-single-page-questions, ise-uiuc/Magicoder-Evol-Instruct-110K, wikimedia/wikipedia 20231101.it y HuggingFaceH4/ultrachat_200k), generando las respuestas con el checkpoint original y capturando entradas y enrutamiento del MoE. Una segunda ronda de otros 166k tokens no produjo cambios medibles. No existe un maestro bf16 de los expertos: el GPTQ partio de los pesos desencuantizados NVFP4/MXFP8, por lo que la referencia de calidad es el checkpoint publicado. El pipeline de cuantizacion esta en el directorio `prepare/` de HyperInkling.

No se dispone de datos del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con temperatura por defecto de 1,0.
- Razonamiento explicito con parser de reasoning en vLLM (`--reasoning-parser inkling`).
- Llamadas a herramientas y function calling con parser dedicado (`--tool-call-parser inkling`), incluidos nombres exactos de herramientas.
- Comprension de imagenes: tareas image-text-to-text, incluido OCR documental (evaluado con DocVQA en JSON estricto).
- Generacion de codigo e instrucciones tecnicas (calibracion con Magicoder y evaluacion en tareas de codigo).
- Matematicas y razonamiento numerico (GSM8K).
- Soporte multilingue: no disponible documentado oficialmente; la calibracion incluye italiano.
- Capacidad de bucle iterativo (controladores de loop) integrada en la arquitectura.
- Aceleracion por decodificacion especulativa con drafter DSpark propio y DFlash2 (`incoai/Inkling-2-Mini-DFlash2`).
- Servidor compatible con OpenAI (`/v1`, modelo `inkling-2-mini`) en HyperInkling.

## Casos de uso

- Atencion al cliente multimodal en una RTX 3090: el modelo gestiona conversaciones multi-turno con imagenes adjuntas y contexto efectivo de cientos de miles de tokens en servidor con KV en FP8, lo que permite mantener historial extenso sin truncar.
- Analisis de documentos escaneados con salida estructurada: la evaluacion en DocVQA con JSON estricto (ANLS 0,935 y 99,5 % de JSON valido) lo hace adecuado para extraer campos de facturas o formularios en pipelines automaticos.
- Agentes con llamadas a herramientas: la combinacion de tool calling exacto (0,710 en el checkpoint cuantizado) y parsers de tool y reasoning en vLLM permite construir bucles multi-paso, con la precaucion de limitar turnos y `max_tokens`.
- Asistente de programacion y refactorizacion: soporte de codigo en contexto, respuestas con bloques de codigo y formatos estructurados; el drafter DFlash2 da ventaja en prompts cortos y tareas de codigo y JSON.
- Razonamiento matematico en produccion de baja latencia: GSM8K de 0,970 sin perdida apreciable frente al original en el servidor de referencia, con decodificacion especulativa que casi duplica el throughput.
- Busqueda y resumen sobre corpus largos (hasta 374k tokens por defecto con vision, 452k sin especulacion, 516k en el extremo medido): util para analizar libros tecnicos, expedientes o logs extensos en una sola peticion.
- Servicio local OpenAI-compatible para entornos con requisitos de privacidad: al caber en una sola tarjeta de 24 GB, se puede desplegar via Docker Compose del repositorio HyperInkling sin dependencias de nube.

## Benchmarks y rendimiento

Calidad frente al checkpoint original, evaluacion forzada por profesor sobre 22 transcripciones retenidas (imagenes, tool calls, codigo, italiano, chat), una peticion a la vez:

| Configuracion | KL mediana | KL media | Coincidencia top-1 |
|---|---|---|---|
| Original contra si mismo | 0 | 0 | 100 % |
| INT4 round-to-nearest (build anterior) | 0,0039 | 0,133 | 91,2 % |
| INT4 GPTQ (este checkpoint) | 0,0030 | 0,117 | 92,5 % |
| + INT8 atencion, head, embeddings y KV FP8 | 0,0031 | 0,125 | 92,1 % |

Precision en tareas, 200 elementos por prueba, decodificacion codiciosa, margen de ruido de aproximadamente +-1 a +-3 puntos:

| Tarea | Checkpoint original | Este checkpoint en HyperInkling |
|---|---|---|
| GSM8K | 0,970 | 0,970 |
| Tool calls exactos (solo nombres) | 0,645 (0,735) | 0,615 (0,710) |
| DocVQA como JSON estricto, ANLS (JSON valido) | 0,938 (99,5 %) | 0,935 (99,5 %) |

Rendimiento en una RTX 3090 Ti con undervolt a 350 W, KV FP8 E4M3, chunk de prefill 2048 y planificacion asincrona, prompts exactos de 8k o 32k tokens y 512 tokens de salida:

| Metrica | 1 peticion sin especulacion | 1 peticion DSpark | 1 peticion DFlash2 | 6 peticiones sin especulacion | 6 peticiones DSpark | 6 peticiones DFlash2 |
|---|---|---|---|---|---|---|
| Prefill por peticion, 8k (tok/s) | 6.148 | 6.307 | 6.267 | 1.831 | 1.857 | 1.825 |
| Decodificacion por peticion, 8k (tok/s) | 131 | 290 | 219 | 69 | 117 | 106 |
| Decodificacion agregada, 8k (tok/s) | 131 | 290 | 219 | 414 | 702 | 636 |
| Prefill por peticion, 32k (tok/s) | 5.550 | 5.555 | 5.533 | 1.677 | 1.650 | 1.677 |
| Decodificacion por peticion, 32k (tok/s) | 123 | 261 | 204 | 57 | 111 | 93 |
| Decodificacion agregada, 32k (tok/s) | 123 | 261 | 204 | 345 | 664 | 561 |

Contexto maximo de una peticion con 8 peticiones concurrentes y KV FP8 E4M3, ajustado por el servidor al arrancar:

| Torre de vision | DFlash2 (por defecto) | DSpark | Sin especulacion |
|---|---|---|---|
| En GPU (por defecto) | 374k | 364k | 452k |
| En RAM del host | 412k | 398k | 491k |
| Ninguna (solo texto) | 415k | 399k | 496k |

Con planificacion asincrona desactivada se ganan unos 15k tokens y con chunk de 1024 unos 14k adicionales; el maximo medido es 516k tokens.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 17,2 GB en disco y esta disenado para una tarjeta de 24 GB; la carga efectiva depende de la longitud de contexto y de si la torre de vision esta en GPU o en RAM del host.
- GPU soportadas: unicamente RTX 3090 o RTX 3090 Ti (Ampere). El autor indica explicitamente que no hay soporte para otras generaciones ni para multi-GPU.
- No cabe en tarjetas de consumo de 16 GB o menos con esta configuracion; para ello haria falta una cuantizacion adicional o descargar la torre de vision a RAM.
- Despliegue: HyperInkling (vLLM fijado con parche para el formato de expertos INT4 y compilacion Marlin en Ampere), servido como endpoint compatible con OpenAI. vLLM estandar no soporta el formato sin ese parche. No se menciona soporte en llama.cpp, Ollama, TGI ni otras herramientas.
- Rendimiento estimado en RTX 3090 Ti: 131 a 290 tok/s por peticion en 8k (segun especulacion) y hasta 702 tok/s agregados con 6 peticiones y DSpark; prefill de 5.500 a 6.307 tok/s en 8k y 32k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (original) | no disponible | no disponible en la informacion | Referencia; KL 0, GSM8K 0,970, DocVQA 0,938 | Apache-2.0 | thinkingmachines/Inkling-2-Mini |
| Inkling-2-Mini-W4A16-g128-gptq (este) | no disponible | Hasta 516k en HyperInkling | KL mediana 0,0030; GSM8K 0,970; DocVQA 0,935 | Apache-2.0 | Hub, requiere HyperInkling |
| Inkling-2-Mini-DFlash2 (drafter) | no disponible | no aplica | Mejora latencia en prompts cortos y codigo | no disponible | incoai/Inkling-2-Mini-DFlash2 |
| Modelos de la misma categoria | No se dispone de datos de comparativas en la informacion proporcionada. | | | | |

## Limitaciones y advertencias

- Requiere un vLLM parcheado (HyperInkling); el servidor estandar no carga el formato de expertos INT4.
- Restriccion de hardware: solo Ampere de 24 GB (RTX 3090 y 3090 Ti); no hay multi-GPU ni soporte para otras generaciones.
- Es un proyecto personal sin promesa de soporte ni mantenimiento.
- La torre de vision en GPU reduce el contexto maximo util respecto a su descarga a RAM (374k frente a 515k aproximados).
- El modelo base muestra bucles largos de razonamiento; el autor recomienda limitar `max_tokens` y el numero de turnos del agente.
- Riesgo de alucinacion: no documentado en la informacion; se aplica el riesgo generico de modelos conversacionales, amplificado ligeramente por la cuantizacion.
- Sesgos: no documentados en la informacion; la calibracion usa datasets publicos mayoritariamente en ingles con algo de italiano.
- Idiomas: no se publica lista oficial; la ventana amplia de contexto y la cobertura multilingue del base no estan cuantificadas.
- Licencia Apache-2.0: permite uso comercial, pero habra que respetar las obligaciones de atribucion y conservar los avisos del modelo base y del drafter.
- Compatibilidad de KV FP8 E4M3 y configuraciones de larga longitud no estan validadas fuera de vLLM parcheado.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Pentium95/Inkling-2-Mini-W4A16-g128-gptq
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio HyperInkling: https://github.com/Pento95/HyperInkling
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- PR de vLLM con soporte base: https://github.com/vllm-project/vllm/pull/69028
- PR de vLLM para Ampere (Ar4ikov): https://github.com/vllm-project/vllm/pull/69165
- PR de vLLM FP8 KV (johnsonshi, gau-nernst): https://github.com/vllm-project/vllm/pull/70581
- Enfoque de portado HyperQwen: https://github.com/syv-ai/HyperQwen
- Utilidad gpu-unlock: https://github.com/zagitta/gpu-unlock
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
