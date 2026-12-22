# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8

## Resumen
edama-petit-0.1-31b-a3b-roleplay-ja-w4a8 es una version cuantizada en W4A8 (pesos INT4 agrupados en grupos de 64 y activaciones de 8 bits) de un modelo de rol y chat de personajes en japones, derivado de `third-intelligence/edama-petit-0.1-31b-a3b`. Lo publica el usuario `StudioYebisu-ship-it` y esta pensado para ejecutarse en entornos con VRAM muy limitada, en concreto Google Colab Free con GPU T4 de 15 GiB, donde el autor reporta pruebas de humo completas de inferencia, recuperacion de conocimiento mediante el modulo Engram y entrenamiento LoRA.

El modelo emplea una arquitectura hibrida `nemotron_h` que combina capas Mamba (SSM) con capas de mezcla de expertos (MoE) y atencion, con 31b de parametros totales y unos 3b activos por token segun la nomenclatura `31b-a3b`. Se distribuye en 4 shards de safetensors (unos 17,97 GiB en disco) junto con un sidecar externo `EdamaEngramSidecar` en BF16 y un kit de LoRA para personajes.

Su relevancia reside en que demuestra una via practica de servir un MoE de 31b en hardware consumer de gama baja mediante cuantizacion W4A8 con offload parcial de expertos a CPU, manteniendo calidad de personaje y recall de lore en japones, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H hibrida: Mamba (SSM) + atencion + MoE |
| Parametros totales | 31b (aproximado, segun nombre del modelo) |
| Parametros activos | 3b (aproximado, segun nombre `a3b`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 group-64 INT4 en expertos enrutados + BF16 en capas no expertas; fallback dinamico INT8 por token; ruta FP8 E4M3 en sm_89+ |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (4 shards, formato `edama_w4a8_g64_v1`), mas sidecar BF16 y kit Python |

## Arquitectura y entrenamiento
El modelo base `third-intelligence/edama-petit-0.1-31b-a3b` sigue la arquitectura `nemotron_h`, que combina capas de espacio de estados (Mamba) con capas de atencion y bloques MoE. En esta release W4A8, los expertos enrutados (que representan el 94,08 % de los parametros) se almacenan en INT4 con signo en grupos de 64 (`up_packed`/`down_packed` con escalas BF16) y se calculan con activaciones de 8 bits. Las capas no expertas (atencion, SSM, experto compartido, embeddings y salida) permanecen en BF16 y ocupan 3,46 GiB en GPU.

La cuantizacion se calibro con busqueda en rejilla de clipping ponderada por imatrix, con un error L2 relativo medio de 0,1027 y un error L2 relativo ponderado por pesos de 0,0705. En GPUs Ada, Hopper o Blackwell (`sm_89+`) se usa la ruta FP8 E4M3 con `torch._scaled_mm`; en T4 (`sm_75`) o CPU se aplica un fallback INT8 simetrico dinamico por token. El modelo se acompana de un sidecar externo `EdamaEngramSidecar` en BF16 con edicion de lore (`EngramEdit`) y de un kit de LoRA para personajes (`kit/`), que permite ajuste fino por personaje sin recargar el modelo completo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en japones e ingles, orientada a rol y chat de personajes.
- Recuperacion de conocimiento de lore mediante el modulo Engram, con sidecar editable para fijar nombres propios, tics de habla y detalles de personaje.
- Entrenamiento de LoRA por personaje con el kit incluido (`train_lora`), validado en T4 con una reduccion de loss de 2,9696 a 2,6954 en 2 pasos.
- Ejecucion con presupuesto de VRAM configurable (`vram_budget_gib`, `headroom_gib`) y offload parcial de expertos MoE a CPU fijada en memoria.
- Compatibilidad con `transformers` y con `endpoints_compatible` segun las etiquetas del repositorio.
- Modo de generacion sin etiquetas think (`enable_thinking=False` en la API de ejemplo).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso
- Chat de personajes en japones en entornos de bajo presupuesto: el modelo cabe en una T4 de 15 GiB con 12 de 23 capas MoE en GPU y 11 en CPU fijada, lo que permite desplegar un personaje conversacional en Colab Free sin GPU de gama alta.
- Prototipado rapido de bots de rol para juegos o novelas interactivas: el kit de LoRA permite entrenar un adaptador por personaje y cambiar de personalidad sin redistribuir el modelo base.
- Fijacion de lore y nombres propios mediante Engram: el sidecar `edama-rp-engram-edited` permite corregir detalles como nombres de objetos o tics de habla sin reentrenar, util en mundos ficticios con terminologia consistente.
- Evaluacion de tecnicas de cuantizacion W4A8 en MoE: el repositorio incluye configuracion de cuantizacion, notebook de Colab y metricas de error, lo que lo hace util como banco de pruebas para investigadores que comparan INT4/INT8/FP8 en arquitecturas hibridas.
- Despliegue en CPU o GPU antigua: la ruta de fallback INT8 dinamico por token permite inferencia en CPU y en T4, ampliando el alcance a entornos sin Tensor Cores FP8.
- Generacion de dialogos y guiones en japones para contenido narrativo: el modelo esta especializado en conversacion de personaje, adecuado para producir lineas de dialogo coherentes con un perfil definido.
- Fine-tuning ligero en hardware limitado: el autor confirma entrenamiento LoRA dentro del limite de 15 GiB, lo que permite adaptar el modelo a un personaje concreto en una sola GPU consumer.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son las pruebas de humo del autor en Colab Free T4 con limite duro de 15,0 GiB:

| Modo de prueba | Backend | Capas MoE GPU/CPU | VRAM pico asignada / reservada | Loss LoRA en 2 pasos | Recall de lore Engram |
|---|---|---|---|---|---|
| Inferencia + Engram | `fp8_e4m3fn_scaled_mm` (sm_89+) | 12 / 23 GPU, 11 CPU fijada | 11,414 / 11,461 GiB | no aplica | Coincidencia de tic de habla (omision de `だ` final); deriva del nombre del orbe a `翠嵐の宝珠` con sidecar editado en zero-shot |
| Inferencia + Engram + LoRA | `dynamic_int8_per_token` (compatible T4) | 12 / 23 GPU, 11 CPU fijada | 11,485 / 11,721 GiB | 2,9696 -> 2,6954 | Coincidencia exacta: `「風は嘘をつかない、ただ運ぶだけだ」` y `「碧澪の星珠（へきれいのせいじゅ）」` |

## Requisitos de hardware
- VRAM estimada: unos 11,5 GiB de pico en el modo probado con 12 de 23 capas MoE en GPU y 11 en CPU fijada, dentro de un limite duro de 15,0 GiB.
- Capas no expertas en BF16 residentes en GPU: 3,46 GiB.
- Tamano en disco del repositorio: 1,1 GB segun metadatos de Hugging Face, aunque la model card indica unos 17,97 GiB para los 4 shards; existe discrepancia entre ambos datos.
- GPU recomendadas: Ada, Hopper o Blackwell (`sm_89+`) para la ruta FP8 con Tensor Cores; T4 (`sm_75`) o CPU para el fallback INT8 dinamico.
- Cabe en GPU consumer: si, en T4 de 15 GiB con offload parcial de expertos; no se documenta su encaje en GPUs consumer de menos VRAM.
- Opciones de despliegue: carga mediante `transformers` y el modulo `edama_ft` del kit (`load_w4a8_edama_model`, `EdamaEngramSidecar`, `generate_reply`); notebook de Colab incluido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta release W4A8 (existen releases GGUF separadas en la misma familia).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-roleplay-ja-w4a8 | 31b totales / ~3b activos | no disponible | Pruebas de humo en T4: 11,7 GiB pico, recall de lore exacto con LoRA | Apache-2.0 | Hugging Face, PyTorch W4A8 |
| edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja | 31b totales / ~3b activos | no disponible | BF16 de referencia, sin cuantizar | Apache-2.0 | Hugging Face, BF16 + LoRA Kit |
| edama-petit-0.1-31b-a3b-roleplay-ja-gguf | 31b totales / ~3b activos | no disponible | Variantes `TQ2_0-Ternary`, `MXFP4_MOE`, `Q4_0`, `Q8_0` | Apache-2.0 | Hugging Face, GGUF |
| edama-petit-0.1-31b-a3b-roleplay-ja-ternary | 31b totales / ~3b activos | no disponible | Ternario estricto `{-1, 0, +1}` | Apache-2.0 | Hugging Face, PyTorch |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de otras familias.

## Limitaciones y advertencias
- Modelo especializado en rol y chat de personajes en japones; su rendimiento fuera de ese dominio no esta documentado.
- El recall de lore depende del sidecar Engram: en modo zero-shot con el sidecar editado se observo deriva en el nombre de un objeto (`翠嵐の宝珠`), corregida al aplicar LoRA.
- La cuantizacion INT4 introduce error medible (error L2 relativo medio de 0,1027 en los expertos), lo que puede degradar la fidelidad en tareas sensibles.
- Existe una discrepancia entre el tamano del repositorio indicado en los metadatos (1,1 GB) y el tamano en disco de los shards indicado en la model card (17,97 GiB); conviene verificar antes de planificar el despliegue.
- La ruta FP8 requiere `sm_89+`; en T4 o CPU se usa un fallback INT8 con posible impacto en latencia y calidad no cuantificado.
- No se documentan longitudes de contexto, datos de entrenamiento ni evaluaciones de sesgo; el riesgo de alucinacion en lore no esta medido.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de terceros (`third-intelligence/edama-petit-0.1-31b-a3b`) y conviene revisar sus terminos.
- El repositorio no presenta descargas ni likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8
- Modelo base de la release: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja
- Modelo base original: `third-intelligence/edama-petit-0.1-31b-a3b` (referenciado en la model card, sin URL directa)
- Notebook de Colab: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8/blob/main/colab/edama_quantized_colab_ja.ipynb
- Novel BF16 + LoRA: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Novel GGUF Q8_0: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Roleplay GGUF: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf
- Roleplay ternario: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary
