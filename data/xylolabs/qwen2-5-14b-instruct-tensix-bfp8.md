# Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-Tensix-BFP8 es una cuantizacion del modelo Qwen2.5-14B-Instruct de Alibaba Qwen, adaptada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que aplica su propia tecnica de cuantizacion en block floating point (BFP) mediante el repositorio tensix-bfp-gptq, generando pesos en formato bfloat8_b y bfloat4_b compatibles con el stack tt-metal y ttnn.

El modelo conserva la arquitectura transformer decoder-only del Qwen2.5-14B-Instruct original, con 14.770.033.664 parametros totales, y su proposito es permitir desplegar un modelo de 14B en hardware Tensix reduciendo el peso de los pesos de 28 GB en BF16 a 17,15 GB en la variante BFP8 o 13,76 GB en BFP4. La variante BFP8 presenta una divergencia media de KL de 0,00248 frente a BF16, mientras que la BFP4 sube a 0,10044, lo que la hace mas agresiva en perdida de fidelidad.

Es relevante ahora porque el ecosistema de aceleradores de IA no-GPU (en este caso, las NPU Tensix de Tenstorrent) necesita pesos pre-cuantizados y empaquetados en el formato de tiles nativo del hardware. Este repositorio ofrece tanto los pesos sin empaquetar (carpetas `bfp4/` y `bfp8/`, cargables con transformers) como las versiones empaquetadas como tiles Tensix (`bfp4-packed/` y `bfp8-packed/`, cargables con tensix-runner), con verificacion tensor a tensor de que ambas variantes son identicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-14B-Instruct) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | bfloat8_b (BFP8), bfloat4_b (BFP4), bf16 para capas no cuantizadas |
| Idiomas soportados | en (segun la model card; el modelo base soporta mas idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas sin empaquetar y empaquetadas como tiles Tensix) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B-Instruct, un transformer decoder-only denso de 14.770 millones de parametros. Este repositorio no reentrena el modelo: aplica cuantizacion post-entrenamiento en block floating point sobre los pesos del modelo base. En concreto, la variante BFP8 cuantiza atencion y MLP a bfloat8_b y deja el resto en bf16; la variante BFP4 cuantiza las proyecciones gate y up del MLP a bfloat4_b, atencion y down_proj del MLP a bfloat8_b, y el resto en bf16.

La innovacion tecnica reside en el formato BFP orientado a las NPU Tensix: los pesos se almacenan en bloques con exponente compartido, lo que encaja con el layout de tiles del hardware. Las carpetas `-packed/` contienen los mismos valores que sus equivalentes sin empaquetar, pero almacenados como bytes de tile Tensix; la model card afirma que, tras comparar tensor a tensor, los valores son identicos hasta el signo del cero (-0.0 se carga como +0.0), por lo que las metricas de precision de las carpetas sin empaquetar aplican tambien a las empaquetadas. La evaluacion de divergencia KL se realizo sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-14B-Instruct.
- Razonamiento e instrucciones conversacionales: el sufijo Instruct implica ajuste por instrucciones, aunque la model card no detalla las capacidades especificas conservadas tras la cuantizacion.
- Codigo y matematicas: capacidades propias del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada para esta variante.
- Capacidades multilingues: la model card declara unicamente `en`; el modelo base soporta mas idiomas, pero esta cuantizacion solo se ha validado (en la metrica KL) sobre ingles y coreano.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent Tensix: el caso principal. Permite ejecutar un modelo de 14B en NPU Tensix con pesos pre-cuantizados y empaquetados en tiles, evitando conversion en tiempo de carga. Adecuado porque el repositorio incluye las carpetas `-packed/` listas para tensix-runner.
- Inferencia de texto en ingles con requisitos de memoria reducidos: la variante BFP8 ocupa 17,15 GB frente a los 28 GB en BF16, lo que permite ajustar el modelo en dispositivos con menos DRAM. Adecuado cuando la fidelidad importa (KL de 0,00248).
- Escenarios con restricciones severas de memoria: la variante BFP4 ocupa 13,76 GB, a costa de una KL de 0,10044. Util para prototipado o tareas tolerantes a ruido de cuantizacion.
- Validacion de pipelines de cuantizacion: los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar la equivalencia entre pesos sin empaquetar y empaquetados, util en CI para comprobar integridad de artefactos.
- Investigacion sobre block floating point: el repositorio sirve como referencia reproducible de cuantizacion BFP4/BFP8 con metricas KL publicadas sobre un modelo de 14B.
- Integracion con tt-transformers: la model card documenta la ejecucion mediante pytest sobre tt-metal v0.81.1 con `--use_hf_rope` y configuraciones de precision especificas, lo que facilita evaluar rendimiento en batch 1.

## Benchmarks y rendimiento

La model card publica unicamente divergencia KL frente a BF16 sobre 16.104 posiciones de texto en ingles y coreano:

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 13,756 | 0,10044 |
| BFP4 empaquetado (`bfp4-packed/`) | 13,764 | 0,10044 |
| BFP8 (`bfp8/`) | 17,154 | 0,00248 |
| BFP8 empaquetado (`bfp8-packed/`) | 17,161 | 0,00248 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card remite a BENCHMARKS.md para la comparacion completa con rivales, pero esos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM/DRAM estimada: 17,15 GB para BFP8 y 13,76 GB para BFP4 (tamanos empaquetados de los pesos); hay que anadir la memoria de activaciones y cache KV, no cuantificada en la informacion disponible.
- Hardware objetivo: NPU Tensix de Tenstorrent. La model card exige tensix-runner e4361257 o posterior para las carpetas empaquetadas, y tt-metal v0.81.1 con `--use_hf_rope` para tt-transformers.
- Carga en transformers: la model card muestra carga con `AutoModelForCausalLM.from_pretrained(..., dtype="bfloat16", device_map="auto")`, lo que implica que la ruta transformers reconstruye en bf16 y no aprovecha la cuantizacion BFP en GPU convencional.
- GPU consumer: no disponible. La cuantizacion esta orientada a Tensix; no se documenta soporte en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: tensix-runner (carpetas empaquetadas), tt-transformers sobre tt-metal v0.81.1, y transformers para las carpetas sin empaquetar.
- Latencia y throughput: no disponible en la informacion proporcionada; la model card menciona un test de rendimiento en batch 1 pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8 | 14,77B | no disponible | BFP8 / BFP4 | Apache 2.0 | Tensix (Tenstorrent) |
| Qwen/Qwen2.5-14B-Instruct (base) | 14,77B | no disponible en la informacion | BF16 | Apache 2.0 | GPU/CPU generico |
| Otras cuantizaciones de Qwen2.5-14B (GPTQ, AWQ, GGUF) | 14,77B | no disponible | 4-8 bits | Apache 2.0 (heredada) | GPU consumer / CPU |

La comparativa se limita al modelo base y a familias genericas de cuantizacion; no se dispone de datos de benchmarks de tareas para comparar rendimiento real entre estas variantes.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,10044 frente a BF16, notablemente superior a la de BFP8 (0,00248); puede degradar la calidad en tareas sensibles.
- La evaluacion de KL solo cubre ingles y coreano (WikiText-2 test y Wikipedia en coreano); no hay validacion en otros idiomas ni en tareas de codigo o matematicas.
- La model card declara `language: en`, aunque el modelo base es multilingue; el comportamiento en otros idiomas no esta verificado.
- La ruta de carga con transformers reconstruye en bfloat16 y no aprovecha la cuantizacion BFP; el beneficio de memoria solo se materializa en hardware Tensix.
- Dependencia estricta de versiones: tensix-runner e4361257 o posterior, tt-metal v0.81.1 y `--use_hf_rope`; versiones distintas pueden romper la carga.
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen2.5-14B-Instruct; no se documentan evaluaciones de sesgo especificas para esta cuantizacion.
- Licencia Apache 2.0, igual que el modelo base, permite uso comercial; conviene revisar igualmente los terminos del modelo base Qwen.
- El repositorio tiene 149 descargas y 0 likes en el momento de la consulta, lo que indica adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Paper de referencia (arxiv:2407.10671): https://arxiv.org/abs/2407.10671
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
