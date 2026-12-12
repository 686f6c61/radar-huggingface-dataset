# TheUnderscore/Qwen4-35B-A3B-Unbound-NVFP4-fused

## Resumen

Qwen4-35B-A3B-Unbound-NVFP4-fused es una cuantizacion NVFP4 de precision mixta del finetune nokeepai/Qwen4-35B-A3B-Unbound, un modelo de tipo mixture of experts (MoE) de la familia Qwen4. El autor, TheUnderscore, aplica las herramientas de cuantizacion por tensores de nvidia-modelopt 0.48.0 para reducir el repositorio de 113,7 GB a 46,9 GB, manteniendo en BF16 las capas sensibles (atencion, embeddings, normas, lm_head y las cabezas de prediccion multi-token) y comprimiendo a NVFP4 los expertos del MoE.

El objetivo tecnico no es solo reducir el peso, sino hacer viable la inferencia en hardware antiguo: el modelo esta disenado para ejecutarse con ReVolta sobre 2 GPU V100 de 16 GB con tensor parallelism 2, un escenario que el runtime estandar de vLLM no soporta porque exige capacidad de computo 89 como minimo para cargar el formato `modelopt_mixed`. La fusion de las proyecciones gate y up de cada experto en un unico tensor con escala global compartida es la clave para que la ruta skinny MoE de ReVolta en SM70 no caiga al fallback TurboMind.

El modelo declara 56.823.261.843 parametros totales en safetensors y una ventana de contexto de 131.072 tokens segun los parametros de servicio del autor. Es relevante ahora porque demuestra una via practica para servir modelos MoE grandes en infraestructura legacy de 16 GB, un caso frecuente en laboratorios y clusters academicos con V100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe), con atencion, embeddings, normas y lm_head en BF16; expertos MoE en NVFP4 |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 131.072 tokens (valor de `max_model_len` en el comando de servicio) |
| Tipos de cuantizacion | NVFP4 (float4) grupo 16 en expertos gate_proj/up_proj fusionados y down_proj; FP8 E4M3 por tensor en tabla Ngram (PLE/Engram); BF16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con `hf_quant_config.json` (producer modelopt 0.48.0, `quant_algo: MIXED_PRECISION`) |

## Arquitectura y entrenamiento

Se trata de un modelo MoE de la familia Qwen4 con 56.823.261.843 parametros totales. La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens, y no se indica si hubo RLHF o DPO. Lo que si se describe es la estructura de cuantizacion: los expertos del MoE (proyecciones gate_proj, up_proj y down_proj) se cuantizan en NVFP4 con grupo de 16, mientras que atencion, embeddings, normas, lm_head, MTP (incluidos sus expertos) y hyper-connections permanecen en BF16. La tabla Ngram (PLE/Engram) se cuantiza en FP8 E4M3 por tensor.

La innovacion tecnica principal es la fusion de gate_proj y up_proj de cada experto en un unico tensor cuantizado que comparte una escala global calculada como `amax / (6 * 448)`. La ruta skinny MoE de ReVolta para SM70 exige este factor compartido; si las proyecciones se cuantizan de forma independiente, el runtime cae al fallback TurboMind, que consume aproximadamente 1,45 GiB adicionales por GPU y no cabe en 2 x 16 GB. El empaquetado original de nokeepai usaba escalas globales independientes, lo que provocaba el error "Long-context KV mode cannot hold one request of max_model_len=131,072" con un deficit medido de 0,34 GiB de presupuesto KV; esta re-cuantizacion restaura un presupuesto de clase RadixArk de +1,18 GiB. El proceso se hizo sin datos (amax-based, data-free), con streaming en CPU y un experto a la vez.

## Capacidades

- Generacion de texto y razonamiento: el pipeline declarado es text-generation y la arquitectura MoE esta orientada a tareas de razonamiento y generacion.
- Procesamiento de imagen y texto: la etiqueta image-text-to-text sugiere capacidad multimodal de entrada, aunque la model card no detalla el modulo de vision.
- Decodificacion especulativa: soporta MTP (multi-token prediction) con 3 tokens especulativos configurados mediante `--speculative-config`.
- Contexto largo: ventana de hasta 131.072 tokens con gestion de KV en host mediante long_context_kv y OffloadingConnector.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Servicio de modelos MoE en infraestructura V100: el caso principal es desplegar un modelo de 56,8 mil millones de parametros en 2 GPU V100 de 16 GB con TP=2, algo imposible con el runtime estandar de vLLM. Adecuado para laboratorios con hardware legacy.
- Procesamiento de documentos largos: con 131.072 tokens de contexto y KV en host, se pueden analizar contratos, informes o bases de codigo extensas en una sola peticion sin truncar.
- Investigacion en cuantizacion de precision mixta: el repositorio incluye el script `quantize-nvfp4-qwen4.py`, util para reproducir el pipeline de ModelOpt con fusion de gate/up y estudiar el impacto en presupuesto KV.
- Inferencia con decodificacion especulativa: el uso de MTP con 3 tokens especulativos permite acelerar la generacion en escenarios de baja concurrencia (`--max-num-seqs 4`), adecuado para asistentes interactivos.
- Evaluacion de modelos multimodales: la etiqueta image-text-to-text permite experimentar con entradas de imagen y texto, aunque el modulo de vision no se detalla.
- Prototipado de agentes con contexto largo: la combinacion de contexto de 131K y offloading de KV a host facilita mantener conversaciones multi-turno o cadenas de razonamiento largas en entornos con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor valida el despliegue en 2 GPU V100 de 16 GB (32 GB totales) con TP=2, `--gpu-memory-utilization 0.93` y `--cpu-offload-gb 1`. El repositorio pesa 46,9 GB, por lo que en una sola GPU no cabe sin offloading adicional.
- GPU recomendadas: V100-16GB en configuracion 2x (unico escenario probado). No se han validado A100, H100 ni RTX 4090 en la informacion disponible.
- GPU de consumo: no confirmado. El runtime ReVolta esta orientado a SM70 (V100); vLLM estandar y 1Cat-vLLM no pueden cargar `modelopt_mixed` en SM70 porque exigen capacidad de computo 89 como minimo.
- Opciones de despliegue: exclusivamente ReVolta 0.3.0rc1 (probado) con vLLM serve. Se requiere RAM fijada (pinned) para PLE y KV en host, con `host_store_gib: 28` en la configuracion de contexto largo.
- Latencia y throughput: no disponibles. La configuracion usa `--max-num-seqs 4` y decodificacion especulativa MTP con 3 tokens, lo que sugiere un enfoque de baja concurrencia y baja latencia.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-NVFP4-fused | 56,8B | 131.072 | NVFP4 + FP8 + BF16 mixta | Apache-2.0 | ReVolta (SM70) |
| nokeepai/Qwen4-35B-A3B-Unbound | no disponible | no disponible | BF16 (113,7 GB) | Apache-2.0 | no disponible |
| nokeepai/Qwen4-35B-A3B-Unbound-NVFP4 | no disponible | no disponible | NVFP4 con escalas gate/up independientes | Apache-2.0 | vLLM estandar (no SM70) |

La diferencia clave frente al NVFP4 original de nokeepai es la fusion de escalas gate/up, que habilita SM70 y restaura el presupuesto KV. No se dispone de datos de benchmarks para comparar rendimiento entre las tres variantes.

## Limitaciones y advertencias

- Dependencia de runtime: solo funciona con ReVolta en SM70; vLLM estandar y 1Cat-vLLM fallan al cargar `modelopt_mixed` por requerir capacidad de computo 89.
- Hardware muy especifico: la configuracion validada es 2x V100-16GB con TP=2; no hay garantias de funcionamiento en otras GPU o configuraciones.
- Presupuesto KV ajustado: el autor documenta que el empaquetado original no cabia con contexto de 131.072 tokens (deficit de 0,34 GiB); esta variante lo corrige, pero el margen sigue siendo estrecho.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles, lo que impide evaluar cobertura multilingue.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la dependencia de ReVolta y de hardware V100 puede condicionar el despliegue en produccion.
- Cuantizacion data-free: las escalas se calcularon con amax sin calibracion con datos, lo que puede afectar la precision en dominios alejados de la distribucion de pesos.
- Modelo reciente y poco validado: 0 descargas y 2 likes en el momento de la ficha; sin benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheUnderscore/Qwen4-35B-A3B-Unbound-NVFP4-fused
- Modelo base (finetune): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Cuantizacion NVFP4 original del mismo autor base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Runtime ReVolta: https://github.com/Leonccaa/ReVolta
