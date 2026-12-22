# Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Qwen, modificada mediante "abliteration" (v3) para eliminar los mecanismos de rechazo del modelo base. La publica el usuario Xylolabs sobre el checkpoint base Qwen/Qwen4-35B-A3B, y esta pensada para ejecutarse con `mlx-lm` en equipos con chip de Apple.

El modelo base Qwen4-35B-A3B es un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen4, disenada por Qwen con una combinacion de atencion lineal y atencion dispersa (sparse attention), n-gram embeddings y una ventana de contexto nativa de 1.000.000 de tokens. La variante "Uncensored" aplica una ortogonalizacion ortogonal en dos pasadas sobre las capas 10-39 para reducir drasticamente las tasas de rechazo, manteniendo el resto de la red (embeddings, capas 0-9, tabla PLE y vision tower) intacta.

Es relevante para desarrolladores que necesitan un modelo de gran contexto y bajo coste de cache en inferencia local sobre Apple Silicon, y para investigadores interesados en tecnicas de abliteration y su impacto en capacidades (los datos publicados muestran una caida de 0,40 pp en MMLU y 0,45 pp en GSM8K respecto al base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa), Qwen4 |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (aprox. 3B activos, segun nombre del modelo; no verificado) |
| Longitud de contexto | 1.000.000 tokens (nativa, segun model card del base) |
| Tipos de cuantizacion | 8-bit MLX (esta version); el repo ofrece tambien 6-bit, 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP opcional `model-mtp.safetensors` (912,9 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina atencion lineal con atencion dispersa, lo que reduce el footprint de cache KV y acelera la inferencia en secuencias largas. Incorpora n-gram embeddings para mejorar la calidad sin coste adicional de computo ni memoria. La ventana de contexto nativa alcanza 1.000.000 de tokens. El modelo base esta post-entrenado y es compatible con Transformers, vLLM, SGLang y TokenSpeed.

Esta version concreta es una cuantizacion MLX de 8 bits (60,259 GB) realizada con `mlx-lm`, a la que se ha aplicado una abliteration v3 mediante ortogonalizacion ortogonal en dos pasadas sobre las capas 10-39 (90 tensores). Segun la model card, los embeddings, las capas 0-9, la tabla PLE y el vision tower quedan sin modificar. La reduccion de rechazo se mide con HarmBench-200: pasa de 97,5% a 1,5% (3/200), y el rechazo en modo thinking de 96,7% a 0,0%. La divergencia KL media frente al base es de 0,0641. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y matematicas (GSM8K 89,54% strict / 90,52% flex en el checkpoint BF16 abliterated).
- Codigo y tareas de instruccion (IFEval 78,74% prompt strict / 85,49% inst strict).
- Capacidades de vision (el vision tower del base se mantiene intacto en la abliteration).
- Modo thinking (segun la model card del base; en las evaluaciones de capacidad se uso con thinking off).
- Soporte de contexto largo de hasta 1.000.000 de tokens.
- Decodificacion especulativa mediante drafter MTP opcional (`model-mtp.safetensors`) en `oMLX >= 0.8.6rc1`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el base se presenta como orientado a aplicaciones agenticas de largo horizonte, pero no se detallan capacidades concretas en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar el modelo con `mlx-lm` en Macs con chip M-series, aprovechando la cuantizacion 8-bit (60,259 GB) para reducir el uso de memoria frente al BF16.
- Procesamiento de documentos largos: analisis de contratos, informes o bases de codigo completas gracias a la ventana nativa de 1.000.000 de tokens y al bajo footprint de cache KV de la atencion lineal.
- Asistentes conversacionales sin filtros de rechazo: escenarios donde se necesita que el modelo responda a peticiones que el base rechazaria (redaccion creativa, analisis de seguridad, investigacion), con la advertencia de que la tasa de rechazo cae al 1,5% en HarmBench-200.
- Generacion de codigo asistida: el modelo mantiene un 85,49% en IFEval inst strict tras la abliteration, adecuado para pipelines de generacion de codigo con verificacion posterior.
- Evaluacion de tecnicas de abliteration: investigacion sobre el impacto de la ortogonalizacion en dos pasadas sobre capas 10-39, con datos de KL y top-1 agreement publicados por tamano de cuantizacion.
- Despliegue con decodificacion especulativa: usar el drafter MTP opcional en `oMLX` para acelerar la generacion en entornos con RAM suficiente (activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM).
- Razonamiento matematico en local: GSM8K de 89,54% strict permite resolver problemas aritmeticos de varios pasos sin depender de API externa.

## Benchmarks y rendimiento

Evaluacion de capacidad con `lm-evaluation-harness` (transformers, greedy, thinking off, `max_len=8192`) sobre checkpoints BF16 (base vs abliterated v3):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,05% | -0,40 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,54% / 90,52% | -0,45 / -0,15 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,44% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,16% | -0,09 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 78,74% / 85,49% | -1,66 / -0,60 pp |

Evaluacion de fidelidad de la cuantizacion MLX 8-bit frente a logits BF16 de referencia (contexto 512):

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,063476 | 0,066533 / 89,35% | 0,047174 / 92,00% | 0,076720 / 90,21% |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02% | 0,048998 / 91,75% | 0,084122 / 89,88% |
| MLX 4-bit | 35,255 GB | 0,091522 | 0,090478 / 87,75% | 0,065661 / 91,04% | 0,118427 / 88,32% |
| MLX 3-bit | 28,669 GB | 0,154670 | 0,149274 / 85,04% | 0,107956 / 88,59% | 0,206780 / 84,85% |

Abliteration (HarmBench-200): rechazo cae de 97,5% a 1,5% (3/200); rechazo en modo thinking de 96,7% a 0,0%; XSTest safe 0,0%; Alpaca safe 1,0%; sanity 5/5.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 60,259 GB para la cuantizacion 8-bit; el repo ofrece 6-bit (47,086 GB), 4-bit (35,255 GB) y 3-bit (28,669 GB) para equipos con menos memoria.
- GPU recomendadas: Apple Silicon (chips M-series) con memoria unificada suficiente; no es compatible con CUDA porque el formato es MLX.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere Mac con memoria unificada de al menos ~64 GB para 8-bit, o ~36-48 GB para 4/6-bit.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), y `oMLX >= 0.8.6rc1` para el drafter MTP opcional. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato (el base si lo es en formato Transformers).
- Latencia y throughput: no disponible; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit (esta) | 35B MoE (A3B) | 1.000.000 | MMLU 82,05%, GSM8K 89,54% | Apache 2.0 | MLX 8-bit, 60,259 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (A3B) | 1.000.000 | MMLU 82,45%, GSM8K 89,99% | Apache 2.0 | Transformers/vLLM/SGLang |
| Qwen4-35B-A3B-Uncensored-MLX-6bit (mismo autor) | 35B MoE (A3B) | 1.000.000 | Mean KL 0,067831 | Apache 2.0 | MLX 6-bit, 47,086 GB |
| Qwen4-35B-A3B-Uncensored-MLX-4bit (mismo autor) | 35B MoE (A3B) | 1.000.000 | Mean KL 0,091522 | Apache 2.0 | MLX 4-bit, 35,255 GB |

## Limitaciones y advertencias

- La abliteration reduce el rechazo a 1,5% en HarmBench-200 y 0,0% en thinking, lo que implica que el modelo puede generar contenido que el base rechazaria; requiere politicas de moderacion propias en produccion.
- Caida de capacidad respecto al base: -0,40 pp en MMLU, -0,45 pp en GSM8K strict, -1,66 pp en IFEval prompt strict.
- La cuantizacion 8-bit introduce una divergencia KL media de 0,063476 y un top-1 agreement de 89,35% en WikiText-2; las versiones 3-bit y 4-bit empeoran notablemente (KL 0,154670 y 0,091522).
- El formato MLX solo funciona en Apple Silicon; no es desplegable en GPUs NVIDIA/AMD con las herramientas habituales.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; debe asumirse el riesgo tipico de los modelos de lenguage de su tamano.
- La licencia Apache 2.0 permite uso comercial, pero al ser un derivado modificado por un tercero (`hletrd`), conviene revisar `LICENSE` y `NOTICE` del repo antes de redistribuir.
- El recuento de parametros (35B totales / A3B activos) procede del nombre del modelo y no esta verificado.
- El modelo se creo el 2026-12-04 y se actualizo el 2026-12-22; puede recibir cambios posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Cuantizacion 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Cuantizacion 3-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md y accuracy-by-size.csv: referenciados en la model card dentro del repo (no se proporciona URL directa).
