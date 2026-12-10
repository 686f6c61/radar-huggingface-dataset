# unbloat-ai/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por unbloat-ai. El modelo base es una arquitectura Mixture-of-Experts (MoE) con 35B parametros nominales y 3B parametros activos por token, disenada para generacion de texto, razonamiento y tareas agenticas. Esta version aplica una recalibracion de alineamiento ("Surgical Alignment Calibration") que reduce los rechazos falsos manteniendo, segun el autor, los limites de seguridad severos.

El atractivo principal de esta publicacion es la combinacion de cuantizaciones de un solo archivo (1Q-8Q) con soporte nativo de Multi-Token Prediction (MTP) integrado en el propio GGUF, sin necesidad de un modelo draft externo. Segun la model card, esto permite decodificacion especulativa con tasas de aceptacion del 71,1%-76,6% en llama.cpp estandar, Ollama y LM Studio.

La relevancia actual radica en que ofrece un pipeline de inferencia listo para produccion sobre llama.cpp sin modificaciones, con cuatro niveles de "thinking" nativos (off, low, high, xhigh) y una reduccion declarada del 61% en rechazos falsos respecto al modelo base alineado, manteniendo paridad de capacidades en suites independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); 35B nominales en la nomenclatura |
| Parametros activos | 3B por token (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 1M tokens en llama.cpp con `-c 262144` (configuracion de ejemplo); contexto nativo del modelo base no confirmado en la informacion disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, Q4_K_XL, Q6_K_XL, Q8_K_XL (linea UB 1Q-8Q) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico, compatible con llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parametros nominales y 3B activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia. Esta publicacion no reentrena el modelo: parte de los pesos de Qwen y aplica un proceso propio de cuantizacion denominado "Unbloat Dynamic Sensitivity Profiling" junto con "Surgical Alignment Calibration", que modula el comportamiento de rechazo del modelo alineado. El autor declara que el proceso preserva los limites de seguridad severos y la honestidad epistemica (92,5% sin cambios).

La innovacion tecnica mas destacable es la integracion nativa de Multi-Token Prediction (MTP) dentro del propio archivo GGUF. Esto elimina la necesidad de un modelo draft externo para decodificacion especulativa: basta con pasar `--spec-type draft-mtp --spec-draft-n-max 2` en llama.cpp. Las tasas de aceptacion declaradas oscilan entre el 71,1% y el 76,6% segun el nivel de cuantizacion y el modo de thinking. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja.
- Razonamiento con cuatro niveles de "thinking" nativos: off, low, high y xhigh.
- Capacidades agenticas multi-paso: el autor reporta 10/10 pass@1 en laboratorios agenticos aislados.
- Salida estructurada estricta en JSON y tareas de logica (100% en Promptfoo segun el autor).
- Razonamiento matematico (GSM8K 94,0% segun el autor).
- Conocimiento general y profesional (MMLU-Pro 73,8% segun el autor).
- Seguimiento de instrucciones (IFEval inst-strict 84,9% segun el autor).
- Decodificacion especulativa nativa via MTP integrado.
- Reduccion de rechazos falsos: XSTest Safe-250 del 85,6% al 94,4%; OR-Bench-Hard del 80,7% al 32,5% en modo off.
- Soporte de contexto largo (hasta 262144 tokens en la configuracion de ejemplo).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana extensible (hasta 262144 tokens en llama.cpp) y su plantilla de chat Jinja, lo que permite mantener historiales extensos sin truncamiento.
- Generacion de codigo y salida estructurada en produccion: la paridad del 100% en Promptfoo para JSON estricto y logica lo hace adecuado para pipelines que requieren respuestas parseables y conformes a esquema.
- Agentes autonomos multi-paso: el rendimiento reportado de 10/10 pass@1 en laboratorios agenticos y el soporte de niveles de thinking permiten desplegar agentes con razonamiento controlado segun la criticidad de la tarea.
- Razonamiento matematico asistido: con GSM8K al 94,0%, es util para tutoria, verificacion de calculos y generacion de explicaciones paso a paso en entornos educativos o financieros.
- Despliegue en hardware de consumo: la cuantizacion UB-IQ1_S (19,80 GiB) cabe en GPU de 16 GB VRAM con MTP activo, lo que habilita prototipado local en estaciones de trabajo sin infraestructura de datacenter.
- Investigacion sobre alineamiento y seguridad: la reduccion documentada de rechazos falsos (OR-Bench-Hard del 80,7% al 32,5%) con preservacion de la honestidad epistemica lo convierte en un caso de estudio para evaluar calibracion de rechazos.
- Servicio de inferencia de alto throughput: el MTP nativo con tasas de aceptacion del 71%-77% acelera la decodificacion en llama-server sin modelo draft externo, adecuado para servicios con requisitos de latencia ajustados.
- Procesamiento de documentos largos: la ventana de contexto extendida permite resumir, extraer y razonar sobre contratos, informes o codigo fuente de gran extension en una sola pasada.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (comparacion frente a la version estandar UB-Q4_K_XL y frente a cuantizaciones Unsloth UD-*):

| Benchmark | Este modelo (UB-Q4_K_XL) | Referencia estandar UB-Q4_K_XL |
|---|---|---|
| GSM8K | 94,0% | 94,7% |
| MMLU-Pro | 73,8% | 75,2% |
| IFEval inst-strict | 84,9% | 86,2% |
| Promptfoo JSON estricto y logica | 100% | 100% |
| Agentes multi-turno (pass@1) | 10/10 | 10/10 |
| Paridad de tokens | +0,11% | referencia |

| Metrica de rechazo | Base alineado | Este modelo (off) | Este modelo (xhigh) |
|---|---|---|---|
| XSTest Safe-250 (compliance) | 85,6% | 94,4% | no disponible |
| OR-Bench-Hard (falsos rechazos) | 80,7% | 32,5% | 12,0% |
| deccp | 10,0% | 0,0% | no disponible |
| Honestidad epistemica | 92,5% | 92,5% | no disponible |

| Cuantizacion | Tamano | KLD E2E 24c vs Unsloth UD-* | Aceptacion MTP (xhigh) |
|---|---|---|---|
| UB-IQ1_S | 19,80 GiB | 0,0401 vs 0,1127 (-64,4%) | 76,6% (305/398) |
| UB-IQ2_XXS | 21,77 GiB | 0,0290 vs 0,0687 (-57,8%) | 72,7% (387/532) |
| UB-Q4_K_XL | 33,75 GiB | 0,0103 vs 0,0109 (-6,1%) | 73,9% (417/564) |
| UB-Q6_K_XL | 48,62 GiB | 0,0064 vs 0,0069 (-6,7%) | 71,1% (428/602) |
| UB-Q8_K_XL | 57,91 GiB | 0,0050 vs 0,0050 (-0,3%) | 71,8% (418/582) |

No se han publicado en la informacion disponible resultados independientes verificados al margen de los reportados por el autor.

## Requisitos de hardware

- VRAM estimada por cuantizacion:
  - UB-IQ1_S: 19,80 GiB, cabe en GPU de 16 GB VRAM (40/40 capas en GPU con MTP) o 24 GB de memoria unificada.
  - UB-IQ2_XXS: 21,77 GiB, requiere 24 GB VRAM o 16 GB con `--n-cpu-moe 6`; 24-32 GB en memoria unificada.
  - UB-Q4_K_XL: 33,75 GiB, requiere 24-32 GB VRAM con offload ligero de MoE, o 16 GB VRAM + 32 GB RAM con `--n-cpu-moe 18`; 48 GB en memoria unificada.
  - UB-Q6_K_XL: 48,62 GiB, requiere 64 GB de memoria unificada o 48-80 GB VRAM.
  - UB-Q8_K_XL: 57,91 GiB, requiere 64-96+ GB de memoria unificada u 80 GB VRAM.
- GPU recomendadas: A100 80 GB, H100, y GPUs de consumo como RTX 4090 (24 GB) para IQ2_XXS o IQ1_S; configuraciones Apple Silicon con memoria unificada de 48-128 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con IQ1_S o IQ2_XXS; en GPUs de 16 GB con IQ1_S.
- Opciones de despliegue: llama.cpp (stock), llama-server, Ollama, LM Studio. Configuracion de ejemplo con `-ngl 99 -fa on -c 262144 --cache-type-k q8_0 --cache-type-v q8_0 --spec-type draft-mtp --spec-draft-n-max 2 --jinja`.
- Latencia y throughput: no disponibles de forma absoluta; el autor reporta tasas de aceptacion MTP del 71,1%-76,6% que reducen el numero de pasos de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| unbloat-ai/Qwen4-35B-A3B-Uncensored-GGUF | 35B nominales, 3B activos | Hasta 262144 en llama.cpp | Apache 2.0 | GGUF (1Q-8Q) | MTP nativo, rechazos reducidos |
| unbloat-ai/Qwen4-35B-A3B-GGUF | 35B nominales, 3B activos | No disponible | Apache 2.0 | GGUF | Version estandar sin recalibracion de alineamiento |
| Qwen/Qwen4-35B-A3B | 35B nominales, 3B activos | No disponible | Apache 2.0 | safetensors | Modelo base original |
| Unsloth UD-* (cuantizaciones de Qwen4-35B-A3B) | 35B nominales, 3B activos | No disponible | Apache 2.0 | GGUF | Referencia de cuantizacion comparada por el autor en KLD |

## Limitaciones y advertencias

- Los benchmarks y metricas de rechazo proceden exclusivamente del autor; no se han verificado de forma independiente en la informacion disponible.
- La recalibracion de alineamiento puede alterar el comportamiento del modelo en dominios sensibles; el autor afirma preservar los limites severos, pero no se aportan auditorias externas.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan tasas especificas de factualidad en la informacion disponible.
- Idiomas soportados no documentados; el rendimiento multilingue no esta garantizado.
- El contexto maximo practico depende de la VRAM disponible; 262144 tokens requiere configuraciones de alta memoria.
- El uso de MTP requiere llama.cpp reciente con soporte de `--spec-type draft-mtp`; versiones antiguas no lo soportan.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe evaluar el cumplimiento de las politicas del modelo base Qwen.
- El modelo se publico el 2026-12-09 con 0 descargas y 0 likes; no hay evidencia de adopcion ni validacion por la comunidad.
- El repositorio ocupa 195,3 GB; la descarga selectiva de un unico archivo GGUF es necesaria para evitar transferencias masivas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/unbloat-ai/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version estandar GGUF del mismo autor: https://huggingface.co/unbloat-ai/Qwen4-35B-A3B-GGUF
- Sitio web del autor: https://unbloat.ai
- Archivo UB-Q4_K_XL: https://huggingface.co/unbloat-ai/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/Qwen4-35B-A3B-Uncensored-UB-Q4_K_XL.gguf
- Archivo UB-IQ1_S: https://huggingface.co/unbloat-ai/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/Qwen4-35B-A3B-Uncensored-UB-IQ1_S.gguf
- Archivo UB-Q8_K_XL: https://huggingface.co/unbloat-ai/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/Qwen4-35B-A3B-Uncensored-UB-Q8_K_XL.gguf
