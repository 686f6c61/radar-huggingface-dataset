# swbiggart/Qwen4-35B-A3B-UTQ-2.0bpw-12G

## Resumen

Qwen4-35B-A3B-UTQ-2.0bpw-12G es un checkpoint cuantizado del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario swbiggart. Se trata de una cuantizacion de tipo Unified Trellis Quantization (UTQ 0.1.0, formato de cable `utq.v1`) pensada para ejecutar el mismo archivo `.safetensors` sin re-codificacion tanto en NVIDIA CUDA (mediante vLLM o Transformers) como en Apple Silicon (mediante `utq omlx serve` o `utq.mlx`).

El checkpoint aplica una estructura uniforme con `K=1`, 2.0 bits por peso (bpw) en las capas enrutadas (routed), 4.0 bpw en las capas densas y 6.0 bpw en `lm_head`, combinando `nf4_ple_gs64`, `int8_gs64`, `nf4_mtp_gs64` y un refit de escalas en FP64. El payload de texto puro ocupa 10.14 GiB (11.40 GiB sin PLE) y la descarga completa con el PLE en NF4 (10.13 GiB) suma 21.54 GiB, lo que permite ajustar el modelo en una GPU NVIDIA de 16 GB (por ejemplo, RTX 5080) o en Apple Silicon con 16-24 GB de memoria unificada.

El modelo base es un MoE (Qwen4-35B-A3B) bajo licencia Apache 2.0, y este checkpoint mantiene esa licencia. Su relevancia actual radica en que demuestra una cuantizacion agresiva (2.0 bpw en capas enrutadas) con perdida de calidad medida en KL muy contenida (0.06788 nats en multi-dominio y 0.24619 nats en WikiText-2) y portabilidad cross-platform sin re-codificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B); cuantizacion UTQ (`utq.v1`) con `K=1` |
| Parametros totales | No disponible (el recuento de parametros no esta verificado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de vLLM usa `--max-model-len 12288` |
| Tipos de cuantizacion | UTQ 2.0 bpw routed / 4.0 bpw dense / 6.0 bpw `lm_head`; `nf4_ple_gs64`, `int8_gs64`, `nf4_mtp_gs64`, refit de escalas FP64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`utq.v1`); libreria `mlx`; compatible con vLLM, Transformers, oMLX y MLX |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un Mixture-of-Experts (MoE) de la familia Qwen4. Este checkpoint concreto no reentrena el modelo: aplica una cuantizacion post-entrenamiento denominada Unified Trellis Quantization (UTQ 0.1.0), con un formato de cable congelado `utq.v1` que permite que un unico archivo `.safetensors` se ejecute sin re-codificacion en CUDA (vLLM/Transformers) y en Apple Silicon (oMLX/MLX).

La estructura de cuantizacion es uniforme con `K=1`: 2.0 bpw para las capas enrutadas del MoE, 4.0 bpw para las capas densas y 6.0 bpw para `lm_head`. El payload de texto puro pesa 10.14 GiB (11.40 GiB sin PLE) y el PLE en NF4 anade 10.13 GiB, totalizando 21.54 GiB de descarga completa. La evaluacion de calidad se realizo sobre una cache de profesor unica congelada del 2026-12-20 (360 documentos multi-dominio / 253K tokens y 580 documentos de WikiText-2 / 148K tokens, con `max|Δteacher_nll| = 0.0`), obteniendo KL de 0.06719 nats (control con PLE en BF16) y 0.06788 nats (PLE en NF4 desplegado) en multi-dominio, y 0.24445 / 0.24619 nats en WikiText-2.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades detalladas del modelo base no disponibles en esta ficha).
- Ejecucion cross-platform sin re-codificacion: el mismo checkpoint corre en NVIDIA CUDA (vLLM, Transformers) y en Apple Silicon (oMLX, MLX).
- Soporte de `--language-model-only` en vLLM para despliegues solo-texto.
- Decodificacion con `xgrammar` en el flujo MLX (generacion restringida por gramatica).
- Capacidades de vision/audio: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue en GPU consumer de 16 GB: con `--language-model-only` y `--gpu-memory-utilization 0.95`, el checkpoint cabe en una RTX 5080 de 16 GB con 48.4K de KV cache y 15.0 GiB de RSS, alcanzando 208.5 tok/s. Es adecuado para prototipado local de un MoE de 35B sin necesidad de GPU de datacenter.
- Inferencia local en Apple Silicon: con 16-24 GB de memoria unificada, se puede servir mediante `utq omlx serve` o generar con `utq mlx generate`, lo que permite usar el modelo en portatiles Mac para tareas de generacion de codigo y texto.
- Generacion de codigo asistida: el ejemplo de la model card (`Write a Python LRU cache.`) y el soporte de `xgrammar` en MLX lo hacen util para generacion de codigo con restricciones gramaticales en entornos locales.
- Servidor de inferencia unificado CUDA/Apple: al usar el mismo archivo `.safetensors` en ambas plataformas, es adecuado para equipos que desarrollan en Mac y despliegan en NVIDIA sin re-cuantizar.
- Evaluacion de calidad de cuantizaciones: el checkpoint incluye metricas KL sobre caches de profesor congeladas, lo que lo hace util como referencia para comparar tecnicas de cuantizacion (UTQ frente a otras) en tareas de investigacion.
- Verificacion de integridad en pipelines: el comando `utq verify --strict-align --check-sha256` permite validar el checkpoint antes de servirlo, adecuado para pipelines de CI/CD que despliegan modelos cuantizados.
- Experimentacion con mezclas de dominios y presupuestos de CPU personalizados: el repositorio `Qwen4-35B-A3B-UTQ-Sources` permite explorar configuraciones de cuantizacion alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de divergencia KL frente a un profesor:

| Metrica | Control BF16 PLE | NF4 PLE desplegado |
|---|---|---|
| Multi-domain KL (nats) | 0.06719 | 0.06788 |
| WikiText-2 KL (nats) | 0.24445 | 0.24619 |

Datos de evaluacion: cache de profesor congelada del 2026-12-20 (360 documentos multi-dominio / 253K tokens; 580 documentos WikiText-2 / 148K tokens; `max|Δteacher_nll| = 0.0`).

Rendimiento de inferencia reportado: 208.5 tok/s en RTX 5080 (16 GB, `--language-model-only`, 48.4K KV cache, 15.0 GiB RSS).

## Requisitos de hardware

- VRAM estimada para inferencia: ajuste en GPU NVIDIA de 16 GB (`RTX 5080`) con `--language-model-only`; se recomienda 24 GB o mas para margen adicional.
- GPU recomendadas: NVIDIA RTX 5080 (16 GB) como minimo verificado; GPUs de 24 GB o mas para despliegues con mayor contexto o concurrencia.
- Apple Silicon: 16-24 GB de memoria unificada.
- Cabe en GPU consumer: si, en RTX 5080 de 16 GB con las opciones indicadas.
- Opciones de despliegue: vLLM (`--trust-remote-code`), Transformers, `utq omlx serve` (oMLX 0.8.7), `utq.mlx` (MLX).
- Latencia y throughput estimados: 208.5 tok/s en RTX 5080 con 48.4K de KV cache y 15.0 GiB de RSS (dato reportado por el autor).
- Tamano de descarga: 21.54 GiB completos (con PLE en NF4 de 10.13 GiB); payload de texto puro 10.14 GiB (11.40 GiB sin PLE).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UTQ-2.0bpw-12G | No disponible (MoE 35B-A3B) | No disponible (`--max-model-len 12288` en ejemplo) | KL multi-dominio 0.06788 nats; 208.5 tok/s en RTX 5080 | Apache 2.0 | Hugging Face (10 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / A3B activos (segun nombre) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| swbiggart/Qwen4-35B-A3B-UTQ-Sources | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras cuantizaciones (por ejemplo, GGUF Q4 o AWQ) en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado en la ficha; no se deben inferir tamano de pesos ni VRAM a partir del nombre del modelo.
- La cuantizacion a 2.0 bpw en capas enrutadas introduce perdida de calidad medible (KL de 0.06788 nats en multi-dominio frente a 0.06719 del control BF16), aunque contenida.
- El PLE en NF4 anade 10.13 GiB a la descarga; sin el, el payload de texto puro es de 10.14 GiB.
- Requiere `--trust-remote-code` en vLLM y el paquete `utq==0.1.0`, lo que implica ejecutar codigo remoto y una dependencia especifica del autor.
- El formato `utq.v1` es un formato de cable congelado de una implementacion concreta (`utq 0.1.0`); la compatibilidad futura depende del mantenimiento del repositorio `github.com/swbiggart/utq`.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni restricciones adicionales mas alla de la licencia Apache 2.0.
- El modelo tiene muy poca traccion (10 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de uso en produccion.
- El ejemplo de vLLM limita el contexto a 12288 tokens; no se indica la longitud de contexto nativa del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-2.0bpw-12G
- Repositorio UTQ y benchmarks completos: https://github.com/swbiggart/utq
- Fuentes de presupuestos de CPU y mezcla de dominios: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-Sources
- Panel de evaluacion publico: https://huggingface.co/datasets/swbiggart/utq-eval-public-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
