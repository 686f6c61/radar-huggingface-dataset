# SergiioB/Qwen4-35B-A3B-XeBit8.6

## Resumen

Qwen4-35B-A3B-XeBit8.6 es una cuantizacion de 8 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario SergiioB. Se trata de un checkpoint nativo para Intel Arc Xe2 (Battlemage) pensado para el servidor de inferencia `xe-serve v0.5.0`, con un formato de pesos propietario basado en safetensors y una receta de cuantizacion All-W8A16 INT8. El modelo base es un transformer con arquitectura MoE (mixture of experts) de 35.484.935.331 parametros totales, con capacidades multimodales de imagen a texto.

La relevancia de esta ficha radica en que es una de las pocas cuantizaciones optimizadas especificamente para GPUs Intel Arc Battlemage (B50, B60, B65, B70, B580), un ecosistema con soporte de software mucho mas limitado que NVIDIA o AMD. El autor ofrece una escalera de cuatro niveles de cuantizacion (XeBit4.3, XeBit4.9, XeBit6.1 y XeBit8.6) con contextos verificados que llegan hasta 1M de tokens en configuraciones multi-GPU.

El checkpoint ocupa 34,9 GiB en disco (shards del decodificador) mas 851,8 MiB del modulo de vision empaquetado, y requiere 32,22 GiB de VRAM de pesos en configuracion TP=2. Esta pensado para despliegues en hardware Intel Arc profesional y de consumo, no en GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con vision, base Qwen4-35B-A3B |
| Parametros totales | 35.484.935.331 |
| Parametros activos | no disponible (modelo A3B, activacion estimada ~3B, dato no confirmado) |
| Longitud de contexto | 256K verificado en 2x B60; 896K verificado en 2x B65/B70 con `--tp 2`; hasta 917.504 tokens configurado en el ejemplo de arranque |
| Tipos de cuantizacion | All-W8A16 INT8 (8,56 bits por peso efectivos), W8A16 VNNI Hyper-Connections, `lm_head` W8A16 por fila; opciones `--bf16-head` y `--bf16-hc` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint nativo `xe-serve`), con `tensor_sha256_manifest.json` fail-closed |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) de 35.484.935.331 parametros totales, con 256 expertos enrutados segun la model card del checkpoint cuantizado. Incorpora un modulo de vision (`qwen4_vision.safetensors`, 851,8 MiB) que habilita la entrada multimodal imagen-texto. El checkpoint incluye lo que el autor denomina Hyper-Connections con cuantizacion W8A16 VNNI sin perdida, y un `lm_head` tambien en W8A16 por fila.

La cuantizacion aplica INT8 con activaciones en 16 bits (W8A16) a todas las capas densas, compartidas y a los 256 expertos MoE enrutados (`gate_up` y `down_proj`). El autor reporta 8,56 bits por peso efectivos sobre 35,0376B parametros del decodificador, excluyendo la tabla PLE (probabilistic lookup embedding) alojada en host/NVMe. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la informacion proporcionada solo cubre el checkpoint cuantizado.

## Capacidades

- Generacion de texto conversacional y multimodal (pipeline `image-text-to-text`).
- Razonamiento multi-paso y soporte de agentes, segun los tags y la orientacion del servidor `xe-serve`.
- Entrada de imagenes mediante el modulo de vision empaquetado (`--vision`).
- Decodificacion especulativa mediante DFlash-K7 (drafter de terceros, instalable como addon) con ganancias de throughput reportadas.
- Soporte de MTP (multi-token prediction) con opcion `--no-mtp` para liberar VRAM.
- Compatibilidad con adaptador Looped Adapter experimental (`--loop --loop-depth 2|3`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue de inferencia local en GPUs Intel Arc Battlemage: el checkpoint esta disenado para `xe-serve v0.5.0` sobre B50, B60, B65, B70 y B580, lo que permite servir un MoE de 35B en hardware Intel sin depender de CUDA.
- Procesamiento de documentos largos con vision: con 256K tokens verificados en 2x B60 y vision habilitada, se pueden analizar contratos, informes o expedientes completos con imagenes embebidas en una sola pasada.
- Atencion al cliente automatizada multi-turno: el contexto de 896K verificado en 2x B65/B70 permite mantener historiales de conversacion muy extensos con recuperacion de contexto sin truncar.
- Generacion de codigo con decodificacion especulativa: DFlash-K7 alcanza 218,20 tok/s a 0K y 183,62 tok/s a 8K en 2x B70, adecuado para asistentes de codigo interactivos.
- Analisis de imagenes en pipelines de vision por computador: el modulo de vision empaquetado permite clasificar, describir o extraer informacion de imagenes en flujos automatizados.
- Experimentacion con adaptadores Looped: el soporte `--loop` permite probar tecnicas de profundidad recursiva sobre el modelo con sobrecoste de VRAM medido (+2,27 GiB a 128K con T=3).
- Servicio de inferencia en estaciones de trabajo con multiples Arc Pro B70: el throughput de prefill de 7.943,1 tok/s a 2K y 7.253,2 tok/s a 8K en TP=2 lo hace viable para cargas de batch moderadas.

## Benchmarks y rendimiento

Calidad de cuantizacion medida contra referencia BF16 sin cuantizar (`xe-serve v0.5.0 --eval-seq-logits`, n=2.048, 4x512 ventanas):

| Dominio | Mean KL ↓ | Top-1 | Top-5 | Top-10 |
|---|---:|---:|---:|---:|
| WikiText-2 | 0,03194 | 91,55% | 99,80% | 99,95% |
| Code | 0,06848 | 94,09% | 99,51% | 99,85% |

Velocidad medida en 2x Arc Pro B70 (`--tp 2`, 17,84 GiB/GPU a 12K, `--no-vision`, n=3 mediana):

| Escenario | Throughput |
|---|---:|
| Prefill 2K | 7.943,1 tok/s |
| Prefill 8K | 7.253,2 tok/s |
| Serial 0K / 8K | 134,40 / 121,43 tok/s |
| DFlash-K7 0K / 8K | 218,20 / 183,62 tok/s |

Comparativa dentro de la escalera del autor (mismo modelo base, distintas cuantizaciones):

| Tier | bpw efectivos | Disco / VRAM pesos | WT2 Mean KL ↓ | Code Mean KL ↓ |
|---|---:|---:|---:|---:|
| XeBit4.3 | 4,29 | 17,5 / 16,24 GiB | 0,11106 | 0,18396 |
| XeBit4.9 | 4,91 | 20,0 / 18,74 GiB | 0,06581 | 0,11622 |
| XeBit6.1 | 6,11 | 24,9 / 23,66 GiB | 0,05206 | 0,10755 |
| XeBit8.6 | 8,56 | 34,9 / 32,22 GiB | 0,03194 | 0,06848 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: 32,22 GiB en TP=2 (17,84 GiB/GPU a 12K con `--no-vision`).
- Disco: 34,9 GiB de shards del decodificador mas 851,8 MiB de vision; la tabla PLE se descarga aparte (version completa o alternativa de 9,54 GiB para hosts con poca RAM o NVMe pequeno).
- GPUs soportadas: Intel Arc Battlemage B50, B60, B65, B70 y B580; verificado en Arc Pro B70 (32 GB) y 2x B60, 2x B65/B70.
- Configuraciones de contexto: 256K en 2x B60; 896K en 2x B65/B70 con `--tp 2`; para 1M + vision en 2x 32 GB se recomienda el tier XeBit6.1.
- No cabe en una unica GPU de consumo de 24 GB ni en GPUs NVIDIA; requiere hardware Intel Arc.
- Despliegue: exclusivamente mediante `xe-serve v0.5.0+`; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Carga en frio: ~6,86 s con `mmap-fast` PLE y 32 grafos de replay pregrabados en ~37 ms.
- Ahorro de VRAM: `--no-mtp` libera ~0,72 GiB en B60 de 24 GB o 2x B580; `--vision` anade +1,0 GiB y reduce ~44K de KV en 1 GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XeBit8.6 | 35,48B (MoE) | 896K verificado (2x B65/B70) | All-W8A16 INT8 | Intel Arc Battlemage | Apache 2.0 |
| Qwen4-35B-A3B-XeBit6.1 | 35,48B (MoE) | 1M + vision (2x B65/B70) | ~6,11 bpw | Intel Arc Battlemage | Apache 2.0 |
| Qwen4-35B-A3B-XeBit4.9 | 35,48B (MoE) | 1M (2x B65/B70) | ~4,91 bpw | Intel Arc Battlemage | Apache 2.0 |
| Qwen4-35B-A3B (BF16 original) | 35,48B (MoE) | no disponible | BF16 | Multiples (segun runtime) | Apache 2.0 |

Las alternativas comparables dentro de la informacion disponible son los otros tiers de la misma escalera del autor y el modelo base sin cuantizar. No se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de `xe-serve v0.5.0+`: no es compatible con runtimes estandar como vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Requiere hardware Intel Arc Battlemage; no funciona en GPUs NVIDIA ni AMD.
- La actualizacion desde `v0.4.x` exige recompilar los 19 paquetes de kernels AOT (`bash kernels/build_all.sh` o `./install.sh --install-bin`).
- El drafter DFlash es de terceros (repositorio RadixArk sin archivo de licencia) y no se empaqueta; se instala como addon con SHA-256 fijado.
- El adaptador Looped es experimental y anade sobrecoste de VRAM (+2,27 GiB a 128K con T=3 en TP=1).
- La cuantizacion introduce degradacion medible: Mean KL de 0,03194 en WikiText-2 y 0,06848 en codigo frente a BF16; mayor que tiers inferiores en tamano pero no identica al original.
- El checkpoint incluye un manifiesto SHA-256 fail-closed, lo que implica que cualquier discrepancia en los tensores impide la carga.
- Idiomas soportados no disponibles en la informacion proporcionada; riesgo de alucinacion y sesgos no documentados en la model card.
- El contexto maximo practico depende de la configuracion de GPU y del uso de vision; con `--vision` se pierden ~44K de KV en 1 GPU.
- La tabla PLE debe descargarse por separado y su version completa requiere RAM y NVMe suficientes.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit8.6
- Coleccion completa: https://huggingface.co/collections/SergiioB/xe-serve-qwen4-35b-a3b-intel-arc-battlemage-6b13db5dbb20ee56eb44363f
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio `xe-serve`: https://github.com/SergiioB/xe-serve
- Guia de actualizacion v0.5.0: https://github.com/SergiioB/xe-serve/blob/main/docs/AGENT-UPGRADE-v0.5.0.md
- Tiers de cuantizacion: https://github.com/SergiioB/xe-serve/blob/main/docs/QUANTIZATION-TIERS.md
- Benchmarks: https://github.com/SergiioB/xe-serve/blob/main/docs/BENCHMARKS.md
- Tier XeBit4.3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.3
- Tier XeBit4.9: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.9
- Tier XeBit6.1: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit6.1
- Tabla PLE compartida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Adaptador Looped: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
