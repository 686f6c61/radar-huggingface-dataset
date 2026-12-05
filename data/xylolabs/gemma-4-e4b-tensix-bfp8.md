# Xylolabs/gemma-4-E4B-Tensix-BFP8

## Resumen

Gemma-4-E4B-Tensix-BFP8 es una cuantizacion del modelo base google/gemma-4-E4B, desarrollada por Xylolabs, especificamente empaquetada para su ejecucion sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo emplea formatos de coma flotante por bloques (block-floating-point, BFP), concretamente bfloat8_b y bfloat4_b, aplicados a las capas de atencion y MLP, mientras el resto de los tensores permanece en bf16. El repositorio combina ambas variantes (bfp4 y bfp8) en un unico paquete desde el 27 de noviembre de 2026.

El modelo base pertenece a la familia Gemma 4 de Google, con 8.667.245.130 parametros totales segun los pesos en safetensors, y esta disenado para tareas any-to-any (entrada y salida multimodal). Esta ficha se centra en la version cuantizada para hardware Tensix, que preserva la fidelidad numerica respecto al BF16 original con una divergencia KL media de 0.00186 para bfp8 y 0.05101 para bfp4, medida sobre 8.176 posiciones de texto en ingles y coreano.

La relevancia de esta publicacion radica en que demuestra la viabilidad de ejecutar modelos de 8.600 millones de parametros en aceleradores de inferencia alternativos a las GPU tradicionales, con perdidas de calidad controladas y una reduccion del tamano del checkpoint de 15.04 GB (BF16) a 11.337 GB (bfp8) o 9.365 GB (bfp4). La licencia Apache 2.0 facilita su adopcion en entornos productivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), cuantizado para NPU Tensix |
| Parametros totales | 8.667.245.130 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8), bfloat4_b (BFP4), BF16, Q4_K_M con blk.N.proj Q8_0 (referencia llama.cpp) |
| Idiomas soportados | no disponible (la validacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json y model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B es un transformer de la familia Gemma 4, documentado en el informe tecnico arXiv:2607.02770. La version aqui descrita no reentrena el modelo, sino que aplica una cuantizacion post-entrenamiento de tipo block-floating-point (BFP) sobre los pesos originales en BF16. Concretamente, las capas de atencion y MLP se almacenan en bfloat8_b o bfloat4_b, mientras el resto de tensores (embeddings, normalizaciones, cabezas) permanece en bf16. Esta estrategia de cuantizacion por bloques es la que soportan nativamente las NPU Tensix mediante la libreria ttnn.

El pipeline de cuantizacion se apoya en la herramienta tensix-bfp-gptq de Xylolabs, publicada en GitHub bajo la misma licencia Apache 2.0. La validacion de fidelidad se realizo calculando la divergencia KL media frente al modelo BF16 sobre 8.176 posiciones de texto plano en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con un limite de KL media de 1.5 veces la referencia Q4_K_M de llama.cpp. Los resultados (0.00186 para bfp8 y 0.05101 para bfp4) indican que la variante bfp8 es practicamente indistinguible del BF16 en terminos de distribucion de salida, mientras que bfp4 introduce una divergencia mayor pero aun inferior a la referencia Q4_K_M (0.24892). No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva: el modelo es de tipo pretrained y continua texto; no incluye plantilla de chat.
- Procesamiento any-to-any: la pipeline_tag del repositorio es any-to-any, lo que sugiere capacidades multimodales de entrada y salida, aunque no se detallan en la model card.
- Inferencia sobre NPU Tensix: soporte nativo de los formatos bfloat8_b y bfloat4_b mediante ttnn, con empaquetado y verificacion incluidos en el repositorio (pack_tensix.py, verify_grid.py).
- Compatibilidad con transformers: carga mediante AutoModelForCausalLM y AutoTokenizer con dtype bfloat16 y device_map auto.
- Soporte multilingue: la validacion KL cubre ingles y coreano, pero no se especifica la lista completa de idiomas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal es ejecutar inferencia de un modelo de 8.600 millones de parametros en NPU Wormhole o Blackhole, aprovechando el empaquetado BFP para reducir el uso de DRAM y aumentar el throughput frente a BF16.
- Investigacion en cuantizacion BFP: el repositorio incluye scripts de empaquetado y verificacion que permiten reproducir la cuantizacion y medir la divergencia KL, util para estudiar el impacto de bfloat4_b y bfloat8_b en la calidad.
- Generacion de texto en produccion con restricciones de memoria: la variante bfp8 ocupa 11.337 GB empaquetada frente a 15.04 GB en BF16, lo que permite ajustar el modelo en aceleradores con DRAM limitada manteniendo una KL media de 0.00186.
- Benchmarking de hardware alternativo: sirve como carga de trabajo de referencia para comparar el rendimiento de las NPU Tensix con GPU en tareas de generacion de texto a gran escala.
- Prototipado de pipelines multimodales: al ser un modelo any-to-any, puede emplearse como base para experimentos de entrada/salida multimodal, aunque la model card no detalla las modalidades concretas.
- Validacion de fidelidad numerica: los scripts verify_grid.py permiten comprobar el round-trip de los pesos empaquetados en la NPU, util en procesos de certificacion de despliegues cuantizados.
- Inferencia con llama.cpp como referencia: la variante Q4_K_M incluida en la tabla comparativa sirve como linea base para evaluar la calidad de la cuantizacion BFP frente a esquemas de cuantizacion mas tradicionales.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento disponible es la divergencia KL frente al BF16, medida sobre 8.176 posiciones de texto en ingles y coreano:

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| bfp4 | 9.365 | 0.05101 |
| bfp8 | 11.337 | 0.00186 |
| BF16 (base) | 15.04 | 0 |
| Q4_K_M (llama.cpp) | 5.349 | 0.24892 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 11.337 GB para bfp8 y 9.365 GB para bfp4 (tamanos empaquetados); en BF16 serian 15.04 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante la libreria ttnn y tt-metal.
- GPU consumer: no se documenta soporte especifico para GPU consumer; la carga via transformers con dtype bfloat16 requeriria al menos 16 GB de VRAM (por ejemplo, RTX 4090 de 24 GB), pero no se confirma en la model card.
- GPU de datacenter: no se especifican modelos concretos (A100, H100); el foco del repositorio es Tensix.
- Opciones de despliegue: ttnn/tt-metal para Tensix, transformers para carga en bf16, y llama.cpp como referencia de cuantizacion (Q4_K_M).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-Tensix-BFP8 | 8.667.245.130 | no disponible | BFP4/BFP8 | Apache 2.0 | NPU Tensix |
| google/gemma-4-E4B (base) | 8.667.245.130 | no disponible | BF16 | Apache 2.0 | GPU/CPU |
| Q4_K_M de gemma-4-E4B (llama.cpp) | 8.667.245.130 | no disponible | Q4_K_M + Q8_0 | Apache 2.0 | CPU/GPU |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria con los que contrastar parametros, contexto y rendimiento. No disponible para alternativas externas.

## Limitaciones y advertencias

- El modelo es pretrained y no incluye plantilla de chat; no debe usarse directamente como asistente conversacional sin un ajuste posterior.
- La cuantizacion BFP4 introduce una divergencia KL media de 0.05101 frente al BF16, superior a la de bfp8 (0.00186); en tareas sensibles a la precision conviene usar bfp8.
- La validacion de fidelidad solo cubre ingles y coreano; el comportamiento en otros idiomas no esta documentado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- El repositorio esta orientado a hardware Tensix; su uso en GPU o CPU requiere cargar los pesos en bf16, lo que incrementa los requisitos de memoria a 15.04 GB.
- La licencia Apache 2.0 permite uso comercial, pero se debe consultar el fichero NOTICE para conocer los cambios introducidos por Xylolabs respecto al modelo base.
- El modelo base google/gemma-4-E4B puede tener sus propias condiciones de uso; la model card indica que la licencia Apache 2.0 se aplica segun la tarjeta del modelo base, por lo que conviene verificar la licencia original de Gemma 4.
- No se documentan limitaciones de contexto ni de idioma mas alla de lo indicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4 (arXiv): https://arxiv.org/abs/2607.02770
- Version BF16 del modelo base (revision referenciada): https://huggingface.co/google/gemma-4-E4B/tree/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd
