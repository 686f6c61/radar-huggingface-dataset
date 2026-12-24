# Xylolabs/Hy4.1-flash-INT4

## Resumen

Hy4.1-flash-INT4 es la versión cuantizada a INT4 de Hy4.1-flash, un modelo multimodal de tipo mixture-of-experts desarrollado por Tencent y distribuida en este repositorio por Xylolabs. El modelo base es un MoE de 220.000 millones de parámetros totales (de los cuales unos 64.000 millones corresponden a las tablas de búsqueda Engram) con 12.000 millones de parámetros activos por token, capaz de aceptar entradas de texto e imagen y generar texto con una ventana de contexto de hasta 1M de tokens.

Esta variante INT4, generada con la librería compressed-tensors a partir de los pesos BF16 (revisión `0db369642c`), reduce la descarga de 440,6 GB a 153,4 GB, lo que hace viable su despliegue en una única GPU H200, algo impracticable en el modelo original. El repositorio está orientado a servir con vLLM mediante los parsers `hy_v4` de tool calling y razonamiento, e incluye soporte experimental de decodificación especulativa con el método `dfly`.

Su relevancia práctica radica en que hace accesible en hardware de una sola GPU un modelo MoE multimodal de gran escala con modo de razonamiento activable, tool calling nativo y contexto de más de 100.000 tokens en producción, con una degradación documentada por KL divergence de apenas 0,03-0,05 frente al modelo BF16.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + imagen); backbone de 42 capas: 1 capa densa y 41 capas MoE, con Hyper-Connections de identidad (iHC) para el flujo de información entre capas; tablas de búsqueda Engram |
| Parámetros totales | 91,75 mil millones según metadatos del Hub (91.749.579.309); la model card del modelo base cita 220B totales incluyendo 64B de parámetros Engram |
| Parámetros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens en el modelo base; en esta variante el ejemplo de despliegue usa `--max-model-len 131072` |
| Tipos de cuantización | INT4 (pesos cuantizados con compressed-tensors) |
| Idiomas soportados | Inglés (en) y chino (zh); los tests de fidelidad usan también textos en coreano |
| Licencia | Tencent Hy License, Version 1.0 (`license: other`, `tencent-hy-license`) |
| Formato de pesos | safetensors, librería vLLM |

## Arquitectura y entrenamiento

Hy4.1-flash es un modelo de lenguaje multimodal de arquitectura mixture-of-experts con 42 capas en el backbone: una capa densa de feed-forward y 41 capas MoE. El modelo incorpora Hyper-Connections de identidad (iHC) que gestionan el flujo de información entre capas, y tablas de búsqueda Engram de unos 64,7 GB que se mantienen en memoria principal durante la inferencia en vLLM. Incluye un codificador de visión adaptado para procesar entradas de imagen junto con texto.

La model card menciona innovaciones orientadas a tres áreas: trabajo de conocimiento cotidiano, desarrollo frontend y uso de computadora (computer use). El modelo soporta modo de pensamiento (etiquetas think) antes de responder, desactivable mediante el parámetro `reasoning_effort: "no_think"`. Para decodificación especulativa se ha publicado un modelo draft asociado, DFly2.1, que según la documentación eleva el rendimiento en un H200 de 96 a 143 tokens por segundo en peticiones individuales usando el método `dfly` con 7 tokens especulativos.

No se dispone de información específica sobre la composición del dataset de entrenamiento, el número de tokens de preentrenamiento ni sobre si se aplicaron etapas de RLHF o DPO en la información proporcionada. La cuantización INT4 fue realizada por Xylolabs a partir de los pesos BF16 del modelo base, con comprobación de once tareas cortas en vLLM (incluyendo tool calling, dos imágenes y una pregunta sobre un prompt de 94.827 tokens).

## Capacidades

- Generación de texto multimodal: acepta entradas de texto e imagen (image-text-to-text) y genera texto.
- Razonamiento: modo de pensamiento integrado (etiquetas think), desactivable por petición con `reasoning_effort: "no_think"`.
- Tool calling / function calling: soporte nativo mediante el parser `hy_v4` de vLLM y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y agentes: el parser de razonamiento `hy_v4` permite encadenar razonamiento y llamadas a herramientas.
- Contexto largo: ventana de hasta 1M tokens en el modelo base; en los tests de esta variante se verifica una pregunta sobre un prompt de 94.827 tokens.
- Multilingüe: inglés y chino como idiomas oficiales del modelo; los tests de fidelidad de la cuantización incluyen texto en coreano.
- Desarrollo frontend y computer use: ámbitos destacados por la documentación del modelo base.
- Decodificación especulativa: compatible con el draft model DFly2.1 (método `dfly`, 7 tokens especulativos).
- Compatibilidad con frameworks: vLLM (validado) y SGLang; Transformers a través de la API OpenAI-compatible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto muy largo (hasta 1M tokens en el modelo base y 131.072 en el ejemplo de despliegue) para mantener historial completo, documentación de producto y políticas sin truncar; el modo `no_think` reduce latencia en respuestas simples.
- Generación de código y desarrollo frontend en producción: el soporte nativo de tool calling con el parser `hy_v4` permite integrar el modelo en pipelines de CI/CD y agentes de programación que llaman a herramientas de compilación, tests y repositorios.
- Agentes de computer use: el modelo base destaca específicamente en interacción con entornos de computadora, por lo que sirve para automatizar tareas de escritorio vía llamadas a herramientas.
- Automatización de documentos con imágenes: combinación de OCR visual y razonamiento sobre facturas, formularios o capturas de pantalla, procesando lotes de hasta 16 secuencias concurrentes según la configuración de vLLM.
- Procesamiento de contexto masivo (long-context QA): análisis de bases de código, expedientes o manuales de cientos de miles de tokens, verificable mediante la petición de prueba de 94.827 tokens incluida en la suite de validación.
- Asistentes bilingües inglés-chino para atención y soporte técnico internacional, aprovechando los dos idiomas oficiales del modelo.
- Razonamiento complejo en producción con coste contenido: el MoE con 12B activos reduce el coste de cómputo por token frente a modelos densos comparables, y la cuantización INT4 reduce la VRAM a 90,4 GiB para pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. La documentación proporciona únicamente métricas de fidelidad de la cuantización frente al modelo BF16, calculadas con vLLM en una H200:

| Cuantización | Tamaño | KL, respuestas propias | KL, WikiText-2 | KL, held-out | KL, thinking | Top-1 | Checks |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs INT4 | 153,4 GB | 0,0303 | 0,0511 | 0,0513 | 0,0304 | 96,4% | 11/11 |

Las métricas KL miden la divergencia entre las probabilidades del siguiente token del modelo cuantizado y las del BF16 (menor es mejor). La columna de respuestas propias emplea 120 preguntas (mitad inglés, mitad coreano) con el modo de pensamiento desactivado; la columna de "thinking" usa 40 respuestas con el pensamiento activado. Top-1 indica la coincidencia del token elegido entre ambos modelos. Los once "checks" son tareas cortas en vLLM: un tool call, dos imágenes y una pregunta sobre un prompt de 94.827 tokens.

Rendimiento de inferencia documentado: 96 tokens por segundo en peticiones individuales en una H200, y 143 tokens por segundo con el draft model DFly2.1 (7 tokens especulativos, método `dfly`).

## Requisitos de hardware

- VRAM para inferencia: los pesos INT4 ocupan 90,4 GiB en GPU. Las tablas de búsqueda Engram (64,7 GB adicionales) permanecen en memoria principal, por lo que se recomienda RAM del sistema abundante.
- GPU: una única NVIDIA H200 es suficiente según la documentación de arranque. No se indica compatibilidad con A100, H100 ni RTX 4090; los 90,4 GiB de pesos superan la VRAM de cualquier GPU consumer (máximo 24 GB en RTX 4090), por lo que no cabe en GPU consumer.
- Concurrencia: con 90,4 GiB ocupados en H200 y `--gpu-memory-utilization 0.92`, quedan 11 peticiones simultáneas de 131.072 tokens; el ejemplo recomienda `--max-num-seqs 16`.
- Backend de atención: `FLASHMLA_SPARSE`, según la configuración de vLLM proporcionada.
- Opciones de despliegue: vLLM con la imagen Docker `vllm/vllm-openai:hy41-flash`, o una build de vLLM que contenga el commit `a8a0566`; también se menciona SGLang en la documentación del modelo base. No se proporciona configuración para llama.cpp, Ollama o TGI.
- Arranque: la primera carga tarda varios minutos según el autor.
- Latencia y throughput: 96 tokens/s en peticiones individuales en H200; 143 tokens/s con decodificación especulativa DFly2.1. No se han publicado latencias de prefill ni throughput multiusuario.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Hy4.1-flash-INT4 (esta ficha) | 91,75B según Hub (modelo base cita 220B totales con Engram) | 12B | Hasta 1M en el base; 131.072 en el ejemplo | Tencent Hy License 1.0 | safetensors INT4, vLLM |
| tencent/Hy4.1-flash (BF16) | 220B totales (64B Engram) | 12B | Hasta 1M | Tencent Hy License 1.0 | BF16, descarga de 440,6 GB |
| Alternativas de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos en la información proporcionada para construir una comparativa cuantitativa con modelos competidores de la misma categoría; la única comparación documentada es la del propio modelo base BF16 frente a la versión INT4 mediante KL divergence.

## Limitaciones y advertencias

- Riesgo de alucinación: no hay datos específicos publicados; como modelo de lenguaje generativo, es esperable, especialmente con el modo de pensamiento desactivado. La retirada de las etiquetas think mediante `reasoning_effort: "no_think"` puede degradar la precisión en tareas de razonamiento.
- Idiomas: solo inglés y chino están listados oficialmente; el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Licencia: Tencent Hy License 1.0 no es una licencia permisiva estándar (es `license: other`); es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial o redistribución.
- Cuantización INT4: introduce una divergencia no nula respecto al BF16 (KL de 0,0303-0,0513 según el conjunto de evaluación); tareas sensibles a precisión numérica deberían validarse antes de producción.
- Memoria: aunque los pesos caben en una H200, las tablas Engram (64,7 GB) requieren memoria principal adicional; el despliegue en hardware con menos de ~90 GiB de VRAM no es viable.
- Rendimiento: los datos de throughput (96 y 143 tokens/s) corresponden a peticiones individuales en H200; no hay cifras publicadas para cargas concurrentes.
- Estado del repositorio: 0 descargas y 0 likes en el momento de redactar; es una cuantización de terceros (Xylolabs) sobre un modelo de Tencent, por lo que la responsabilidad de validación recae en el operador.
- Dependencia de versión: el arranque sin Docker exige una build de vLLM con el commit `a8a0566`, lo que puede limitar la portabilidad a versiones estándar del framework.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- README en chino del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- ModelScope del modelo base: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit del modelo base: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- Commit de vLLM requerido: https://github.com/vllm-project/vllm/commit/a8a0566cc6225723bf522cc023754ee02259dda3
- Fichero de benchmarks: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4/blob/main/BENCHMARKS.md
- Fichero accuracy-by-size: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4/blob/main/NOTICE
