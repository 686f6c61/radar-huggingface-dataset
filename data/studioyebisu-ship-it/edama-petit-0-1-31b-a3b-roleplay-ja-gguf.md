# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf

## Resumen

`edama-petit-0.1-31b-a3b-roleplay-ja-gguf` es un paquete de cuantizaciones GGUF del modelo `edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja`, publicado por el usuario `StudioYebisu-ship-it`. Se trata de un modelo de 31.000 millones de parametros totales con 3.000 millones activos (arquitectura MoE de tipo `nemotron_h_moe`, que combina capas Mamba/SSM con mezcla de expertos) especializado en roleplay y chat de personajes en japones, con soporte secundario de ingles.

Su relevancia practica esta en el empaquetado: el repositorio ofrece cuatro variantes GGUF ejecutables en `llama.cpp` sin modificaciones, incluida una cuantizacion ternaria estricta (`TQ2_0-Ternary`, valores `{-1, 0, +1}`) de solo 9,55 GiB que cabe en una GPU T4 gratuita de Google Colab. El autor documenta una auditoria completa de los 29.374.808.064 elementos de expertos enrutados, verificando que no existe ningun codigo ilegal en la cuantizacion ternaria.

El modelo base declara una longitud de contexto de 262.144 tokens, licencia Apache 2.0 y tokenizador GPT-2 con pre-tokenizador `starcoder`. El repositorio incluye un notebook de Colab listo para ejecutar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h_moe` (hibrida Mamba/SSM + MoE), 401 tensores |
| Parametros totales | 31B (denominacion del modelo; 29.374.808.064 elementos en expertos enrutados) |
| Parametros activos | 3B (denominacion `a3b`) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | `Q8_0` (8,507 bpw), `MXFP4_MOE` (4,508 bpw), `Q4_0` (4,551 bpw), `TQ2_0-Ternary` (2,627 bpw); KV cache opcional `A4W8` (4 bits) |
| Idiomas soportados | Japones (`ja`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con `llama.cpp`) |

Dimensiones internas declaradas: `hidden_size = 2688`, `moe_intermediate_size = 1856`. Tokens especiales: `bos_token_id = 0`, `eos_token_id = 65001` (`<|im_end|>`), `padding_token_id = 1`.

## Arquitectura y entrenamiento

La arquitectura es `nemotron_h_moe`, un diseno hibrido que combina capas de espacio de estados (Mamba/SSM) con capas de mezcla de expertos. El modelo tiene 31B parametros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un denso equivalente. Los expertos enrutados son el bloque dominante en numero de elementos (29.374.808.064), mientras que las capas no expertas (atencion, SSM, experto compartido, embeddings y salida) se mantienen en `Q8_0` y las normas y routers en `F32` en todas las variantes cuantizadas.

El ajuste fino es de tipo roleplay y chat de personajes en japones, derivado de un kit de LoRA de personajes (`roleplay-character-lora-kit-ja`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles en la informacion proporcionada.

La innovacion tecnica destacada es la cuantizacion ternaria estricta. Como `hidden_size = 2688` y `moe_intermediate_size = 1856` no son multiplos de 256, las cuantizaciones estandar de bloque 256 (`TQ1_0`, `TQ2_0`, `Q*_K`, `IQ*`) caen silenciosamente a otro formato dentro de `llama.cpp`. El autor resuelve esto usando el formato de bloque 64 `GGML_TYPE_Q2_0` (tipo 42, `llama_ftype=41`), divisible por todas las dimensiones, con optimizacion de grupo 64 ponderada por imatrix. La auditoria reporta: codigo 0 (`-1`) en el 25,380%, codigo 1 (`0`) en el 49,288%, codigo 2 (`+1`) en el 25,332% y codigo 3 (ilegal `+2`) en 0 elementos.

## Capacidades

- Generacion de texto conversacional en japones con control de personaje mediante prompt de sistema.
- Roleplay multi-turno y chat de personajes con consistencia de personalidad (el ejemplo de la model card define un personaje con nombre, edad, ocupacion y estilo de habla).
- Razonamiento desactivable mediante el parametro `--reasoning off` en `llama.cpp`, lo que sugiere soporte de etiquetas think en el modelo base.
- Soporte de plantilla de chat Jinja en `llama-server` (`--jinja`).
- Capacidad multilingue limitada a japones e ingles.
- No se documentan capacidades de vision, audio, tool calling ni uso como agente en la informacion disponible.

## Casos de uso

- Roleplay de personajes en japones en local: el modelo acepta un prompt de sistema con ficha de personaje (nombre, edad, tono, pronombres) y mantiene la voz en conversaciones multi-turno. La variante `TQ2_0-Ternary` de 9,55 GiB permite ejecutarlo en una T4 gratuita de Colab con `-c 4096`.
- Prototipado de videojuegos o novelas visuales: integracion via `llama-server` con `--jinja` y `--port 8080` para servir dialogos de PNJ con contexto de 8.192 tokens o mas, usando `MXFP4_MOE` o `Q4_0` en GPUs de 16 GiB.
- Evaluacion de tecnicas de cuantizacion extrema: el repositorio sirve como caso de estudio reproducible de cuantizacion ternaria estricta con auditoria de codigos, util para investigadores que comparan `Q2_0` frente a `MXFP4` y `Q4_0` con perplejidad medida sobre `val_rp_ja`.
- Generacion de ficcion y novelas ligeras en japones: el ecosistema del autor incluye un repositorio hermano `edama-petit-0.1-31b-a3b-novel-ja` para narrativa, y este modelo de roleplay puede usarse para dialogos de personajes dentro de esas obras.
- Despliegue en entornos con VRAM limitada: con `TQ2_0-Ternary` (9,55 GiB) y KV cache cuantizada a 4 bits (`-ctk q4_0 -ctv q4_0`), el modelo cabe en GPUs consumer de 12-16 GiB y mantiene velocidades de generacion de 77-84 tokens/s segun las mediciones del autor.
- Ajuste de personajes mediante LoRA: al derivar de un kit de LoRA de personajes, el modelo base BF16 puede adaptarse a nuevos personajes sin reentrenar el modelo completo, y luego re-cuantizarse con los scripts del repositorio.

## Benchmarks y rendimiento

El autor publica perplejidad sobre un corpus de validacion japones de roleplay (`val_rp_ja`, 8 chunks, `-c 512`) y velocidad de generacion en `CUDA0` para dos personajes (Serina / Tsundere):

| Variante | Tamano (GiB) | bpw | Formato de expertos | PPL (`val_rp_ja`) | Velocidad (t/s) |
|---|---:|---:|---|---:|---|
| BF16 (base) | 58,17 | 16,00 | BF16 (46) | 1,2462 ± 0,02645 | no disponible |
| `Q8_0` | 30,924 | 8,507 | `Q8_0` (46) | 1,2438 ± 0,02605 | 88,1 / 107,8 |
| `Q8_0` + KV 4 bits | 30,924 | 8,507 | `Q8_0` (46) | 1,2457 ± 0,02608 | 87,0 / 74,3 |
| `MXFP4_MOE` | 16,391 | 4,508 | `MXFP4` (46) | 1,2394 ± 0,02591 | 76,5 / 78,0 |
| `Q4_0` | 16,546 | 4,551 | `Q4_0` (44), `Q4_1` (2) | 1,2567 ± 0,02786 | 88,2 / 80,6 |
| `TQ2_0-Ternary` | 9,551 | 2,627 | `Q2_0` estricto (46) | 1,2198 ± 0,02250 | 77,8 / 83,8 |

El propio autor advierte que el corpus de validacion es pequeno (8 chunks) y que las diferencias entre 1,22 y 1,25 estan dentro del error estadistico; los valores confirman que el dialogo de personajes en japones se mantiene sin degradacion apreciable en todas las variantes, no que la cuantizacion ternaria sea mas precisa que BF16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,55 GiB (`TQ2_0-Ternary`), 16,39 GiB (`MXFP4_MOE`), 16,55 GiB (`Q4_0`), 30,92 GiB (`Q8_0`), mas el espacio de KV cache segun contexto.
- GPU recomendadas: T4 de 15 GiB para `TQ2_0-Ternary` (caso validado en Colab Free); GPUs de 16-24 GiB para `MXFP4_MOE` y `Q4_0`; A100 40/80 GiB o H100 para `Q8_0` con contextos largos.
- Cabe en GPU consumer: si, en tarjetas de 12-16 GiB con `TQ2_0-Ternary` y KV cache cuantizada a 4 bits (`-fa on -ctk q4_0 -ctv q4_0`).
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), descarga con `huggingface-cli`, y notebook de Google Colab incluido en el repositorio.
- Latencia y throughput: 76-88 tokens/s en el primer personaje y 74-108 tokens/s en el segundo, medidos en `CUDA0` por el autor. El throughput mas alto corresponde a `Q8_0` (107,8 t/s) y el mas bajo a `Q8_0` con KV de 4 bits (74,3 t/s).

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a modelos de la misma categoria en la informacion proporcionada. La unica comparativa interna disponible es entre las variantes del propio repositorio, recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `edama-petit-0.1-31b-a3b-roleplay-ja-gguf` | 31B totales / 3B activos | 262.144 | Apache 2.0 | GGUF en Hugging Face |
| `edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja` (base BF16) | 31B totales / 3B activos | 262.144 | Apache 2.0 | BF16 + LoRA en Hugging Face |
| `edama-petit-0.1-31b-a3b-roleplay-ja-w4a8` (hermano PyTorch) | 31B totales / 3B activos | no disponible | Apache 2.0 | PyTorch `W4A8` en Hugging Face |
| Otros modelos de roleplay japones | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al ser un ajuste sobre roleplay japones, es previsible una fuerte especializacion que puede degradar el rendimiento en tareas generales.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el modelo esta orientado a dialogo creativo, no a tareas de precision.
- Cobertura de idiomas limitada a japones e ingles; el rendimiento en castellano no esta documentado.
- La evaluacion de perplejidad se realizo sobre un corpus sintetico pequeno de 8 chunks que comparte plantillas con el entrenamiento, por lo que las cifras no son comparables con benchmarks estandar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion del modelo base y de los datos de entrenamiento no documentados.
- Caveat tecnico: las cuantizaciones de bloque 256 (`TQ1_0`, `TQ2_0`, `Q*_K`, `IQ*`) caen silenciosamente a otro formato en `llama.cpp` con estas dimensiones; solo la variante `TQ2_0-Ternary` del repositorio usa el bloque 64 correcto.
- En `Q4_0`, `llama.cpp` promociona automaticamente las capas `blk.1`/`blk.3` `ffn_down_exps` y `ffn_down_shexp` a `Q4_1`, por lo que el formato efectivo no es homogeneo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf
- Modelo base (BF16 + LoRA de personajes): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja
- Notebook de Colab: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf/blob/main/colab/edama_quantized_colab_ja.ipynb
- Repositorio hermano de novela (BF16 + LoRA): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Repositorio hermano de novela (GGUF `Q8_0`): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Repositorio hermano PyTorch `W4A8`: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8
