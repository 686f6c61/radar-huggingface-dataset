# zhyGuGu/Tacit-Qwen3-8B-r256

## Resumen

Tacit-Qwen3-8B-r256 es un conjunto de pesos de un compilador de documentos forward-only, denominado Tacit, entrenado sobre el modelo base congelado Qwen/Qwen3-8B. Lo desarrollan investigadores de Xiaohongshu y Georgia Institute of Technology (Zhiyuan Gu, Xinxin Hu y colaboradores) y se publica bajo el paper "Tacit: Learning to Learn from a Poor Gradient for Forward-Only Document Internalization". El objetivo es internalizar un documento en un estado compacto de adaptador sin backpropagation, de modo que el modelo pueda responder preguntas sobre ese documento sin retener ni el texto original ni su caché KV.

La relevancia radica en que propone una alternativa al paradigma de contexto largo y RAG: en lugar de mantener documentos en la ventana de contexto, se compila cada documento en un estado por documento de 75,5 MB en BF16 (constante hasta más de 60K tokens) mediante pasadas internas whitened con rango r=256 y K=4. El repo contiene únicamente los parámetros del escritor Tacit en BF16 (1,21 GB); los pesos del modelo base Qwen/Qwen3-8B se cargan por separado.

Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, pensado para reproducir el método del paper más que para despliegue directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador Tacit (LoRA de rango r=256 con K=4 pasadas internas whitened) sobre Qwen/Qwen3-8B congelado |
| Parametros totales | No disponible (el repo contiene 1,21 GB de pesos BF16 del escritor; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 60K+ tokens en compilación (según la model card); contexto nativo del host Qwen3-8B no especificado en la información disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT (el modelo base Qwen/Qwen3-8B queda sujeto a Apache-2.0) |
| Formato de pesos | safetensors (BF16) + tacit_config.json (formato tacit_writer_v1) |

## Arquitectura y entrenamiento

Tacit no es un modelo generativo independiente, sino un módulo de compilación de documentos que se acopla a un host congelado (Qwen/Qwen3-8B con thinking deshabilitado). El escritor Tacit se entrena con meta-learning y test-time training para producir, a partir de un documento, un estado por documento de 75,5 MB en BF16 que actúa como adaptador de bajo rango (r=256) inyectado en el host. La compilación es forward-only: no requiere backpropagation, y se apoya en K=4 pasadas internas whitened que refinan el estado del adaptador. El paper lo describe como "aprender a aprender a partir de un gradiente pobre".

El entrenamiento se realiza sobre el host congelado, de modo que los pesos de Qwen/Qwen3-8B no se modifican. El repo publica solo los pesos del escritor compartido (1,21 GB en BF16) y un fichero de configuración `tacit_config.json` con formato `tacit_writer_v1`. La memoria pico de compilación reportada es de 21,8 GiB en una H800 para documentos de hasta 60K tokens. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Internalización de documentos: compila un documento en un estado de adaptador de 75,5 MB que permite responder preguntas sobre él sin retener el texto ni la caché KV.
- Compilación forward-only: no requiere backpropagation en tiempo de compilación.
- Razonamiento y QA sobre documentos compilados: el host Qwen3-8B responde consultas en modo `qa_compiled` usando el adaptador generado.
- Generalización cross-domain: la model card reporta resultados zero-shot en dominios distintos al de entrenamiento (F1 45,07 / Binding 36,17).
- Evaluación en LongBench zero-shot: F1 24,45 / Binding 9,72.
- Soporte de documentos largos: estado por documento constante hasta 60K+ tokens.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking (el host se usa con thinking deshabilitado).

## Casos de uso

- Internalización de documentación técnica extensa: compilar manuales o especificaciones de más de 60K tokens en un adaptador de 75,5 MB permite consultarlos sin cargar el texto completo en la ventana de contexto, reduciendo el coste de memoria por consulta.
- Análisis de contratos y documentación legal: el estado por documento constante permite mantener muchos documentos compilados simultáneamente en memoria (75,5 MB cada uno) y responder preguntas sobre cada uno sin reindexar.
- Investigación en memoria externa para LLM: sirve como banco de pruebas para estudiar alternativas a RAG y a ventanas de contexto largas, comparando F1 y Binding en dominios cruzados.
- Evaluación de generalización cross-domain: el modelo reporta métricas zero-shot en dominios distintos al de entrenamiento, útil para estudiar la transferencia de la internalización de documentos.
- Prototipado de asistentes sobre corpus privados: al no retener el documento ni su caché KV tras la compilación, se reduce la superficie de exposición del texto original en el pipeline de inferencia.
- Reproducción de resultados del paper: el repo incluye código de carga (`tacit.host.FrozenHost`, `tacit.compiler.TacitCompiler`, `tacit.writer.TacitWriter`) y configuración `configs/qwen3_8b_r256.yaml` para replicar las métricas publicadas.
- Fine-tuning de adaptadores de documento en entornos con GPUs de gama alta: la compilación cabe en 21,8 GiB en H800 para documentos de hasta 60K tokens, lo que permite procesar corpus en lote en un único acelerador.

## Benchmarks y rendimiento

Datos reportados en la model card (F1 / Binding):

| Benchmark | F1 | Binding |
|---|---|---|
| In-Domain Val | 56,15 | 37,92 |
| In-Domain Test | 53,83 | 40,51 |
| LongBench Zero-Shot | 24,45 | 9,72 |
| Cross-Domain Zero-Shot | 45,07 | 36,17 |
| Media de 4 benchmarks | 44,87 | 31,08 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM de compilación: 21,8 GiB pico en H800 para documentos de hasta 60K tokens (dato de la model card).
- Pesos del escritor Tacit: 1,21 GB en BF16; el host Qwen/Qwen3-8B se carga aparte en BF16 (tamaño de pesos del host no verificado en la información disponible).
- Estado por documento: 75,5 MB en BF16, constante hasta 60K+ tokens.
- GPU recomendadas: H800 (referencia de la model card); no se especifican otras.
- GPU de consumo: no disponible en la información proporcionada; el pico de 21,8 GiB de compilación excede la VRAM de GPUs de consumo típicas de 24 GB solo si se añade el host, por lo que no se garantiza su encaje en RTX 4090.
- Opciones de despliegue: el flujo oficial usa el repositorio `zhyGuGu/Tacit` con `transformers`, `tacit.host.FrozenHost`, `tacit.compiler.TacitCompiler` y `tacit.writer.TacitWriter`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (compiladores forward-only de documentos sobre hosts congelados) ni datos de otros sistemas de internalización de documentos.

## Limitaciones y advertencias

- Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- El estado por documento es un adaptador de bajo rango sobre un host congelado: la calidad de las respuestas depende del host Qwen/Qwen3-8B y de la fidelidad de la compilación, no de un modelo entrenado de forma independiente.
- Los resultados en LongBench zero-shot son bajos (F1 24,45 / Binding 9,72), lo que sugiere degradación fuera del dominio de entrenamiento.
- Riesgo de alucinación: no se documentan mecanismos de citación o atribución; el adaptador puede generar respuestas plausibles no ancladas al documento compilado.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá de la del host.
- Licencia MIT para los pesos Tacit, pero el uso del host Qwen/Qwen3-8B queda sujeto a Apache-2.0; hay que cumplir ambas.
- El recuento de parámetros del repo no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La compilación requiere el repositorio oficial `zhyGuGu/Tacit` y una GPU con al menos ~22 GiB de VRAM para documentos largos; no hay soporte documentado para cuantización ni para backends de inferencia alternativos.
- El host se usa con thinking deshabilitado; no se documenta el comportamiento con modos de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/zhyGuGu/Tacit-Qwen3-8B-r256
- Repositorio de código: https://github.com/zhyGuGu/Tacit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper (referencia arXiv, sin identificador en la información disponible): "Tacit: Learning to Learn from a Poor Gradient for Forward-Only Document Internalization", Gu et al., 2026.
