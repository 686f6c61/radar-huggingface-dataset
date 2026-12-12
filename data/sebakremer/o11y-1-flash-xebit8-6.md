# SebaKremer/o11y-1-flash-XeBit8.6

## Resumen

o11y-1-flash-XeBit8.6 es una cuantización de 8 bits del modelo grafanalabs/o11y-1-flash, un modelo de lenguaje especializado en observabilidad (Prometheus, PromQL, LogQL, TraceQL y Grafana) desarrollado por Grafana Labs sobre la base de Qwen3.5-27B. La versión que nos ocupa la publica el usuario SebaKremer y emplea el formato propietario XeBit8.6 (int8_had128_v1), diseñado para ejecución nativa sobre GPUs Intel Arc Xe2 (Battlemage) mediante el runtime xe-serve.

El modelo conserva la arquitectura qwen3_5 de 27B en variante densa híbrida, con 48 capas Gated-DeltaNet y 16 capas de atención completa con compuertas, además de una cabeza MTP (multi-token prediction) integrada que actúa como borrador especulativo. La cuantización aplica una rotación de Sylvester Hadamard por bloques de 128 con semilla fija (had_seed=101) sobre las 496 proyecciones lineales, lo que permite mantener una fidelidad media de 41,06 dB de SQNR respecto a BF16.

Su relevancia actual radica en dos factores: por un lado, traslada un modelo de dominio muy específico (diagnóstico de sistemas y consultas de observabilidad) a hardware Intel Arc, un ecosistema con menos soporte de cuantización que NVIDIA o AMD; por otro, demuestra que la decodificación especulativa nativa (MTP-K3) funciona sobre este stack con tasas de aceptación superiores al 59 % y velocidades de decodificación cercanas a 66-68 tok/s en configuraciones de dos GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5, densa híbrida: 48 capas Gated-DeltaNet + 16 capas Gated Full-Attention + cabeza MTP nativa |
| Parametros totales | 27.324.601.856 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (nativo, con KV en BF16 o INT8) |
| Tipos de cuantizacion | XeBit8.6 (int8_had128_v1), W8A16 en decode/verify y W8A8 en prefill; rotación Hadamard por bloques de 128 |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (18 shards, 28,23 GiB en total) |

## Arquitectura y entrenamiento

La arquitectura subyacente es qwen3_5 en configuración densa de 27B, con un diseño híbrido que combina 48 capas Gated-DeltaNet (atención lineal con estado recurrente) y 16 capas de atención completa con compuertas. Esta mezcla reduce el coste de atención en contextos largos manteniendo capacidad de recuperación global. El checkpoint incluye además una cabeza MTP (multi-token prediction) de 0,79 GiB que actúa como borrador especulativo nativo, lo que permite decodificación especulativa sin un modelo drafter externo. La torre de visión del modelo base se ha eliminado en esta versión, por lo que el checkpoint es exclusivamente de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. El modelo base (grafanalabs/o11y-1-flash) está especializado en observabilidad y construido sobre Qwen3.5-27B / Qwen3.8-27B, pero los detalles de su pipeline de entrenamiento no se detallan en la model card de esta cuantización. La innovación técnica destacable de esta versión es la cuantización XeBit8.6: una rotación Hadamard ortogonal por bloques de 128 aplicada antes de la cuantización INT8, que reduce los valores atípicos y permite una fidelidad de 41,06 dB de SQNR medio frente a BF16 en las 496 proyecciones lineales rotadas.

## Capacidades

- Generación de texto conversacional en inglés, orientada a dominios técnicos de observabilidad.
- Consultas PromQL, LogQL y TraceQL: el modelo está especializado en la sintaxis y semántica de estos lenguajes de consulta.
- Diagnóstico de sistemas y razonamiento sobre métricas, logs y trazas de Grafana.
- Tool calling mediante llamadas XML paralelas, verificado en el endpoint OpenAI HTTP `/v1/chat/completions`.
- Decodificación especulativa nativa vía cabeza MTP con `--mtp-k 3`, con tasas de aceptación del 59,4 % al 61,7 %.
- Contexto largo de hasta 262.144 tokens, adecuado para volcar trazas o logs extensos.
- Capacidades multilingües limitadas al inglés (idioma declarado: en).
- No incluye visión ni audio (torre de visión eliminada en esta cuantización).

## Casos de uso

- Asistencia a SRE y equipos de guardia: el modelo puede interpretar métricas y logs de Prometheus y Loki en conversaciones multi-turno, aprovechando la ventana de 262.144 tokens para incluir el histórico de una incidencia completa y sugerir consultas de diagnóstico.
- Generación y depuración de PromQL: a partir de una descripción en lenguaje natural ("tasa de errores 5xx por servicio en los últimos 15 minutos"), el modelo produce consultas PromQL correctas y explica su semántica, lo que acelera la creación de paneles y alertas en Grafana.
- Construcción de dashboards y alertas: puede traducir requisitos operativos a consultas LogQL y TraceQL y a expresiones de alerta, reduciendo el tiempo de configuración de Grafana.
- Análisis de trazas distribuidas: con contexto largo, el modelo puede recibir trazas completas de una transacción y razonar sobre cuellos de botella o latencias anómalas entre servicios.
- Automatización de runbooks: integrado vía tool calling en un agente que consulta la API de Grafana, el modelo puede ejecutar pasos de diagnóstico multi-paso (consultar métrica, correlacionar log, abrir traza) y devolver un resumen de causa raíz.
- Despliegue en infraestructura Intel Arc: equipos con GPUs Arc Pro B60/B65/B70 pueden servir el modelo en local con xe-serve, útil para entornos con requisitos de soberanía de datos o sin acceso a GPUs NVIDIA.
- Chatbot interno de documentación técnica: el modelo puede responder preguntas sobre configuración de Prometheus, reglas de grabación y estructura de dashboards, con conocimiento específico del dominio.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Sí proporciona métricas de rendimiento de inferencia verificadas sobre 2× Intel Arc Pro B70 32 GB con `--tp 2` y contexto completo de 262.144 tokens en KV BF16:

| Metrica | Valor |
|---|---|
| Prefill (OpenAI HTTP, tool calls XML paralelas, MTP-K3) | 1.771,0 tok/s |
| Decode (OpenAI HTTP, MTP-K3) | 65,97 tok/s |
| Aceptación MTP-K3 (HTTP) | 59,4 % |
| Prefill (CLI diagnóstico, MTP-K3, seed=42) | 1.111,4 tok/s |
| Decode (CLI diagnóstico, MTP-K3, seed=42) | 68,22 tok/s |
| Aceptación MTP-K3 (CLI) | 61,7 % (2,84 tok/step) |
| Paridad greedy (MTP-K0 vs MTP-K3) | ndiff = 0 |
| SQNR medio vs BF16 | 41,06 dB (496 proyecciones) |
| VRAM usada (Rank 0 / Rank 1) | 26,29 GiB / 23,39 GiB de 30,30 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 28,23 GiB en disco; en ejecución con contexto completo y KV BF16 se midieron 26,29 GiB en el rango 0 y 23,39 GiB en el rango 1 sobre GPUs de 32 GB.
- GPUs recomendadas: 2× Intel Arc Pro B70 32 GB o 2× Arc Pro B65. Con 2× Arc Pro B60 de 24 GB es posible arrancar reduciendo `--max-seq 196608` y usando `--kv-quant int8`.
- No cabe en GPUs de consumo convencionales de 24 GB o menos con contexto completo; requiere al menos dos GPUs Arc Xe2 de gama profesional.
- Opciones de despliegue: exclusivamente xe-serve (runtime específico para Intel Arc Xe2). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, dado el formato propietario XeBit8.6.
- Latencia y throughput: prefill de 1.111-1.771 tok/s y decode de 65,97-68,22 tok/s con MTP-K3 en la configuración de 2× B70 descrita.
- Verificación de integridad: `xe-serve inspect --verify-sha256` contra el manifiesto de 1.362 tensores (`tensor_sha256_manifest.json`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| o11y-1-flash-XeBit8.6 (este) | 27,3B | 262.144 | XeBit8.6 (INT8) | Apache-2.0 | Intel Arc Xe2 (xe-serve) |
| grafanalabs/o11y-1-flash (base) | 27B | no disponible en la información | BF16 | Apache-2.0 | GPU genérica |
| Qwen3.5-27B (ancestro) | 27B | no disponible en la información | safetensors | no disponible en la información | GPU genérica |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría (modelos especializados en observabilidad o cuantizaciones INT8 para Intel Arc) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea inferior.
- Es un modelo de dominio especializado en observabilidad; su rendimiento en tareas generales puede ser inferior al de un modelo de propósito general del mismo tamaño.
- Riesgo de alucinación en consultas PromQL/LogQL/TraceQL: puede generar sintaxis plausible pero incorrecta, por lo que conviene validar las consultas antes de aplicarlas en producción.
- La cuantización INT8 introduce una pérdida de fidelidad (41,06 dB de SQNR medio); aunque se describe como "near-lossless", no es idéntica al BF16 original y puede degradar tareas sensibles.
- Dependencia total del runtime xe-serve y del hardware Intel Arc Xe2: no es portable a NVIDIA, AMD ni CPU con los stacks habituales.
- La torre de visión ha sido eliminada; no hay capacidades multimodales.
- Aunque la licencia es Apache-2.0, se trata de pesos modificados derivados de grafanalabs/o11y-1-flash y de Qwen3.5-27B; conviene revisar las condiciones de los modelos base para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La fecha de creación del repositorio (2026-12-11) es posterior a la fecha actual; verificar la vigencia y procedencia del checkpoint antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SebaKremer/o11y-1-flash-XeBit8.6
- Modelo base: https://huggingface.co/grafanalabs/o11y-1-flash
- Runtime xe-serve: https://github.com/SergiioB/xe-serve
