# SJTU-DAI-Sys/Qwen3-4B-DFlux

## Resumen

Qwen3-4B-DFlux es un modelo borrador (draft model) de decodificacion especulativa desarrollado por SJTU-DAI-Sys para acelerar la inferencia de Qwen/Qwen3-4B. No es un modelo generativo autonomo: se trata de un checkpoint auxiliar de 632 millones de parametros que propone bloques de tokens candidatos que el modelo objetivo Qwen3-4B verifica mediante rejection sampling, preservando exactamente la distribucion del modelo grande mientras reduce el numero de pasos de decodificacion necesarios.

La arquitectura DFlux combina un backbone hibrido SWA-GQA (5 capas de sliding-window attention seguidas de 1 capa densa de full attention, cada una con convolucion local por bloques), un modulo R-Corrector que corrige residuos predecesor-sucesor sobre los 16 candidatos mas probables manteniendo los logits completos del vocabulario, y un esquema de supervision jerarquica que optimiza directamente la longitud de aceptacion por bloque mediante la perdida D-PAL. El entrenamiento se realizo con el framework LEGOSpec sobre 1,4 millones de muestras regeneradas por Qwen3-4B.

Su relevancia practica es directa: la decodificacion especulativa es una de las tecnicas mas extendidas para reducir latencia en produccion sin degradar la calidad de salida. DFlux reporta longitudes medias de aceptacion (tau) superiores a las de borradores previos como DFlash, DFlash2, DSpark y DLite en todos los benchmarks evaluados, incluyendo tareas de contexto largo (32K-64K tokens) y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlux: backbone hibrido SWA-GQA con convolucion local por bloques + R-Corrector |
| Parametros totales | 632.360.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; evaluado con entradas de 32K-64K tokens en LongBench-v2 y SWE-bench |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone de DFlux es un transformer hibrido que intercala cinco capas de sliding-window attention con una capa densa de group-query attention (GQA) de atencion completa, repitiendo el patron. Cada capa incorpora ademas una convolucion agrupada local por bloques que preserva dependencias dentro del bloque de tokens propuesto, manteniendo acotado el crecimiento del KV cache historico. Sobre la salida del backbone, el R-Corrector calcula correcciones residuales paralelas entre token predecesor y sucesor sobre los 16 candidatos con mayor probabilidad, conservando los logits de vocabulario completo para que el rejection sampling del modelo objetivo reproduzca exactamente su distribucion original.

El entrenamiento se realizo con LEGOSpec sobre 1,4 millones de muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2 y 200K de WildChat. Los prompts se conservaron y las respuestas se regeneraron con Qwen3-4B a temperatura 1. Se optimizo durante 6 epocas en 16 GPU NVIDIA H800 con batch global de 128, usando Adam (lr = 6e-4) y Muon (lr = 0.01). La supervision es jerarquica: el backbone se entrena con KL forward para cobertura de candidatos y la salida final con la perdida D-PAL para optimizar directamente la longitud de aceptacion a nivel de bloque.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3-4B, no generacion autonoma.
- Propuesta de bloques de hasta 8 tokens (block size 8) que el modelo objetivo verifica en paralelo.
- Preservacion exacta de la distribucion del modelo objetivo gracias al rejection sampling sobre los logits completos.
- Soporte de decodificacion greedy (temperature 0.0) y estocastica (temperature > 0, top_p configurable) a traves de la API `spec_generate` de LEGOSpec.
- Manejo de contextos largos: evaluado con entradas de 32K-64K tokens en MD-QA, L-ICL, SD-QA y SWE-bench.
- Cobertura de dominios diversos: chat general, matematicas (GSM8K, MATH-500), codigo (MBPP, LiveCodeBench) e instrucciones (Alpaca, MT-Bench).
- Integracion con SGLang para serving segun el repositorio LEGOSpec.
- No soporta tool calling, agentes, vision ni audio de forma nativa; esas capacidades dependen del modelo objetivo Qwen3-4B.

## Casos de uso

- Aceleracion de inferencia en produccion para Qwen3-4B: desplegar DFlux junto al modelo objetivo en vLLM o SGLang reduce el numero de pasos de decodificacion, ya que cada paso acepta en media entre 3,6 y 6,5 tokens segun la tarea. Adecuado cuando la latencia por token es critica.
- Serving de chatbots con Qwen3-4B: en MT-Bench la longitud media de aceptacion es 4,39, lo que implica que en conversacion general cada verificacion del modelo grande rinde mas de cuatro tokens, reduciendo coste por consulta.
- Generacion de codigo asistida: en MBPP y LiveCodeBench se alcanzan tau de 5,74 y 4,95 respectivamente, por lo que pipelines de autocompletado o generacion de parches se benefician de una reduccion significativa de llamadas al modelo objetivo.
- Razonamiento matematico en lote: con tau de 6,47 en GSM8K y 6,35 en MATH-500, es util para procesar grandes volumenes de problemas matematicos donde el coste por token del modelo grande domina.
- Analisis de repositorios y contexto largo: en SWE-bench con entradas de 32K-64K tokens la tau es 4,08, la mas alta de la comparativa, lo que lo hace apto para tareas de agente sobre codigo con contexto extenso.
- Recuperacion aumentada con documentos largos: en MD-QA, L-ICL y SD-QA mantiene tau entre 3,60 y 3,81 sobre contextos largos, adecuado para sistemas RAG que necesitan responder con baja latencia sobre documentacion extensa.
- Evaluacion e investigacion en decodificacion especulativa: sirve como referencia reproducible para comparar estrategias de draft modeling, dado que LEGOSpec publica scripts de evaluacion y serving.

## Benchmarks y rendimiento

Longitud media de aceptacion (tau) a temperatura 1, block size 8 (DFlash2 con block size 9), maximo 1.024 tokens generados, rejection sampling, media de 5 semillas. Contextos largos con entradas de 32K-64K tokens.

| Metodo | Alpaca | MT-Bench | GSM8K | MATH-500 | MBPP | LCB | MD-QA | L-ICL | SD-QA | SWE |
|---|---|---|---|---|---|---|---|---|---|---|
| DFlash | 3,23 | 3,75 | 5,63 | 5,32 | 4,77 | 3,97 | 2,14 | 2,52 | 2,50 | 1,58 |
| DFlash2 | 3,25 | 3,88 | 5,87 | 5,64 | 4,83 | 3,89 | 3,12 | 3,45 | 3,17 | 2,96 |
| DSpark | 3,57 | 3,89 | 6,04 | 5,61 | 5,12 | 4,30 | 2,42 | 2,75 | 2,67 | 2,24 |
| DLite | 3,56 | 3,88 | 6,12 | 5,98 | 5,14 | 4,04 | 2,74 | 3,11 | 2,98 | 3,03 |
| DFlux | 4,03 | 4,39 | 6,47 | 6,35 | 5,74 | 4,95 | 3,60 | 3,81 | 3,63 | 4,08 |

DFlux supera a todos los borradores comparados en las diez tareas. La mejora es especialmente marcada en SWE-bench (4,08 frente a 3,03 del siguiente mejor) y en los benchmarks de contexto largo, lo que sugiere que la convolucion local por bloques y el R-Corrector mitigan la degradacion tipica de los borradores en secuencias extensas.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 1,3 GB en bfloat16 (632M parametros), mas la memoria del modelo objetivo Qwen3-4B (unos 8 GB en bf16).
- Conjunto completo en bf16: alrededor de 9-10 GB de VRAM, sin contar el KV cache.
- GPU recomendadas: A100, H100, H800 para serving de produccion; tambien viable en RTX 4090 (24 GB) al acomodar borrador y objetivo juntos.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y potencialmente en GPUs de 16 GB si el objetivo se cuantiza.
- Opciones de despliegue: LEGOSpec (API Python `spec_generate`) y SGLang segun el repositorio del proyecto; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible de forma absoluta; la ganancia teorica depende de la tau, con aceleraciones esperadas proporcionales a la longitud media de aceptacion menos el coste de verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Block size | Tau media (aprox.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlux (Qwen3-4B-DFlux) | 632M | 8 | 4,6 | Apache 2.0 | Hugging Face |
| DFlash | no disponible | no disponible | 3,6 | no disponible | no disponible |
| DFlash2 | no disponible | 9 | 3,8 | no disponible | no disponible |
| DSpark | no disponible | no disponible | 3,7 | no disponible | no disponible |
| DLite | no disponible | no disponible | 3,8 | no disponible | no disponible |

La comparativa se limita a los borradores reportados en la model card, ya que no se dispone de especificaciones detalladas (parametros, licencia, repositorio) de DFlash, DFlash2, DSpark ni DLite en la informacion proporcionada. DFlux es el unico con licencia Apache 2.0 confirmada y el unico con tau superior a 4 en la mayoria de tareas.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen/Qwen3-4B como modelo objetivo para embeddings compartidos, cabeza de salida y verificacion. Sin el, no puede generar texto.
- Dependencia de LEGOSpec: la API de inferencia (`spec_generate`) y el serving via SGLang estan ligados al framework del autor; no hay soporte documentado en vLLM, llama.cpp u Ollama.
- Idiomas soportados no declarados: la model card no especifica cobertura linguistica; hereda las capacidades de Qwen3-4B pero no hay evaluacion multilingue publicada.
- Riesgo de alucinacion: al preservar la distribucion del modelo objetivo mediante rejection sampling, la calidad factual es la de Qwen3-4B; el borrador no introduce ni corrige alucinaciones, pero tampoco las mitiga.
- Sesgos: los datasets de entrenamiento (Open-PerfectBlend, Nemotron-Post-Training-v2, WildChat) pueden introducir sesgos presentes en el modelo objetivo; no se documenta analisis de sesgo especifico.
- Longitud de contexto no declarada de forma explicita: aunque se evalua con entradas de 32K-64K tokens, la model card no fija un limite maximo contractual.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue en produccion exige verificar la licencia del modelo objetivo Qwen3-4B y del framework LEGOSpec por separado.
- Naturaleza experimental: 142 descargas y 0 likes en el momento de la ficha; no hay evidencia de adopcion en produccion ni reportes independientes de latencia real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DAI-Sys/Qwen3-4B-DFlux
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Paper LEGOSpec (arXiv:2611.33004): https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
