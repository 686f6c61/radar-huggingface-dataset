# swbiggart/Qwen4-35B-A3B-UTQ-5.0bpw-23G

## Resumen

Qwen4-35B-A3B-UTQ-5.0bpw-23G es una cuantización del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del modelo base) realizada por el usuario swbiggart mediante el formato Unified Trellis Quantization (UTQ 0.1.0, formato de cable `utq.v1`). El checkpoint se distribuye como un único archivo `.safetensors` que, según el autor, funciona sin recodificar tanto en NVIDIA CUDA (vLLM, Transformers) como en Apple Silicon (utq omlx serve, utq.mlx).

La relevancia de esta ficha reside en la técnica de cuantización: UTQ combina cuantización trellis con un presupuesto uniforme de 5.0 bits por peso (bpw) en las capas enrutadas, 6.0 bpw en las capas densas y 6.0 bpw en `lm_head`, con un refit de escalas en FP64. El autor reporta una divergencia KL de 0,00968 nats (control BF16 PLE) y 0,01015 nats (PLE NF4 desplegado) en un conjunto multidominio, y de 0,03370 / 0,03883 nats en WikiText-2.

El modelo está pensado para despliegue en equipos con 32 GB o más de VRAM en NVIDIA (RTX 5090 o GPU de 48-96 GB) o con 48-64 GB de memoria unificada en Apple Silicon, lo que lo sitúa en el rango de estaciones de trabajo de gama alta y servidores pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), según el tag del repositorio |
| Parametros totales | 35B (según la nomenclatura del modelo base; no verificado) |
| Parametros activos | 3B (según la nomenclatura del modelo base; no verificado) |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa `--max-model-len 16384`) |
| Tipos de cuantizacion | UTQ 0.1.0 (`utq.v1`): `nf4_ple_gs64`, `int8_gs64`, `nf4_mtp_gs64`, refit de escalas en FP64; 5.0 bpw enrutado / 6.0 bpw denso / 6.0 bpw `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de cable `utq.v1`) |
| Tamano del repo | 35,5 GB (payload de texto puro: 21,66 GiB; payload sin PLE: 22,92 GiB; descarga completa con PLE NF4 de 10,13 GiB: 33,05 GiB) |
| Libreria | mlx |
| Descargas / likes | 7 / 0 |
| Fecha de creacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B (commit `849378c8db0d4537b7c6731738147378729d8920`), un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura. El repositorio etiqueta la arquitectura como `qwen4_moe`. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

La innovación de este checkpoint es la cuantización UTQ (Unified Trellis Quantization, versión 0.1.0, formato `utq.v1`), que aplica cuantización trellis con presupuesto uniforme (K=1) y anclaje de techo: 5,0 bpw en las capas enrutadas del MoE, 6,0 bpw en las capas densas y 6,0 bpw en `lm_head`. El checkpoint incluye capas PLE (probablemente *per-layer embeddings* o *positional learned embeddings*, no se especifica en la documentación) cuantizadas en NF4 con grupo de 64 (`nf4_ple_gs64`, 10,13 GiB), además de `int8_gs64` y `nf4_mtp_gs64` (multi-token prediction). Las escalas se reajustan en FP64. El autor reporta métricas de fidelidad frente al modelo en BF16: KL multidominio de 0,00968 nats (control BF16 PLE) y 0,01015 nats (PLE NF4 desplegado), y KL en WikiText-2 de 0,03370 y 0,03883 nats respectivamente, evaluadas sobre una caché de profesor congelada del 2026-12-20 (360 documentos multidominio / 253K tokens y 580 documentos de WikiText-2 / 148K tokens, con `max|Δteacher_nll| = 0.0`).

## Capacidades

- Generación de texto en el modelo base Qwen4-35B-A3B; las capacidades específicas del modelo base no están detalladas en la información proporcionada.
- Razonamiento y generación de código: el ejemplo de la model card muestra la generación de una caché LRU en Python, lo que confirma soporte de código.
- Capacidades multilingües: no disponibles (el repositorio no declara idiomas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: el checkpoint incluye `nf4_mtp_gs64` (multi-token prediction), lo que sugiere soporte de decodificación especulativa o predicción de múltiples tokens; no se detalla su funcionamiento.
- Ejecución multiplataforma: un único checkpoint funciona en NVIDIA CUDA (vLLM, Transformers) y Apple Silicon (utq omlx serve, utq.mlx) sin recodificar.
- Verificación de integridad: el comando `utq verify` permite comprobar alineación estricta y SHA-256.

## Casos de uso

- Inferencia local en estaciones de trabajo Apple Silicon: con 48-64 GB de memoria unificada, el modelo se sirve mediante `utq omlx serve` o `utq mlx generate`, lo que permite ejecutar un MoE de 35B en un Mac Studio o MacBook Pro de gama alta sin GPU dedicada.
- Servicio en GPU NVIDIA de gama alta: con 32 GB o más de VRAM (RTX 5090 o GPU de 48-96 GB), se despliega con `vllm serve` usando `--max-model-len 16384`, adecuado para servir cargas de trabajo de generación de texto y código en un servidor pequeño.
- Generación de código asistida: el ejemplo de la model card genera una caché LRU en Python; el modelo puede integrarse en asistentes de programación o pipelines de revisión de código.
- Evaluación de técnicas de cuantización: investigadores que comparan UTQ frente a GGUF, AWQ o GPTQ pueden usar este checkpoint junto con el panel de evaluación público `swbiggart/utq-eval-public-v1` y la caché de profesor congelada para reproducir las métricas KL.
- Presupuestos de cuantización personalizados: el repositorio `swbiggart/Qwen4-35B-A3B-UTQ-Sources` permite mezclar dominios y ajustar presupuestos de CPU, útil para adaptar el checkpoint a un hardware concreto.
- Despliegue híbrido CUDA/Apple: al compartir el mismo formato `utq.v1`, un equipo puede desarrollar en Mac y desplegar en NVIDIA sin reconvertir pesos, lo que simplifica los flujos de trabajo de I+D.
- Verificación de integridad en producción: `utq verify --strict-align --check-sha256` permite auditar el checkpoint antes de cargarlo en un entorno de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al modelo BF16:

| Metrica | BF16 PLE (control) | NF4 PLE (desplegado) |
|---|---|---|
| KL multidominio (nats) | 0,00968 | 0,01015 |
| KL WikiText-2 (nats) | 0,03370 | 0,03883 |

Evaluado sobre la caché de profesor congelada del 2026-12-20: 360 documentos multidominio / 253K tokens y 580 documentos de WikiText-2 / 148K tokens, con `max|Δteacher_nll| = 0.0`.

## Requisitos de hardware

- VRAM estimada para inferencia: 32 GB o más en NVIDIA CUDA (el autor indica `RTX 5090` o GPU de 48-96 GB); 48-64 GB o más de memoria unificada en Apple Silicon.
- Descarga completa: 33,05 GiB (incluye PLE NF4 de 10,13 GiB); payload de texto puro 21,66 GiB; payload sin PLE 22,92 GiB.
- GPU NVIDIA recomendadas: RTX 5090 (32 GB), GPU de 48-96 GB (A6000, L40S, A100 80 GB, H100).
- Apple Silicon: Mac con 48-64 GB o más de memoria unificada.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) según el autor; no en GPUs de 24 GB o menos.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 16384`), Transformers, `utq omlx serve` (wrapper oMLX 0.8.7), `utq mlx generate` (MLX independiente). Requiere `pip install utq==0.1.0` y, para MLX, `utq[mlx,vlm]==0.1.0`, `tiktoken` y `xgrammar`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. La siguiente tabla recoge únicamente los datos objetivos disponibles del checkpoint:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UTQ-5.0bpw-23G | 35B totales / 3B activos (según nomenclatura) | no disponible | UTQ `utq.v1` (safetensors) | Apache 2.0 | Hugging Face, 7 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (según nomenclatura) | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Alternativas de cuantización (GGUF, AWQ, GPTQ) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es una cuantización de terceros (swbiggart) del modelo base Qwen/Qwen4-35B-A3B; la calidad final depende del proceso UTQ y de la fidelidad reportada por el autor (KL de 0,01015 nats multidominio y 0,03883 nats en WikiText-2), no de una evaluación independiente.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él; las cifras de 35B/3B provienen únicamente de la nomenclatura del modelo base.
- El repositorio tiene 7 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- Requiere el paquete `utq==0.1.0` y `--trust-remote-code` en vLLM; el código remoto debe auditarse antes de ejecutarlo en entornos sensibles.
- La longitud de contexto máxima no está documentada; el ejemplo de vLLM usa 16.384 tokens, pero no se confirma que sea el límite del modelo.
- No se declaran idiomas soportados ni sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen/Qwen4-35B-A3B y los términos de UTQ antes de desplegar.
- Riesgo de alucinación: no evaluado en la información proporcionada; aplican los riesgos habituales de los modelos de lenguaje.
- El formato `utq.v1` es propietario del ecosistema UTQ; no es compatible con llama.cpp, Ollama ni GGUF sin conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-5.0bpw-23G
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio UTQ y benchmarks completos: https://github.com/swbiggart/utq
- Presupuestos de CPU personalizados y mezcla de dominios: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-Sources
- Panel de evaluación público: https://huggingface.co/datasets/swbiggart/utq-eval-public-v1
