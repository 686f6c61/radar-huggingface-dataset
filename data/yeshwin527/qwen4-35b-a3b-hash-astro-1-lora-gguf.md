# yeshwin527/Qwen4-35B-A3B-Hash-Astro-1-LoRA-GGUF

## Resumen

Qwen4-35B-A3B-Hash-Astro-1-LoRA-GGUF es un adaptador LoRA de bajo rango (rank 16) entrenado sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos. Lo publica el usuario yeshwin527 en Hugging Face bajo licencia Apache-2.0 y esta pensado para cargarse con llama.cpp sobre la cuantizacion UD-IQ2_XXS del modelo base.

El adaptador se entrena con Unsloth en una Google Colab gratuita con T4 (15 GB de VRAM) usando 2.954 ejemplos de mlabonne/FineTome-100k durante 30 pasos, con longitud maxima de secuencia de 2.048 tokens y un loss final de 0,6456. Afecta unicamente a las proyecciones de atencion y a Gated DeltaNet (q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z, out_proj); los expertos enrutados, el modulo engram y el codificador de vision quedan congelados.

Su relevancia es de nicho: demuestra que es posible ajustar por LoRA un MoE de 35B en hardware consumer mediante GGUF empaquetado y offload automatico de capas, aunque el resultado es un cambio de estilo e instrucciones, no una ganancia fiable de conocimiento. El repositorio pesa 0,1 GB y contiene unicamente los pesos del adaptador, no los pesos fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con Gated DeltaNet, modulo engram y MTP; adaptador LoRA rank 16 sobre atencion y Gated DeltaNet |
| Parametros totales | 35B en el modelo base (3B activos, 20B engram n-gram, 2B MTP segun la model card); el adaptador LoRA no declara recuento |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | 1M tokens en el modelo base; el entrenamiento del adaptador se hizo con 2.048 tokens |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS (2 bits, ~22,3 GiB en 2 shards) para el modelo base; adaptador en safetensors PEFT y GGUF LoRA para llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) y GGUF LoRA en llama_cpp_lora/ |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 35B de parametros totales y 3B activos, vocabulario de 248.320 tokens, ventana de 1M tokens, un modulo engram de 20B parametros y una cabeza MTP de 2B. El adaptador LoRA se aplica con rank 16 y alpha 16 sobre q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z y out_proj, dejando congelados los expertos enrutados, el engram y el codificador de vision.

El entrenamiento se realizo con Unsloth sobre el GGUF empaquetado UD-IQ2_XXS (gguf_packed=True, offload_layers="auto") en una T4 de Colab con 15 GB de VRAM. El dataset fue mlabonne/FineTome-100k [train[:3000]], con 2.954 ejemplos utiles, 30 pasos, tasa de aprendizaje 0,0002, optimizador adamw_torch y longitud maxima de 2.048 tokens. El loss final registrado es 0,6456. No se documenta RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto e instrucciones en el modelo base; el adaptador modula estilo y seguimiento de instrucciones.
- Razonamiento y codigo heredados del modelo base Qwen4-35B-A3B, no verificados tras el ajuste.
- Capacidad multimodal (vision) presente en el modelo base, pero el adaptador se entreno solo con datos de texto y el codificador de vision queda congelado.
- Soporte de tool calling y function calling: no disponible en la informacion del adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion del adaptador.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.
- Carga mediante llama.cpp con --lora sobre el GGUF UD-IQ2_XXS de dos shards.

## Casos de uso

- Experimentacion academica con LoRA sobre MoE en hardware consumer: el adaptador permite reproducir un ajuste de 30 pasos en una T4 con 15 GB de VRAM usando Unsloth y GGUF empaquetado, util para validar pipelines de entrenamiento de bajo coste.
- Ajuste de estilo de respuesta en un asistente local: al modificar las proyecciones de atencion y Gated DeltaNet, puede usarse para homogeneizar el tono o el formato de salida en un despliegue con llama.cpp sobre el modelo base cuantizado a UD-IQ2_XXS.
- Prototipado de adaptadores sobre FineTome-100k: sirve como referencia de hiperparametros (rank 16, alpha 16, LR 0,0002, 30 pasos) para quien quiera repetir el flujo con otro dataset o mayor numero de pasos.
- Evaluacion de perdida de calidad por cuantizacion 2 bits: al estar entrenado sobre UD-IQ2_XXS, permite comparar el comportamiento del adaptador frente al modelo base en BF16 y medir el impacto de la cuantizacion.
- Pruebas de carga de LoRA GGUF en llama.cpp: el archivo en llama_cpp_lora/ sirve para validar el flujo llama-cli -m ... --lora ... en entornos de CI o scripts de despliegue.
- Base para adaptadores especializados posteriores: el adaptador puede servir como punto de partida para ajustes adicionales sobre el mismo modelo base en tareas de dominio, siempre que se documente que no anade conocimiento factual nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en UD-IQ2_XXS ocupa ~22,3 GiB en dos shards; el adaptador LoRA anade un archivo GGUF de tamano reducido dentro de un repositorio de 0,1 GB.
- GPU recomendadas: no disponible en la informacion; el entrenamiento del adaptador se realizo en una T4 de 15 GB con offload automatico de capas.
- GPU consumer: no cabe en una T4 de 15 GB sin offload; para el modelo base completo en 2 bits se necesita mas VRAM que la disponible en GPUs consumer habituales, salvo con offload a RAM o CPU.
- Opciones de despliegue: llama.cpp con llama-cli y la opcion --lora; los archivos PEFT (adapter_model.safetensors, adapter_config.json) permiten otros entornos compatibles con PEFT, aunque se entrenaron sobre el GGUF empaquetado y no sobre el checkpoint bnb-4bit.
- Latencia y throughput: no disponibles.
- Fusion del adaptador con el modelo base: requiere aproximadamente 70 GB de RAM o disco para obtener pesos en 16 bits, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hash-Astro-1-LoRA-GGUF | Adaptador LoRA sobre base de 35B (3B activos) | 1M en el base; 2.048 en entrenamiento | Apache-2.0 | Hugging Face, 0 descargas, 0 likes | Solo adaptador; requiere el GGUF UD-IQ2_XXS del base |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | 1M | Apache-2.0 | Hugging Face | Modelo base multimodal; sin adaptador |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, 3B activos | 1M | Apache-2.0 | Hugging Face | Cuantizaciones GGUF del base, incluida UD-IQ2_XXS |
| mlabonne/FineTome-100k | no aplica | no disponible | no disponible | Hugging Face | Dataset de 100k ejemplos usado en el entrenamiento |

## Limitaciones y advertencias

- No es un fine-tune completo ni pesos fusionados de 35B; el repositorio contiene unicamente el adaptador LoRA.
- La cuantizacion UD-IQ2_XXS es de 2 bits y conlleva perdida de calidad frente al base en BF16; la guia de Unsloth recomienda usar el LoRA entrenado sobre ese mismo archivo GGUF.
- Un entrenamiento corto de 30 pasos cambia estilo y comportamiento de instrucciones, pero no anade conocimiento factual de forma fiable.
- El modelo base es multimodal, pero el adaptador se entreno solo con datos de texto y el codificador de vision esta congelado.
- La fusion a 16 bits necesita unos 70 GB de RAM o disco, fuera del alcance de Colab gratuito o High-RAM.
- No hay informacion sobre sesgos, idiomas soportados, rendimiento en benchmarks ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-31; no hay evidencia de validacion por la comunidad.
- Los archivos PEFT se entrenaron sobre el GGUF empaquetado (gguf_packed=True), no sobre el checkpoint bnb-4bit, lo que puede afectar a la compatibilidad con otros entornos de carga.
- El recuento de parametros del modelo base proviene de la model card y no esta verificado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/yeshwin527/Qwen4-35B-A3B-Hash-Astro-1-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/FineTome-100k
- llama.cpp: https://github.com/ggml-org/llama.cpp
