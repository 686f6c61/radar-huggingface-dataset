# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf

## Resumen

`edama-petit-0.1-31b-a3b-novel-ja-gguf` es la version cuantizada en GGUF `Q8_0` del modelo `edama-petit-0.1-31b-a3b-novel-ja`, un modelo especializado en escritura creativa y novela en japones, publicado por el usuario de Hugging Face StudioYebisu-ship-it. Parte del modelo base `third-intelligence/edama-petit-0.1-31b-a3b` y se distribuye bajo licencia Apache-2.0.

El modelo emplea una arquitectura hibrida `nemotron_h_moe` de 52 capas que combina Mamba-2, atencion clasica y expertos mezclados (MoE), con 31.224.242.496 parametros totales y aproximadamente 3,2B activos por token. Su ventana de contexto verificada en los metadatos GGUF es de 262.144 tokens, lo que lo hace adecuado para generacion de prosa larga y continuacion de novelas.

Es relevante porque demuestra una especializacion sectorial (ficcion japonesa) sobre un modelo MoE hibrido, junto con un ecosistema de herramientas asociadas (`edama-studio`) que incluye un motor de inferencia hibrido CPU/GPU orientado a entornos con VRAM limitada (16 GB o menos) y un servidor compatible con la API de OpenAI. La cuantizacion `Q8_0` se eligio por encima de formatos K-quant porque las dimensiones del modelo (`hidden_size=2688`, `moe_intermediate_size=1856`) no son divisibles por 256, pero si por 64 y 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h_moe`: hibrida Mamba-2 + atencion + MoE, 52 capas |
| Parametros totales | 31.224.242.496 (~31,2B) |
| Parametros activos | ~3,2B (segun la model card) |
| Longitud de contexto | 262.144 tokens (verificado en metadatos GGUF) |
| Tipos de cuantizacion | GGUF `Q8_0` (164 tensores `Q8_0`, 237 tensores `F32`; 8,507 bpw) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`, `llama-server`, compatible con endpoints) |

Tamano del archivo `Q8_0`: 30,924 GiB (33.204.664.320 bytes). Tamano total del repositorio: 33,2 GB. Tokenizer: `gpt2` con pre-tokenizer `starcoder`; `bos_token_id = 0`, `eos_token_id = 65001` (`<|im_end|>`), `padding_token_id = 1`.

## Arquitectura y entrenamiento

La arquitectura es `nemotron_h_moe`, una combinacion hibrida de capas Mamba-2 (modelo de espacio de estados), atencion y bloques MoE dispersos. El modelo tiene 52 capas y una ventana de contexto de 262.144 tokens. La model card indica 31,2B parametros totales y 3,2B activos, lo que implica que solo una fraccion de los expertos se evalua por token.

La cuantizacion se realizo con `llama-imatrix` sobre 24 fragmentos de 512 tokens (`--parse-special`) procedentes de muestras de calibracion de novela japonesa, cubriendo tanto el modo directo como el modo de prosa con etiquetas think. No se detalla en la informacion disponible el proceso de preentrenamiento del modelo base (numero de tokens, composicion del dataset, ni si se aplicaron RLHF o DPO). La model card indica que la cuantizacion `Q8_0` se publica a proposito para preservar la calidad literaria, y que las variantes de menor bit, PyTorch `W4A8` y ternarizacion estricta se ofrecen en los repositorios del modo roleplay.

## Capacidades

- Generacion de texto en japones orientada a prosa literaria y novelas.
- Modo directo (`--reasoning off`) y modo de razonamiento (`--reasoning on`, con etiquetas think) para obtener prosa directa o un borrador de razonamiento previo.
- Soporte bilingue japones/ingles, con especializacion marcada en japones.
- Generacion con contexto largo de hasta 262.144 tokens, util para continuaciones de novela y tramas largas.
- Compatible con `llama.cpp` (`llama-cli`) y con `llama-server` en modo compatible con `/v1/chat/completions` (OpenAI), lo que habilita integraciones via API.
- Integracion prevista con SillyTavern y otras interfaces de chat segun la model card.
- Ecosistema complementario `edama-studio` con generacion de tramas en dos fases, supresion de repeticiones, vista previa vertical y cambio en caliente de LoRA/Engram.
- No se documentan capacidades de vision ni audio en la informacion disponible.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Escritura y continuacion de novelas en japones: usar `llama-cli` o `llama-server` con el prompt de sistema `あなたは情景描写と人物心理の機微に優れた日本の小説家です。` y modo directo para obtener prosa sin razonamiento visible. La ventana de 262.144 tokens permite arrastrar capitulos completos como contexto.
- Serveis de edema de defensa: no disponible.
- Asistente literario con razonamiento intermedio: activar `--reasoning on` para que el modelo elabore un esquema antes de redactar, util en planificacion de escenas o generacion de tramas en dos fases (capacidad que la model card atribuye a `edama-studio`).
- Servidor compatible con OpenAI para prototipos rapidos: lanzar `llama-server -m ... -ngl 99 -c 16384 --port 8080 --jinja` y consumir `/v1/chat/completions` desde una aplicacion de escritorio o web.
- Integracion con SillyTavern y juegos de rol narrativos: la model card indica conectividad directa via API compatible con OpenAI; existen repositorios hermanos de rol con cuantizaciones ternarias y LoRA de personajes para este escenario.
- Inferencia en entornos con VRAM limitada (16 GB o menos): el motor `edama-studio` admite colocar solo las capas no-expertas en GPU (~3,46 GiB) y ejecutar en CPU los expertos seleccionados con kernels AVX2+FMA escritos en C++17/Rust; la model card reporta 5,10 GiB de VRAM maxima y 16,93 tok/s en un limite de 8 GiB.
- Generacion de prosa con control de repeticiones: la model card menciona funciones de supresion de repeticiones en `edama-studio`, aplicables a contextos de generacion larga.
- Documentacion y pruebas en CI de modelos GGUF: usar `llama-cli` con los parametros documentados (`--temp 0.7 --top-p 0.9`) como referencia de calidad al verificar cargas y cuantizaciones.

## Benchmarks y rendimiento

La model card incluye mediciones de perplejidad y velocidad, no benchmarks clasicos (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible.

| Variante | Perplejidad (`-c 512 --chunks 8`) | Prompt (directo) | Generacion (directo) | Prompt (thinking) | Generacion (thinking) |
|---|---:|---:|---:|---:|---:|
| BF16 (modelo base) | 2,4485 ± 0,10134 | no disponible | no disponible | no disponible | no disponible |
| GGUF `Q8_0` | 2,4465 ± 0,10113 | 306,9 t/s | 264,5 t/s | 124,7 t/s | 109,5 t/s |

Velocidades medidas en una RTX PRO 6000 (`CUDA0`). La perplejidad de la cuantizacion `Q8_0` (2,4465) es practicamente identica a la del BF16 (2,4485), lo que sugiere que la perdida de calidad por la cuantizacion es despreciable segun los datos de la model card.

## Requisitos de hardware

- El archivo `Q8_0` ocupa 30,924 GiB en disco. Para cargarlo completamente en GPU se necesita un minimo de unos 31-32 GiB de VRAM (mas espacio para la cache KV), por lo que no cabe en GPUs de consumo de 24 GB.
- En GPUs de gran memoria (A100 40/80 GB, H100, RTX PRO 6000) se puede ejecutar en su totalidad con `-ngl 99`.
- En configuraciones con VRAM limitada, la model card documenta el uso de `edama-studio` con offload de expertos a CPU: el resultado reportado es de 5,10 GiB de VRAM maxima y 16,93 tok/s en un limite de 8 GiB, utilizando la variante ternaria `roleplay-ja-ternary` con `EdamaEngramSidecar`.
- La model card menciona uso de PyTorch con `kit/ --low-vram` en entornos de 16 GB o mas de VRAM para el modelo base BF16 (no para el GGUF).
- Opciones de despliegue: `llama-cli`, `llama-server` (compatible con OpenAI), `llama.cpp`; la model card tambien menciona `edama-studio` como aplicacion dedicada y proporciona un cuaderno de Google Colab (`colab/edama_quantized_colab_ja.ipynb`).
- Velocidad documentada (RTX PRO 6000, `Q8_0`): 306,9 t/s de prompt y 264,5 t/s de generacion en modo directo; 124,7 t/s y 109,5 t/s en modo thinking.
- No se indican requisitos concretos de RAM del sistema para el offload de CPU mas alla del caso `edama-studio`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada que permitan una comparativa cuantitativa fiable. Se puede comparar frente a las propias variantes de la familia del autor:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Calidad/PPL |
|---|---:|---:|---|---|---|
| `edama-petit-0.1-31b-a3b-novel-ja` (BF16) | 31,2B | 262.144 (segun GGUF derivado) | BF16 (16 bpw) | Apache-2.0 | PPL 2,4485 |
| `edama-petit-0.1-31b-a3b-novel-ja-gguf` (`Q8_0`) | 31,2B | 262.144 | GGUF Q8_0 (8,507 bpw) | Apache-2.0 | PPL 2,4465 |
| `edama-petit-0.1-31b-a3b-roleplay-ja-gguf` | 31,2B | no disponible | TQ2_0-Ternary, MXFP4_MOE, Q4_0, Q8_0 | Apache-2.0 (segun el repo) | no disponible |

Comparaciones con modelos de terceros (por ejemplo, otros MoE hibridos o modelos de escritura en japones) no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La especializacion es en prosa de novela japonesa; el uso generalista fuera de ese dominio no esta documentado y podria degradarse.
- Solo se publica cuantizacion `Q8_0` en GGUF: no hay versiones K-quant mas ligeras en este repositorio, por lo que el despliegue en GPUs de 24 GB requiere offload parcial o variantes de otros repositorios del autor.
- El soporte de idiomas se limita a japones e ingles; no hay evidencia de calidad en castellano.
- No se documentan apoyos de tool calling, function calling ni agentes; no debe asumirse su funcionamiento en pipelines de herramientas.
- Riesgo de alucinacion no evaluado en la informacion disponible; la model card no incluye seccion de evaluaciones de sesgos ni de seguridad.
- El modelo base es `third-intelligence/edama-petit-0.1-31b-a3b`, de terceros; la model card declara licencia Apache-2.0 tanto para el modelo base como para esta distribucion, pero conviene verificar los terminos y cualquier restriccion adicional del modelo base.
- La arquitectura `nemotron_h_moe` con capas Mamba-2 puede no estar soportada en todos los backends; requiere un `llama.cpp` reciente que implemente `nemotron_h_moe`.
- Los datos de velocidad y PPL se miden en una RTX PRO 6000 con configuracion documentada; los valores en otros equipos variaran, especialmente en escenario de offload de CPU.
- Los resultados de calidad literaria y perplejidad proceden del propio autor, sin validacion independiente.

## Enlaces

- Repo Hugging Face (GGUF Q8_0): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Modelo base BF16 (novela): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Modelo base original: `third-intelligence/edama-petit-0.1-31b-a3b` (citado en la model card; sin enlace directo en la informacion disponible)
- Repo GGUF roleplay: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf
- Repo BF16 roleplay con kit LoRA de personajes: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja
- Repo PyTorch W4A8 roleplay: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8
- Repo PyTorch ternario estricto roleplay: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary
- Aplicacion `edama-studio`: https://github.com/yebisu0529-ship-it/edama-studio
- Cuaderno Colab: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf/blob/main/colab/edama_quantized_colab_ja.ipynb
- `llama.cpp` (no incluido como enlace en la model card; disponible en GitHub)
