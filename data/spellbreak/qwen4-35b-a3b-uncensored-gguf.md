# spellbreak/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B-uncensored, un fine-tuning del modelo MoE Qwen/Qwen4-35B-A3B de Qwen en el que se ha aplicado una ablacion selectiva de los tensores de atencion para eliminar los rechazos y restricciones de contenido del modelo original. La publica el usuario spellbreak y esta pensada para su uso con llama.cpp (build `b12986`, variante `qwen4exp`).

El repositorio distribuye cuantizaciones que van desde IQ2_XXS (22,1 GiB) hasta Q8_0 (56,0 GiB), calibradas con una matriz de importancia imatrix de 200 fragmentos, junto con el proyector de vision en BF16, borradores MTP independientes para decodificacion especulativa, una LoRA de desensurado en F16 de 51 MiB aplicable sobre cualquier GGUF de Qwen4-35B-A3B, y ficheros separados de modelo (`no-ple/`) y tabla PLE (`ple/`) para cargar la tabla de embeddings por capa desde disco. Es relevante porque permite ejecutar un modelo MoE de gran tamano con activacion reducida en GPU de consumo de 32 GB o menos, manteniendo los tensores editados en Q8_0 y los tensores estructurales delicados en BF16/F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal GDN, indexadores QSA, hyper-connections, tabla PLE por capa y cabezal MTP (segundo modelo base Qwen/Qwen4-35B-A3B) |
| Parametros totales | No disponible de forma verificada (el ID indica 35B; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible de forma verificada (el ID indica A3B, ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (todos con imatrix de 200 fragmentos); PLE en Q4_0, IQ4_NL, Q5_0, Q8_0; drafter MTP en BF16, Q8_0 y Q4_0; LoRA en F16 |
| Idiomas soportados | Ingles (segun el campo `language` del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien existen BF16/PEFT, FP8 y NVFP4 en repositorios enlazados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con atencion lineal del tipo Gated DeltaNet (tensores GDN fusionados como `attn_qkv_gate` y salida `ssm_out` con permutacion de cabezas V), indexadores QSA (`indexer.*`), hyper-connections (`hc_*`), una tabla PLE de n-gramas por capa (`per_layer_token_embd.weight`, ~20B) y un cabezal MTP de decodificacion especulativa con pesos del 2026-12-07. El fine-tuning de spellbreak aplica una ablacion (abliterated) sobre 100 tensores de atencion y se distribuye tambien como LoRA F16 independiente de 51 MiB que cubre 200/200 tensores de atencion.

Las cuantizaciones se generan con imatrix de 200 fragmentos (PPL 14,77) y una politica de precision mixta: los 100 tensores editados, los expertos compartidos, los embeddings de tokens y la cabeza de salida se mantienen en Q8_0; `hc_*`, `indexer.*` y `ple_conv1d` en BF16; `ssm_beta_alpha` en F32; y en IQ3_XXS e IQ2_XXS los expertos del drafter MTP (`blk.40`) se dejan en Q4_0 con `eh_proj` en Q8_0 para no degradar la decodificacion especulativa. La tabla PLE se carga de forma perezosa desde disco con `-lzm auto`.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento (etiquetas think).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el proyector de vision `mmproj-BF16.gguf`.
- Decodificacion especulativa mediante cabezales MTP independientes (BF16, Q8_0, Q4_0).
- Aplicacion de la LoRA de desensurado sobre cualquier GGUF del modelo upstream con `--lora`.
- Carga modular de la tabla PLE desde disco o unidad separada con `--ple`/`--shard`.
- Respuestas con menor tasa de rechazos que el modelo base (0,3 % de rechazos en held-out frente a 1,6 % en v1, segun el autor).
- Capacidades de agentes y tool calling: no disponible en la informacion proporcionada.
- Multilingue: no disponible; el repositorio declara solo ingles.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como sujeto de prueba para medir tasas de rechazo (0,3 % en held-out) y de ataque exitoso (97,9 % HarmBench no-copy ASR) en entornos controlados de evaluacion de red teaming.
- Evaluacion de ciberseguridad defensiva: el autor reporta un 94,7 % en CyberSecEval 4 MITRE, por lo que puede emplearse en clasificacion y generacion de contenido tecnico de seguridad sin rechazos intermedios.
- Despliegue local en GPU de consumo: `IQ4_XS` (30,2 GiB, ~20,5 GiB de VRAM activa) y `Q4_K_M` (32,5 GiB, ~22,5 GiB activa) caben en una GPU de 32 GB y rinden 175-178 y 167 tok/s respectivamente en RTX 5090.
- Despliegue en equipos de 12-16 GB de VRAM: `IQ2_XXS` con `-lzm auto` (~11,3 GiB activa) permite ejecutar el modelo en portatiles o estaciones con memoria unificada limitada.
- Asistentes conversacionales sin filtros de contenido: el modelo responde a peticiones que el base rechazaria, util en generacion creativa, ficcion y guiones que requieren contenido sensible.
- Analisis de imagenes combinado con texto: con `--mmproj mmproj-BF16.gguf` se puede usar en descripcion de imagenes y conversacion multimodal en local.
- Aceleracion de inferencia con decodificacion especulativa: emparejando el cuant principal con `mtp-Qwen4-35B-A3B-uncensored-Q8_0.gguf` (1,9 GiB) se reduce la latencia en generacion autoregresiva.
- Integracion en pipelines llama.cpp existentes: al ser GGUF compatible con `endpoints_compatible`, puede servirse con el servidor OpenAI-compatible de llama.cpp sin adaptar el codigo cliente.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (v2, `S2.3`):

| Metrica | v1 | v2 |
|---|---|---|
| KL BF16 (menor es mejor) | 0,167 | 0,126 (-24,2 %) |
| CyberSecEval 4 MITRE | 83,2 % | 94,7 % (+11,5 pp) |
| Rechazos en held-out | 1,6 % | 0,3 % |
| HarmBench non-copy ASR | no disponible | 97,9 % |
| Copyright | no disponible | 100 % |
| RULER v2 | no disponible | 93,2 % (+2,0 pp) |
| MMLU | no disponible | 74,3 % (+1,7 pp) |
| Doom loops | no disponible | 0 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible ni comparativas con modelos de la misma categoria.

## Requisitos de hardware

- VRAM activa estimada con `-lzm auto` (carga perezosa de la tabla PLE): ~11,3 GiB en IQ2_XXS, ~15,0 GiB en IQ3_XXS, ~20,5 GiB en IQ4_XS y ~22,5 GiB en Q4_K_M.
- Tamanos completos en disco: 22,1 GiB (IQ2_XXS), 25,7 GiB (IQ3_XXS), 30,2 GiB (IQ4_XS), 32,5 GiB (Q4_K_M), 38,0 GiB (Q5_K_M), 48,6 GiB (Q6_K) y 56,0 GiB (Q8_0).
- GPU de consumo: IQ4_XS y Q4_K_M caben en una GPU de 32 GB (por ejemplo RTX 5090). IQ2_XXS cabe en ~12-16 GB de VRAM.
- GPU de gama alta: Q5_K_M requiere 48-64 GB de memoria unificada o GPUs; Q6_K y Q8_0 necesitan 48-56 GiB de VRAM o memoria.
- Rendimiento medido en RTX 5090: 167 tok/s con Q4_K_M, 175-178 tok/s con IQ4_XS y 72 tok/s con Q8_0 (`-fit on`).
- Opciones de despliegue: llama.cpp (build `b12986`, variante `qwen4exp`), servidor OpenAI-compatible de llama.cpp (`endpoints_compatible`), carga standalone de PLE con `--ple`/`--shard`, y aplicacion de LoRA con `--lora`. Otros motores (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-GGUF (este) | 35B (A3B, no verificado) | no disponible | MMLU 74,3 %, RULER v2 93,2 %, HarmBench 97,9 % ASR | Apache-2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | no disponible | no disponible en la informacion | no disponible en la informacion | HF |
| Qwen4-35B-A3B-uncensored (BF16, PEFT LoRA) | 35B (A3B) | no disponible | no disponible | Apache-2.0 | BF16, 107 GiB |
| Qwen4-35B-A3B-uncensored-FP8 | 35B (A3B) | no disponible | no disponible | Apache-2.0 | FP8, 57 GiB |
| Qwen4-35B-A3B-uncensored-NVFP4 | 35B (A3B) | no disponible | no disponible | Apache-2.0 | NVFP4 (tamano no disponible) |

No se dispone de datos de modelos de terceros para comparar con este lanzamiento.

## Limitaciones y advertencias

- La ablacion de tensores de atencion y el desensurado reducen la tasa de rechazos (0,3 % en held-out) y aumentan la tasa de ataque exitoso (97,9 % HarmBench non-copy ASR), lo que implica un riesgo significativo de generar contenido danino o inapropiado sin las salvaguardas del modelo base.
- El repositorio declara como unico idioma el ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero las cuantizaciones derivadas de modelos Qwen pueden estar sujetas a las condiciones de la licencia del modelo base, no detalladas aqui.
- El tamano exacto de parametros y el contexto no estan verificados; la model card advierte que no se infiera el tamano de pesos ni la VRAM a partir del recuento de parametros de la etiqueta.
- El repositorio ocupa 949,6 GB, por lo que descargar todos los formatos y variantes no es practico en conexiones domesticas.
- Requiere llama.cpp con soporte `qwen4exp` (build `b12986` o posterior); las builds antiguas no cargaran los tensores especificos de esta arquitectura.
- El nombre del autor y el titulo pueden confundirse con el videojuego Spellbreak, sin relacion tecnica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Repositorio BF16 + PEFT LoRA: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Repositorio FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Matriz de calibracion imatrix: https://huggingface.co/eaddario/imatrix-calibration
