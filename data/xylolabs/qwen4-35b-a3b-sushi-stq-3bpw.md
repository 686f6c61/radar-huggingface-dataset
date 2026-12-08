# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-3bpw es una cuantizacion de 3 bits por peso (3bpw) del modelo Qwen4-35B-A3B, desarrollada por Xylolabs mediante su pipeline Sushi STQ. El modelo base, Qwen4-35B-A3B, es un modelo MoE (mixture of experts) de la familia Qwen4 de Alibaba, disenado para inferencia eficiente y aplicaciones agenticas de largo horizonte, con una ventana de contexto nativa de 1.000.000 de tokens y una arquitectura hibrida de atencion lineal y atencion dispersa.

Esta version cuantizada reduce el peso de los pesos GPU a 14.919 GiB (frente a los 18.671 GiB de la variante 4bpw y los 12.106 GiB de la 2.25bpw), lo que permite ejecutar el modelo en equipos Apple Silicon con 24 GB o mas de memoria unificada. Incluye el backbone de lenguaje completo, la torre de vision, el drafter MTP y una tabla n-gram por capa en BF16, sin omitir modulos.

La relevancia actual radica en que demuestra que un modelo MoE de ~29.000 millones de parametros reales (segun safetensors) puede desplegarse en hardware de consumo con una perdida de calidad controlada: un KL medio de 0.072025 y un 87.72% de acuerdo top-1 en WikiText-2 frente a la referencia BF16 en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa), con torre de vision y drafter MTP |
| Parametros totales | 28.923.571.603 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo base) |
| Longitud de contexto | 1.000.000 de tokens (ventana nativa del modelo base) |
| Tipos de cuantizacion | STQ 3bpw: PAIR1 mixto K=2.0-4.0 en expertos enrutados, SPEC1 K=6.0 en trunk, 8-bit group_size=64 afín en embeddings/LM head/router, BF16 en tabla n-gram |
| Idiomas soportados | no disponible (la evaluacion incluye fragmentos en coreano y codigo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 57.0 GB (53.07 GiB descargados; 14.919 GiB de pesos GPU residentes, 12.235 GB de shards de expertos enrutados) |
| Hardware objetivo | Apple Silicon con 24 GB+ de memoria unificada |
| Runtime requerido | `sushi` (beamivalice/sushi) con soporte Qwen4 STQ PAIR1/SPEC1 en macOS Apple Silicon |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal con atencion dispersa, disenada para reducir la huella de cache y acelerar la inferencia en secuencias largas, habilitando una ventana de contexto nativa de 1.000.000 de tokens. Es un modelo MoE con aproximadamente 3.000 millones de parametros activos sobre un total nominal de 35B (28.923.571.603 parametros reales en safetensors). Incluye una torre de vision (capacidad image-text-to-text), un drafter MTP para decodificacion especulativa y una tabla n-gram por capa en BF16 para decodificacion asistida. El modelo base esta post-entrenado y es compatible con Transformers, vLLM, SGLang y TokenSpeed.

La cuantizacion de Xylolabs aplica tecnicas especificas por clase de tensor: Full-Hessian LDLQ exacto por experto (ventana `pair1-w16-v1`) con refit ponderado por Hessiana (`svh`) y alineacion de escala KL de extremo a extremo. Los expertos enrutados usan PAIR1 mixto con K entre 2.0 y 4.0 mediante MCKP asimetrico global sobre 6 grupos; el trunk (atencion densa, DeltaNet, expertos compartidos, proyecciones PLE) usa SPEC1 K=6.0; embeddings, LM head, router y proyecciones pequenas usan 8-bit group_size=64 afín con Full-Hessian Block-OBS. El drafter MTP usa PAIR1 K=4.0. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de vision incluida.
- Razonamiento y codigo: la evaluacion incluye fragmentos de codigo como conjunto held-out.
- Capacidades multilingues: se evalua con fragmentos en coreano, aunque el listado completo de idiomas no esta disponible.
- Decodificacion especulativa mediante drafter MTP incluido.
- Decodificacion asistida por tabla n-gram por capa (BF16, sin perdida).
- Soporte de contexto muy largo (hasta 1.000.000 de tokens en el modelo base).
- Capacidades agenticas de largo horizonte heredadas de la arquitectura Qwen4 (el modelo base esta disenado para aplicaciones agenticas).
- Tool calling / function calling: no confirmado explicitamente para esta cuantizacion en la informacion disponible; el modelo base se sirve via Qwen Cloud con herramientas integradas oficiales, lo que sugiere soporte en el modelo original.

## Casos de uso

- Despliegue local en Apple Silicon: ejecutar un MoE de ~29.000 millones de parametros en un Mac con 24 GB o mas de memoria unificada usando `sushi serve`, ideal para desarrolladores que quieren inferencia privada sin GPU dedicada.
- Asistente conversacional de contexto largo: aprovechar la ventana de hasta 1.000.000 de tokens del modelo base para resumir o consultar documentos extensos, con la salvedad de que la cuantizacion a 3bpw introduce degradacion medible (KL 0.072).
- Procesamiento de documentos con imagen: al incluir la torre de vision, permite extraer y razonar sobre texto en imagenes (facturas, formularios, capturas) en un flujo image-text-to-text local.
- Generacion de codigo en entornos con recursos limitados: el modelo mantiene un 86.00% de acuerdo top-1 en fragmentos held-out (incluye codigo), adecuado para autocompletado y generacion asistida en estaciones de trabajo sin GPU de datacenter.
- Prototipado de agentes multi-paso: el drafter MTP y la tabla n-gram aceleran la decodificacion, lo que facilita iterar sobre flujos agenticos en local antes de escalar a la API oficial de Qwen Cloud.
- Evaluacion e investigacion de cuantizacion: sirve como referencia practica para estudiar el compromiso entre tamano (14.919 GiB de pesos GPU) y calidad (KL medio 0.072025) frente a las variantes 4bpw y 2.25bpw del mismo autor.
- Traduccion y procesamiento multilingue: la evaluacion held-out en coreano sugiere utilidad en tareas multilingues, aunque la cobertura completa de idiomas no esta documentada.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a log-probabilidades BF16 exactas en PyTorch, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K).

| Pack | Pesos GPU | Shards enrutados | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18.671 GiB | 16.263 GB | 0.044292 | 0.053673 / 90.27% | 0.025427 / 92.50% | 0.053775 / 88.80% |
| **Xylolabs 3bpw (este modelo)** | 14.919 GiB | 12.235 GB | 0.072025 | 0.089854 / 87.72% | 0.042563 / 90.48% | 0.083656 / 86.00% |
| Xylolabs 2.25bpw | 12.106 GiB | 9.215 GB | 0.130726 | 0.161252 / 83.91% | 0.084552 / 87.54% | 0.146374 / 80.66% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 14.919 GiB de pesos GPU residentes mas 12.235 GB de shards de expertos enrutados y 40.6 GiB de tabla n-gram transmitida por streaming; total del repo 53.07 GiB.
- Hardware objetivo declarado: Apple Silicon con 24 GB o mas de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el runtime `sushi` indicado, que esta limitado a macOS Apple Silicon; no se documenta despliegue en GPU NVIDIA para este formato STQ.
- Opciones de despliegue: `sushi serve` (beamivalice/sushi) exclusivamente para este formato. El modelo base sin cuantizar es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion STQ no.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-3bpw (este) | 28.923.571.603 reales (3B activos) | 1.000.000 | 0.072025 | apache-2.0 | Hugging Face, solo Apple Silicon via sushi |
| Qwen4-35B-A3B-Sushi-STQ-4bpw | mismo base | 1.000.000 | 0.044292 | apache-2.0 | Hugging Face, 18.671 GiB GPU |
| Qwen4-35B-A3B-Sushi-STQ-2.25bpw | mismo base | 1.000.000 | 0.130726 | apache-2.0 | Hugging Face, 12.106 GiB GPU |
| Qwen4-35B-A3B (base BF16) | 28.923.571.603 reales (3B activos) | 1.000.000 | referencia | apache-2.0 | Transformers, vLLM, SGLang, TokenSpeed, Qwen Cloud |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- Cuantizacion agresiva a 3bpw: la divergencia KL media de 0.072025 y el 86.00% de acuerdo top-1 en held-out implican degradacion perceptible frente al modelo BF16, especialmente en tareas sensibles a la precision.
- Dependencia de runtime: requiere `sushi` en macOS Apple Silicon; no es desplegable en vLLM, SGLang ni GPU NVIDIA en este formato, lo que limita su uso en produccion convencional.
- Streaming de la tabla n-gram: 40.6 GiB de tabla BF16 transmitida por streaming puede introducir latencia adicional en hardware con memoria justa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion puede amplificarlo en dominios especializados no cubiertos por la evaluacion (WikiText-2, chat y fragmentos de coreano/codigo).
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de seguridad en la informacion proporcionada.
- Idiomas: el listado completo de idiomas soportados no esta disponible; la evaluacion solo cubre coreano y codigo como held-out.
- Licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado; conviene validar en el dominio de produccion antes de desplegar.
- Popularidad muy baja (47 descargas, 0 likes) y fecha de creacion reciente: ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Variante 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Runtime sushi: https://github.com/beamivalice/sushi
- Repositorio del pipeline Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw/blob/main/BENCHMARKS.md
