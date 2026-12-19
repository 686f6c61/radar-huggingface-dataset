# tobiasoberrauch/bienenelfe-mini-mlx-q4

## Resumen

Bienenelfe Mini MLX Q4 es una cuantizacion de 4 bits en formato MLX del modelo Aleph-Alpha/Bienenelfe-Mini, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) de aproximadamente 11.924 millones de parametros. La cuantizacion ha sido realizada por el usuario tobiasoberrauch y esta disenada especificamente para inferencia local en Apple Silicon, reduciendo el peso del modelo de unos 22 GiB (BF16) a aproximadamente 6.3 GiB.

El modelo emplea cuantizacion afin nativa de MLX a 4 bits con tamano de grupo 64, manteniendo las compuertas del router y los sesgos de expertos en fp32 para preservar la fidelidad. Segun la model card, la calidad a nivel de distribucion se mantiene bien: frente a la variante BF16, el ratio de perplejidad es 1.028, la KL media es 0.12 y la coincidencia top-1 es del 80 %. Es relevante para desarrolladores que necesitan ejecutar un MoE de ~12B en equipos Apple con memoria unificada limitada.

La arquitectura requiere un fork de mlx-lm (PR upstream #2209) para funcionar, lo que anade una dependencia no estandar para su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 384 expertos, transformer |
| Parametros totales | 11.924.513.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 (router gates y expert biases en fp32) |
| Idiomas soportados | no disponible (la model card menciona corpus DE/EN para evaluacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, ~6.3 GiB |

## Arquitectura y entrenamiento

El modelo base Aleph-Alpha/Bienenelfe-Mini es un transformer con arquitectura MoE de 384 expertos y 11.924.513.024 parametros totales. La model card de esta cuantizacion no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion sobre datos de evaluacion indica el uso de un corpus fijo DE/EN con 1376 posiciones para medir la fidelidad de la cuantizacion.

La innovacion tecnica destacable de esta variante es la cuantizacion afin nativa de MLX a 4 bits con grupo de 64, que reduce el peso de ~22 GiB a ~6.3 GiB. Se mantienen las compuertas del router y los sesgos de expertos en fp32, lo que preserva la calidad de enrutamiento del MoE. La model card advierte que la coincidencia literal de tokens no es alcanzable por dos motivos: el empaquetado Q4 afin de MLX difiere del Q4_K_M de GGUF (prefijo 29.7 %, por posicion 76.9 % en un prompt corto) y la coincidencia top-1 inherente al decodificado greedy de un MoE de 384 expertos es del ~80-100 % por token, decayendo exponencialmente con la longitud.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, aunque no se detallan en la model card.
- Soporte multilingue: no confirmado; la evaluacion menciona corpus DE/EN, lo que sugiere al menos aleman e ingles.
- Inferencia local en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el modelo cabe en ~6.3 GiB, por lo que puede ejecutarse en equipos Apple con 16 GB de RAM unificada, algo inviable con la variante BF16 de ~22 GiB.
- Prototipado de aplicaciones conversacionales en desarrollo: permite iterar sobre prompts y flujos multi-turno sin depender de GPU dedicada ni de la nube.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de Q4 frente a BF16 en un MoE de 384 expertos, con metricas de PPL ratio y KL ya publicadas.
- Procesamiento de texto en aleman e ingles: la evaluacion sobre corpus DE/EN sugiere uso en tareas de generacion en esos idiomas, aunque el soporte multilingue no esta formalmente documentado.
- Despliegue en entornos con restricciones de memoria: al ocupar ~6.3 GiB, es adecuado para portatiles Apple en tareas de generacion de texto offline.
- Investigacion sobre fidelidad de cuantizacion: la model card documenta metricas concretas (PPL ratio 1.028, KL 0.12, top-1 80 %) que sirven como caso de estudio para tecnicas de cuantizacion afin en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente a la variante BF16:

| Metrica | Valor |
|---|---|
| PPL ratio (Q4 vs BF16) | 1.028 |
| KL media | 0.12 |
| Coincidencia top-1 | 80 % |
| Coincidencia de prefijo vs GGUF Q4_K_M | 29.7 % |
| Coincidencia por posicion vs GGUF Q4_K_M | 76.9 % |
| Corpus de evaluacion | DE/EN, 1376 posiciones, teacher forcing |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: ~6.3 GiB en pesos (Q4 MLX); el overhead adicional de activaciones y KV cache no se detalla.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; el formato MLX esta disenado para Apple Silicon.
- Cabe en consumer GPU: si, en equipos Apple con 16 GB o mas de memoria unificada. No aplica a GPU NVIDIA/AMD porque MLX es especifico de Apple.
- Opciones de despliegue: mlx-lm (fork tobiasoberrauch/mlx-lm@bienenelfe1, PR upstream #2209); CLI `mlx_lm.generate` y API Python `mlx_lm.load`. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tobiasoberrauch/bienenelfe-mini-mlx-q4 | 11.924.513.024 | no disponible | MLX safetensors Q4 (~6.3 GiB) | Apache 2.0 | Hugging Face |
| tobiasoberrauch/bienenelfe-mini-mlx | 11.924.513.024 | no disponible | MLX safetensors BF16 (~22 GiB) | Apache 2.0 | Hugging Face |
| Aleph-Alpha/Bienenelfe-Mini | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Hugging Face |

La alternativa principal es la variante BF16 del mismo autor, que sirve como referencia de fidelidad cuando la memoria no es una restriccion. El modelo base Aleph-Alpha/Bienenelfe-Mini es el origen de ambas cuantizaciones. No se dispone de datos de benchmarks para comparar rendimiento con otras familias de modelos.

## Limitaciones y advertencias

- La coincidencia literal de tokens con la variante BF16 no es alcanzable; la coincidencia top-1 por token es del ~80-100 % y decae exponencialmente con la longitud de la secuencia.
- El empaquetado Q4 afin de MLX difiere del Q4_K_M de GGUF, por lo que los resultados no son intercambiables entre formatos.
- Requiere un fork no estandar de mlx-lm (PR upstream #2209 pendiente de fusion), lo que anade riesgo de mantenimiento y compatibilidad.
- Solo funciona en Apple Silicon; no es desplegable en GPU NVIDIA/AMD con las herramientas habituales (vLLM, llama.cpp, TGI).
- Los idiomas soportados no estan documentados formalmente; la evaluacion se limita a DE/EN.
- La longitud de contexto y los parametros activos no estan disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no documentados en la model card, pero aplican los del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar los terminos del modelo base Aleph-Alpha/Bienenelfe-Mini.

## Enlaces

- Hugging Face (cuantizacion Q4 MLX): https://huggingface.co/tobiasoberrauch/bienenelfe-mini-mlx-q4
- Variante BF16 MLX: https://huggingface.co/tobiasoberrauch/bienenelfe-mini-mlx
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Fork de mlx-lm: https://github.com/tobiasoberrauch/mlx-lm/tree/bienenelfe1
- PR upstream mlx-lm #2209: https://github.com/ml-explore/mlx-lm/pull/2209
- Repositorio MLX: https://github.com/ml-explore/mlx
