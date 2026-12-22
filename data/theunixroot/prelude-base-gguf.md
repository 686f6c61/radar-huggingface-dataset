# Theunixroot/prelude-base-GGUF

## Resumen

`Theunixroot/prelude-base-GGUF` es un repositorio de cuantizaciones GGUF de baja precision del modelo base `openeurollm/prelude-base`, un transformer de 9B con arquitectura Qwen3, vocabulario de 262.145 tokens y embeddings no atados, publicado bajo licencia Apache-2.0. El autor del repositorio (Theunixroot) no es el desarrollador del modelo original: se trata de un tercero que genera y evalua cuantizaciones de forma sistematica frente a una referencia BF16 propia.

El interes de este repositorio no esta en el modelo en si, sino en la metodologia de cuantizacion: incluye 12 ficheros GGUF desde IQ1_S (2,4 GiB en disco) hasta Q4_K_M (5,4 GiB), con metricas reales de KLD, SameTop y perplejidad medidas contra la referencia BF16 sobre WikiText-2, ademas de una receta experimental de precision mixta (`Exp007-IQ2_XXS-mix`) que mejora la uniforme IQ2_XXS a coste casi nulo de memoria. Todo ello con una correccion del tokenizador (`tokenizer.ggml.add_space_prefix = false`) imprescindible para que los ids coincidan con Hugging Face.

La relevancia actual es doble: permite ejecutar un modelo de 9B en GPUs de consumo con 4-8 GiB de VRAM y documenta de forma reproducible el compromiso entre tamano, memoria y degradacion de calidad, algo poco habitual en repositorios comunitarios de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (base `openeurollm/prelude-base`) |
| Parametros totales | 9.093.567.488 (9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion del repo GGUF (el checkpoint antiguo tenia 4096; no confirmado para esta revision) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, Q3_K_M, Q4_0, Q4_K_M y mezcla experimental Exp007-IQ2_XXS-mix |
| Idiomas soportados | ingles (medido solo en ingles; el modelo base tiene vocacion multilingue europea, no evaluada aqui) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 44,8 GB (todos los ficheros) |
| Vocabulario | 262.145 tokens, embeddings no atados |
| Herramienta de cuantizacion | llama.cpp build 13559 (commit `6a72ead81`), `llama-quantize` con imatrix (`imatrix_prelude.dat`) |

## Arquitectura y entrenamiento

El modelo subyacente, `openeurollm/prelude-base`, es un transformer decoder-only de 9B parametros con arquitectura Qwen3 y vocabulario de 262.145 tokens con embeddings no atados (es decir, `token_embd` y `output` son tensores separados). Se trata de un modelo **base**, no afinado para instrucciones: no hay informacion en la model card sobre el corpus de entrenamiento, el numero de tokens vistos, ni si se aplico RLHF o DPO. El autor del repo GGUF no documenta detalles de entrenamiento del modelo original.

La innovacion tecnica del repositorio esta en el proceso de cuantizacion: las variantes IQ y la mezcla Exp007 usan una importance matrix generada con `llama-imatrix` sobre 96 chunks de 512 tokens de `wiki.train`. Los ficheros Q2_K, Q3_K_M, Q4_0 y Q4_K_M son cuantizaciones one-shot sin imatrix. La receta Exp007 combina IQ2_XXS como base con `token_embd` y `output` en Q3_K, `ffn_down` de los bloques 0-7 y 28-35 (de 36 totales) en IQ3_XXS, y `attn_v` y `attn_output` en Q4_K. Ademas, los GGUF incluyen `tokenizer.ggml.add_space_prefix = false` para corregir una discrepancia del conversor estandar de llama.cpp con el tokenizador SentencePiece (`prepend_scheme: never`) del modelo.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste de instrucciones).
- Razonamiento y continuacion de texto: al ser un modelo base, su uso principal es el preentrenamiento/continuacion y el fine-tuning posterior, no el dialogo directo.
- Capacidades multilingues: el modelo base esta orientado a lenguas europeas segun el proyecto OpenEuroLLM, pero **no se han medido** en este repositorio; todas las metricas son en ingles.
- No hay soporte documentado de tool calling, function calling, agentes ni modo de razonamiento extendido (etiquetas think).
- No hay vision, audio ni capacidades multimodales.
- No hay datos sobre instruction following ni calidad de generacion (explicitamente no testado).

## Casos de uso

- **Fine-tuning en GPU de consumo**: usar `prelude-base-Q4_K_M.gguf` (5,4 GiB en disco, KLD 0,0197 frente a BF16) como base para LoRA o QLoRA en una RTX 4090 o similar, aprovechando que la degradacion respecto al BF16 es minima.
- **Despliegue en servidores con VRAM limitada**: `prelude-base-IQ2_XS.gguf` ocupa 3.009 MiB en disco y unos 3.989 MiB de VRAM a 4K de contexto, con KLD 0,2827 y PPL 8,70; adecuado para inferencia en GPUs de 8 GiB con margen para KV cache.
- **Investigacion sobre cuantizacion de baja precision**: el repositorio sirve como banco de pruebas reproducible (scripts de `llama-perplexity` e `llama-imatrix` documentados) para estudiar el compromiso entre bits por peso y KLD en modelos de 9B.
- **Evaluacion de recetas de precision mixta**: `Exp007-IQ2_XXS-mix` permite comparar una receta mixta (KLD 0,3643) frente a la uniforme IQ2_XXS (KLD 0,3983) con solo +6 MiB de VRAM, util para quienes disenan pipelines de cuantizacion propios.
- **Prototipado de modelos base en ingles**: para tareas de continuacion de texto, scoring de perplejidad o generacion de datos sinteticos en ingles con un modelo Apache-2.0 sin restricciones comerciales.
- **Integracion en llama.cpp / Ollama**: los ficheros GGUF son directamente cargables en llama.cpp, Ollama o servidores compatibles con la API de endpoints, lo que facilita pruebas locales sin infraestructura GPU dedicada.
- **Base para modelos especializados en lenguas europeas**: aunque no medido aqui, el modelo base de OpenEuroLLM esta pensado para fine-tuning en lenguas europeas; las cuantizaciones permiten iterar rapidamente en ese proceso.

## Benchmarks y rendimiento

Metricas medidas por el autor contra una referencia BF16 propia sobre 64 chunks de 512 tokens de `wiki.test` (se puntuan los ultimos 255 tokens de cada chunk). PPL de la referencia BF16: 6,56. Menor KLD es mejor.

| Fichero | Disco (MiB) | VRAM 4K (MiB) | VRAM 32K (MiB) | KLD | SameTop | PPL |
|---|---:|---:|---:|---:|---:|---:|
| IQ1_S | 2456 | 3435 | 7467 | 1,0590 | 56,5 % | 19,09 |
| IQ1_M | 2590 | 3685 | 7717 | 0,6873 | 64,6 % | 13,15 |
| IQ2_XXS | 2813 | 3793 | 7825 | 0,3983 | 72,6 % | 9,74 |
| Exp007-IQ2_XXS-mix | 2924 | 3799 | 7831 | 0,3643 | 71,7 % | 9,43 |
| IQ2_XS | 3009 | 3989 | 8021 | 0,2827 | 76,4 % | 8,70 |
| IQ2_S | 3214 | 4089 | 8121 | 0,2498 | 77,7 % | 8,39 |
| IQ2_M | 3392 | 4267 | 8299 | 0,1868 | 80,4 % | 7,85 |
| IQ3_XXS | 3695 | 4571 | 8603 | 0,1001 | 85,2 % | 7,20 |
| Q2_K (one-shot) | 3625 | n/m | n/m | 0,3352 | 73,2 % | 9,01 |
| Q3_K_M (one-shot) | 4472 | n/m | n/m | 0,0610 | 87,7 % | 6,96 |
| Q4_0 (one-shot) | 5150 | n/m | n/m | 0,0420 | 89,6 % | 6,78 |
| Q4_K_M (one-shot) | 5391 | n/m | n/m | 0,0197 | 93,1 % | 6,69 |

Notas del autor: VRAM medida como pico con `nvidia-smi` menos la linea base en reposo, KV cache f16, flash-attention activado, `-b/-ub 512` y offload completo. Ningun fichero cabe en 2 GiB de VRAM. La mejora de Exp007-mix frente a IQ2_XXS es de ΔKLD = -0,034 (IC 95 %: -0,042 a -0,026) con bootstrap emparejado sobre 512 bloques de 512 tokens; el autor la clasifica como "B debil" porque IQ2_XS cuesta solo 85 MiB mas en disco y obtiene KLD 0,283.

## Requisitos de hardware

- **VRAM estimada**: entre 3,4 GiB (IQ1_S a 4K de contexto) y 8,6 GiB (IQ3_XXS a 32K). Con cuantizaciones Q*_K no se midio VRAM, pero por tamano en disco se espera un rango de 4-6 GiB a 4K.
- **GPUs recomendadas**: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las variantes IQ2-IQ3; A100 o H100 si se necesita contexto largo (32K) o mayor throughput.
- **Cabe en consumer GPU**: si, desde GPUs de 6-8 GiB para IQ1/IQ2 a 4K de contexto. Con 32K de contexto se recomienda al menos 12 GiB. Ningun fichero cabe en 2 GiB.
- **Opciones de despliegue**: llama.cpp (build 13559 o superior), Ollama, servidores compatibles con la API de endpoints; el repo esta etiquetado como `endpoints_compatible`. No hay informacion sobre vLLM o TGI para estos GGUF.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| prelude-base-GGUF (este repo) | 9B | no disponible (checkpoint previo: 4096) | IQ1_S a Q4_K_M + mezcla Exp007 | KLD 0,0197-1,0590; PPL 6,69-19,09 sobre WikiText-2 | Apache-2.0 | Hugging Face, GGUF |
| `mradermacher/prelude-base-*` (GGUF comunitario) | 9B | 4096 (checkpoint antiguo) | GGUF comunitarias | No comparable: checkpoint distinto (vocab 262272, pesos diferentes) | Apache-2.0 | Hugging Face |
| `openeurollm/prelude-base` (original BF16) | 9B | no disponible | BF16 | Referencia (PPL 6,56 en el mismo harness) | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de 9B (p. ej. Gemma 2 9B, Llama 3.1 8B) en la informacion proporcionada.

## Limitaciones y advertencias

- **Solo ingles evaluado**: todas las metricas (KLD, SameTop, PPL) se midieron sobre WikiText-2 en ingles. El proposito principal del modelo base (lenguas europeas) no esta evaluado; no se debe inferir calidad multilingue de estas tablas.
- **Modelo base, no instruct**: no se ha probado instruction following, calidad de generacion ni razonamiento; el uso directo en chat no esta validado.
- **Riesgo de alucinacion**: inherente a un modelo base de 9B sin ajuste; no hay datos especificos.
- **Contexto**: no se documenta la longitud de contexto de esta revision; el checkpoint anterior tenia 4096 tokens y las cuantizaciones comunitarias de `mradermacher` se hicieron sobre ese checkpoint antiguo, por lo que no son comparables.
- **Tokenizador**: sin `tokenizer.ggml.add_space_prefix = false`, llama.cpp anade un espacio ficticio y el primer token difiere de Hugging Face. Si se reconvierte el modelo, hay que fijar ese parametro.
- **Medicion de memoria**: los valores de VRAM son picos de `nvidia-smi`, no del allocator; las diferencias relativas son consistentes pero los valores absolutos son ligeramente superiores a los que reportaria el allocator.
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo es base y no se ha validado su comportamiento en produccion.
- **Exp007-mix**: el autor la califica como "B debil"; para la mayoria de usuarios IQ2_XS es mejor compromiso (KLD 0,283 frente a 0,364 por 85 MiB mas en disco).
- **No testado**: calidad de generacion, long-context, instruction following y cualquier idioma distinto del ingles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Theunixroot/prelude-base-GGUF
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Cuantizaciones comunitarias de referencia (checkpoint antiguo, no comparables): `mradermacher/prelude-base-*` en Hugging Face
- llama.cpp (build 13559, commit `6a72ead81`): https://github.com/ggml-org/llama.cpp
- Imagen Docker de llama.cpp full-cuda: `ghcr.io/ggml-org/llama.cpp`
