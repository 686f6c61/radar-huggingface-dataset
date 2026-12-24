# Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF es una cuantizacion GGUF hibrida del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE), publicada por el usuario Plebestrian. No es un modelo entrenado desde cero: es una derivacion de las cuantizaciones GSQ-RCO de ISTA-DASLab y de Unsloth, donde las proyecciones densas, la cabeza de salida, una proyeccion de expertos y la capa MTP se sustituyen por tensores Q8_0 de Unsloth, manteniendo el resto en IQ3_S. El objetivo es acelerar la inferencia en GPU Pascal sin `dp4a` (concretamente una Tesla P100 de 16 GB), donde el cuello de botella es el desempaquetado de pesos cuantizados y no el ancho de banda.

El autor reporta unos 92 tokens/s en chat y unos 114 tokens/s escribiendo codigo con 256k tokens de contexto en una unica P100 de 16 GB, usando el motor Strata. Frente a la cuantizacion IQ3_S de la que parte, la mejora es de aproximadamente el 22% (20% en chat y 33% en codigo), con una divergencia KL ligeramente inferior. El repo ocupa 58,8 GB divididos en dos shards: el modelo en si (17,8 GB) y una tabla de embeddings por capa (PLE) en BF16 de 41 GB que permanece en RAM del sistema.

Es relevante ahora por dos motivos: demuestra que es viable ejecutar un MoE de 35B con contexto de 256k en hardware de datacenter antiguo, y documenta un metodo reproducible de mezcla de cuantizaciones (Q8_0 en capas densas y en IQ3_S en expertos) validado con divergencia KL por dominio. Conviene senalar que se trata de un proyecto de aficionado, con mediciones en una sola maquina y codigo no revisado linea por linea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa MTP (especulativa); mezcla de atencion y SSM segun los nombres de tensores (`attn_*`, `ssm_*`) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (35B del modelo + ~20B de tabla n-gram PLE + capa MTP) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 256k tokens (reportado por el autor) |
| Tipos de cuantizacion | IQ3_S (masa de expertos), Q8_0 (capas densas, cabeza de salida, `blk.2.ffn_down_exps`, capa MTP), BF16 (tabla PLE); el PLE admite IQ4_NL, Q8_0, Q5_0/Q5_1, Q4_0 y FP8 en Strata |
| Idiomas soportados | No disponibles en los metadatos; la evaluacion de KL cubre aleman, frances, espanol, ruso, chino y japones |
| Licencia | `other`, licencia mixta por fichero (`mixed-per-file`); enlace en `LICENSES/README.md` |
| Formato de pesos | GGUF (dos shards: `00001-of-00002` de 17,8 GB y `00002-of-00002` de 41 GB) |
| Tamano del repositorio | 58,8 GB |
| Descargas / likes | 6.015 descargas / 0 likes |
| Creado / actualizado | 2026-12-09 / 2026-12-23 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un MoE de ~35B parametros totales con ~3B activos por token, segun las etiquetas y los permisos de inferencia del README. Los nombres de tensores que cita el autor (`attn_qkv_gate`, `attn_q`, `attn_output`, `ssm_out`, `ffn_down_exps`) indican una combinacion de capas de atencion y capas con modulos de tipo SSM. La capa `blk.40` es una capa MTP (multi-token prediction) asociada a una actualizacion de Qwen del 7 de diciembre de 2026, usada para decodificacion especulativa. Esta cuantizacion no entrena ni hace fine-tuning: reempaqueta tensores.

El interes tecnico esta en la mezcla de cuantizaciones. La P100 carece de `dp4a`, de modo que el coste dominante es el desempaquetado aritmetico; por eso los k-quants e i-quants resultan caros. El autor mantiene IQ3_S en los expertos (la mayor parte del modelo, que debe caber en VRAM) y sustituye por tensores Q8_0 reales de Unsloth, no por reescalado de los existentes, las 74 proyecciones densas que no eran Q8_0, `output.weight` (de Q6_K a Q8_0), `blk.2.ffn_down_exps` (de IQ2_S a Q8_0, porque Strata no ejecuta proyecciones down IQ2_S en GPU) y `blk.40` (de Q4_K a Q8_0). La compatibilidad de los tensores mezclados se valido comprobando nombres, formas, pesos del router, tensores sin cuantizar identicos salvo `ssm_a` (diferencia de ~1e-8 por redondeo en coma flotante), tensores del mismo tipo byte a byte identicos y brecha esperada en los de tipo distinto (coseno 0,966-0,9998). No consta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles y en varios idiomas (la evaluacion KL incluye aleman, frances, espanol, ruso, chino y japones).
- Escritura y autocompletado de codigo en C++ y Python: el autor mide 114 tokens/s escribiendo codigo en P100.
- Contexto largo: ventana declarada de 256k tokens, con evaluacion en ventanas de 32k.
- Razonamiento multi-paso y seguimiento de instrucciones, heredado del modelo base Qwen4-35B-A3B.
- Decodificacion especulativa mediante capa MTP (`blk.40`) convertida a Q8_0.
- Compatible con endpoints (`endpoints_compatible` en las etiquetas) y pipeline conversacional (`conversational`), aunque el campo `pipeline` del Hub figura como no disponible.
- No se reportan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Inferencia local en hardware antiguo: ejecutar un MoE de 35B con contexto de 256k en una unica Tesla P100 de 16 GB, dejando la tabla PLE de 41 GB en RAM; es el escenario para el que se diseno y se midio (92 tokens/s en chat).
- Servidor de codigo asistido en produccion sobre GPUs recicladas: 114 tokens/s escribiendo codigo permiten servir autocompletado y generacion de funciones en un nodo con P100 sin migrar a GPU con `dp4a` o tensor cores.
- Analisis de repositorios completos: la ventana de 256k admite volcar varios ficheros de codigo en un mismo prompt para revision de cambios o generacion de tests.
- Procesamiento multilingue de cadenas de interfaz: el modelo conserva calidad medida sobre textos de UI en seis idiomas, util para traduccion y normalizacion de recursos.
- Experimentos de investigacion sobre cuantizacion: caso de uso metodologico, ya que la ficha y el repositorio documentan un procedimiento replicable de mezcla de cuantizaciones con verificacion por divergencia KL.
- Base para comparativas de motores: el autor compara el mismo modelo en Strata y en llama.cpp, por lo que sirve para evaluar kernels Pascal frente a implementaciones genericas.
- Evaluacion de divergencia KL por dominio: util en pipelines internos que necesitan medir la perdida de calidad de una cuantizacion frente a Q8_0 antes de desplegarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor aporta divergencia KL frente a Q8_0 completo de Unsloth con `llama-perplexity --kl-divergence`, sobre textos locales (documentacion, C++, Python y cadenas de UI multilingues), no sobre un conjunto estandar.

Contexto corto (ventanas de 512 tokens, 32 por dominio; menor es mejor):

| Modelo | Prosa | C++ | Python | Multilingue | Media | Mismo token top-1 |
|---|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 0.0633 | 0.1089 | 0.1262 | 0.0832 | 0.0954 | 91,6% |
| Este modelo (D8H) | 0.0602 | 0.1049 | 0.1241 | 0.0779 | 0.0918 | 91,7% |

Contexto largo (ventanas de 32k tokens, con al menos 16k de contexto previo por token evaluado):

| Modelo | Codigo | Prosa | Media | Mismo token top-1 |
|---|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 0.0413 | 0.0655 | 0.0534 | 92,4% |
| Este modelo (D8H) | 0.0398 | no disponible (cifra truncada en la fuente) | no disponible | no disponible |

Rendimiento en una Tesla P100 de 16 GB con Strata: ~92 tokens/s en chat y ~114 tokens/s escribiendo codigo, con 256k de contexto; aproximadamente un 22% mas rapido que el IQ3_S base (20% en chat, 33% en codigo). En una RX 6600 XT este D8H es un 12% mas lento que el IQ3_S base, segun el autor. Sustituir la tabla PLE BF16 por la copia IQ4_NL de Unsloth (11,5 GB) mantiene la velocidad, aumenta ~2% la KL en contexto corto, no afecta en contexto largo y reduce ~29 GB de RAM.

## Requisitos de hardware

- VRAM: el primer shard (17,8 GB nominales en fichero) debe caber en GPU; el autor lo ejecuta en una GPU de 16 GB con este shard cargado y el segundo fuera de VRAM. Para contexto de 256k hay que anadir la cache KV, cuyo tamano no esta documentado en la informacion disponible.
- RAM del sistema: ~41 GB para la tabla PLE en BF16. Con la copia IQ4_NL (11,5 GB) el modelo cabe en una maquina de 64 GB; la copia Q8_0 (~21 GB) se situa entre ambas.
- GPU: Tesla P100 de 16 GB es el objetivo primario. El autor indica que en GPUs modernas con `dp4a` o tensor cores conviene usar el GSQ-RCO IQ3_S base o cuantizaciones superiores. No hay datos para A100, H100 ni RTX 4090.
- Consumer GPU: en una RX 6600 XT el D8H es un 12% mas lento que el IQ3_S base; no se indican requisitos de VRAM para esa tarjeta. No hay datos de otras GPU de consumo.
- Motores de despliegue: Strata (patch del autor, con kernel especifico para Q8_0 en Pascal) es el motor de referencia. El autor menciona comparaciones con llama.cpp (`llama-perplexity`), pero no confirma compatibilidad de los ficheros D8H con llama.cpp, vLLM, TGI o Ollama.
- Latencia y throughput: ~92 tokens/s en chat y ~114 tokens/s en codigo en P100; no hay medidas de latencia por token ni de time-to-first-token.

## Comparativa con modelos similares

No hay datos de benchmarks publicados que permitan comparar con modelos de la misma categoria. Las unicas referencias con datos son las cuantizaciones del mismo modelo base:

| Modelo | Parametros | Contexto | Rendimiento (P100, chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GSQ-RCO IQ3_S D8H P100) | 56,4B en total (~3B activos) | 256k | ~92 t/s | `other`, mixta por fichero | Repo de Plebestrian |
| GSQ-RCO IQ3_S (ISTA-DASLab) | 35B + PLE | 256k | ~79 t/s (base; un 20% menos en chat) | no disponible | Repo de ISTA-DASLab |
| Cuantizaciones de Uns loth (Q8_0/IQ4_NL) | 35B + PLE | 256k | no disponible | no disponible | `unsloth/Qwen4-35B-A3B-GGUF` |
| Qwen4-35B-A3B (base, BF16) | 35B | 256k | no disponible (no cabe en 16 GB) | no disponible | `Qwen/Qwen4-35B-A3B` |

## Limitaciones y advertencias

- Proyecto de aficionado: las mediciones se hicieron en una sola maquina y el codigo original (patch de Strata y scripts) no ha sido revisado linea por linea, segun el propio autor.
- Licencia `other` con esquema mixto por fichero: la reutilizacion comercial depende del fichero concreto y debe verificarse en `LICENSES/README.md`. La licencia del modelo base Qwen4-35B-A3B no figura en la informacion disponible.
- Necesita ambos shards: sin la tabla PLE de 41 GB en RAM el modelo no es utilizable; requiere ~41 GB de sistema (o 11,5 GB con la copia IQ4_NL).
- Riesgo de alucinacion no cuantificado: no hay evaluacion en conjunto estandar, ni mediciones sobre exactitud factual, codigo compilable o matematica.
- Idiomas: los metadatos no enumeran idiomas soportados; la evidencia se limita a una medicion de KL sobre cadenas de UI en seis idiomas, que no equivale a una evaluacion de calidad multilingue.
- Rendimiento especifico de Pascal: la ganancia es negativa en algunas GPU modernas (un 12% mas lento que el IQ3_S base en RX 6600 XT); no es una cuantizacion universal.
- Compatibilidad de motores no garantizada: el valor anade un motor especifico (Strata) con kernels propios; el uso en llama.cpp, vLLM, TGI u Ollama no esta documentado.
- La cifra de 56,4B parametros del Hub incluye el PLE y la capa MTP: quien dimensione infraestructura no debe confundirla con los 35B del modelo activo.
- Posible limitacion de la capa MTP: por si sola aporta poco a la ganancia de velocidad; la mayor parte proviene de las capas densas en Q8_0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF
- Licencias (ficheros): https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF/blob/main/LICENSES/README.md
- Motor Strata: https://github.com/Niko1221/Strata
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
