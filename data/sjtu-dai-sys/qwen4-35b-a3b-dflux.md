# SJTU-DAI-Sys/Qwen4-35B-A3B-DFlux

## Resumen

Qwen4-35B-A3B-DFlux es un modelo borrador (draft model) de decodificacion especulativa desarrollado por SJTU-DAI-Sys para acelerar la inferencia de Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos. No es un modelo generativo autonomo: se trata de un checkpoint auxiliar que propone tokens candidatos que el modelo objetivo verifica despues mediante rejection sampling, preservando la distribucion exacta del modelo grande.

La arquitectura DFlux combina un backbone hibrido SWA-GQA (cuatro capas de sliding-window attention seguidas de una capa densa de GQA full-attention) con convoluciones locales por bloque que acotan el crecimiento del KV cache. Sobre esa base incorpora un R-Corrector que calcula correcciones residuales paralelas sobre los 16 candidatos mas probables manteniendo los logits completos del vocabulario, y un esquema de supervision jerarquica que combina forward KL para cobertura de candidatos con perdida D-PAL para optimizar directamente la longitud de aceptacion por bloque.

El checkpoint fue entrenado con el framework LEGOSpec sobre 1,45 millones de muestras y contiene 452,8 millones de parametros en safetensors (0,9 GB). Es relevante para equipos que despliegan Qwen4-35B-A3B en produccion y necesitan reducir la latencia de decodificacion sin sacrificar fidelidad respecto al modelo objetivo. Esta version corresponde al checkpoint original entrenado solo con texto, antes del ajuste fino multimodal posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlux: backbone hibrido SWA-GQA (4 capas SWA + 1 capa GQA full-attention) con convolucion agrupada local por bloque y R-Corrector residual |
| Parametros totales | 452.831.744 (draft); modelo objetivo Qwen4-35B-A3B: 35B totales / 3B activos |
| Parametros activos | No aplica al draft (denso); modelo objetivo: 3B activos (MoE) |
| Longitud de contexto | Entrenado y evaluado con entradas de 32K-64K tokens en benchmarks de contexto largo; ventana nativa no especificada |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El draft model emplea un backbone hibrido que intercala cuatro capas de sliding-window attention con una capa densa de grouped-query attention, cada una acompanada de una convolucion agrupada local por bloque que preserva dependencias dentro del bloque tanto en contexto corto como largo y limita el crecimiento del KV cache. Sobre la salida del backbone, el R-Corrector calcula correcciones residuales paralelas predecessor-sucesor sobre los 16 candidatos principales conservando los logits de vocabulario completo, lo que garantiza que la distribucion del modelo objetivo se mantenga intacta bajo rejection sampling. El entrenamiento combina forward KL sobre el backbone para maximizar la cobertura de candidatos y perdida D-PAL sobre la salida final para optimizar directamente la longitud de aceptacion a nivel de bloque.

El dataset de entrenamiento suma 1,45 millones de muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2, 200K de WildChat, 150K de LLaVA-Instruct-150K y 20K de EST-VQA (las dos ultimas multimodales). Las respuestas se regeneraron con Qwen/Qwen4-35B-A3B a temperatura 1 con mezcla de esfuerzo de razonamiento medio y alto. El entrenamiento se ejecuto en 16 GPU NVIDIA H800 con batch global de 128, usando Adam (lr = 6e-4) y Muon (lr = 0.01). El checkpoint comparte embeddings y cabeza de salida con el modelo objetivo.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen4-35B-A3B, con verificacion por rejection sampling que preserva la distribucion del modelo objetivo.
- Aceptacion por bloque con tamano de bloque 8, optimizada mediante perdida D-PAL.
- Cobertura de tareas de chat, razonamiento, matematicas, codigo y contexto largo, segun los benchmarks de aceptacion reportados.
- Soporte de contexto largo: evaluado con entradas de 32K-64K tokens en MD-QA, SD-QA, LongICL y SWE-bench.
- Capacidad multimodal parcial: el checkpoint incluye datos de LLaVA-Instruct-150K y EST-VQA en el entrenamiento, y reporta aceptacion en MMBench(en); el autor indica que esta es la version previa al ajuste fino multimodal posterior.
- No es un modelo autonomo: requiere el modelo objetivo Qwen4-35B-A3B para embeddings compartidos, cabeza de salida y verificacion.
- No dispone de tool calling, agentes ni modo thinking propios; hereda el comportamiento del modelo objetivo a traves de la verificacion.

## Casos de uso

- Aceleracion de inferencia en produccion de Qwen4-35B-A3B: desplegar el draft junto al modelo objetivo en SGLang (soportado por LEGOSpec) para reducir la latencia por token mediante decodificacion especulativa con bloques de 8.
- Servicio de chat de alto throughput: la longitud de aceptacion de 3,17 en MT-Bench indica que mas de tres tokens por paso se aceptan de media en conversacion, lo que reduce el numero de pasos de decodificacion.
- Razonamiento matematico en linea: con aceptacion de 6,16 en GSM8K y 5,53 en MATH-500, adecuado para asistentes que resuelven problemas paso a paso y necesitan baja latencia interactiva.
- Generacion de codigo en pipelines de CI/CD: aceptacion de 4,89 en HumanEval, 4,63 en MBPP y 3,90 en LiveCodeBench, util para autocompletado y revision de codigo donde el coste por token es critico.
- Analisis de documentos largos: la ventana de 32K-64K tokens evaluada en MD-QA, SD-QA y LongICL permite acelerar resumenes y QA sobre documentacion extensa manteniendo el KV cache acotado por el diseno SWA.
- Agentes de ingenieria de software: aceptacion de 4,00 en SWE-bench con entradas de 32K-64K tokens, adecuado para tareas de reparacion de bugs con contexto de repositorio amplio.
- Evaluacion de pipelines de decodificacion especulativa: como referencia reproducible para comparar estrategias de draft (LEGOSpec frente a EAGLE, Medusa u otras) sobre un objetivo MoE de 35B.

## Benchmarks y rendimiento

Resultados de longitud de aceptacion (accept length tau) con tamano de bloque 8, longitud maxima de generacion de 1.024 tokens y rejection sampling. Los benchmarks de contexto largo usan entradas de 32K-64K tokens.

| Dataset | Accept length tau |
|---|---|
| Alpaca | 3,01 |
| MT-Bench | 3,17 |
| GSM8K | 6,16 |
| MATH-500 | 5,53 |
| HumanEval | 4,89 |
| MBPP | 4,63 |
| LiveCodeBench | 3,90 |
| MD-QA | 3,23 |
| SD-QA | 3,38 |
| LongICL | 3,92 |
| SWE-bench | 4,00 |
| MMBench(en) | 3,40 |

No se han publicado en la informacion disponible comparativas de estos valores frente a otros draft models (EAGLE, Medusa, etc.) ni mediciones de speedup o throughput en tokens por segundo.

## Requisitos de hardware

- VRAM estimada para el draft: aproximadamente 0,9 GB en bfloat16 (452,8 M de parametros); el modelo objetivo Qwen4-35B-A3B requiere su propio presupuesto de VRAM, no cubierto en esta ficha.
- GPU recomendadas: el entrenamiento se realizo en 16 NVIDIA H800; para inferencia el draft es lo bastante pequeno para compartir GPU con el modelo objetivo en A100, H100 o H800.
- Cabe en GPU de consumo: si, el draft por si solo ocupa menos de 1 GB, aunque el modelo objetivo de 35B condiciona el requisito total del sistema.
- Opciones de despliegue: SGLang mediante los scripts de serving de LEGOSpec; la carga del checkpoint se realiza con LegoSpecModel y LegoSpecConfig en bfloat16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras absolutas; la mejora depende de la longitud de aceptacion (entre 3,01 y 6,16 segun tarea) y del coste de verificacion del modelo objetivo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros draft models de decodificacion especulativa (EAGLE, Medusa, Lookahead, etc.) ni con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: sin Qwen/Qwen4-35B-A3B no puede generar texto, ya que comparte embeddings y cabeza de salida con el objetivo.
- Licencia no especificada: no se puede confirmar el uso comercial; debe verificarse antes de desplegar en produccion.
- Idiomas soportados no declarados; el rendimiento multilingue no esta caracterizado en la informacion disponible.
- Esta version es el checkpoint previo al ajuste fino multimodal; las capacidades de vision son limitadas respecto a la version posterior.
- No se documentan sesgos conocidos ni tasas de alucinacion; al tratarse de un draft verificado por el objetivo, la fidelidad de la distribucion se preserva por rejection sampling, pero la calidad final depende del modelo objetivo.
- La longitud de aceptacion varia significativamente por tarea (desde 3,01 en Alpaca hasta 6,16 en GSM8K), por lo que el speedup real dependera del dominio de despliegue.
- Dependencia del framework LEGOSpec y de SGLang para el serving; no hay soporte documentado en otros runtimes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DAI-Sys/Qwen4-35B-A3B-DFlux
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Paper LEGOSpec: https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
- Dataset LLaVA-Instruct-150K: https://huggingface.co/datasets/liuhaotian/LLaVA-Instruct-150K
- Dataset EST-VQA: https://github.com/xinke-wang/EST-VQA
