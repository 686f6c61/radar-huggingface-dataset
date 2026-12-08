# SergiioB/Qwen4-35B-A3B-XeBit4

## Resumen

Qwen4-35B-A3B-XeBit4 es una cuantización de 4 bits del modelo Qwen4-35B-A3B, desarrollada por el usuario SergiioB para su ejecución nativa en GPUs Intel Arc Xe2 (Battlemage). El checkpoint emplea GPTQ con agrupación de 16 y rotación Hadamard (`HadAutoNoPerm`) para comprimir los pesos del modelo base hasta un total de 20,08 GiB en safetensors, más una tabla n-gram PLE de 19,37 GiB en INT8 que reside en memoria del host.

El modelo base es una arquitectura híbrida de 40 capas que combina 30 capas de atención lineal Gated DeltaNet con 10 capas de atención dispersa QSA, un MoE de 256 expertos con top-8 y conexiones Hyper-Connections de 4 flujos. Esta cuantización está pensada exclusivamente para el runtime `xe-serve`, que implementa kernels nativos para la arquitectura Xe2 de Intel y aprovecha las instrucciones INT8 VNNI del hardware.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización específica para hardware Intel Arc, un ecosistema con menos soporte que CUDA; por otro, el autor marca explícitamente este checkpoint como reemplazado por `XeBit4.9`, que actualiza los pesos densos y compartidos a W8A16 INT8 y reduce la divergencia KL. El repositorio se conserva por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (30 capas de atención lineal) + QSA Sparse Attention (10 capas de atención completa, cada 4ª capa) + MoE de 256 expertos top-8 + Hyper-Connections de 4 flujos + cabecera MTP híbrida de 1 capa |
| Parametros totales | 35B-A3B según el modelo base (el recuento de safetensors muestra 6.374.827.171 elementos por el empaquetado `q_pack` de pesos de 4 bits en `int32`) |
| Parametros activos | 3B (MoE top-8 sobre 256 expertos) |
| Longitud de contexto | 80K verificado con NIAH de 3 códigos (3/3); contexto máximo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | GPTQ-G16 de 4 bits (`hf_int4_g16`, `group_size=16`) con rotación Hadamard; `dense_bits`: gdn=4, qsa=4, shared=4, hc=16; `moe_bits`: gate_up=4, down=4; `mtp_moe_bits=4`; cabecera draft `lm_head_draft` a 4 bits; runtime INT8 VNNI para HC y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 20,08 GiB) + tabla n-gram PLE `ngram_int8_row128.bin` (19,37 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas: 30 capas de atención lineal Gated DeltaNet y 10 capas de atención completa QSA Sparse Attention intercaladas cada cuatro capas. La capa MoE contiene 256 expertos con enrutamiento top-8, con `moe_intermediate_size=512` y `shared_expert_intermediate_size=512`. Además incorpora conexiones Hyper-Connections de 4 flujos (`hc_count=4`, `hc_lowrank=256`), una tabla PLE n-gram en la capa 1 y una cabecera MTP (Multi-Token Prediction) híbrida de 1 capa con convención `grouped_2048` y `pos_shift: 1`.

La cuantización aplica GPTQ con grupo de 16 y rotación Hadamard `HadAutoNoPerm` (`had_block=128`, `had_seed=101`), con verificación fail-closed del hash de signos Hadamard para `K ∈ {256, 512, 2048, 4096, 8192}`. Todas las proyecciones del decodificador (Gated DeltaNet, QSA, expertos compartidos, MoE enrutado y MoE de la cabecera MTP) se cuantizan a 4 bits. En tiempo de carga, `xe-serve` convierte las proyecciones Hyper-Connection y `lm_head` a INT8 VNNI por filas (anulable con `XE_BF16_HC=1` y `XE_BF16_LMH=1`). El manifiesto `tensor_sha256_manifest.json` verifica la integridad de 1.702 tensores. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso gracias a la arquitectura MoE con 3B de parámetros activos.
- Decodificación especulativa nativa mediante la cabecera MTP (`--mtp-k 1..2`), que acelera la generación al predecir varios tokens por paso.
- Ventana de contexto larga: 80K verificados con la prueba NIAH de 3 códigos (3/3).
- Soporte de atención lineal eficiente en 30 de las 40 capas, lo que reduce el coste computacional en secuencias largas.
- Servicio concurrente mediante gráficos grabados por slot en `xe-serve`.
- Muestreo top-K sobre el vocabulario completo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión: la variante `XeBit4.9` incluye visión, pero esta versión `XeBit4` no la menciona explícitamente.

## Casos de uso

- Inferencia local en GPUs Intel Arc: el checkpoint está diseñado para ejecutarse en una B70 (unos 18,1 GiB de VRAM) o en dos B70 con tensor parallelism (9,9–10,4 GiB por GPU), lo que permite desplegar un modelo de 35B en hardware consumer de Intel.
- Procesamiento de documentos largos: con 80K de contexto verificado, el modelo puede resumir o extraer información de contratos, informes o expedientes extensos en una sola pasada.
- Servicio concurrente de bajo coste: los gráficos grabados por slot de `xe-serve` permiten atender varias peticiones simultáneas en un mismo dispositivo, adecuado para prototipos de API internas.
- Generación asistida con decodificación especulativa: la cabecera MTP permite acelerar la generación en aplicaciones interactivas donde la latencia importa, como asistentes de escritura o chat.
- Investigación en cuantización para hardware no CUDA: sirve como referencia reproducible para estudiar el impacto de GPTQ-G16 con rotación Hadamard en arquitecturas híbridas de atención lineal más MoE.
- Despliegue en hosts con poca RAM: el streaming NVMe de la tabla PLE mantiene un RSS de host de aproximadamente 4,15 GiB, lo que permite ejecutar el modelo en máquinas con 8–16 GB de RAM.
- Reproducción de experimentos: el manifiesto SHA-256 de 1.702 tensores y la conservación intacta de los ficheros facilitan la verificación de resultados en entornos de investigación.

## Benchmarks y rendimiento

La model card menciona una evaluación held-out de 40 capas frente a la referencia BF16 de Qwen4-35B-A3B, con `WT2 PPL = 7,3107` y `Code PPL = 2,1167` para la referencia. Sin embargo, los valores concretos de `XeBit4` no aparecen completos en la información proporcionada (el texto se interrumpe). No se han publicado resultados completos de benchmarks en la información disponible.

| Metrica | Referencia BF16 | XeBit4 |
|---|---|---|
| WT2 PPL | 7,3107 | no disponible |
| Code PPL | 2,1167 | no disponible |
| NIAH 80K (3 códigos) | no disponible | 3/3 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 18,1 GiB en una Intel Arc B70; 9,9–10,4 GiB por GPU en configuración de 2× B70 con `--tp 2`.
- GPU recomendadas: Intel Arc B70 (1× o 2×), B65, B60 y B50 según la tabla de reemplazo de la model card (1× B65/B70 con 384K, 1× B60 con 112K, 2× B50 con 256K para la variante 4.9).
- No es compatible con GPUs NVIDIA o AMD: los kernels son nativos para Intel Xe2 Wave 4.
- Memoria de host: la tabla PLE INT8 de 19,37 GiB se mantiene en RAM si hay espacio libre; en hosts de 8–16 GB se transmite por NVMe con un RSS de aproximadamente 4,15 GiB. Existe una tabla LM4 de 9,54 GiB como alternativa.
- Opciones de despliegue: exclusivamente `xe-serve` (v0.3.1, commit `c39b59e`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XeBit4 | 35B-A3B | 80K verificado | GPTQ-G16 4 bits | Apache 2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B-XeBit4.9 | 35B-A3B | 384K (1× B65/B70) | W8A16 INT8 en densos + 4 bits en MoE | Apache 2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B-XeBit3 | 35B-A3B | no disponible | 3 bits | Apache 2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B (BF16) | 35B-A3B | no disponible | BF16 | Apache 2.0 | GPU con suficiente VRAM |

## Limitaciones y advertencias

- Checkpoint reemplazado: el autor recomienda migrar a `XeBit4.9` para `xe-serve v0.5.0+`, que mejora la fidelidad (W8A16 INT8 en pesos densos y compartidos) con un uso de VRAM prácticamente idéntico.
- Dependencia total del runtime `xe-serve`: no funciona con vLLM, llama.cpp, Ollama ni TGI, lo que limita su portabilidad.
- Exclusivo para hardware Intel Arc Xe2: no se puede ejecutar en GPUs NVIDIA o AMD.
- El recuento de parámetros del badge de Hugging Face (6.374.827.171) no refleja el total lógico de 35B debido al empaquetado `q_pack` de pesos de 4 bits en `int32`; hay que tenerlo en cuenta al comparar tamaños.
- La tabla PLE añade 19,37 GiB en disco y requiere gestión explícita de residencia (RAM o streaming NVMe), lo que complica el despliegue en producción.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; se aplican los del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- La cuantización a 4 bits puede degradar la perplejidad y la calidad en código respecto a BF16; los valores completos de la evaluación held-out no están disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4
- Reemplazo recomendado XeBit4.9: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.9
- Tabla PLE compartida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Variante compacta XeBit4.3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.3
- Variante XeBit6.1: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit6.1
- Variante XeBit8.6: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit8.6
- Variante XeBit3.6m: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3.6m
- Variante XeBit3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
- Tabla PLE LM4 de medio tamaño: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Colección xe-serve para Qwen4-35B-A3B en Intel Arc Battlemage: https://huggingface.co/collections/SergiioB/xe-serve-qwen4-35b-a3b-intel-arc-battlemage-6b13db5dbb20ee56eb44363f
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
- Cookbook de inferencia en Intel Arc Pro B70: https://github.com/SergiioB/intel-arc-pro-b70-inference-cookbook
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
