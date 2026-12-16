# oneiron-dev/Ornith-1.5-9B-DFlash2-GGUF

## Resumen
Ornith-1.5-9B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa, publicado por oneiron-dev y cuantizado en formato GGUF para su uso con llama.cpp. No es un modelo generativo completo, sino un drafter de 6 capas y 8 taps de atencion sobre el modelo objetivo ornith-ai/Ornith-1.5-9B, disenado para acelerar la inferencia del target mediante propuestas de tokens en paralelo con `block_size=16`.

El modelo se inicializa a partir de ornith-ai/Ornith-1.5-9B-DFlash y se adapta sobre rollouts on-policy en BF16 completo con alineamiento causal estricto, destilacion KL dispersa top-64 y destilacion de selector de candidatos por pares. La variante destacada incorpora VocaTrim, un recorte del head de borrador a 98.304 tokens que reduce el coste de verificacion y eleva el throughput de decodificacion de 142,28 a 321,06 tok/s sobre una RTX 4090, un 2,257x respecto al modelo base sin drafter.

Su relevancia actual radica en que permite acelerar la inferencia de un modelo de 9B en GPUs de consumo con llama.cpp upstream sin parches de motor ni cambios en el cliente, usando unicamente los flags `-md` y `--spec-type draft-dflash2`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Draft model tipo DFlash2 para decodificacion especulativa (6 capas, 8 target taps, block_size=16) |
| Parametros totales | 1.470.621.184 segun metadatos del Hub (nota: discrepancia con el nombre "9B", que corresponde al modelo objetivo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo objetivo; el ejemplo usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M, Q4_0-mix, Q8_0 (cuerpo); head `d2t` en Q4_0 con recorte VocaTrim a 98K o 131K tokens |
| Idiomas soportados | en |
| Licencia | mit |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo es un drafter de decodificacion especulativa DFlash2 con `block_size=16`, 6 capas y 8 target taps sobre el modelo objetivo Ornith-1.5-9B. Se inicializa (warm-start) desde ornith-ai/Ornith-1.5-9B-DFlash y se adapta en BF16 completo sobre rollouts on-policy con alineamiento causal estricto de contexto. El entrenamiento emplea destilacion KL dispersa top-64 y destilacion de selector de candidatos por pares, seguida de exportacion con cuantizaciones de vocabulario completo y heads de borrador recortados mediante `d2t` estandar de llama.cpp.

La innovacion principal es VocaTrim: el head del drafter se recorta a 98.304 tokens (frente al vocabulario completo de 248.320), lo que reduce el coste de propuesta y verificacion manteniendo una tasa de aceptacion alta (3,64 tokens aceptados por paso en la variante ganadora). El drafter propone hasta 6 tokens en paralelo que el modelo objetivo verifica en una sola pasada. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades
- Generacion de tokens candidatos para decodificacion especulativa sobre Ornith-1.5-9B (no es un modelo generativo autonomo).
- Aceleracion de inferencia en llama.cpp upstream con los flags `-md` y `--spec-type draft-dflash2`.
- Soporte de muestreo greedy y probabilistico (`--spec-draft-sampling probabilistic`).
- Compatibilidad con KV cache cuantizada `q8_0` y flash attention (`-fa on`).
- Capacidad multilingue limitada al ingles (tag `en`).
- No soporta tool calling, agentes ni vision por si mismo; esas capacidades residen en el modelo objetivo.

## Casos de uso
- Servicio de chat de baja latencia en produccion: desplegar llama-server con el target Ornith-1.5-9B-Q4_K_M y este drafter permite pasar de 142,28 a 321,06 tok/s en una RTX 4090, adecuado para atencion al cliente interactiva donde la latencia percibida es critica.
- Generacion de codigo asistida en IDE: la categoria coding alcanza 362,19 tok/s (2,543x sobre el target sin drafter) con 4,12 tokens aceptados por paso, lo que reduce el tiempo de respuesta en autocompletado y generacion de funciones.
- Extraccion estructurada de datos: la categoria extraction logra 444,00 tok/s (3,124x) y 5,19 tokens aceptados por paso, optimo para pipelines de parsing de documentos y conversion a JSON.
- Razonamiento matematico por lotes: math alcanza 417,53 tok/s (2,935x) con 4,80 tokens aceptados, util para evaluaciones offline o generacion masiva de soluciones.
- Evaluacion comparativa de modelos: permite correr suites tipo MT-Bench con mayor throughput sin cambiar el modelo objetivo, acelerando iteraciones de investigacion sobre prompts y parametros de muestreo.
- Despliegue en estaciones de trabajo con GPU de consumo: el peak VRAM combinado es de 7.876 MiB con target Q4_K_M, drafter ganador y KV cache q8_0, lo que cabe en una RTX 4090 de 24 GB con margen amplio.
- Integracion en pipelines CI/CD de generacion de texto: al no requerir parches de motor ni cambios en el cliente, se puede anadir el drafter a un servidor llama.cpp existente cambiando solo la linea de comandos.

## Benchmarks y rendimiento
Evaluacion en run `NE-428-ornith15-9b-v2-colab-eval-r3` sobre 80 prompts de MT-Bench en 8 categorias balanceadas, decodificacion greedy, un solo usuario, KV cache `q8_0`, RTX 4090, llama.cpp upstream, `--spec-draft-n-max 6`.

| Arm | Weighted tok/s | vs Plain | vs DFlash v1 | Live acc. len | Peak VRAM (MiB) |
|---|---:|---:|---:|---:|---:|
| Plain target (dos cold runs) | 142,28 | baseline | — | — | — |
| `ngram-mod` | 143,90 | 1,011x | — | — | — |
| DFlash v1 Q4_K_M | 305,12 | 2,144x | baseline | 4,07 | — |
| DFlash2 Q8_0 (full vocab) | 289,65 | 2,036x | 0,949x | 4,15 | 8544 |
| DFlash2 Q4_K_M (full vocab) | 299,27 | 2,103x | 0,981x | 4,11 | 7868 |
| DFlash2 Q4_0-mix (full vocab) | 295,31 | 2,076x | 0,968x | 4,10 | 7928 |
| DFlash2 Q4_0-mix VocaTrim d2t-98K | 321,06 | 2,257x | 1,052x | 3,64 | 7876 |
| DFlash2 Q4_K_M VocaTrim d2t-98K | 320,58 | 2,253x | 1,051x | 3,66 | 7816 |
| DFlash2 Q4_0-mix VocaTrim d2t-131K | 318,25 | 2,237x | 1,043x | 3,64 | 8012 |
| DFlash2 Q4_K_M VocaTrim d2t-131K | 319,61 | 2,246x | 1,048x | 3,66 | 7952 |
| DFlash2 Q8_0 VocaTrim d2t-98K | 305,18 | 2,145x | 1,000x | 3,65 | 8492 |

Desglose por categoria para la variante ganadora (DFlash2 Q4_0-mix VocaTrim d2t-98K):

| Categoria | Weighted tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| coding | 362,19 | 2,543x | 4,12 |
| extraction | 444,00 | 3,124x | 5,19 |
| humanities | 259,82 | 1,826x | 2,91 |
| math | 417,53 | 2,935x | 4,80 |
| reasoning | 323,00 | 2,267x | 3,65 |
| roleplay | 273,62 | 1,924x | 3,10 |
| stem | 298,46 | 2,098x | 3,36 |
| writing | 280,98 | 1,976x | 3,15 |

Muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=20`, 16 prompts): target plano 142,27 tok/s; draft greedy 273,87 tok/s (1,925x, 3,09 tokens aceptados); draft probabilistico 298,29 tok/s (2,097x, 3,39 tokens aceptados). Cero divergencias greedy de margen amplio en todos los brazos.

## Requisitos de hardware
- VRAM del drafter solo: 1.094.444.800 bytes (Q4_K_M d2t-98K) a 1.170.204.416 bytes (Q4_K_M d2t-131K) en disco; en GPU el overhead medido es de 2.346 MiB.
- Peak VRAM combinado con target Q4_K_M, drafter ganador y KV cache q8_0: 7.876 MiB (target solo: 5.530 MiB).
- GPU recomendadas: RTX 4090 (medido); cabe en cualquier GPU consumer con al menos 8 GB de VRAM libre para el conjunto target+drafter, como RTX 4080, 4070 Ti o 3080.
- Opciones de despliegue: llama.cpp upstream con `--spec-type draft-dflash2` (llama-server o llama-cli). No requiere parches de motor ni cambios de cliente.
- Flags de ejemplo: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dflash2 --spec-draft-n-max 6 --spec-draft-p-min 0`.
- Throughput medido: 321,06 tok/s en RTX 4090 con target Q4_K_M, drafter Q4_0-mix VocaTrim d2t-98K, greedy, MT-Bench 80.

## Comparativa con modelos similares
| Modelo | Tipo | Tamano | Throughput en RTX 4090 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-DFlash2-GGUF (este) | Draft DFlash2, GGUF | 1,47B (metadatos) | 321,06 tok/s (mejor variante) | MIT | Hugging Face, llama.cpp upstream |
| DFlash v1 Q4_K_M (aminya/Ornith-1.5-9B-DFlash-GGUF) | Draft DFlash v1 | no disponible | 305,12 tok/s | no disponible | Hugging Face |
| ngram-mod (integrado en llama.cpp) | Draft n-grama | n/a | 143,90 tok/s | MIT (llama.cpp) | Incluido en llama.cpp |
| Sin drafter (plain target Ornith-1.5-9B-Q4_K_M) | Modelo base | ~9B | 142,28 tok/s | MIT | Hugging Face |

## Limitaciones y advertencias
- Es un draft model, no un modelo generativo autonomo: requiere el target ornith-ai/Ornith-1.5-9B y llama.cpp con soporte `--spec-type draft-dflash2`.
- Solo soporta ingles (tag `en`); no se declaran otros idiomas.
- El recorte VocaTrim reduce el vocabulario del head a 98.304 o 131.000 tokens; la tasa de aceptacion baja ligeramente respecto al vocabulario completo (3,64 frente a 4,15 tokens aceptados por paso), aunque el throughput neto mejora por el menor coste de propuesta.
- La ganancia depende del tipo de tarea: humanities (1,826x) y roleplay (1,924x) rinden notablemente peor que extraction (3,124x) o math (2,935x).
- En muestreo no greedy con draft greedy el throughput cae a 1,925x; se recomienda `--spec-draft-sampling probabilistic` para mantener ganancias (2,097x).
- Existe una discrepancia entre el nombre comercial "9B" y los parametros reales del drafter (1,47B segun metadatos): el "9B" corresponde al modelo objetivo, no al drafter.
- No se han publicado datos sobre sesgos, alucinacion ni evaluaciones de seguridad del drafter; al ser un componente de decodificacion especulativa, la calidad final la determina el modelo objetivo.
- Requiere `llama.cpp` actualizado con soporte `draft-dflash2`; versiones anteriores no reconocen el flag.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo objetivo y del head recortado antes de desplegar en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Ornith-1.5-9B-DFlash2-GGUF
- Modelo base (target): https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Modelo base (draft DFlash v1): https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- GGUF del target: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- DFlash v1 GGUF de terceros: https://huggingface.co/aminya/Ornith-1.5-9B-DFlash-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
