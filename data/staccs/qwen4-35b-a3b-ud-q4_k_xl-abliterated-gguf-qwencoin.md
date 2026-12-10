# staccs/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF-Qwencoin

## Resumen
Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF-Qwencoin es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario staccs bajo el paraguas del proyecto denominado QwenCoin. Se trata de una variante "abliterated", es decir, con la edicion de rechazo (refusal edit) aplicada sobre 78 tensores del modelo original para eliminar comportamientos de negativa, partiendo del trabajo de OpenUncensored y de la cuantizacion UD-Q4_K_XL de Unsloth. El resultado se distribuye junto con un llama.cpp parcheado (llama-q4-cp4) y plantillas de chat propias.

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 35B parametros, del que solo se activan aproximadamente 3B por token, lo que permite inferencia en GPUs de consumo. La cuantizacion UD-Q4_K_XL ocupa 57,04 GiB en dos shards y, segun la model card, permite servir el modelo con 262.144 tokens de contexto en una GPU de 8 GB junto con 32 GB de RAM de sistema, gracias a un KV cache en q8_0 y a un indexado selectivo de celdas.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de gran contexto, una edicion de rechazo verificada byte a byte contra la cuantizacion original, y un runtime parcheado con metricas de rendimiento publicadas. No obstante, el repositorio presenta carencias documentales importantes (falta de benchmarks estandar, subida incompleta de una variante, ausencia de manifiesto de circuitos) que conviene tener en cuenta antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atencion lineal tipo Gated DeltaNet; modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token (segun la denominacion A3B) |
| Longitud de contexto | 262.144 tokens (segun la model card, con KV cache q8_0) |
| Tipos de cuantizacion | UD-Q4_K_XL (unica completa); UD-Q4_K_XL-hp incompleta (1 de 2 shards); variante high-precision con K/V en F16 y gates en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: ablit-00001-of-00002 y ablit-00002-of-00002) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion lineal Gated DeltaNet, segun se desprende de los nombres de tensores citados en la model card (ssm_out, attn_output, ffn_down_shexp, ffn_down_exps). La capa MoE contiene 256 expertos enrutados mas un experto compartido, y la edicion de rechazo se aplica sobre las capas 8 a 33. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion principal de esta publicacion no esta en el entrenamiento sino en el proceso de edicion y cuantizacion. La edicion de rechazo consiste en una ablacion direccional W' = W - 1,5 B Bᵀ W sobre el lado de salida residual de 2.048 dimensiones, con B formado por 2 direcciones ortonormales por tensor, aplicada a 78 tensores (20 de ssm_out, 6 de attn_output, 26 de ffn_down_shexp y 26 de ffn_down_exps). Cada tensor se tomo en BF16 del GGUF original de Unsloth, se edito en float64 y se recuantizo con el cuantizador de ggml usando la imatrix original de Unsloth, evitando la ruta de desquantizar-editar-recuantizar que, segun la card, introduce un 37% mas de error de redondeo. El autor verifico que la receta reconstruye los tensores sin editar de Unsloth (52 tensores Q8_0 identicos byte a byte) y que la edicion se lee de vuelta del fichero con un error inferior al 2,4% a lo largo de B.

## Capacidades
- Generacion de texto conversacional multi-turno con ventanas de contexto muy largas (hasta 262.144 tokens).
- Razonamiento y modo thinking, con etiquetas think que pueden desactivarse en la generacion.
- Capacidad de codigo y matematicas, inferida del modelo base Qwen4 y de las pruebas de perplejidad sobre codigo citadas en la card.
- Soporte de llama.cpp nativo para Qwen4 a partir de la build b12971 (PR #33626).
- Ejecucion en backends HIP (ROCm), Vulkan y Metal.
- Plantilla de chat propia ("Arrow template") orientada a tareas de agente.
- Comportamiento sin rechazo en prompts propensos a negativa, segun la edicion aplicada.
- No se documenta soporte explicito de tool calling ni de vision en la informacion disponible.

## Casos de uso
- Agentes de codigo con contexto de repositorio completo: con 262.144 tokens de contexto y un KV cache q8_0, el modelo puede mantener en memoria ficheros y trazas de un proyecto mediano y razonar sobre ellos en una sola sesion, sin fragmentar el contexto.
- Asistente conversacional sin filtros de rechazo: la ablacion elimina las negativas en prompts propensos a rechazo, lo que resulta util en entornos de investigacion sobre seguridad y alineamiento donde se necesita estudiar respuestas sin censura.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion UD-Q4_K_XL (57,04 GiB) cabe en una GPU de 128 GB tipo Strix Halo con pool HIP medido de 107,87 GiB, y con el runtime parcheado se sirve en 8 GB de VRAM mas 32 GB de RAM.
- Procesamiento de documentos largos: contratos, informes o expedientes de decenas de miles de tokens pueden analizarse en una sola pasada gracias al contexto extendido y al prompt processing de hasta 1.064 t/s en una RTX 3070 Ti Laptop.
- Evaluacion de robustez y red teaming: al ser una variante abliterated, sirve para comparar el comportamiento del modelo original frente al editado en pruebas de refusal y sesgo.
- Prototipado de pipelines de agentes multi-paso: la plantilla Arrow y el soporte de llama.cpp permiten montar bucles de razonamiento y llamadas a herramientas en local sin depender de APIs externas.
- Inferencia en hardware Apple Silicon o AMD: los backends Metal, Vulkan y HIP estan soportados por el runtime incluido, lo que facilita pruebas en Mac y en GPUs AMD.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta metricas de perplexity y velocidad del runtime parcheado:

| Metrica | Valor |
|---|---|
| Perplexity en codigo, KV q4_0 (cp3) | 1,7655 |
| Perplexity en codigo, KV q8_0 (cp4) | 1,7620 |
| Perplexity en codigo, cache q8_0 completo | 1,7614 |
| Prompt 20,7k tokens, RTX 3070 Ti Laptop 8 GB | 1.064 t/s (cp4) frente a 955 t/s (cp3) |
| Prompt 50k tokens, RTX 3070 Ti Laptop 8 GB | 890-930 t/s (cp4) frente a 600-650 t/s (cp3) |
| Prompt 204k tokens, RTX 3070 Ti Laptop 8 GB | 824 t/s |
| Decode, RTX 3070 Ti Laptop 8 GB | 35,3 t/s |
| Prompt 20,7k tokens, RTX 5070 12 GB | 1.473 t/s (cp4) frente a 1.083 t/s (cp3) |

## Requisitos de hardware
- VRAM estimada: 57,04 GiB solo de pesos en UD-Q4_K_XL; 57,20 GiB contando KV en fp16 a 8.192 tokens. La variante high-precision requiere 10,6 GB adicionales de disco.
- GPU recomendadas: no cabe en GPUs de 24 GB ni de 36 GB; si cabe en una GPU de 128 GB (Strix Halo con pool HIP de 107,87 GiB). Para GPUs de 8 GB se depende del runtime parcheado con KV q8_0 y 32 GB de RAM de sistema.
- GPU de consumo: una RTX 3070 Ti Laptop de 8 GB puede servir el modelo con 262.144 tokens de contexto usando el llama.cpp parcheado, segun las metricas del autor.
- Opciones de despliegue: llama.cpp (build >= b12971, con soporte nativo Qwen4), backends HIP, Vulkan y Metal. TensorFold para ROCm, MLX y MPS esta en PRs abiertos y, segun la card, aun no ha generado tokens desde ningun checkpoint.
- Latencia y throughput: decode de 35,3 t/s y prompt processing de 824-1.473 t/s segun GPU y longitud de contexto, con los datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B UD-Q4_K_XL abliterated (este) | 56,4B totales, ~3B activos | 262.144 | Apache-2.0 | GGUF en HF, llama.cpp parcheado |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales, ~3B activos | no disponible en la informacion | Apache-2.0 | GGUF en HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,4B totales, ~3B activos | no disponible en la informacion | no disponible | HF (fuente de la edicion) |
| gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF | 56,4B totales, ~3B activos | 262.144 | no disponible | GGUF en HF (incluye high-precision) |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las metricas de perplexity y velocidad del runtime.

## Limitaciones y advertencias
- La edicion abliterated elimina los rechazos del modelo, lo que puede producir contenido inapropiado, inseguro o legalmente problematico; no es apta para despliegues orientados al publico sin moderacion adicional.
- No se han publicado benchmarks estandar, por lo que no es posible evaluar la degradacion de capacidades respecto al modelo original mas alla de la perplexity en codigo.
- La subida de la variante UD-Q4_K_XL-hp esta incompleta (1 de 2 shards), por lo que esa cuantizacion no es utilizable tal cual.
- El manifiesto de circuitos (qwencoin-circuits.json) no existe en el repositorio, aunque se incluye un fichero model-qwencoin-circuits.safetensors sin cobertura documental.
- TensorFold (ROCm, MLX, MPS) no ha generado tokens desde ningun checkpoint segun la propia card; solo llama.cpp esta verificado.
- La informacion sobre idiomas soportados no esta disponible, lo que impide garantizar calidad multilingue.
- El modelo tiene 56,4B parametros totales pese a la denominacion comercial de 35B, lo que puede inducir a error al planificar requisitos de hardware.
- La licencia Apache-2.0 se hereda del modelo base, pero la cadena de ediciones (Unsloth, OpenUncensored, gbuzhf, staccs) conviene revisarla para uso comercial.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF-Qwencoin
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fuente de la edicion de rechazo: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante high-precision: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/high-precision
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- PR de llama.cpp con soporte Qwen4 nativo: #33626 (referenciado en la model card, sin URL directa)
