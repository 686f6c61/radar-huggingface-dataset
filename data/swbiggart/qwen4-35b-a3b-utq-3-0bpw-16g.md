# swbiggart/Qwen4-35B-A3B-UTQ-3.0bpw-16G

## Resumen

Qwen4-35B-A3B-UTQ-3.0bpw-16G es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B realizada por el autor swbiggart mediante Unified Trellis Quantization (UTQ 0.1.0, formato wire `utq.v1`). El checkpoint se distribuye en un unico archivo `.safetensors` que, segun la model card, se ejecuta sin re-codificacion tanto en NVIDIA CUDA (vLLM, Transformers) como en Apple Silicon (utq omlx serve, utq.mlx).

La cuantizacion aplica un esquema uniforme (K=1) con 3,0 bits por peso (bpw) en las capas enrutadas del MoE, 5,0 bpw en las capas densas y 6,0 bpw en `lm_head`, combinando `nf4_ple_gs64`, `int8_gs64` y `nf4_mtp_gs64` con un reajuste de escalas en FP64. El checkpoint completo ocupa 25,42 GiB e incluye 10,13 GiB de embeddings posicionales (PLE) en NF4; el payload de texto puro son 14,03 GiB. El objetivo declarado es caber en una GPU de 24 GB con margen para la cache KV, o en Apple Silicon con 24-32 GB de memoria unificada.

Es relevante porque propone un formato de cuantizacion unico y portable entre ecosistemas CUDA y MLX, algo poco comun en cuantizaciones de modelos MoE de este tamano, y porque el modelo base tiene 35B de parametros totales con solo 3B activos, lo que reduce el coste computacional por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) segun tags; detalles internos no disponibles |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de vLLM usa `--max-model-len 16384` |
| Tipos de cuantizacion | UTQ 0.1.0 (`utq.v1`): 3,0 bpw capas enrutadas, 5,0 bpw capas densas, 6,0 bpw `lm_head`; `nf4_ple_gs64`, `int8_gs64`, `nf4_mtp_gs64`, escalas FP64; tag adicional `8-bit` |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `utq.v1`); libreria MLX |

Datos adicionales del checkpoint: tamano del repo 27,3 GB; descarga completa 25,42 GiB; payload de texto puro 14,03 GiB; payload no-PLE 15,29 GiB; PLE en NF4 10,13 GiB.

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card proporcionada corresponde unicamente a la cuantizacion.

La innovacion destacable es el esquema UTQ (Unified Trellis Quantization), que combina cuantizacion trellis con precisiones mixtas por tipo de capa y un reajuste de escalas en FP64. El checkpoint se evaluo contra un cache de profesor congelado del 2026-12-20 (360 documentos multi-dominio, 253K tokens; 580 documentos de WikiText-2, 148K tokens; `max|Δteacher_nll| = 0.0`). La divergencia KL reportada es de 0,02451 nats (control con PLE en BF16) y 0,02479 nats (PLE en NF4 desplegado) en multi-dominio, y de 0,09633 / 0,09908 nats en WikiText-2, lo que indica una perdida de calidad muy contenida por la cuantizacion.

## Capacidades

- Generacion de texto en el modelo base Qwen4-35B-A3B; capacidades concretas de razonamiento, codigo o matematicas no detalladas en la informacion disponible.
- Ejecucion sin re-codificacion en dos ecosistemas: NVIDIA CUDA (vLLM, Transformers) y Apple Silicon (utq omlx serve, utq.mlx).
- Verificacion local de integridad del checkpoint con `utq verify --strict-align --check-sha256` (solo stdlib).
- Servidor compatible con oMLX 0.8.7 mediante wrapper de proceso local (`utq omlx serve`).
- Generacion standalone en MLX con `utq mlx generate` y soporte de `tiktoken` y `xgrammar` (gramaticas restringidas).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de 24 GB: el checkpoint esta disenado para caber en una GPU NVIDIA de 24 GB con margen para la cache KV, lo que permite servir un MoE de 35B en hardware de gama profesional (RTX 4090, L4, A10G) usando vLLM con `--max-model-len 16384`.
- Inferencia local en Mac: en Apple Silicon con 24-32 GB de memoria unificada se puede ejecutar el modelo via `utq omlx serve` o `utq mlx generate`, habilitando asistentes locales de codigo o chat sin GPU dedicada.
- Servicio de chat con contexto medio: el ejemplo de vLLM fija 16K tokens de contexto, adecuado para conversaciones multi-turno, resumen de documentos y analisis de codigo de tamano moderado.
- Generacion de codigo con gramaticas restringidas: el soporte de `xgrammar` en el path MLX permite forzar salidas JSON o esquemas concretos, util para extraccion estructurada y pipelines de datos.
- Evaluacion y reproducibilidad de cuantizaciones: el checkpoint incluye verificacion SHA-256 y metricas KL frente a un profesor congelado, por lo que sirve como referencia para comparar esquemas de cuantizacion en modelos MoE.
- Prototipado multiplataforma: al usar un unico `.safetensors` sin re-codificacion, un mismo artefacto puede desarrollarse en Mac y desplegarse en CUDA, reduciendo discrepancias entre entornos.
- Investigacion sobre cuantizacion trellis: el repo de UTQ y el dataset de evaluacion publica permiten reproducir y extender los experimentos con presupuestos de CPU personalizados y mezcla de dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de divergencia KL frente al modelo profesor:

| Metrica | BF16 PLE (control) | NF4 PLE (desplegado) |
|---|---|---|
| Multi-domain KL (nats) | 0,02451 | 0,02479 |
| WikiText-2 KL (nats) | 0,09633 | 0,09908 |

Evaluado sobre cache de profesor congelado del 2026-12-20 (360 docs multi-dominio / 253K tokens; 580 docs WikiText-2 / 148K tokens; `max|Δteacher_nll| = 0.0`).

## Requisitos de hardware

- VRAM estimada: 24 GB en GPU NVIDIA para el checkpoint completo con margen de cache KV (dato declarado en la model card).
- Memoria unificada en Apple Silicon: 24-32 GB.
- Tamano en disco: 27,3 GB de repo; descarga completa 25,42 GiB; payload de texto puro 14,03 GiB.
- GPU recomendadas: RTX 4090 (24 GB), L4, A10G o superiores en el rango de 24 GB; no se especifican modelos de datacenter como A100 u H100 en la informacion disponible.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) segun el dato de ajuste declarado.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 16384`), Transformers, `utq omlx serve`, `utq mlx generate`, verificacion con `utq verify`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UTQ-3.0bpw-16G | 35B totales / 3B activos (sin verificar) | No disponible (ejemplo con 16K) | UTQ 3,0 bpw enrutadas / 5,0 densas / 6,0 lm_head | Apache 2.0 | Hugging Face, repo 27,3 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (sin verificar) | No disponible | BF16 (presumible, no confirmado) | No disponible en la informacion | Hugging Face |
| Otras cuantizaciones del mismo base | 35B totales / 3B activos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de contexto de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y esta marcado como sin verificar; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion a 3,0 bpw en capas enrutadas introduce una divergencia KL no nula (0,02479 nats multi-dominio, 0,09908 nats WikiText-2) frente al modelo en BF16; en tareas sensibles a precision puede haber degradacion.
- El checkpoint requiere `--trust-remote-code` en vLLM y la instalacion del paquete `utq==0.1.0`, lo que implica ejecutar codigo de terceros.
- La ejecucion en Apple Silicon depende de oMLX 0.8.7 y de un wrapper de proceso local; no se garantiza compatibilidad con otras versiones.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse antes de desplegar.
- El modelo tiene 10 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-21) sin validacion comunitaria extensa.
- La longitud de contexto real del modelo base no se detalla; el ejemplo de 16K es solo una configuracion de servidor.

## Enlaces

- Hugging Face: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-3.0bpw-16G
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio UTQ y benchmarks completos: https://github.com/swbiggart/utq
- Fuentes de presupuestos CPU y mezcla de dominios: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-Sources
- Panel de evaluacion publica: https://huggingface.co/datasets/swbiggart/utq-eval-public-v1
