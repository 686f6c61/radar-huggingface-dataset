# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja

## Resumen

`edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja` es un paquete integral publicado por StudioYebisu-ship-it que adapta el modelo base `third-intelligence/edama-petit-0.1-31b-a3b` al roleplay de personajes en japones. Incluye el modelo completo fusionado en BF16 (con proporciones de mezcla `rp:1.0 + novel:0.15`), adaptadores LoRA independientes, una memoria externa condicionada llamada `EdamaEngramSidecar` con herramienta de edicion `EngramEdit`, y un kit autocontenido para crear LoRA de personaje propios a partir de datos de tono del usuario (CSV, guiones Markdown, JSON/JSONL) con entrenamiento en Google Colab y VRAM de 16 GB o mas.

El modelo base es un hibrido Mamba-2 + Attention con MoE de 128 expertos y 52 capas (`NemotronHForCausalLM`), con 31,2B parametros totales y 3,2B activos en BF16. El repositorio pesa 63,9 GB y se distribuye bajo licencia Apache-2.0, con soporte para japones e ingles. Su relevancia radica en que combina un modelo grande de arquitectura dispersa con un flujo de trabajo reproducible para personalizar personajes conversacionales, algo poco habitual en el ecosistema abierto.

La propuesta de valor no es solo el modelo, sino el ecosistema: versiones cuantizadas en GGUF, W4A8 y ternario estricto, un motor de inferencia hibrido propio (`edama-studio`) y guias para que un agente de IA genere automaticamente el dataset de tono y el parche de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + Attention con MoE de 128 expertos (`NemotronHForCausalLM`) |
| Parametros totales | 31,2B (31.2B) |
| Parametros activos | 3,2B (3.2B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16; GGUF (`TQ2_0-Ternary`, `MXFP4_MOE`, `Q4_0`, `Q8_0`); PyTorch W4A8 (Group-64 INT4 x FP8/INT8); ternario estricto `{-1, 0, +1}` |
| Idiomas soportados | japones (`ja`), ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (12 shards BF16 en este repo, 59,57 GiB); GGUF en repositorios derivados |

## Arquitectura y entrenamiento

El modelo base `edama-petit-0.1-31b-a3b` es un transformer hibrido de 52 capas que intercala bloques Mamba-2 (modelo de espacio de estados) con capas de atencion y una mezcla de expertos de 128 expertos con 3,2B parametros activos sobre 31,2B totales. Esta estructura apunta a reducir el coste de inferencia respecto a un transformer denso del mismo tamano, manteniendo una ventana de contexto eficiente en secuencias largas. El autor no detalla la composicion del dataset de preentrenamiento ni si se aplicaron etapas de RLHF o DPO sobre el modelo base.

Este repositorio aplica un ajuste fino con mezcla de datos (`rp:1.0 + novel:0.15`) orientado a roleplay de personajes en japones, y distribuye ademas adaptadores LoRA, un ejemplo editado de la memoria `EngramEdit` y un kit de entrenamiento que convierte datasets de tono en LoRA de personaje. El proceso de creacion de LoRA se ejecuta en Google Colab con un notebook que detecta sobreajuste, valida la coherencia del pronombre de primera persona y de posibles meta-mensajes de IA, y anade automaticamente el bloque `system`. La sintesis opcional de datos se hace mediante la API de `GEMINI_API_KEY` (etiquetado en el repositorio como "gemini-4-neon"), solo en niveles de pago del notebook.

## Capacidades

- Generacion de texto en japones e ingles con foco en roleplay de personajes.
- Conversaciones multi-turno con mantenimiento de tono y registro mediante LoRA de personaje.
- Separacion entre conocimiento del personaje (memediante `EngramEdit`) y estilo del habla (memediante LoRA), lo que permite actualizar identidad y recuerdos de forma independiente.
- Memoria externa condicionada (`EdamaEngramSidecar`) inyectable en tiempo de ejecucion, con aproximadamente 560 MB por parche en version BF16.
- Compatibilidad con servidores estilo OpenAI (`/v1/chat/completions`) a traves de `edama-studio`, lo que habilita integracion con SillyTavern y clientes parecidos.
- Herramientas para crear datasets de tono a partir de CSV, guiones Markdown `---` y JSONL de mensajes OpenAI/ShareGPT, con modo sin API (`DATASET_MODE = "my_dataset"`) o con sintesis via API (`gemini_neon_api`).
- Modo de memoria solo para personajes cuyo tono aun no esta entrenado (`DATASET_MODE = "engram_only"`).
- No consta soporte de tool calling, vision, audio ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- **Roleplay conversacional de personaje original**: el modelo permite fijar personalidad via `system`, fijar memoria con `EngramEdit` y entrenar tono con LoRA sobre 30-200 conversaciones, algo adecuado porque el kit incluye validacion de coherencia pronominal y alerta de sobreajuste.
- **Estudio de escritura de novela japonesa**: el repo hermano `edama-petit-0.1-31b-a3b-novel-ja` reutiliza la misma base y `edama-studio` incorpora vista previa vertical y generacion de trama en dos fases, lo que sirve para borradores largos en japones.
- **Personajes con memoria persistente**: usar `EdamaEngramSidecar` en CPU permite mantener recuerdos y datos biograficos en un parche de 560 MB sin reentrenar pesos, lo que libera al LoRA para tareas puramente de estilo.
- **Despliegue en Google Colab T4 (15 GB)**: las versiones GGUF (`TQ2_0-Ternary` 9,55 GiB, `MXFP4_MOE` 16,39 GiB, `Q8_0` 30,92 GiB) y W4A8 (19,04 GiB, cuatro shards) estan pensadas para ese entorno, lo que permite prototipar sin GPU dedicada.
- **Integracion con SillyTavern u otros frontales de chat**: al exponer un endpoint OpenAI-compatible desde `edama-studio`, se puede conectar como backend de un front-end de roleplay que espere `/v1/chat/completions`.
- **Creacion de kits de personajes de forma asistida por agente**: el archivo `AI_AGENT_HOWTO_JA.md` esta pensado para pegarlo a un agente de IA que conduce una entrevista socratica (round 1) y genera el dataset de tono y el parche de memoria listos para entrenar.
- **Prototipado en GPU de consumo con motor hibrido**: con `edama-studio` solo se cargan en GPU las capas no expertas (unos 3,46 GiB), mientras que los expertos se cuantizan o triternarizan en CPU y se calculan con kernels AVX2+FMA en C++17/Rust; el autor reporta un pico de 5,10 GiB y 16,93 tok/s en un tope duro de 8,0 GiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor si reporta metricas operativas concretas de su motor propio `edama-studio`, en modo `roleplay-ja-ternary` con `EdamaEngramSidecar` descargado a CPU y tope duro de 8,0 GiB:

| Metrica | Valor |
|---|---|
| Pico de VRAM | 5,10 GiB |
| Decodificacion | 16,93 tok/s |
| Mejora frente a offload via PCIe | 2,81x |
| Capas no expertas en GPU | ~3,46 GiB |
| Expertos cuantizados en CPU | 23/23 residentes en GPU en modo ternario, 6 activos por token |

No se compara contra modelos de la misma categoria ni se ofrecen resultados de benchmarks academicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- **BF16 completo (este repo)**: 12 shards, 59,57 GiB en disco; requiere GPU con 80 GB (A100/H100) o inferencia offload muy agresiva. No es apto para consumer GPU en ejecucion directa.
- **PyTorch W4A8**: 19,04 GiB repartidos en cuatro shards (Group-64 INT4 x FP8/INT8); soporta T4 de 15 GiB segun el autor.
- **GGUF**: cuatro variantes empaquetadas en `edama-petit-0.1-31b-a3b-roleplay-ja-gguf`:
  - `TQ2_0-Ternary`: 9,55 GiB.
  - `MXFP4_MOE`: 16,39 GiB.
  - `Q4_0`: 16,55 GiB.
  - `Q8_0`: 30,92 GiB (A4W8 KV).
- **Ternario estricto `{-1, 0, +1}`**: 12,20 GiB en tres shards; el autor indica que permite carga en GPU de los 23/23 expertos MoE.
- **Motor `edama-studio`**: pico de 5,10 GiB en un tope duro de 8,0 GiB, con expertos calculados en CPU mediante AVX2+FMA (C++17/Rust).
- **GPU recomendadas**: A100/H100 para BF16; RTX 4090, L4, RTX 3090 o similar para cuantizado; T4 (15 GiB) en Colab para W4A8 y las GGUF de menor peso.
- **Opciones de despliegue**: `edama-studio` (motor propio, con servidor `/v1/chat/completions`), `llama.cpp`/Ollama sobre GGUF, y carga con transformers y `NemotronHForCausalLM` para los formatos PyTorch.
- **Latencia y throughput**: 16,93 tok/s en decodificacion con el motor hibrido sobre 8,0 GiB; no hay cifras publicadas para el resto de configuraciones.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. La tabla siguiente resume solo las variantes del mismo modelo publicadas por el mismo autor, que sirven como referencia interna, no como alternativas de tercera parte.

| Modelo | Peso en disco | Formato | Uso previsto |
|---|---|---|---|
| `roleplay-character-lora-kit-ja` (este repo) | 59,57 GiB BF16 + kit | safetensors, LoRA, Engram | Roleplay japones con personalizacion |
| `roleplay-ja-gguf` | 9,55 / 16,39 / 16,55 / 30,92 GiB | GGUF | Inferencia en consumer GPU / Colab |
| `roleplay-ja-w4a8` | 19,04 GiB (4 shards) | PyTorch W4A8 | T4 15 GiB |
| `roleplay-ja-ternary` | 12,20 GiB (3 shards) | PyTorch ternario | GPU de 16 GB con expertos residentes |
| `novel-ja` | 58,34 GiB BF16 | safetensors | Escritura de novela |
| `novel-ja-gguf` | 30,92 GiB Q8_0 | GGUF | Escritura de novela en Colab |

Modelos comparables de terceros: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **No contiene personaje fijo**: el modelo, el LoRA y la memoria `adapters/edama-rp-engram/` no incluyen la personalidad de Serafina ni de otro personaje concreto; `adapters/edama-rp-engram-edited/` es un ejemplo de validacion de `EngramEdit`, no un personaje listo para uso comercial.
- **Solo japones e ingles**: no hay soporte multilingue declarado para castellano u otros idiomas.
- **Riesgo de alucinacion**: el modelo es de generacion de texto libre sin citacion ni verificacion; en roleplay, los hechos de mundo (lugar, equipo, biografia) deben fijarse via `EngramEdit` o `system` para evitar mezclas.
- **Sobreajuste en LoRA personalizados**: el kit lo intenta mitigar ajustando pasos segun el tamano de dataset, pero los datasets de 30-200 conversaciones siguen siendo propensos a sobreajuste; conviene validar con el showcase `edama_base_vs_ft_showcase.ipynb`.
- **Calidad de datos de tono**: el notebook detecta cambios de primera persona y meta-mensajes de IA, pero la calidad del tono resultante depende directamente de la del dataset subido.
- **Sintesis via API**: la generacion de datos con `gemini_neon_api` requiere nivel de pago de Colab y clave `GEMINI_API_KEY`; sin clave hay que usar `DATASET_MODE = "my_dataset"`.
- **Licencia**: Apache-2.0 en este repo; el resto de repositorios de la familia declaran la misma licencia, pero conviene verificar antes de reempaquetar en un producto comercial. El modelo base y las dependencias (Mamba-2, tooling del motor) tienen su propia licencia.
- **Recuento de parametros no verificado**: el propio repo advierte que el reclamo de 31,2B/3,2B no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM sin medir.
- **Motor y dependencias**: `edama-studio` depende de kernels C++17/Rust con AVX2+FMA; no habra aceleracion en CPU sin estas instrucciones.
- **Contexto**: la longitud de contexto no se ha publicado en la informacion disponible, por lo que no conviene disenar conversaciones largas fiandose de una ventana concreta.

## Enlaces

- Modelo (este repo): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Repositorio GGUF roleplay: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf
- Repositorio W4A8: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8
- Repositorio ternario: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary
- Repositorio novela BF16: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Repositorio novela GGUF: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Motor `edama-studio`: https://github.com/yebisu0529-ship-it/edama-studio
- Colab LoRA de personaje: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja/blob/main/kit/colab/edama_character_lora_neon.ipynb
- Colab comparativa base vs fine-tuned: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja/blob/main/kit/colab/edama_base_vs_ft_showcase.ipynb
- Guia de creacion de personajes: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja/blob/main/CHARACTER_GUIDE_JA.md
- Guia para agentes: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja/blob/main/AI_AGENT_HOWTO_JA.md
