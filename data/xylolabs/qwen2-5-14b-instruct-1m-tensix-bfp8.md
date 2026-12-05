# Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-1M-Tensix-BFP8 es una cuantizacion del modelo Qwen2.5-14B-Instruct-1M de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (NPUs). El modelo base es un transformer denso de 14.770.033.664 parametros con ventana de contexto extendida hasta 1 millon de tokens, disenado originalmente para generacion de texto, razonamiento y tareas de instrucciones con contexto muy largo.

La contribucion de Xylolabs no es un reentrenamiento, sino una conversion de pesos a formatos de coma flotante por bloques (block floating point, BFP) propios del hardware Tensix: bfloat8_b y bfloat4_b. El repositorio empaqueta dos variantes (bfp8 y bfp4) junto con scripts de empaquetado y verificacion para tt-metal/ttnn, lo que permite cargar los pesos directamente en la NPU sin conversion en tiempo de ejecucion.

Es relevante porque demuestra un flujo practico de cuantizacion post-entrenamiento orientado a aceleradores no-GPU, con metricas de divergencia (KL) frente al modelo en BF16 y comparacion con cuantizaciones estandar como Q4_K_M de llama.cpp. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (modelo base Qwen2.5-14B-Instruct-1M) |
| Tipos de cuantizacion | bfloat8_b (BFP8), bfloat4_b (BFP4); resto en bf16 |
| Idiomas soportados | en (segun model card); el modelo base Qwen2.5 es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado Tensix), con metadatos quant4.json e index.json |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer decoder-only denso de aproximadamente 14,77 mil millones de parametros, con atencion causal estandar y contexto extendido a 1M de tokens mediante las tecnicas descritas en el informe tecnico Qwen2.5-1M (arXiv:2501.15383). El modelo Instruct incorpora ajuste por instrucciones y preferencias sobre el preentrenamiento de Qwen2.5.

Esta version concreta no introduce entrenamiento adicional: Xylolabs aplica cuantizacion post-entrenamiento a coma flotante por bloques (BFP) compatible con las unidades Tensix. La variante bfp8 cuantiza atencion y MLP a bfloat8_b dejando el resto en bf16, mientras que bfp4 cuantiza gate y up del MLP a bfloat4_b, atencion y down del MLP a bfloat8_b, y el resto en bf16. El repositorio incluye `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar el round-trip contra los valores originales en hardware o en CPU.

## Capacidades

- Generacion de texto e instrucciones en ingles (idioma declarado en la model card).
- Razonamiento multi-turno y conversacional con contexto de hasta 1M de tokens en el modelo base.
- Generacion de codigo y matematicas heredadas del modelo base Qwen2.5-14B-Instruct.
- Soporte de plantilla de chat (`apply_chat_template`) con roles system/user/assistant.
- Ejecucion en NPUs Tenstorrent Tensix mediante ttnn (bfloat8_b, bfloat4_b, TILE_LAYOUT).
- Carga estandar en transformers con `dtype="bfloat16"` y `device_map="auto"` para inferencia en GPU/CPU.
- Capacidades multilingues del modelo base (no declaradas explicitamente en esta ficha, que solo lista en).

## Casos de uso

- Despliegue en infraestructura Tenstorrent: cargar la variante bfp8 en una NPU Tensix para servir generacion de texto sin GPU, usando los scripts de empaquetado incluidos y ttnn para la conversion a TILE_LAYOUT.
- Procesamiento de documentos largos: aprovechar el contexto de 1M tokens del modelo base para resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Evaluacion de cuantizacion BFP: usar las metricas de KL publicadas (0,00197 para bfp8 y 0,07850 para bfp4 frente a BF16) para decidir que variante desplegar segun tolerancia a la perdida de calidad.
- Prototipado en transformers: ejecutar la carpeta bfp8 con `AutoModelForCausalLM` en una GPU convencional para validar prompts antes de migrar a Tensix.
- Generacion de codigo asistida: emplear el modelo base Instruct para autocompletado y explicacion de codigo en pipelines de desarrollo, con la salvedad de que esta ficha declara solo ingles.
- Investigacion en hardware alternativo: comparar el rendimiento y la fidelidad de BFP8/BFP4 en Tensix frente a Q4_K_M en llama.cpp (KL 0,07403) para estudiar el impacto de formatos de cuantizacion.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|
| bfp4 (BFP4/BFP8 mixto) | 13,756 | 0,07850 |
| bfp8 (BFP8) | 17,154 | 0,00197 |
| BF16 (modelo base) | 29,54 | 0 |
| Q4_K_M (llama.cpp) | 8,988 | 0,07403 |

La KL se calculo sobre 16.184 posiciones de texto en ingles y coreano (test de WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia en bf16: aproximadamente 29,5 GB de pesos, mas overhead de activaciones y cache KV (que crece con el contexto).
- VRAM para bfp8: alrededor de 17,2 GB de pesos empaquetados; en carga transformers se expande a bf16, por lo que el requisito efectivo vuelve a ~29,5 GB salvo uso nativo en Tensix.
- VRAM para bfp4: alrededor de 13,8 GB empaquetados.
- GPU recomendadas: A100 40/80 GB, H100, o RTX 4090 (24 GB) solo para variantes comprimidas con cuidado del cache KV; el contexto de 1M exige hardware con memoria abundante.
- Consumer GPU: posible con cuantizaciones adicionales (por ejemplo Q4_K_M de 8,99 GB), no directamente con los pesos BFP sin soporte Tensix.
- Despliegue: transformers (GPU/CPU), ttnn/tt-metal y tt-forge en Tenstorrent Tensix; llama.cpp para la variante Q4_K_M del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Instruct-1M-Tensix-BFP8 | 14,77 B | 1M | BFP8/BFP4 Tensix | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Instruct-1M (base) | 14,77 B | 1M | BF16 | Apache 2.0 | Hugging Face |
| Q4_K_M del modelo base | 14,77 B | 1M | Q4_K_M | Apache 2.0 | llama.cpp |
| Qwen2.5-14B-Instruct (sin 1M) | 14,77 B | 32.768 | BF16, GPTQ, AWQ | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks frente a otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara unicamente ingles como idioma, aunque el modelo base es multilingue; el rendimiento en otros idiomas no esta garantizado en esta version.
- La cuantizacion BFP4 introduce una divergencia KL de 0,07850, superior a la de Q4_K_M (0,07403); puede degradar la calidad en tareas sensibles.
- Los pesos estan pensados para Tensix; cargarlos en transformers los expande a bf16, por lo que no se obtiene la ventaja de memoria salvo en NPU.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- El contexto de 1M tokens implica un coste de cache KV elevado y posible degradacion en el extremo de la ventana.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de LICENSE y NOTICE.
- El repositorio tiene 165 descargas y 0 likes, lo que sugiere validacion comunitaria limitada.
- No se han publicado benchmarks de tareas para esta variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Paper Qwen2.5-1M: https://arxiv.org/abs/2501.15383
