# oneiron-dev/MiniCPM-V-4.7-35B-A3B-DSpark-GGUF

## Resumen
MiniCPM-V-4.7-35B-A3B-DSpark-GGUF es un modelo borrador (draft model) para decodificacion especulativa, publicado por el usuario oneiron-dev y derivado del modelo multimodal MiniCPM-V-4.7-35B-A3B de OpenBMB. No es un modelo generativo autonomo: es una cabeza borradora de 5 capas y block_size 15 que acelera la inferencia del modelo objetivo MiniCPM-V-4.7-35B-A3B en llama.cpp mediante decodificacion especulativa con el tipo de especulacion draft-dspark.

El artefacto combina dos tecnicas: por un lado mantiene las proyecciones de las cabezas Markov y de confianza (markov_*, conf_proj*) en F16 mientras cuantiza el backbone transformer de 5 capas a Q4_0_DS, Q4_K_M_DS o Q8_0_DS; por otro aplica VocaTrim, una reduccion del vocabulario del cabezal de salida y de markov_w2.weight de las 248.144 entradas completas a subconjuntos de 32K, 65K o 98K tokens mediante el mecanismo d2t estandar de llama.cpp, preservando todos los tokens especiales de control, chat y vision/video.

Su relevancia practica es el rendimiento medido: en MT-Bench (80 prompts, decodificacion greedy, RTX 4090) la variante Q4_0_DS con VocaTrim d2t-98K alcanza 354,05 tok/s frente a 235,25 tok/s del objetivo sin borrador (1,505x) y 343,71 tok/s del DSpark Q8_0 oficial de OpenBMB (1,030x). El modelo base declarado tiene 401.228.545 parametros en safetensors y el repo ocupa 3,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de 5 capas con cabezas Markov y de confianza (decodificacion especulativa DSpark, block_size 15) |
| Parametros totales | 401.228.545 (dato safetensors del modelo base); tamano del repo 3,5 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa -c 4096) |
| Tipos de cuantizacion | Q4_0_DS, Q4_K_M_DS, Q8_0_DS (backbone); cabezas Markov y confianza en F16; cabezal LM y markov_w2 en Q4_0 o Q8_0 segun variante |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo es un borrador de decodificacion especulativa de tipo DSpark con block_size 15 y 5 capas transformer. Sobre el backbone cuantizado se mantienen en F16 las proyecciones de las cabezas Markov (markov_*) y de confianza (conf_proj*), que son las que guian la aceptacion de tokens candidatos. La innovacion principal es VocaTrim: se aplica el mecanismo d2t estandar de llama.cpp para reducir el vocabulario del cabezal de salida (output.weight) y de markov_w2.weight de 248.144 entradas a 32.768, 65.536 o 98.304 tokens, conservando integros todos los tokens especiales de control, chat y vision/video. Esto reduce el coste de las proyecciones sin degradar la aceptacion.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la informacion proporcionada. El modelo se deriva directamente de openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf en F16, por lo que hereda el entrenamiento del borrador original de OpenBMB.

## Capacidades
- Aceleracion de inferencia: actua como modelo borrador para decodificacion especulativa del objetivo MiniCPM-V-4.7-35B-A3B en llama.cpp con --spec-type draft-dspark.
- Aceptacion de tokens: 3,46 tokens aceptados en vivo por paso en la variante ganadora (hasta 5,88 en matematicas y 5,75 en extraccion).
- Compatibilidad multimodal: soporta entradas de imagen y video cuando el objetivo se carga con --mmproj, ya que preserva los tokens especiales de vision/video.
- Multilingue: ingles y chino, segun los idiomas declarados.
- Sin parches de motor: funciona con llama.cpp upstream que soporte qwen35moe y --spec-type draft-dspark, sin cambios en el cliente.
- No es un modelo generativo autonomo: no debe usarse solo, sino siempre emparejado con el modelo objetivo.

## Casos de uso
- Servicio de chat de baja latencia: desplegar llama-server con el objetivo IQ4_XS y este borrador permite pasar de 235 a 354 tok/s en una RTX 4090, reduciendo el tiempo hasta el primer token percibido en conversaciones multi-turno.
- Generacion de codigo en produccion: la categoria coding alcanza 446,02 tok/s (1,894x sobre el objetivo sin borrador), lo que lo hace adecuado para asistentes de autocompletado y generacion de parches en pipelines de CI/CD.
- Extraccion de datos estructurados: con 558,97 tok/s y 5,75 tokens aceptados por paso en la categoria extraction, es idoneo para procesar lotes de documentos y convertirlos a JSON.
- Razonamiento matematico por lotes: la categoria math llega a 563,19 tok/s (2,396x), util para resolucion masiva de problemas y verificacion de calculos.
- Analisis de imagenes y video en tiempo real: al preservar los tokens de vision y funcionar con --mmproj, acelera pipelines de captioning o VQA sobre el objetivo multimodal.
- Evaluacion y benchmarking de modelos: permite medir el impacto de la decodificacion especulativa con distintas cuantizaciones y tamanos de vocabulario d2t sobre un mismo objetivo.
- Despliegue en una sola GPU de consumo: con 19.844 MiB de VRAM pico (objetivo IQ4_XS + borrador + KV cache q8_0), cabe en una RTX 4090 de 24 GB.

## Benchmarks y rendimiento
Resultados en MT-Bench (80 prompts, greedy, RTX 4090, llama.cpp upstream, KV cache q8_0, run NE-437-minicpmv47-35b-a3b-dspark-eval-r2):

| Variante | tok/s ponderado | vs Plain | vs mejor oficial | Long. aceptada | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|
| Objetivo sin borrador | 235,25 | baseline | — | — | — |
| ngram-mod | 234,92 | 0,999x | — | — | — |
| DSpark F16 oficial (OpenBMB) | 311,93 | 1,326x | — | 3,55 | 20.180 |
| DSpark Q8_0 oficial (OpenBMB) | 343,71 | 1,461x | — | 3,54 | 19.822 |
| DSpark Q4_K_M oficial (OpenBMB) | 342,50 | 1,456x | — | 3,52 | 19.642 |
| DSpark Q4_0_DS (vocab completo) | 318,48 | 1,354x | 0,927x | 3,51 | 19.808 |
| DSpark Q4_0_DS + d2t-32K | 333,85 | 1,419x | 0,971x | 3,15 | 19.740 |
| DSpark Q4_0_DS + d2t-65K | 349,08 | 1,484x | 1,016x | 3,35 | 19.792 |
| **DSpark Q4_0_DS + d2t-98K** | **354,05** | **1,505x** | **1,030x** | **3,46** | **19.844** |
| DSpark Q4_0_DS + d2t-65K Q8_0 | 348,35 | 1,481x | 1,014x | 3,38 | 19.856 |
| DSpark Q4_K_M_DS + d2t-65K | 350,77 | 1,491x | 1,020x | 3,38 | 19.798 |
| DSpark Q8_0_DS + d2t-65K Q8_0 | 347,26 | 1,476x | 1,010x | 3,40 | 19.980 |

Desglose por categoria (variante d2t-98K):

| Categoria | tok/s | vs Plain | Long. aceptada |
|---|---:|---:|---:|
| coding | 446,02 | 1,894x | 4,44 |
| extraction | 558,97 | 2,383x | 5,75 |
| humanities | 280,49 | 1,192x | 2,70 |
| math | 563,19 | 2,396x | 5,88 |
| reasoning | 397,21 | 1,687x | 3,93 |
| roleplay | 249,00 | 1,059x | 2,38 |
| stem | 378,11 | 1,606x | 3,71 |
| writing | 245,39 | 1,042x | 2,33 |

Muestreo no greedy (T=1,0, top_p=0,95, top_k=20, 16 prompts): objetivo sin borrador 234,70 tok/s; borrador ganador 349,47 tok/s (1,489x, 3,42 tokens aceptados). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM: el objetivo IQ4_XS solo consume 18.338 MiB; con el borrador y KV cache q8_0 se llega a 19.844 MiB (sobrecarga del borrador: 1.506 MiB).
- GPU recomendada: RTX 4090 (24 GB) es la plataforma medida. Para modelos mayores no hay datos; el borrador en si ocupa entre 340 MB y 450 MB segun variante.
- GPU de consumo: cabe en RTX 4090 y probablemente en GPUs de 24 GB o mas; no hay datos para 16 GB o menos con el objetivo completo.
- Despliegue: llama.cpp upstream con soporte de qwen35moe y --spec-type draft-dspark; se usa llama-server con -md para el borrador y -ngl/-ngld 99, -fa on, --cache-type-k/v q8_0 y --jinja.
- Throughput: 354,05 tok/s en greedy y 349,47 tok/s en muestreo no greedy sobre RTX 4090 con el objetivo IQ4_XS.
- Ajustes del borrador: --spec-draft-n-max 7 y --spec-draft-p-min 0, seleccionados sobre un conjunto de desarrollo sintetico de 8 prompts.

## Comparativa con modelos similares

| Modelo | Rol | Cuantizacion | tok/s (MT-Bench) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| oneiron-dev DSpark Q4_0_DS d2t-98K | Borrador especulativo | Q4_0_DS + d2t 98K | 354,05 | apache-2.0 | Hugging Face (este repo) |
| OpenBMB DSpark Q8_0 oficial | Borrador especulativo | Q8_0 | 343,71 | apache-2.0 | Hugging Face (openbmb) |
| OpenBMB DSpark F16 oficial | Borrador especulativo | F16 | 311,93 | apache-2.0 | Hugging Face (openbmb) |
| ngram-mod (llama.cpp) | Borrador n-grama | — | 234,92 | MIT (llama.cpp) | Integrado en llama.cpp |
| Sin borrador (objetivo IQ4_XS) | Objetivo solo | IQ4_XS | 235,25 | apache-2.0 | Hugging Face (openbmb) |

## Limitaciones y advertencias
- No es un modelo autonomo: requiere siempre el objetivo MiniCPM-V-4.7-35B-A3B cargado y no genera texto por si mismo.
- Dependencia de version: necesita llama.cpp upstream con soporte de qwen35moe y --spec-type draft-dspark; versiones anteriores no lo cargaran.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta medido y podria reducir la tasa de aceptacion.
- La aceleracion depende mucho de la categoria: en writing (1,042x) y roleplay (1,059x) la ganancia es marginal, mientras que en math y extraction supera 2,3x.
- El tamano de vocabulario d2t es un compromiso: d2t-32K baja la longitud aceptada a 3,15 y el rendimiento a 333,85 tok/s, por debajo del DSpark Q8_0 oficial.
- Riesgo de alucinacion y sesgos: heredados del modelo objetivo; el borrador no corrige sesgos ni veracidad, solo acelera.
- Sin datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad en la informacion disponible.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado fuera del benchmark del autor.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el objetivo deben cumplir sus propias condiciones.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/oneiron-dev/MiniCPM-V-4.7-35B-A3B-DSpark-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Borrador base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark
- GGUF oficial del borrador: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf
- GGUF del objetivo: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
