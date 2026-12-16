# oneiron-dev/MiniCPM5-2B-DSpark-GGUF

## Resumen

MiniCPM5-2B-DSpark-GGUF es una coleccion de modelos borrador (draft models) cuantizados en formato GGUF, publicados por oneiron-dev, para acelerar la inferencia de openbmb/MiniCPM5-2B mediante decodificacion especulativa nativa en llama.cpp (tipo `draft-dspark`). El modelo base es MiniCPM5-2B, un transformer de 2B parametros de OpenBMB, y el borrador deriva de openbmb/MiniCPM5-2B-DSpark, que no dispone de builds GGUF oficiales.

La contribucion tecnica de esta release es doble: por un lado cuantiza la proyeccion secuencial de salida Markov (`markov_w2.weight`, 130.560 filas) en Q4_0, Q4_K o Q8_0 manteniendo `markov_w1.weight` en F16 y la cabeza de confianza `conf_proj.*` en F32; por otro aplica VocaTrim `d2t` (reduccion de cabezas a 49K, 65K o 98K vocabulario) para recortar ancho de banda en cada paso de borrador. El resultado medido en una RTX 4090 es de 721,57 tok/s frente a 335,64 tok/s del target sin borrador (2,150x), con 4,07 tokens aceptados por paso y 0 divergencias greedy de margen amplio.

Es relevante porque permite acelerar un modelo de 2B en hardware consumer sin parches de motor ni cambios en el cliente: basta cargar el GGUF junto al target con `-md` y `--spec-type draft-dspark` en versiones recientes de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con borrador especulativo DSpark (5 capas, `block_size=7`, proyeccion Markov secuencial) |
| Parametros totales | 323.776.001 (metadatos del Hub para los pesos del borrador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (los ejemplos usan `-c 4096`) |
| Tipos de cuantizacion | Q4_0, Q4_K, Q8_0 (sobre `markov_w2.weight`); `markov_w1.weight` en F16; `conf_proj.*` en F32; VocaTrim `d2t` a 49K/65K/98K |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El borrador DSpark es un modelo auxiliar de 5 capas con `block_size=7` que propone hasta 7 tokens en paralelo para que el modelo objetivo (MiniCPM5-2B) los verifique en una sola pasada. Incluye una proyeccion Markov secuencial (`markov_w1.weight` como lookup de entrada y `markov_w2.weight` como proyeccion de salida de 130.560 filas) y una cabeza de confianza (`conf_proj.*`) que decide cuantos tokens propuestos continuar. La cuantizacion selectiva de esta release mantiene las partes sensibles en precision alta (F16/F32) y comprime solo la matriz grande de salida Markov, reduciendo el ancho de banda GEMV en cada paso de borrador.

VocaTrim `d2t` recorta simultaneamente `output.weight` y `markov_w2.weight` a 49K, 65K o 98K entradas, reduciendo el coste de la cabeza sin tocar el vocabulario del target. La conversion parte de `openbmb/MiniCPM5-2B-DSpark` en safetensors BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO para el borrador.

## Capacidades

- Generacion de texto autoregresiva como modelo borrador dentro de un pipeline de decodificacion especulativa.
- Propuesta paralela de hasta 7 tokens por paso (`--spec-draft-n-max 7`), verificados por el modelo objetivo.
- Reduccion de vocabulario mediante VocaTrim `d2t` (49K/65K/98K) compatible con llama.cpp upstream.
- Soporte multilingue limitado a ingles y chino (heredado del modelo base MiniCPM5-2B).
- Integracion directa con `llama-server` mediante `--spec-type draft-dspark`, sin parches de motor.
- Compatibilidad con cuantizacion de KV cache (`q8_0`) y Flash Attention (`-fa on`).
- No es un modelo de proposito general: no se usa solo, requiere el target MiniCPM5-2B.

## Casos de uso

- Aceleracion de servidores de inferencia en produccion: desplegar `llama-server` con el target MiniCPM5-2B-Q4_K_M y el borrador `d2t98k-Q4_0` para pasar de 335,64 a 721,57 tok/s en RTX 4090, con un coste de 912 MiB adicionales de VRAM.
- Asistentes conversacionales de baja latencia: la ventana de contexto de 4096 tokens configurada en los ejemplos y la aceleracion 2,15x permiten respuestas multi-turno mas rapidas en GPUs consumer.
- Generacion de codigo asistida: la categoria coding rinde 721,44 tok/s (2,149x) con 4,07 tokens aceptados por paso, adecuado para autocompletado en IDE.
- Procesamiento de extraccion estructurada: la categoria extraction alcanza 795,67 tok/s (2,372x) y 4,54 tokens aceptados, util para pipelines de parsing de documentos.
- Razonamiento matematico interactivo: la categoria math llega a 886,67 tok/s (2,638x, 5,11 tokens aceptados), el mejor rendimiento por categoria, util para tutoria o resolucion paso a paso.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repo incluye un benchmark reproducible sobre MT-Bench 80 con intervalos bootstrap, util para investigacion en sistemas de inferencia.
- Despliegue en entornos con VRAM limitada: el pico total con target, borrador y KV cache q8_0 es de 2886 MiB, por debajo de los 3192 MiB del borrador BF16 sin cuantizar.

## Benchmarks y rendimiento

Medidos en RTX 4090 con llama.cpp upstream, 80 prompts MT-Bench sin tocar, decodificacion greedy, KV cache `q8_0`, orden A/B/B/A balanceado por categoria.

| Arm | tok/s ponderado | vs Plain (IC bootstrap) | vs Paretrix | Tokens aceptados | VRAM pico (MiB) | Div. margen amplio |
|---|---:|---:|---:|---:|---:|---:|
| Target sin borrador (2 runs frios) | 335,64 | baseline | — | — | — | — |
| `ngram-mod` | 357,94 | 1,066x | — | — | — | — |
| Paretrix-Balanced publico | 683,07 | 2,035x | baseline | 4,20 | 2776 | — |
| DSpark BF16 (vocab completo) | 629,31 | 1,875x [1,806; 1,948] | 0,921x | 4,20 | 3192 | 0 |
| DSpark Q8_0_DS2 | 689,36 | 2,054x [1,978; 2,133] | 1,009x | 4,20 | 2922 | 0 |
| DSpark Q4_0_DS2 | 700,94 | 2,088x [2,012; 2,169] | 1,026x | 4,14 | 2782 | 0 |
| DSpark Q4_K_M_DS2 | 700,84 | 2,088x [2,013; 2,168] | 1,026x | 4,19 | 2790 | 0 |
| DSpark Q4_0_DS2 + d2t-49K | 710,40 | 2,116x [2,039; 2,198] | 1,040x | 3,91 | 2826 | 0 |
| DSpark Q4_0_DS2 + d2t-65K | 714,56 | 2,129x [2,052; 2,211] | 1,046x | 3,97 | 2846 | 0 |
| DSpark Q4_0_DS2 + d2t-98K | 721,57 | 2,150x [2,071; 2,233] | 1,056x | 4,07 | 2886 | 0 |
| DSpark Q4_K_M_DS2 + d2t-65K | 718,31 | 2,140x [2,063; 2,221] | 1,052x | 4,01 | 2852 | 0 |

Desglose por categoria del mejor arm (Q4_0_DS2 + d2t-98K):

| Categoria | tok/s | vs Plain | Tokens aceptados |
|---|---:|---:|---:|
| coding | 721,44 | 2,149x | 4,07 |
| extraction | 795,67 | 2,372x | 4,54 |
| humanities | 613,16 | 1,829x | 3,41 |
| math | 886,67 | 2,638x | 5,11 |
| reasoning | 766,98 | 2,288x | 4,35 |
| roleplay | 657,09 | 1,956x | 3,68 |
| stem | 677,82 | 2,021x | 3,80 |
| writing | 719,55 | 2,141x | 4,05 |

Muestreo no greedy (T=1,0, top_p=0,95, top_k=20, 16 prompts): target 336,24 tok/s, borrador ganador 567,69 tok/s (1,688x, 3,17 tokens aceptados).

## Requisitos de hardware

- VRAM pico total con target MiniCPM5-2B-Q4_K_M, borrador ganador y KV cache q8_0: 2886 MiB (target solo: 1974 MiB; sobrecarga del borrador: 912 MiB).
- VRAM del borrador BF16 sin cuantizar: 3192 MiB pico con el target.
- GPU recomendada en los datos publicados: RTX 4090. No hay mediciones para A100, H100 ni otras GPU.
- Cabe en GPU consumer: si, con 4-6 GB de VRAM libre adicional al target; el pico de 2886 MiB deja margen en tarjetas de 8 GB o superiores.
- Opciones de despliegue: llama.cpp upstream `b13171` o superior con soporte `--spec-type draft-dspark`; `llama-server` con `-md`, `-ngl 99`, `-ngld 99`, `-fa on`, `--cache-type-k/v q8_0`.
- Throughput medido en RTX 4090: 721,57 tok/s greedy, 567,69 tok/s con muestreo T=1,0.
- Latencia no reportada de forma explicita; el throughput por token equivale a unos 1,39 ms/token en el mejor arm greedy.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | tok/s (RTX 4090) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| MiniCPM5-2B-DSpark-GGUF (esta release, d2t-98K) | Borrador especulativo | 323.776.001 (borrador) | no disponible | 721,57 | apache-2.0 | Hugging Face (oneiron-dev) |
| MiniCPM5-2B-DSpark-Paretrix-GGUF (Soulfate24) | Borrador especulativo | no disponible | no disponible | 683,07 | no disponible | Hugging Face |
| DSpark BF16 (openbmb/MiniCPM5-2B-DSpark) | Borrador especulativo | no disponible | no disponible | 629,31 | apache-2.0 (heredada) | Hugging Face (safetensors BF16, sin GGUF oficial) |
| `ngram-mod` (llama.cpp) | Borrador heuristico | no aplica | no disponible | 357,94 | MIT (llama.cpp) | Incluido en llama.cpp |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere MiniCPM5-2B como target y llama.cpp `b13171` o superior con `--spec-type draft-dspark`.
- Solo soporta ingles y chino; no hay evaluacion multilingue fuera de esos idiomas.
- La aceleracion cae en muestreo no greedy: de 2,150x a 1,688x con T=1,0, top_p=0,95, top_k=20.
- VocaTrim `d2t` reduce el vocabulario del borrador y puede introducir divergencias en tokens fuera del rango recortado; la model card reporta 0 divergencias de margen amplio en las pruebas, pero no se detalla el efecto en dominios fuera de MT-Bench.
- Los benchmarks provienen de un unico conjunto de 80 prompts MT-Bench y una sola GPU (RTX 4090); no hay validacion en otras GPU ni en cargas largas.
- Riesgo de alucinacion del target: el borrador no lo mitiga, solo acelera la generacion; la calidad final depende de MiniCPM5-2B.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base MiniCPM5-2B y de la release DSpark original antes de produccion.
- El repo pesa 5,9 GB e incluye multiples variantes; hay que descargar solo el GGUF deseado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/MiniCPM5-2B-DSpark-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- DSpark original: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- GGUF oficial del target: https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Release comparable Paretrix: https://huggingface.co/Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
