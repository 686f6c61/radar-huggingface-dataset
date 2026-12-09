# Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF es una cuantizacion hibrida del modelo Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Publicada por el usuario Plebestrian, esta variante combina los expertos pequenos en formato IQ3_S (procedentes de la cuantizacion GSQ-RCO de ISTA-DASLab) con las capas densas y la cabeza de salida en Q8_0 (tomadas de la cuantizacion de Unsloth), de ahi el sufijo "D8H" (dense/head en 8 bits).

El objetivo es concreto: maximizar el throughput en una GPU Tesla P100 de 16 GB, una tarjeta Pascal sin producto punto int8 por hardware (`dp4a`). En ese hardware, el cuello de botella no es el ancho de banda sino el desempaquetado aritmetico de los pesos cuantizados. Al sustituir las proyecciones densas y la cabeza por Q8_0, que tiene un kernel dedicado en el motor Strata, el autor reporta ~80 tokens/s en generacion corta y ~77 tokens/s con 83k tokens de contexto, con una calidad ligeramente superior a la del IQ3_S original.

El modelo base declara 35B de parametros con ~3B activos por token, aunque el repositorio muestra 56.376.690.560 parametros porque incluye una tabla de lookup n-gram de ~20B parametros (PLE) en un segundo shard que reside en RAM del sistema, no en VRAM. La licencia es Apache 2.0. El proyecto se declara explicitamente como trabajo en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas SSM (hibrida, segun nombres de tensores `ssm_out`, `ssm_a`) y decodificacion especulativa MTP |
| Parametros totales | 35B en el modelo base; 56.376.690.560 contados por Hugging Face (incluye tabla PLE de ~20B y capa MTP) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 256k tokens maximos; probado a 83k |
| Tipos de cuantizacion | IQ3_S (expertos), Q8_0 (proyecciones densas, cabeza de salida, `blk.2.ffn_down_exps` y capa MTP), BF16 (tabla PLE del shard 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards: 17,8 GB + 41 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que incorpora componentes de espacio de estados (SSM), a juzgar por los tensores `ssm_out` y `ssm_a` presentes en el checkpoint y por la mencion a "SSM" en la model card. La capa `blk.40` es una capa MTP (multi-token prediction) que se usa como drafter para decodificacion especulativa, actualizada por Qwen el 7 de diciembre. El modelo tiene 40 bloques mas la capa MTP, y una tabla de embedding por capa (PLE) de ~20B parametros que solo se consulta por filas.

Esta cuantizacion concreta no entrena nada: recombina tensores de dos fuentes. Los expertos y metadatos provienen del GSQ-RCO IQ3_S de ISTA-DASLab; las 74 proyecciones densas que no eran ya Q8_0 (`attn_qkv_gate`, `attn_q`, `attn_output`, `ssm_out`), la cabeza de salida (`output.weight`, antes Q6_K), la down projection de expertos de la capa 2 (`blk.2.ffn_down_exps`, antes IQ2_S) y la capa MTP (antes Q4_K) se sustituyen por copias byte a byte de los tensores Q8_0 de Unsloth. El autor verifico compatibilidad: nombres, formas y pesos de router coinciden; los tensores sin cuantizar son identicos salvo `ssm_a` (~1e-8 de redondeo); los tensores del mismo tipo son byte-identicos. No se aplico RLHF ni DPO adicional en esta variante.

La innovacion tecnica es el uso de kernels Pascal especificos para Q8_0 en el motor Strata, que evitan el coste de desempaquetado de los k-quants e i-quants en hardware sin `dp4a`. El resultado es un intercambio deliberado: se reduce la cache de expertos (6.477 slots frente a 8.723) y baja el procesamiento de prompts cortos (~99 t/s frente a ~129), a cambio de mas velocidad de generacion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (probado a 83k tokens, maximo 256k).
- Generacion y edicion de codigo: el autor reporta 100-110 t/s escribiendo codigo, el escenario donde mas se beneficia la variante D8H.
- Razonamiento de varios pasos y agentes: el modelo base es un MoE de la familia Qwen4, pero la model card no detalla capacidades de tool calling ni function calling.
- Decodificacion especulativa mediante la capa MTP incluida (`--spec 2` o `--spec 4 --spec-min-p 0.7`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local sobre GPU Pascal: con 100-110 t/s escribiendo codigo y soporte de edicion de archivos de 30k tokens a 87 t/s, es adecuado para autocompletado y edicion de codigo en un equipo con una P100 de 16 GB, sin depender de la nube.
- Edicion de archivos grandes de codigo: el contexto de 256k y el rendimiento sostenido a 83k tokens (~77 t/s) permiten cargar un modulo completo y aplicar refactorizaciones con contexto suficiente.
- Despliegue en hardware legacy: organizaciones con servidores P100 en desuso pueden servir un MoE de 35B a velocidades interactivas gracias a los kernels Q8_0 de Strata, evitando el coste de GPU nuevas.
- Chat conversacional de contexto largo: la ventana de 256k permite mantener conversaciones con historial extenso o documentos largos adjuntos, con decodificacion especulativa que mantiene la latencia baja.
- Experimentacion con cuantizacion hibrida: sirve como referencia reproducible para investigar la mezcla de tipos de cuantizacion (IQ3_S + Q8_0) y su impacto en KLD y velocidad sobre hardware sin `dp4a`.
- Procesamiento por lotes en RAM abundante: el shard PLE de 41 GB reside en RAM del sistema, por lo que el modelo encaja en escenarios con 128 GB de RAM y una unica GPU de 16 GB, util para pipelines de generacion en segundo plano.

## Benchmarks y rendimiento

Calidad medida con `llama-perplexity --kl-divergence` (40 x 512 tokens de prosa inglesa y C++) frente al Q8_0 completo de Unsloth:

| Modelo | KLD media | Percentil 99 | Mismo token top | PPL vs Q8_0 |
|---|---|---|---|---|
| GSQ-RCO IQ3_S | 0,0796 | 0,945 | 88,8% | +0,9% |
| Este modelo (D8H) | 0,0764 | 0,920 | 89,3% | +0,7% |
| GSQ-RCO Q2_K_XL (referencia) | 0,1216 | 1,287 | 87,1% | +1,8% |

Velocidad en Tesla P100-PCIE-16GB, Xeon E5-2696 v2, 128 GB RAM, contexto 256k, KV cache int8, 256 tokens a temperatura 0, `--spec 2`:

| Metrica | GSQ-RCO IQ3_S | Este modelo |
|---|---|---|
| Generacion, prompt corto | ~67 t/s | ~80 t/s |
| Procesamiento de prompt, 83k tokens | ~768 t/s | ~750 t/s |
| Generacion a 83k de profundidad | ~65 t/s | ~77 t/s |
| Procesamiento de prompt corto | ~129 t/s | ~99 t/s |

Segunda prueba a temperatura 0,6, top-p 0,95, top-k 20, limite de 150 W, dos rondas:

| t/s | Chat | Codigo nuevo | Edicion de archivo de 30k |
|---|---|---|---|
| IQ3_S, `--spec 2` | 70 | 74 | 69 |
| IQ3_S, `--spec 4 --spec-min-p 0.7` | 63 | 72 | 71 |
| Este modelo, `--spec 2` | 77 (+11%) | 87 (+18%) | 87 (+25%) |

## Requisitos de hardware

- VRAM: ~16 GB para el primer shard (17,8 GB en disco) en una P100 de 16 GB; la cache de expertos ocupa 6.477 slots.
- RAM del sistema: ~41 GB para el segundo shard (tabla PLE en BF16); el autor indica que una copia Q8_0 la reduciria a ~21 GB.
- GPU probada: Tesla P100-PCIE-16GB. El motor Strata tiene kernels Pascal dedicados para Q8_0; el rendimiento en otras arquitecturas no esta documentado en la model card.
- GPU consumer: no hay datos de compatibilidad con RTX 4090 u otras; el diseno esta optimizado para Pascal sin `dp4a`.
- Despliegue: motor Strata (https://github.com/Niko1221/Strata). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput: ~80 t/s en generacion corta, ~77 t/s a 83k de contexto, 100-110 t/s escribiendo codigo; procesamiento de prompt ~750 t/s a 83k y ~99 t/s en prompts cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD vs Q8_0) | Velocidad (P100) | Licencia |
|---|---|---|---|---|---|
| Este modelo (D8H) | 35B (3B activos) | 256k | 0,0764 | ~80 t/s | Apache 2.0 |
| GSQ-RCO IQ3_S (origen) | 35B (3B activos) | 256k | 0,0796 | ~67 t/s | Apache 2.0 |
| GSQ-RCO Q2_K_XL | 35B (3B activos) | 256k | 0,1216 | no disponible | Apache 2.0 |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Trabajo en curso: el autor advierte que las cifras pueden cambiar y que quedan capas BF16 pendientes de migrar a Q8_0.
- Solo probado en Tesla P100 con el motor Strata; el rendimiento en otras GPU o motores de inferencia es desconocido.
- Requiere ambos shards: el segundo (41 GB) debe residir en RAM del sistema, lo que exige ~64 GB de RAM o mas en la practica.
- Procesamiento de prompts cortos mas lento que el IQ3_S original (~99 t/s frente a ~129) y cache de expertos un 25% menor.
- Mezcla de cuantizaciones de dos fuentes distintas: aunque el autor verifico compatibilidad byte a byte, es una practica no estandar que puede complicar la reproducibilidad.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser una cuantizacion de 3 bits en los expertos, la degradacion frente al BF16 original existe (KLD 0,0764), aunque es menor que en Q2_K_XL.
- Idiomas soportados no declarados; la evaluacion de calidad se hizo solo con prosa inglesa y C++.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de origen: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizacion Q8_0 de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
