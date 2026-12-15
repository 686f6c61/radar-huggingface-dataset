# Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF es una cuantizacion hibrida del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) publicada por el usuario Plebestrian, orientada especificamente a GPUs Pascal como la Tesla P100 de 16 GB. La propuesta combina los expertos en IQ3_S (la mayor parte del modelo, que debe caber en VRAM) con las capas densas y la cabeza de salida en Q8_0 tomadas de la cuantizacion de Unsloth, aprovechando que el motor Strata dispone de un kernel Pascal dedicado para Q8_0.

El resultado, segun el autor, es de aproximadamente 92 tokens/s en chat y 114 tokens/s generando codigo sobre una unica Tesla P100 de 16 GB con contexto de 256k, un 22% mas rapido que la cuantizacion GSQ-RCO IQ3_S de partida y con calidad ligeramente superior (menor divergencia KL frente al Q8_0 completo). El repo ocupa 58,8 GB en dos shards: el modelo (~17,8 GB) y una tabla de embeddings por capa (PLE) en BF16 de ~41 GB que permanece en RAM del sistema.

Es un proyecto de aficionado, con mediciones realizadas en una sola maquina y codigo en su mayoria generado con asistencia de IA y no revisado linea a linea. Su relevancia radica en demostrar que un MoE de 35B con contexto de 256k puede ejecutarse a velocidades interactivas en hardware Pascal sin dp4a, mediante una mezcla deliberada de tipos de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con capas SSM segun los tensores `ssm_out` y `ssm_a` citados) |
| Parametros totales | 56.376.690.560 en el Hub (incluye ~35B del modelo, ~20B de tabla PLE y capa MTP); ~3B activos por token |
| Parametros activos | ~3B |
| Longitud de contexto | 256k |
| Tipos de cuantizacion | IQ3_S (expertos), Q8_0 (capas densas, cabeza de salida, proyeccion down de capa 2, capa MTP), BF16 (tabla PLE) |
| Idiomas soportados | no disponible (la evaluacion de calidad incluye aleman, frances, espanol, ruso, chino y japones) |
| Licencia | other / mixed-per-file (ver LICENSES/README.md en el repo) |
| Formato de pesos | GGUF (dos shards: 17,8 GB + 41 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE de Qwen con aproximadamente 35B de parametros totales y unos 3B activos por token. Los tensores citados en la model card (`attn_qkv_gate`, `attn_q`, `attn_output`, `ssm_out`, `ssm_a`) indican una arquitectura hibrida que combina atencion con capas de tipo SSM. Incluye una capa MTP (multi-token prediction, `blk.40`) para decodificacion especulativa y una tabla de embeddings por capa (PLE, per-layer token embedding) de unos 20B de parametros que solo realiza busquedas por fila y permanece en RAM.

Esta cuantizacion no implica reentrenamiento: es una mezcla byte a byte de tensores de dos cuantizaciones del mismo modelo base (GSQ-RCO IQ3_S de ISTA-DASLab y Q8_0 de Unsloth). El autor verifico que nombres, formas y pesos de router coinciden, que los tensores sin cuantizar son identicos salvo `ssm_a` (diferencia de redondeo ~1e-8) y que la brecha entre tipos distintos corresponde al redondeo propio de GSQ (coseno 0.966-0.9998). La idea tecnica es sustituir las capas densas y la cabeza de salida por Q8_0 para aprovechar el kernel Pascal de Strata, ya que la P100 carece de `dp4a` y el cuello de botella es el desempaquetado de pesos, no el ancho de banda de memoria.

## Capacidades

- Generacion de texto conversacional en contexto de hasta 256k tokens.
- Generacion de codigo (el autor reporta 114 tokens/s escribiendo codigo en P100).
- Razonamiento multi-turno y conversaciones largas gracias a la ventana de 256k.
- Capacidades multilingues (evaluadas en aleman, frances, espanol, ruso, chino y japones, aunque el soporte oficial no esta declarado).
- Decodificacion especulativa mediante capa MTP incluida en el propio GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia en hardware Pascal heredado: despliegue de un MoE de 35B con contexto de 256k en una Tesla P100 de 16 GB usando el motor Strata, aprovechando el kernel Q8_0 para las capas densas y manteniendo la tabla PLE en RAM del sistema (~41 GB).
- Asistente de programacion local: generacion de codigo a ~114 tokens/s en P100, adecuado para autocompletado y refactorizacion en entornos sin GPU moderna.
- Chat conversacional de contexto largo: la ventana de 256k permite mantener conversaciones extensas o procesar documentos largos; el autor reporta ~92 tokens/s en chat.
- Procesamiento de repositorios completos: con 256k de contexto se pueden analizar archivos fuente extensos o multiples ficheros en una sola pasada, util para revision de codigo y documentacion tecnica.
- Evaluacion de cuantizaciones: el repo sirve como referencia para estudiar el impacto de mezclar IQ3_S y Q8_0 en calidad (divergencia KL) y velocidad en GPUs sin dp4a.
- Prototipado de decodificacion especulativa: incluye la capa MTP en Q8_0, util para experimentar con speculative decoding en llama.cpp o Strata.
- Despliegue en maquinas de 64 GB de RAM: sustituyendo la tabla PLE BF16 por la copia IQ4_NL de Unsloth (~11,5 GB) el modelo cabe en un equipo de 64 GB con velocidad similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de divergencia KL frente al Q8_0 completo de Unsloth con `llama-perplexity --kl-divergence`, sobre textos locales (documentacion, codigo C++, codigo Python y cadenas de UI multilingues):

Contexto corto (ventanas de 512 tokens, 32 por dominio):

| Modelo | Prosa | C++ | Python | Multilingue | Media | Mismo token top |
|---|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 0.0633 | 0.1089 | 0.1262 | 0.0832 | 0.0954 | 91.6% |
| Este modelo | 0.0602 | 0.1049 | 0.1241 | 0.0779 | 0.0918 | 91.7% |

Contexto largo (ventanas de 32k tokens, al menos 16k de contexto por token evaluado):

| Modelo | Codigo | Prosa | Media | Mismo token top |
|---|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 0.0413 | 0.0655 | 0.0534 | 92.4% |
| Este modelo | 0.0398 | 0.0625 | 0.0512 | 92.5% |

El modelo queda aproximadamente un 4% mas cerca del Q8_0 en todos los dominios y a ambos niveles de contexto. En velocidad, el autor reporta ~92 tokens/s en chat y ~114 tokens/s en codigo sobre una Tesla P100 de 16 GB, un 22% mas rapido que GSQ-RCO IQ3_S (20% en chat, 33% en codigo).

## Requisitos de hardware

- VRAM: 16 GB suficientes para el primer shard (17,8 GB en disco; el autor lo ejecuta en una P100 de 16 GB). El segundo shard (tabla PLE BF16, ~41 GB) permanece en RAM del sistema.
- RAM del sistema: ~41 GB para la tabla PLE en BF16; ~11,5 GB si se usa la copia IQ4_NL de Unsloth (permite equipos de 64 GB de RAM).
- GPU recomendadas: Tesla P100 de 16 GB (objetivo principal). En GPUs con `dp4a` o tensor cores el autor recomienda usar GSQ-RCO IQ3_S base o cuantizaciones superiores.
- GPU de consumo: no disponible; el modelo esta optimizado para Pascal, no para RTX consumer.
- Despliegue: motor Strata (con kernel Pascal para Q8_0); tambien compatible con llama.cpp segun las mediciones KL. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: ~92 tokens/s en chat y ~114 tokens/s en codigo en P100; el autor indica que bajar el reloj de la GPU un tercio reduce la velocidad un 28%, lo que confirma que el cuello de botella es computo de desempaquetado, no memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL media corto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (D8H-P100) | ~35B MoE (~3B activos) + PLE ~20B | 256k | 0.0918 | other / mixed-per-file | GGUF en HF |
| GSQ-RCO IQ3_S (ISTA-DASLab) | ~35B MoE + PLE | 256k | 0.0954 | no disponible | GGUF en HF |
| Q8_0 completo (Unsloth) | ~35B MoE + PLE | 256k | referencia (0) | no disponible | GGUF en HF |

El modelo base Qwen4-35B-A3B de Qwen es la referencia comun; no se dispone de datos de benchmarks estandar para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Proyecto de aficionado: las mediciones se hicieron en una sola maquina y el codigo original (parche de Strata y scripts) fue generado en gran parte con asistencia de IA y no revisado linea a linea.
- Licencia mixta por fichero (`mixed-per-file`): es necesario revisar `LICENSES/README.md` antes de cualquier uso comercial; no se detallan restricciones concretas en la informacion disponible.
- Requiere el motor Strata para el rendimiento anunciado; en llama.cpp u otros motores el comportamiento puede diferir.
- En GPUs con `dp4a` o tensor cores el autor recomienda no usar esta cuantizacion y optar por GSQ-RCO IQ3_S base o superior.
- La tabla PLE en BF16 exige ~41 GB de RAM del sistema; sin ella (usando IQ4_NL) se introduce ~2% mas de divergencia KL en contexto corto.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo, requiere validacion en produccion.
- Idiomas oficialmente soportados: no disponibles; la evaluacion multilingue es empirica y no garantiza cobertura completa.
- No se han publicado resultados en benchmarks estandar, por lo que la comparacion con otros modelos se limita a divergencia KL frente al Q8_0 del mismo modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF
- Licencias: https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF/blob/main/LICENSES/README.md
- Motor Strata: https://github.com/Niko1221/Strata
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizacion Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
