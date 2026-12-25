# YTan2000/Qwen4.0-35B-A3B-TQ

## Resumen

Qwen4.0-35B-A3B-TQ es una familia de cuantizaciones GGUF de Qwen/Qwen4-35B-A3B, un modelo MoE híbrido de 35 mil millones de parámetros totales (3 mil millones activos) con arquitectura `qwen4exp` que combina Gated DeltaNet y capas de atención completa. Lo publica el usuario YTan2000 y usa formatos propietarios de cuantización (TQT y FNT-512/TQ_XS) que requieren el motor tqLLM 2.0.0+ o superior, no siendo compatibles con llama.cpp, Ollama o LM Studio estándar.

El modelo base ofrece una ventana de contexto nativa de 262.144 tokens, 40 capas y 256 expertos (8 activos más un experto compartido). Estas cuantizaciones incrustan la cabecera MTP (Multi-Token Prediction) en el propio GGUF, habilitando decodificación especulativa self-speculative con un vocabulario de borrador podado de 40.960 tokens, lo que reduce el coste de inferencia en GPU de consumo.

Su relevancia radica en que permite ejecutar un MoE de contexto largo en GPUs de 16-24 GB (V100, RTX 3090, RTX 5060 Ti) mediante cuantizaciones agresivas (3,1 bpw en TQ_XS, 4,125 bpw en TQT) con pérdida de fidelidad medida en KLD (0,1074 y 0,0580 frente a BF16 respectivamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp: MoE híbrido Gated DeltaNet + atención completa, 40 capas |
| Parametros totales | 35B (campos nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (8 de 256 expertos + experto compartido) |
| Longitud de contexto | 262.144 nativos; atención dispersa cuantizada con `--qsa-from 4096` |
| Tipos de cuantizacion | TQT (4,125 bpw, tipo 306), FNT-512 / TQ_XS (~3,1 bpw), MTP en IQ4 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF con tensor types propietarios (TQT tipo 306 y FNT-512) |

Tamaño del repositorio: 118 GB. Tamaños de los ficheros principales: TQ_XS 27,19 GB (25,32 GiB); TQT 31,36 GB (29,21 GiB); MTP1207-IQ4 0,51 GB; vocabulario de borrador 0,24 MB.

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts híbrido con 40 capas, 256 expertos (8 activos más uno compartido) y una combinación de Gated DeltaNet (atención lineal tipo SSM) con capas de atención completa. Incluye una capa de predicción multi-token (`nextn_predict_layers=1`, bloque `blk.40.*`) que actúa como draft nativo para decodificación especulativa, permitiendo que el modelo proponga candidatos y los verifique con el modelo principal (`--exact on` garantiza texto idéntico al modo sin especulación). La versión 1207 de la cabecera MTP se incorporó el 2026-12-07; los pesos del modelo principal no cambiaron.

Estas cuantizaciones incrustan el bloque MTP en IQ4 directamente en cada GGUF (block_count=41), de modo que no hace falta un drafter separado ni manifest `.tqfn`. Los datos de entrenamiento, número de tokens del dataset y si hubo RLHF o DPO no están disponibles en la model card proporcionada. El modelo base del que se parte es `Qwen/Qwen4-35B-A3B`.

## Capacidades

- Generación de texto con ventana de contexto nativa de 262.144 tokens y ejecución verificada hasta 256K en una RTX 3090 de 24 GB mediante `--qsa-from 4096`.
- Decodificación especulativa con MTP embebido y vocabulario de borrador de 40.960 tokens.
- Razonamiento multi-paso y modo de pensamiento configurable (thinking off en los benchmarks reportados).
- Generación de código; la model card reporta mejoras de decode de hasta 24-27 % en generación de código al actualizar la cabecera MTP 1207 en GB10.
- Clasificación conversational y pipeline de text-generation.
- Compatible con endpoints estándar (tag `endpoints_compatible`).
- Capacidad MoE con 8 expertos activos de 256, lo que mantiene el coste de inferencia cercano al de un modelo de 3B activos.
- Idiomas: inglés.

## Casos de uso

- Atención al cliente con contexto largo: la ventana de 262.144 tokens permite mantener historiales extensos y documentos de referencia sin cuantizar de forma agresiva; con `--qsa-from 4096` entra en una sola RTX 3090.
- Generación de código en pipelines de desarrollo: el modo MTP con decodificación especulativa acelera las respuestas de código (hasta 161 tok/s en RTX 5060 Ti 16 GB con TQT) y permite integrarlo en bucles de autocompletado.
- Procesamiento de documentos extensos en local: resumen y extracción sobre ficheros de cientos de miles de tokens en hardware de consumo, sin salto a la nube.
- Asistentes agenticos con múltiples pasos: el MoE mantiene calidad en razonamiento y el contexto largo permite conservar el estado intermedio de cadenas de herramientas.
- Evaluación de cuantizaciones en producción: al estar disponibles TQ_XS (KLD 0,1074) y TQT (KLD 0,0580) frente a BF16, el par permite elegir entre memoria y fidelidad según el caso.
- Despliegue self-hosted en Mac Apple Silicon o GB10: la model card reporta 135,5 tok/s en código y 88,8 tok/s en prosa con TQT y MTP 1207 en GB10.
- Servicios con requisitos de privacidad: al correr en hardware local con motor tqLLM (Docker `ytan2000/tqllm:latest`) y licencia Apache 2.0, encaja en entornos donde no se puede usar API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandinizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas propias:

| Prueba | Valor |
|---|---|
| KL divergencia TQ_XS vs BF16 | 0,1074 |
| KL divergencia TQT vs BF16 | 0,0580 |
| Decode GB10, código, TQT, MTP 1207 | 135,5 tok/s |
| Decode GB10, prosa, TQT, MTP 1207 | 88,8 tok/s |
| Decode RTX 5060 Ti 16 GB, código, TQT | 161,0 tok/s |
| Decode RTX 5060 Ti 16 GB, prosa, TQT | 126,5 tok/s |
| Mejora decode MTP 1207 vs anterior | +24-27 % código (GB10), +4-8 % prosa |
| Aceleración tqLLM 3.0.0 vs anterior | 2,97x en V100, 2,36x en 3090, 1,40x en 5060 Ti |

## Requisitos de hardware

- TQ_XS (25,32 GiB): cabe en V100 16 GB parcialmente con offload de PLE a host, y en RTX 3090 de 24 GB; en tarjetas de 16-24 GB requiere offload parcial de PLE al host.
- TQT (29,21 GiB): pensado para GPU de 24 GB con PLE en host, GB10 o Apple Silicon.
- Contexto largo: con `--qsa-from 4096` se pasa a atención dispersa cuantizada a partir de 4.096 tokens y se alcanzan 256K verificados en una sola RTX 3090 de 24 GB o en Mac Apple Silicon.
- Decodificación especulativa: requiere `--mtp --draft-vocab mtp-vocab/qwen4_40960.txt`; sin estos flags funciona en modo plano.
- Motor obligatorio: tqLLM 2.0.0+ (recomendada 3.0.0 o 3.2.0). No es compatible con llama.cpp, Ollama ni LM Studio estándar.
- Instalación: script `curl -fsSL https://tqllm.com/install.sh | bash`, imagen Docker `ytan2000/tqllm:latest` o `ghcr.io/turbo-tan/tqllm:latest`, o compilación de `tqserve` desde el repositorio GitHub.
- Latencia y throughput: los reportados en la tabla de benchmarks; no hay datos de latencia agregada (prefill/ttft) en la información disponible.

## Comparativa con modelos similares

No se han publicado datos de modelos comparables (mismo tamaño MoE o misma arquitectura híbrida) en la información disponible. Los únicos modelos mencionados en la model card son el propio modelo base `Qwen/Qwen4-35B-A3B` (BF16, sin cuantizar), el `UD-IQ4_XS` de Unsloth y una versión NVFP4, sin cifras comparativas de benchmarks.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4.0-35B-A3B-TQ (este) | 35B / 3B activos | 262.144 | Apache 2.0 | GGUF con tqLLM |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | 262.144 | no disponible en esta ficha | BF16 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los ficheros usan tipos de tensor propietarios (TQT tipo 306 y FNT-512) e impiden su carga en llama.cpp estándar, Ollama o LM Studio; el despliegue queda atado a tqLLM.
- El repo pesa 118 GB y conviven revisiones históricas (por ejemplo, las cabeceras MTP antiguas); una descarga puede ser de una revisión con cabecera antigua si no se fija la correcta.
- La cuantización a 3,1 bpw (TQ_XS) introduce una pérdida medible (KLD 0,1074 frente a BF16), lo que puede deteriorar tareas sensibles a la fidelidad.
- La model card solo declara inglés (`en`); el rendimiento multilingüe más allá del inglés no está verificado.
- Riesgo de alucinación no cuantificado en la información disponible.
- La verificación `--exact on` asegura paridad textual con el modo sin especulación, pero la salida no deja de ser la de un modelo de 3B activos, con las limitaciones inherentes a ese nivel de cómputo.
- La licencia Apache 2.0 cubre la cuantización, pero el modelo base proviene de Qwen y conviene revisar su licencia y términos de uso originales (no disponibles en esta ficha).
- La actualización del 2026-12-07 indica que el bloque MTP cambió y los pesos del modelo principal no; sin embargo, el TQ_XS con la nueva cabecera no tiene benchmark de velocidad propio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YTan2000/Qwen4.0-35B-A3B-TQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor tqLLM (web): https://tqllm.com
- Repositorio tqLLM: https://github.com/turbo-tan/tqllm
- Release tqLLM 3.0.0: https://github.com/turbo-tan/tqllm/releases/tag/v3.0.0
- Release tqLLM 3.2.0: https://github.com/turbo-tan/tqllm/releases/tag/v3.2.0
- Imagen Docker: `ytan2000/tqllm:latest` / `ghcr.io/turbo-tan/tqllm:latest`
- Commit del modelo base con MTP 1207: Qwen/Qwen4-35B-A3B commit `e45bb952`
