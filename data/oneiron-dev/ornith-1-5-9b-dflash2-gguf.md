# oneiron-dev/Ornith-1.5-9B-DFlash2-GGUF

## Resumen

Ornith-1.5-9B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa, publicado por oneiron-dev y disenado especificamente para acelerar la inferencia del modelo objetivo ornith-ai/Ornith-1.5-9B. No es un modelo de proposito general: su funcion es proponer multiples tokens candidatos por paso que el modelo objetivo verifica en una sola pasada, reduciendo la latencia de generacion sin alterar la distribucion de salida cuando se configura correctamente.

Tecnicamente emplea la arquitectura DFlash2 con bloques de 16 tokens, 6 capas y 8 tomas de atencion sobre el modelo objetivo (target taps). Se inicializa a partir de ornith-ai/Ornith-1.5-9B-DFlash y se adapta mediante rollouts on-policy en BF16 completo con alineacion causal estricta y destilacion KL dispersa top-64. La variante destacada incorpora VocaTrim, una cabeza borrador recortada a 98.304 tokens que reduce el coste de verificacion sobre el vocabulario completo de 248.320 tokens.

Su relevancia practica es inmediata: sobre una RTX 4090 y con llama.cpp upstream, la version Q4_0-mix con VocaTrim d2t-98K alcanza 321,06 tok/s frente a los 142,28 tok/s del modelo objetivo sin borrador, lo que supone una aceleracion de 2,257x con 3,64 tokens aceptados por paso y cero divergencias greedy de margen amplio. Todo ello con una sobrecarga de VRAM de 2.346 MiB sobre el modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (draft model especulativo, 6 capas, block_size=16, 8 target taps) |
| Parametros totales | 1.470.621.184 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo; el ejemplo de despliegue usa -c 4096) |
| Tipos de cuantizacion | Q4_K_M, Q4_0-mix, Q8_0 en cuerpo; cabeza VocaTrim Q4_0 (d2t-98K y d2t-131K) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DFlash2 que opera junto al objetivo Ornith-1.5-9B. Propone bloques de hasta 16 tokens en paralelo, con 6 capas y 8 tomas de atencion que extraen representaciones intermedias del modelo objetivo. El borrador se inicializa desde ornith-ai/Ornith-1.5-9B-DFlash (DFlash v1) y se adapta sobre rollouts on-policy generados en BF16 completo, con alineacion causal estricta del contexto y destilacion mediante KL dispersa top-64 junto con un selector de candidatos por pares.

La innovacion principal es VocaTrim: en lugar de mantener el vocabulario completo de 248.320 tokens en la cabeza borrador, se recorta a 98.304 tokens mediante una tabla d2t (draft-to-target) compatible con llama.cpp stock. Esto reduce el coste de la cabeza y mejora el throughput neto, ya que la verificacion sigue haciendose contra el vocabulario completo del objetivo en una unica pasada. El modelo se exporta con cuantizaciones de vocabulario completo y cabezas recortadas d2t, y no requiere parches en el motor ni cambios en el cliente: basta cargarlo con `-md` y `--spec-type draft-dflash2`.

## Capacidades

- Generacion de texto acelerada por decodificacion especulativa sobre el modelo objetivo Ornith-1.5-9B.
- Propuesta paralela de hasta 16 tokens por bloque (el ejemplo de despliegue usa `--spec-draft-n-max 6`).
- Verificacion contra el vocabulario completo de 248.320 tokens en una sola pasada del objetivo.
- Compatibilidad con muestreo greedy y probabilistico (`--spec-draft-sampling probabilistic`).
- Soporte de cabezas recortadas VocaTrim d2t en dos tamanos: 98.304 y 131.072 tokens.
- Integracion directa con llama.cpp upstream mediante `--spec-type draft-dflash2`, sin parches.
- Soporte de KV cache cuantizada q8_0 y offload completo de capas (`-ngl 99 -ngld 99`).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No es un modelo conversacional autonomo: no genera respuestas por si mismo, solo acelera al objetivo.

## Casos de uso

- Servicio de chat de baja latencia en produccion: desplegando el borrador junto a Ornith-1.5-9B-Q4_K_M en llama-server, el throughput sube de 142,28 a 321,06 tok/s en RTX 4090, lo que reduce el tiempo hasta el primer token percibido en conversaciones multi-turno con KV cache q8_0.
- Generacion de codigo en pipelines de CI/CD: la categoria coding alcanza 362,19 tok/s (2,543x sobre el objetivo solo) con 4,12 tokens aceptados por paso, adecuado para tareas de autocompletado y generacion de parches donde la latencia es critica.
- Extraccion estructurada de datos: la categoria extraction logra 444,00 tok/s (3,124x) y 5,19 tokens aceptados por paso, el mejor rendimiento por categoria, ideal para pipelines de parsing de documentos y salidas JSON.
- Razonamiento matematico asistido: la categoria math alcanza 417,53 tok/s (2,935x) con 4,80 tokens aceptados, util en herramientas de resolucion de problemas paso a paso donde el modelo objetivo genera cadenas largas.
- Despliegue en hardware consumer: con 7.876 MiB de VRAM pico (objetivo Q4_K_M + borrador + KV q8_0), cabe en una RTX 4090 y permite servir el modelo en estaciones de trabajo sin GPU de datacenter.
- Evaluacion comparativa de tecnicas de aceleracion: sirve como referencia reproducible para medir decodificacion especulativa frente a ngram-mod (143,90 tok/s) o DFlash v1 (305,12 tok/s) en el mismo entorno.
- Generacion de prosa y roleplay con muestreo no greedy: con `--spec-draft-sampling probabilistic` se obtienen 298,29 tok/s (2,097x) y 3,39 tokens aceptados, manteniendo la calidad de muestreo a T=1.0, top_p=0.95, top_k=20.

## Benchmarks y rendimiento

Evaluacion en RTX 4090 con llama.cpp upstream, sobre `question.jsonl` (80 prompts de MT-Bench en 8 categorias balanceadas, decodificacion greedy, un usuario, KV cache q8_0, `--spec-draft-n-max 6`):

| Arm | tok/s ponderado | vs Plain | vs DFlash v1 Q4_K_M | Tokens aceptados | VRAM pico (MiB) | Divergencias greedy |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 142,28 | baseline | — | — | 5.530 | — |
| ngram-mod | 143,90 | 1,011x | — | — | — | — |
| DFlash v1 Q4_K_M | 305,12 | 2,144x | baseline | 4,07 | — | — |
| DFlash2 Q8_0 (vocab completo) | 289,65 | 2,036x | 0,949x | 4,15 | 8.544 | 0 |
| DFlash2 Q4_K_M (vocab completo) | 299,27 | 2,103x | 0,981x | 4,11 | 7.868 | 0 |
| DFlash2 Q4_0-mix (vocab completo) | 295,31 | 2,076x | 0,968x | 4,10 | 7.928 | 0 |
| DFlash2 Q4_0-mix VocaTrim d2t-98K | 321,06 | 2,257x | 1,052x | 3,64 | 7.876 | 0 |
| DFlash2 Q4_K_M VocaTrim d2t-98K | 320,58 | 2,253x | 1,051x | 3,66 | 7.816 | 0 |
| DFlash2 Q4_0-mix VocaTrim d2t-131K | 318,25 | 2,237x | 1,043x | 3,64 | 8.012 | 0 |
| DFlash2 Q4_K_M VocaTrim d2t-131K | 319,61 | 2,246x | 1,048x | 3,66 | 7.952 | 0 |
| DFlash2 Q8_0 VocaTrim d2t-98K | 305,18 | 2,145x | 1,000x | 3,65 | 8.492 | 0 |

Desglose por categoria para DFlash2 Q4_0-mix VocaTrim d2t-98K:

| Categoria | tok/s ponderado | vs Plain | Tokens aceptados |
|---|---:|---:|---:|
| coding | 362,19 | 2,543x | 4,12 |
| extraction | 444,00 | 3,124x | 5,19 |
| humanities | 259,82 | 1,826x | 2,91 |
| math | 417,53 | 2,935x | 4,80 |
| reasoning | 323,00 | 2,267x | 3,65 |
| roleplay | 273,62 | 1,924x | 3,10 |
| stem | 298,46 | 2,098x | 3,36 |
| writing | 280,98 | 1,976x | 3,15 |

Muestreo no greedy (T=1.0, top_p=0.95, top_k=20, 16 prompts): objetivo solo 142,27 tok/s; borrador greedy 273,87 tok/s (1,925x, 3,09 tokens aceptados); borrador probabilistico 298,29 tok/s (2,097x, 3,39 tokens aceptados).

## Requisitos de hardware

- VRAM pico medida con objetivo Ornith-1.5-9B-Q4_K_M, borrador ganador y KV cache q8_0: 7.876 MiB. Solo el objetivo: 5.530 MiB. Sobrecarga del borrador: 2.346 MiB.
- GPU de referencia en las mediciones: NVIDIA RTX 4090 con offload completo (`-ngl 99 -ngld 99`, `-fa on`).
- Cabe en GPU consumer de gama alta con 16 GB o mas (RTX 4090, RTX 4080 Super, RTX 5090). No hay datos publicados para GPUs de 12 GB o menos.
- Despliegue mediante llama.cpp upstream con soporte de `--spec-type draft-dflash2`; el ejemplo usa llama-server con `-c 4096 -np 1 --cache-type-k q8_0 --cache-type-v q8_0 --jinja`.
- Throughput medido: 321,06 tok/s con el borrador Q4_0-mix VocaTrim d2t-98K frente a 142,28 tok/s del objetivo solo. No se han publicado datos de latencia por token ni de throughput con lotes mayores que `-np 1`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | tok/s en RTX 4090 | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Ornith-1.5-9B-DFlash2 (este) | Borrador DFlash2 | 1.470.621.184 | no disponible | 321,06 (Q4_0-mix VocaTrim d2t-98K) | MIT | Hugging Face (oneiron-dev) |
| Ornith-1.5-9B-DFlash (v1) | Borrador DFlash | no disponible | no disponible | 305,12 (Q4_K_M) | no disponible | Hugging Face (aminya/Ornith-1.5-9B-DFlash-GGUF) |
| ngram-mod (llama.cpp) | Borrador n-grama | no aplica | no disponible | 143,90 | MIT (llama.cpp) | Incluido en llama.cpp |
| Ornith-1.5-9B sin borrador | Modelo objetivo | 9B (nominal) | no disponible | 142,28 (Q4_K_M) | no disponible | Hugging Face (ornith-ai/Ornith-1.5-9B-GGUF) |

El borrador DFlash2 supera a DFlash v1 en un 5,2% con VocaTrim d2t-98K y multiplica por 2,23 el rendimiento del objetivo sin aceleracion. Frente a ngram-mod, la mejora es de 2,23x, ya que el metodo n-grama apenas aporta sobre el objetivo solo en este conjunto.

## Limitaciones y advertencias

- Es un modelo borrador, no un modelo de generacion autonomo: requiere cargarse junto a ornith-ai/Ornith-1.5-9B y no produce respuestas utiles por si solo.
- Depende de una version de llama.cpp con soporte de `--spec-type draft-dflash2`; versiones anteriores no podran cargarlo.
- Solo soporta ingles segun los metadatos del modelo; el rendimiento en otros idiomas no esta documentado.
- Los benchmarks se limitan a 80 prompts de MT-Bench en una unica RTX 4090 con un solo usuario y `-np 1`; no hay datos de escalado con lotes concurrentes ni en GPUs de datacenter.
- La aceleracion depende de la categoria: oscila entre 1,826x en humanities y 3,124x en extraction, por lo que cargas muy orientadas a prosa o humanidades obtendran menos beneficio.
- Con muestreo probabilistico la aceleracion baja a 2,097x (298,29 tok/s) frente a 2,257x en greedy, y los tokens aceptados caen de 3,64 a 3,39.
- El recorte VocaTrim reduce los tokens aceptados por paso (3,64 frente a 4,11 del vocabulario completo en Q4_K_M) aunque mejora el throughput neto; en cargas con distribuciones de vocabulario muy distintas al conjunto de evaluacion podria degradarse la tasa de aceptacion.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un borrador, la calidad final la determina el modelo objetivo.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el modelo base ornith-ai/Ornith-1.5-9B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Ornith-1.5-9B-DFlash2-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Borrador DFlash v1: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Cuantizaciones DFlash v1 (aminya): https://huggingface.co/aminya/Ornith-1.5-9B-DFlash-GGUF
- Pesos GGUF del objetivo: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
