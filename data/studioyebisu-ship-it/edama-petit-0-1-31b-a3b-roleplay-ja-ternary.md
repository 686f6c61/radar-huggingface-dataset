# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary

## Resumen

`edama-petit-0.1-31b-a3b-roleplay-ja-ternary` es una version cuantizada en ternario estricto (`{-1, 0, +1}`) del modelo japones de rol y chat de personajes `edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja`, publicado por StudioYebisu-ship-it. Se trata de un modelo de tipo MoE (mixture of experts) con arquitectura hibrida Mamba/MoE (`nemotron_h`) de 31.2 mil millones de parametros totales y aproximadamente 3 mil millones activos (la nomenclatura "31b-a3b" asi lo indica), orientado a generacion de texto conversacional en japones e ingles.

Su relevancia tecnica radica en que comprime el 94,08 % de los parametros (los expertos enrutados de las 23 capas MoE) a un formato `Q2_0` ternario empaquetado en grupos de 64 pesos, con codigos restringidos a `{0, 1, 2}` (es decir, `{-escala, 0, +escala}`), eliminando por completo el codigo ilegal `+2`. El resultado es un repositorio de unos 11,14 GiB en disco (tres shards de safetensors) que permite cargar las 23 capas MoE simultaneamente en una GPU T4 de 15 GiB de Google Colab, con un pico de VRAM medido de 11,885 GiB en inferencia mas entrenamiento LoRA.

El modelo incorpora ademas un mecanismo propietario denominado Engram (un sidecar de memoria de lore de personaje) y un kit de adaptadores LoRA para personalizacion de personajes, lo que lo convierte en una propuesta orientada a despliegues de bajo coste en entornos de rol conversacional en japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba/MoE (`nemotron_h`), transformer/Mamba con capas MoE enrutadas |
| Parametros totales | 31,2 mil millones (31.2B) |
| Parametros activos | Aproximadamente 3 mil millones (indicado por "a3b" en el nombre; no se detalla cifra exacta) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternario estricto `Q2_0` (`edama_ternary_q2_v1`) en expertos enrutados; BF16 en capas no expertas (atencion, SSM, experto compartido, embeddings, salida) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (3 shards, 447 claves, ~11,14 GiB en disco) |

## Arquitectura y entrenamiento

La arquitectura es una variante hibrida Mamba/MoE identificada en los tags como `nemotron_h`, con 23 capas MoE cuyos expertos enrutados concentran 29.374.808.064 pesos (el 94,08 % del total de 31,2B). La cuantizacion ternaria se aplica exclusivamente a esos expertos enrutados mediante un empaquetado `Q2_0` en grupos de 64 pesos, resuelto con un solver exacto ponderado por imatrix. La distribucion de codigos resultante es: `-1` (codigo 0) con 7.455.345.081 pesos (25,380 %), `0` (codigo 1) con 14.478.240.718 pesos (49,288 %) y `+1` (codigo 2) con 7.441.222.265 pesos (25,332 %). El codigo ilegal `+2` (codigo 3) tiene 0 apariciones verificadas en las 46 matrices de expertos enrutados. El error relativo L2 medio es 0,4711 y el error L2 relativo ponderado medio es 0,3370.

Las capas no expertas permanecen en BF16 y ocupan 3,46 GiB en GPU. El modelo se construye sobre un modelo base con adaptadores LoRA de personaje (`edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja`) y se acompana de un sidecar `EdamaEngramSidecar` que actua como memoria de lore de personaje. La model card reporta una recalibracion ternaria del Engram (`EngramEdit`, 80 pasos con Adam en FP32) que reduce el NLL de sonda de 1,9670 a 1,7359. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y chat de personajes en japones e ingles.
- Soporte de plantilla de chat (`chat_template.jinja`) y turnos multi-turno via `ChatTurn`.
- Mecanismo Engram para inyeccion y recuperacion de lore de personaje (sidecar `EdamaEngramSidecar`), con opcion de edicion y recalibracion (`edit_engram_lore`).
- Entrenamiento de adaptadores LoRA sobre el backbone cuantizado (`train_lora`), con presupuesto de VRAM configurable.
- Modo de razonamiento desactivable mediante el parametro `enable_thinking` en `generate_reply`.
- Inferencia con particionado GPU/CPU configurable de capas MoE (`vram_budget_gib`, `headroom_gib`).
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Chat de rol de personajes en japones en entornos de bajo presupuesto: el modelo cabe en una GPU T4 de 15 GiB de Colab con las 23 capas MoE en GPU (pico de 11,885 GiB), lo que permite desplegar conversaciones de personaje con lore inyectado sin infraestructura dedicada.
- Creacion de personajes con memoria persistente: el sidecar Engram permite almacenar y recuperar lore de personaje (nombres, frases, objetos) de forma independiente al backbone, util para asistentes de rol con continuidad narrativa entre sesiones.
- Personalizacion de personajes mediante LoRA: el kit incluido (`train_lora`) permite ajustar adaptadores LoRA sobre el modelo ternario con presupuesto de VRAM controlado, adecuado para estudios pequenos que quieran crear personajes propios sin reentrenar el modelo completo.
- Prototipado de novelas interactivas y ficcion conversacional: el modelo base de la familia (`edama-petit-0.1-31b-a3b-novel-ja`) y este modelo de rol comparten backbone, lo que permite usar la misma infraestructura para narrativa y para dialogo de personajes.
- Evaluacion de cuantizacion ternaria en entornos academicos: el repositorio incluye `ternary_quant_config.json`, `edit_report.json` y scripts de auditoria que documentan la distribucion de codigos y los errores L2, utiles para investigacion sobre cuantizacion extrema de MoE.
- Demostraciones reproducibles en Google Colab: el notebook `colab/edama_quantized_colab_ja.ipynb` permite ejecutar inferencia, LoRA y calibracion de Engram en una sesion gratuita de Colab, adecuado para talleres y tutoriales.
- Despliegue de asistentes conversacionales en japones con requisitos de memoria reducidos: al comprimir el 94 % de los parametros a 2 bits ternarios, el modelo reduce el espacio en disco a ~11,14 GiB frente a las decenas de GiB de un BF16 equivalente, lo que facilita su distribucion y carga en entornos con almacenamiento limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas internas de cuantizacion y de recuperacion de lore:

| Metrica | Valor |
|---|---|
| Peso de expertos enrutados sobre el total | 94,08 % (29.374.808.064 pesos) |
| Codigos `-1` / `0` / `+1` | 25,380 % / 49,288 % / 25,332 % |
| Codigo ilegal `+2` | 0 (verificado en 46 tensores) |
| Error relativo L2 medio | 0,4711 |
| Error L2 relativo ponderado medio | 0,3370 |
| VRAM pico en inferencia + LoRA (r=16, 2 pasos) | 11,885 GiB reservados (23/23 capas MoE en GPU) |
| VRAM pico en calibracion `EngramEdit` in-place | 14,582 GiB reservados (11/23 GPU, 12 CPU) |
| Perdida LoRA (2 pasos, r=16) | 3,0082 → 2,7761 |
| NLL de sonda tras `EngramEdit` | 1,9670 → 1,7359 |
| Recuperacion de lore con Engram calibrado | Coincidencia completa en los ejemplos reportados |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,9 GiB de pico reservado con las 23 capas MoE en GPU y las capas no expertas en BF16 (3,46 GiB residentes en GPU).
- GPU recomendadas: NVIDIA T4 de 15 GiB (Google Colab Free) es el objetivo declarado y validado; GPUs con 16 GiB o mas (RTX 4080/4090, A10, L4) permiten margen adicional.
- Cabe en GPU de consumo: si, en tarjetas con al menos 15-16 GiB de VRAM; en GPUs con menos memoria es posible descargar capas MoE a CPU mediante el parametro `headroom_gib` (la model card demuestra 11/23 capas en GPU y 12 en CPU con `headroom_gib=7.6`).
- Opciones de despliegue: carga nativa con `transformers` y el paquete `edama_ft` (`load_ternary_edama_model`, `EdamaEngramSidecar`, `generate_reply`); notebook de Google Colab incluido. La familia dispone de versiones GGUF (`TQ2_0-Ternary`, `MXFP4_MOE`, `Q4_0`, `Q8_0`) en el repositorio hermano `edama-petit-0.1-31b-a3b-roleplay-ja-gguf`, lo que habilita despliegue con llama.cpp/Ollama en esa variante. No se documenta soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia de familia, el propio autor publica variantes del mismo backbone:

| Modelo | Formato | Tamano en disco | Licencia | Uso |
|---|---|---|---|---|
| `edama-petit-0.1-31b-a3b-roleplay-ja-ternary` (este) | Ternario `Q2_0` + BF16 no expertos | ~11,14 GiB | Apache 2.0 | Rol en japones, VRAM reducida |
| `edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja` | BF16 + LoRA | No disponible | Apache 2.0 | Modelo base de rol |
| `edama-petit-0.1-31b-a3b-roleplay-ja-gguf` | GGUF (`TQ2_0-Ternary`, `MXFP4_MOE`, `Q4_0`, `Q8_0`) | No disponible | Apache 2.0 | Despliegue con llama.cpp |
| `edama-petit-0.1-31b-a3b-roleplay-ja-w4a8` | PyTorch `W4A8` + Engram + LoRA | No disponible | Apache 2.0 | Cuantizacion 4 bits |
| `edama-petit-0.1-31b-a3b-novel-ja` | BF16 + LoRA | No disponible | Apache 2.0 | Novela en japones |

## Limitaciones y advertencias

- La cuantizacion ternaria introduce un error relativo L2 medio de 0,4711 en los expertos enrutados, lo que puede degradar la calidad respecto al modelo base BF16; no se han publicado evaluaciones comparativas de calidad.
- El modelo esta especializado en rol y chat de personajes en japones; su rendimiento en otras tareas (codigo, matematicas, razonamiento) no esta documentado.
- El soporte de idiomas se limita a japones e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- El mecanismo Engram y las utilidades `edama_ft` son codigo propietario del autor incluido en el repositorio (`kit/`); su mantenimiento, soporte y compatibilidad futura con versiones de `transformers` no estan garantizados.
- La recuperacion de lore con el Engram sin calibrar muestra "deriva parcial" segun la propia model card; se recomienda usar el sidecar calibrado (`adapters/edama-rp-engram-edited/`) para inyeccion de memoria.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no existe validacion comunitaria ni auditoria externa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los adaptadores LoRA de personaje incluidos pueden tener condiciones adicionales no detalladas; conviene revisar los repositorios de la familia antes de un despliegue comercial.
- Riesgo de alucinacion en la recuperacion de lore si el sidecar Engram no esta correctamente calibrado o si el lore excede la capacidad del sidecar.
- No se documenta longitud de contexto, por lo que no se puede garantizar el comportamiento en conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary
- Modelo base (LoRA kit de rol): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja
- Notebook de Google Colab: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary/blob/main/colab/edama_quantized_colab_ja.ipynb
- Variante novela BF16 + LoRA: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Variante novela GGUF (`Q8_0`): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Variante rol GGUF (`TQ2_0-Ternary`, `MXFP4_MOE`, `Q4_0`, `Q8_0`): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf
- Variante rol PyTorch `W4A8` + Engram + LoRA: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8
