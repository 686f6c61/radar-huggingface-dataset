# swbiggart/Qwen4-35B-A3B-UTQ-3.6bpw-18G

## Resumen

Qwen4-35B-A3B-UTQ-3.6bpw-18G es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B (un modelo de mezcla de expertos, MoE, de 35B de parametros totales con 3B activos segun la nomenclatura del ID) publicada por el usuario swbiggart. No es un modelo nuevo, sino un checkpoint cuantizado en formato UTQ (Unified Trellis Quantization, version 0.1.0 del wire format utq.v1) que, segun la model card, se ejecuta sin recodificar tanto en NVIDIA CUDA (vLLM, Transformers) como en Apple Silicon (utq omlx serve, utq.mlx).

La relevancia de esta publicacion radica en el objetivo de comprimir un modelo MoE de 35B a un tamano de descarga de 27,62 GiB (16,22 GiB de payload puro de texto y 10,13 GiB de PLE en NF4) manteniendo una fidelidad de distribucion declarada por el autor (KL de 0,06447 nats en WikiText-2 frente a 0,06094 del control BF16 PLE). El autor reporta que el modelo cabe en una GPU de 24 GB (RTX 4090) con 196,4 tok/s, 38,2K de contexto KV y 14,8 GiB de RSS, y en Apple Silicon de 32-48 GB (M4 Pro 48 GB, 54,7 tok/s sin MTP y 60,5 tok/s con MTP).

La ficha se limita a los datos aportados por la model card y los metadatos de Hugging Face; el resto de especificaciones del modelo base (arquitectura exacta, contexto nativo, idiomas, entrenamiento) no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`); arquitectura interna del modelo base no detallada |
| Parametros totales | 35B (segun el ID del modelo base; no verificado en la card) |
| Parametros activos | 3B (segun el sufijo A3B del ID; no verificado en la card) |
| Longitud de contexto | No disponible en la card; el ejemplo de vLLM usa `--max-model-len 16384` y se reportan 38,2K de KV en RTX 4090 |
| Tipos de cuantizacion | UTQ (Unified Trellis Quantization), `utq.v1`; `nf4_ple_gs64`, `int8_gs64`, `nf4_mtp_gs64`, refit de escalas en FP64; 3,59 bpw en expertos enrutados, 5,0 bpw en densos, 6,0 bpw en `lm_head`; tag `8-bit` |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`utq.v1`), compatible con vLLM, Transformers y MLX |

Otros datos de la card: tamano del repo 29,7 GB; descarga completa 27,62 GiB (con 10,13 GiB de NF4 PLE); payload puro de texto 16,22 GiB; payload no-PLE 17,48 GiB.

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B (commit `849378c8db0d4537b7c6731738147378729d8920`). La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento, por lo que no hay datos sobre numero de tokens, composicion del dataset, RLHF, DPO u otras tecnicas de alineacion. El tag `qwen4_moe` indica que el modelo base es de mezcla de expertos.

La innovacion tecnica destacable es el esquema de cuantizacion UTQ (Unified Trellis Quantization, version 0.1.0, wire format `utq.v1` congelado). La cuantizacion es por experto (`K=2`) y combina varios formatos: `nf4_ple_gs64` para el modulo PLE, `int8_gs64` para las capas densas, `nf4_mtp_gs64` para el modulo MTP (multi-token prediction) y un refit de escalas en FP64. El autor declara que el mismo `.safetensors` se ejecuta sin re-codificacion en CUDA (vLLM, Transformers) y en Apple Silicon (MLX, oMLX), lo que es el rasgo diferenciador frente a cuantizaciones especificas de una sola plataforma. Se reporta un "blind X_ood PASS" en la validacion de estructura.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B es un modelo de lenguaje de proposito general; la card no detalla capacidades especificas.
- Capacidades de vision: la card menciona "Full VLM" y "VLM PASS" en el contexto de la prueba en RTX 4090, lo que sugiere soporte multimodal en el modelo base, aunque no se detalla.
- Codigo: el ejemplo de quickstart genera una cache LRU en Python, lo que indica uso habitual para generacion de codigo.
- Multi-token prediction (MTP): el checkpoint incluye un modulo MTP cuantizado (`nf4_mtp_gs64`) y se reportan velocidades con y sin MTP (54,7 vs 60,5 tok/s en M4 Pro 48 GB).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking u otras capacidades especiales: no disponibles.

## Casos de uso

- Inferencia local en GPU de consumo: el checkpoint cabe en una RTX 4090 de 24 GB con 38,2K de contexto KV y 196,4 tok/s, lo que permite ejecutar un modelo MoE de 35B en hardware de gama alta de consumo sin cuantizacion adicional.
- Despliegue en Apple Silicon: con 32-48 GB de memoria unificada (M4 Pro 48 GB reportado, con Δswap = 0 MB) se puede servir el modelo mediante `utq omlx serve` o `utq mlx generate`, util para desarrollo local en portatiles y estaciones Mac.
- Servicio de inferencia con vLLM: la card proporciona un comando `vllm serve ... --trust-remote-code --max-model-len 16384`, lo que permite integrar el modelo en un servidor OpenAI-compatible para aplicaciones de chat o generacion de codigo.
- Generacion de codigo asistida: el ejemplo de quickstart (`Write a Python LRU cache`) y la compatibilidad con xgrammar (grammar-constrained decoding) lo hacen adecuado para generacion de codigo estructurado en entornos de desarrollo.
- Evaluacion y reproducibilidad de cuantizaciones: el comando `utq verify --strict-align --check-sha256` y las metricas KL publicadas (0,01692 nats en multi-domain y 0,06447 nats en WikiText-2 frente al control BF16) permiten usar el checkpoint como referencia reproducible para estudiar el impacto de la cuantizacion UTQ.
- Investigacion sobre cuantizacion hibrida CUDA/MLX: al ser un unico safetensors valido para vLLM y MLX sin re-codificar, sirve como banco de pruebas para comparar rendimiento y fidelidad entre plataformas.
- Uso multimodal (si se confirma el soporte VLM del base): la card menciona "Full VLM" y "VLM PASS" en la prueba en RTX 4090, lo que sugiere posible uso para tareas de vision-lenguaje, aunque no se detallan las capacidades.

## Benchmarks y rendimiento

La card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de cuantizacion (KL frente al modelo BF16) y de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Multi-domain KL (control BF16 PLE / NF4 PLE desplegado) | 0,01605 / 0,01692 nats |
| WikiText-2 KL (control BF16 PLE / NF4 PLE desplegado) | 0,06094 / 0,06447 nats |
| Evaluacion | Cache de profesor unico congelada 2026-12-20: 360 docs multi-domain (253K tokens), 580 docs WikiText-2 (148K tokens), max abs delta teacher NLL = 0,0 |
| Velocidad en RTX 4090 (24 GB) | 196,4 tok/s, 38,2K KV, 14,8 GiB RSS |
| Velocidad en M4 Pro 48 GB | 54,7 tok/s sin MTP / 60,5 tok/s con MTP, Δswap = 0 MB |

No se han publicado resultados de benchmarks de tareas (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM en NVIDIA: la card reporta encaje en 24 GB (RTX 4090) con 14,8 GiB de RSS, 38,2K de contexto KV y 196,4 tok/s. No se detallan requisitos para otras GPU.
- GPU recomendadas: RTX 4090 (24 GB) es la unica GPU NVIDIA verificada en la card. Para H100, A100 u otras no hay datos.
- Apple Silicon: encaje en 32-48 GB de memoria unificada; probado en M4 Pro 48 GB con 54,7 tok/s (sin MTP) y 60,5 tok/s (con MTP) y Δswap = 0 MB.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB segun la card.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code`), Transformers, MLX (`utq mlx generate`), oMLX (`utq omlx serve`). Requiere `pip install utq==0.1.0` (o `utq[mlx,vlm]==0.1.0` para MLX).
- Latencia y throughput: 196,4 tok/s en RTX 4090; 54,7-60,5 tok/s en M4 Pro 48 GB. No se reporta latencia (TTFT).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni de sus benchmarks ni de sus especificaciones verificadas). La unica comparacion interna disponible es frente al control BF16 PLE del propio modelo base:

| Version | Peso de descarga | Multi-domain KL | WikiText-2 KL |
|---|---|---|---|
| Qwen4-35B-A3B-UTQ-3.6bpw-18G (NF4 PLE) | 27,62 GiB | 0,01692 nats | 0,06447 nats |
| Control BF16 PLE (referencia) | No disponible | 0,01605 nats | 0,06094 nats |

## Limitaciones y advertencias

- Es una cuantizacion de terceros (swbiggart), no una publicacion oficial de Qwen; la fidelidad y el comportamiento pueden diferir del modelo base original.
- La cuantizacion introduce perdida de fidelidad medible: KL de 0,06447 nats en WikiText-2 frente a 0,06094 del control BF16 (aumento de aproximadamente 0,0035 nats).
- Requiere codigo remoto (`--trust-remote-code`) y el paquete `utq==0.1.0` para cargar el checkpoint; no es un safetensors estandar cargable con Transformers sin esa dependencia.
- El alcance del recuento de parametros no esta verificado; no se deben inferir tamano de pesos ni VRAM a partir del ID.
- No hay datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad en tareas especificas (razonamiento, codigo, matematicas).
- El contexto nativo del modelo base no se detalla; el ejemplo de vLLM limita a 16384 tokens y en RTX 4090 se reportan 38,2K de KV, pero no se especifica el maximo soportado.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B, que no se detallan en la informacion disponible.
- Modelo con muy poca traccion (9 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento.
- La evaluacion de fidelidad se basa en un unico cache de profesor congelado; no hay evaluacion independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-3.6bpw-18G
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio UTQ y benchmarks completos: https://github.com/swbiggart/utq
- Fuentes de presupuestos CPU y mezcla de dominios: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-Sources
- Panel de evaluacion publico: https://huggingface.co/datasets/swbiggart/utq-eval-public-v1
