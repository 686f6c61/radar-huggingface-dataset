# NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-IQ4R-V4-BF16ngram-DFlash2-R9700

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-IQ4R-V4-BF16ngram-DFlash2-R9700 es una cuantizacion de inferencia de un modelo Mixture-of-Experts (MoE) de 35.000 millones de parametros totales, publicada por el usuario NeuralNotwerk el 7 de diciembre de 2026 y actualizada el 25 de diciembre de 2026. Se deriva del checkpoint OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2 (al que se anade el drafter de difusion por bloques RadixArk/Qwen4-35B-A3B-Dflash2) y se empaqueta en el formato `.rad` del motor Radiance (2.5.0+).

El objetivo es ejecutar el modelo sobre hardware AMD ROCm (una o dos tarjetas Radeon AI PRO R9700, arquitectura gfx1201/RDNA4) con el tronco cuantizado en IQ4R-V4, los expertos en 4 bits y la tabla n-gram (engram) mantenida en BF16 en RAM del host. Se ofrecen tres variantes segun el ancho de bits de atencion (8 bits o 5 bits) y la precision de la tabla n-gram (BF16 frente a E4M3), con una longitud de contexto declarada de 524.288 tokens.

La relevancia practica reside en hacer caber un MoE de 35B activando solo 3B por token en una o dos GPU de consumo profesional con ROCm, con decodificacion especulativa integrada (DFlash2) y divergencia KL cuantificada respecto al BF16 original (0,0318-0,0326 de KL medio). La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes DeltaNet (hibrido, segun los tensores `attn_qg` y `ssm_inz`), mas drafter de difusion por bloques DFlash2 |
| Parametros totales | 35B (segun el nombre; cifra exacta no disponible) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 524.288 tokens (`--max-ctx 524288 --max-tok 4096`) |
| Tipos de cuantizacion | IQ4R-V4: expertos en 4 bits, int8 en K/V/output/shared expert/lm_head; `attn_qg` y `ssm_inz` en int8 (variantes `attn8`) o 5 bits GPTQ trellis (variante upstream); tabla n-gram en BF16 o E4M3 |
| Idiomas soportados | no disponibles (la evaluacion KL incluye prompts en ingles, chino, aleman, codigo, SQL, matematicas y JSON) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (formato propio de Radiance); el repo ocupa 170,0 GB en total |
| Libreria | radiance (2.5.0+) |
| Hardware objetivo | AMD Radeon AI PRO R9700 (gfx1201/RDNA4), 1 o 2 tarjetas (ROCm) |

Tamanos de los tres ficheros publicados:

| Fichero | Atencion q/gate + entrada DeltaNet | Tabla n-gram | Tamano | RAM del host para tabla | KL medio vs BF16 (corpus grande) | Chat thinking-off, TP2 |
|---|---|---|---:|---:|---:|---:|
| `...-iq4r-v4-attn8-bf16ngram-df2.rad` | 8 bits (int8) | BF16 | 59,3 GiB | ~38 GiB | 0,0318 | ~309 tok/s |
| `...-iq4r-v4-bf16ngram-df2.rad` | 5 bits GPTQ trellis | BF16 | 58,9 GiB | ~38 GiB | 0,0326 | ~329-344 tok/s |
| `...-iq4r-v4-attn8-e4m3ngram-df2.rad` | 8 bits (int8) | E4M3 (8 bits) | 40,2 GiB | ~19 GiB | 0,0325 | similar a attn8 |

## Arquitectura y entrenamiento

Se trata de un MoE hibrido: el tronco combina bloques de atencion con proyecciones DeltaNet (los tensores `attn_qg` y `ssm_inz`, los dos de mayor amplitud en la receta original, se cuantizan a 5 bits en la variante upstream y a int8 en las variantes `attn8`). Los pesos de los expertos estan en 4 bits; K/V, salida, experto compartido y `lm_head` en int8. Se anade el drafter DFlash2 de RadixArk, un modelo de difusion por bloques para decodificacion especulativa con `draft-window: adaptive`. La tabla n-gram (engram) se mantiene en BF16 y reside en RAM fijada (pinned) del host, no en VRAM, lo que consume unos 38 GiB de memoria de sistema en lugar de ~19 GiB cuando se comprime a E4M3.

No se dispone de datos de entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada: el repositorio solo describe la conversion a Radiance del checkpoint Heretic-v2, cuyo calibrado GPTQ se realizo sobre las activaciones del propio checkpoint y no sobre las del modelo stock. Las comparativas de precision se midieron con los modos `kld-record`/`kld-ref` del motor frente al contenedor BF16 de referencia: en un corpus de 4.933 posiciones y 44 documentos, KL medio 0,0262, mediana 0,0115, p99 0,241, acuerdo top-1 del 92,5 % y perplejidad 8,103 frente a 8,086 (x1,002). En el corpus grande (138.688 posiciones, 470 documentos), la variante `attn8` reduce el KL medio un 2,4 % respecto a la de 5 bits (IC bootstrap pareado del 95 % de -0,00117 a -0,00044, significativo), con acuerdo top-1 del 92,60 % frente al 92,52 % y peor 0,01 % de posiciones con KL 2,78 frente a 3,17.

## Capacidades

- Generacion de texto en modo chat multilingue: la evaluacion KL usa prompts en ingles, chino y aleman, pero no se declara la lista completa de idiomas soportados.
- Razonamiento y matematicas: GSM8K con 5-shot alcanza 85,6 % ± 2,2 (flexible-extract) y 87,6 % ± 2,1 (strict-match).
- Generacion de codigo, consultas SQL y salida en JSON: presentes en los conjuntos de evaluacion de KL.
- Modo thinking activable o desactivable (etiquetas think del modelo base); la velocidad cambia entre ambos modos (198 frente a 234 tok/s en TP1).
- Salida estructurada mediante `response_format: json_schema` (medida a 215 tok/s en TP1 y 297 tok/s en TP2).
- Capacidad de vision verificada en comprobacion puntual (describio correctamente un cuadrado rojo y un circulo azul).
- Decodificacion especulativa con DFlash2 (`draft-window: adaptive`) para acelerar la generacion.
- Comportamiento "uncensored/heretic" heredado del checkpoint base: el autor indica que se mantiene sin cambios tras la cuantizacion.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada de conversaciones largas: la ventana declarada de 524.288 tokens permite mantener historiales extensos y documentacion de soporte en el mismo contexto, con modo thinking desactivado para reducir latencia (234 tok/s en una R9700, 329 tok/s en dos).
- Servicio de generacion con salida estructurada: `response_format: json_schema` a 215-297 tok/s lo hace util para extraccion de entidades y respuesta en JSON dentro de APIs internas.
- Investigacion sobre modelos sin censura en entornos controlados: el checkpoint conserva el comportamiento Heretic/uncensored para estudios de robustez, red teaming y evaluacion de sesgos, siempre que se aplique filtrado en capa de aplicacion.
- Evaluacion de bajo coste de un MoE de 35B: activando 3B parametros por token, cabe en una o dos GPU profesionales R9700 con ROCm, lo que permite experimentar con arquitecturas MoE sin clúster.
- Razonamiento matematico y resolución de problemas en lote: el rendimiento en GSM8K (87,6 % strict-match) dentro de la precision de la variante block-FP8 sugiere viabilidad para pipelines de evaluación offline con modo thinking.
- Generacion de codigo y consultas SQL bajo contexto largo: al forzar codigo y SQL en el conjunto de evaluacion KL y mantener 524K de contexto, encaja en tareas de reescritura y analisis sobre repositorios o esquemas grandes.
- Desarrollo de decodificacion especulativa: el paquete incluye DFlash2 y configuraciones TP1/TP2, sirviendo como banco de pruebas para medir ganancias entre drafter y cuantizacion.
- Sistemas con memoria de host limitada: la variante `attn8-e4m3ngram-df2` (40,2 GiB de disco, ~19 GiB de RAM para la tabla n-gram) permite desplegar cuando no se dispone de ~40 GiB por instancia, con una perdida de precision acotada (KL medio 0,0325).

## Benchmarks y rendimiento

KL divergence frente al contenedor BF16 del propio checkpoint (4.933 posiciones, 44 documentos, 24 prompts cortos y 20 conversaciones held-out de `no_robots`):

| Metrica | Valor |
|---|---:|
| KL medio | 0,0262 |
| KL mediana | 0,0115 |
| KL p99 | 0,241 |
| Acuerdo top-1 con BF16 | 92,5 % |
| Perplejidad vs BF16 | 8,103 vs 8,086 (x1,002) |

GSM8K (lm-eval 0.4.11, `local-completions`, 5-shot, 250 problemas):

| | flexible-extract | strict-match |
|---|---:|---:|
| Esta build (Radiance, TP2) | 85,6 % ± 2,2 | 87,6 % ± 2,1 |
| Heretic-v2 block-FP8 (vLLM, TP2) | 86,4 % ± 2,2 | 87,2 % ± 2,1 |

Velocidad (Radiance 2.5.0, KV int8, DFlash2 `draft-window: adaptive`, cuatro prompts, 1.000 tokens generados, temperatura 0,7):

| Modo | TP1 (una R9700) | TP2 (dos R9700) |
|---|---:|---:|
| thinking on | 198 tok/s | 285 tok/s |
| thinking off | 234 tok/s | 329 tok/s |
| `response_format: json_schema` | 215 tok/s | 297 tok/s |

Decodificacion agregada en TP2 con contexto 16 (c16) y 200 tokens: 1514-1534 tok/s (medido en la variante de tabla n-gram E4M3). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM: no se detalla un valor exacto, pero el fichero de pesos ocupa 58,9-59,3 GiB (variantes BF16) o 40,2 GiB (E4M3); los expertos en 4 bits y el resto int8 estan cuantizados como para caber en una o dos R9700 (32 GB cada una en el caso de la Radeon AI PRO R9700), y el autor probo TP1 y TP2.
- RAM del host: ~38 GiB por instancia con tabla n-gram BF16; ~19 GiB con la variante E4M3.
- GPU objetivo: AMD Radeon AI PRO R9700 (gfx1201, RDNA4), una o dos tarjetas; no se declara soporte para NVIDIA en la informacion.
- Encaje en GPU de consumo: orientado a gama profesional R9700, no a RTX 4090 (la tarjeta y la pila ROCm son el objetivo principal).
- Despliegue: motor Radiance 2.5.0+ (`stilldeadcode/radiance`), con configuraciones `configs/heretic-v2-iq4r-attn8-e4m3ngram-df2-tp{1,2}.radiance.yaml` y recetas en `recipes/`. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI; vLLM solo aparece como referencia para el block-FP8 original.
- Latencia y throughput: 198-344 tok/s en chat en funcion de modo y TP; 1514-1534 tok/s en decodificacion agregada TP2 c16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (IQ4R-V4, Radiance, TP2) | 35B totales / 3B activos | 524.288 | GSM8K strict 87,6 % ± 2,1; KL 0,0318-0,0326 | Apache-2.0 | Hugging Face, formato `.rad`, ROCm/R9700 |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2 | 35B totales / 3B activos | no disponible | GSM8K strict 87,2 % ± 2,1 en block-FP8 | no disponible en la ficha | Hugging Face, vLLM |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | drafter de difusion por bloques, sin cifras propias | no disponible en la ficha | Hugging Face |
| Otros MoE de ~35B en cuantizacion 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo "uncensored/heretic": la eliminacion de restricciones de alineamiento incrementa el riesgo de contenido inapropiado, sesgos y respuestas daninas; requiere filtrado y politicas de uso en cualquier entorno de produccion.
- Riesgo de alucinacion: no se reportan metricas de factualidad; como todo modelo de 35B activando 3B con cuantizacion de 4 bits en expertos, puede degradar precision en dominios especializados.
- Precision cuantizada: la variante E4M3 de la tabla n-gram renuncia a precision medible (KL medio 0,03250 frente a 0,03184; acuerdo top-1 92,56 % frente a 92,60 %) y las variantes `attn8` cuestan un 3-6 % de velocidad de decodificacion.
- Consumo de memoria de sistema: la tabla n-gram BF16 exige ~38 GiB de RAM del host por instancia; sin eso hay que usar la variante de menor precision.
- Licencia Apache-2.0, pero el modelo base Heretic-v2, el drafter DFlash2 y la cadena de derivacion deben verificarse; el autor no documenta la licencia del checkpoint base ni las condiciones del calibrado GPTQ. No se garantiza uso comercial del comportamiento "uncensored" bajo la legislacion local.
- Idiomas: no se declara lista oficial; la evaluacion KL usa ingles, chino y aleman, por lo que el rendimiento en castellano no esta acreditado.
- Soporte de hardware limitado a ROCm/RDNA4 (R9700) en la documentacion; el formato `.rad` no es trasladable a vLLM/llama.cpp sin reconversion.
- El repositorio Radiance upstream en Codeberg esta inaccesible (a diciembre de 2026); los enlaces apuntan a una copia no oficial de NeuralNotwerk, lo que introduce riesgos de mantenimiento y reproducibilidad.
- No se publican datos de tool calling, function calling ni agentes; las afirmaciones de capacidades agenticas no estan respaldadas por la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-IQ4R-V4-BF16ngram-DFlash2-R9700
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Copia no oficial de Radiance: https://github.com/NeuralNotwerk/StillDeadcode-Radiance
- Repositorio upstream de Radiance (inaccesible a diciembre de 2026): https://codeberg.org/StillDeadcode/radiance
