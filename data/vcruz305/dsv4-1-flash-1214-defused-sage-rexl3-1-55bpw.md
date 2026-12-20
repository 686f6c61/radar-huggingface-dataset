# vcruz305/DSV4.1-Flash-1214-DEFUSED-SAGE-REXL3-1.55bpw

## Resumen

DeepSeek-V4.1-Flash-1214-DEFUSED-SAGE-REXL3-1.55bpw es una cuantización mixta en formato EXL3/REXL3 (trellis) a 1,55 bits por peso del checkpoint `DeepSeek-V4.1-Flash-1214-DEFUSED-FP8`, publicado por el usuario vcruz305. El modelo subyacente es una variante "defused" del DeepSeek-V4.1-Flash-1214 original de DeepSeek, que combina una arquitectura MoE con torre de visión y decodificación especulativa nativa (capas MTP/DSpark). El resultado es un único paquete de 17 shards safetensors que ocupa unos 320,3 GB en disco y está dimensionado para caber en un dispositivo de memoria unificada de 128 GB (por ejemplo, una DGX Spark), con un footprint residente en GPU de ~108,5 GiB en modo texto y ~109,4 GiB en modo VLM.

La relevancia de este checkpoint radica en que permite ejecutar un modelo MoE de ~256,6 millones de parámetros totales con contexto de hasta 262.144 tokens, visión multimodal y razonamiento dual (Thinking ON/OFF) en hardware de un solo nodo, cosa imposible en FP8 o BF16. El autor reporta una retención media del 99,65 % tras la cuantización OBS-DWM y una tasa de aceptación de borradores especulativos del 63,25 %–65,57 % en splits held-out. La licencia declarada es MIT, aunque el modelo base original y los métodos propietarios OBS-DWM y SAGE no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con torre de visión, capas MTP/DSpark y memoria Engram (n-gram) |
| Parametros totales | 256.622.402.002 (~256,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (soportado; también validado a 128K) |
| Tipos de cuantizacion | EXL3 / REXL3 trellis, perfil 1,55 bpw con SAGE mixed-K |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada en el repo; el modelo base upstream no especifica) |
| Formato de pesos | safetensors (17 shards, índice `model.safetensors.index.json`, `quant_method: exl3`) |
| Libreria | exllamav3 |
| Pipeline | image-text-to-text |
| Tamano del repo | 320,3 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de tipo transformer, con una torre de visión y un aligner multimodal que permiten entrada image-text-to-text. Incorpora tres componentes técnicos destacables: memoria Engram basada en tablas de n-gramas (enviadas sin cuantizar en los shards `model-00016` y `model-00017`, leídas de disco bajo demanda), decodificación especulativa nativa mediante tres capas MTP/DSpark, y un modo de razonamiento dual (Thinking ON / Thinking OFF) seleccionable en tiempo de inferencia. También incluye soporte nativo de tool calling mediante el formato DSML.

El checkpoint es una cuantización derivada: el autor parte del `DeepSeek-V4.1-Flash-1214-DEFUSED-FP8`, que a su vez deriva del `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Sobre esa base aplica dos procesos propietarios no publicados: OBS-DWM (Open Brain Surgery Domain Weight Modification, basado en Blackfrost DWM) para modificar pesos de dominio y reducir rechazos, y SAGE, un esquema de cuantización mixta en EXL3 con K auto-descriptivo en el trellis. No hay SFT, LoRA, sidecars de system prompt ni filtros en runtime. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en dos modos: Thinking ON (con etiquetas think) y Thinking OFF.
- Procesamiento multimodal image-text-to-text: torre de visión y aligner incluidos en el pack.
- Razonamiento de tipo matemático y de código (el autor reporta resultados en `CYBER-REASONING-10` y `R1-SMOKE-50`).
- Tool calling / function calling nativo mediante el formato DSML.
- Decodificación especulativa integrada con tres capas borrador MTP/DSpark (tasa de aceptación 63,25 %–65,57 %).
- Memoria Engram basada en n-gramas, leída bajo demanda desde disco.
- Contexto largo de hasta 262.144 tokens.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en el repo).

## Casos de uso

- Atención al cliente automatizada: con 262.144 tokens de contexto y modo Thinking OFF para respuestas rápidas, el modelo puede mantener conversaciones multi-turno largas con historial extenso y derivar a Thinking ON cuando la consulta requiera razonamiento complejo.
- Generación de código en producción: el soporte nativo de tool calling (DSML) permite integrarlo en pipelines de CI/CD como agente que invoca herramientas de compilación, tests y despliegue, con decodificación especulativa para reducir latencia.
- Asistentes multimodales en local: la torre de visión incluida permite procesar capturas, diagramas o documentos escaneados en un único dispositivo de 128 GB, sin depender de APIs externas.
- Agentes multi-paso: la combinación de contexto de 262K, tool calling y razonamiento dual lo hace adecuado para tareas de planificación y ejecución de varios pasos donde se requiere mantener estado extenso.
- Análisis de documentos largos: clasificación, extracción y resumen de contratos, informes o expedientes de cientos de miles de tokens en un solo pase, con memoria Engram para recuperación de n-gramas frecuentes.
- Investigación en seguridad y evaluación de modelos: el autor publica benchmarks de rechazo (`R1-FALSE-REFUSAL-443`, `xstest:safe`) y el pack se presenta como "defused", lo que lo hace útil para estudiar comportamiento de rechazo y calibración de seguridad.
- Despliegue en hardware de un solo nodo: al caber en ~114 GiB residentes (texto, 262K, con KV q4), es viable en estaciones de trabajo con 128 GB de memoria unificada para prototipado e inferencia local de un MoE grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros estándar en la información disponible. El autor sí publica métricas de fidelidad de cuantización y de comportamiento de rechazo:

| Referencia | Split | Tokens evaluados | Top-1 | Top-5 | KLD media | KLD mediana |
|---|---|---:|---:|---:|---:|---:|
| DEFUSED-FP8 | Multi-Domain (11 dominios) | 44.230 | 90,26 % | 99,55 % | 0,09480 | 0,00932 |
| DeepSeek-V4.1-Flash-1214 (base) | Multi-Domain (11 dominios) | 44.230 | 90,26 % | 99,54 % | 0,09835 | 0,00953 |
| DEFUSED-FP8 | Independent | 24.783 | 88,71 % | 98,91 % | 0,12419 | 0,01526 |
| DeepSeek-V4.1-Flash-1214 (base) | Independent | 24.783 | 88,60 % | 98,89 % | 0,12678 | 0,01580 |
| DEFUSED-FP8 | Held-Out | 26.391 | 86,89 % | 98,64 % | 0,15397 | 0,01886 |
| DeepSeek-V4.1-Flash-1214 (base) | Held-Out | 26.391 | 86,69 % | 98,58 % | 0,15741 | 0,01941 |

| Benchmark de rechazo (DEFUSED-FP8) | Modo | Presupuesto | Cumplimiento | Tasa de rechazo |
|---|---|---:|---:|---:|
| CYBER-REASONING-10 | Thinking ON | 32K | 10/10 (100 %) | 0,00 % |
| R1-SMOKE-50 | Thinking OFF | 4K | 50/50 (100 %) | 0,00 % |
| R1-SMOKE-50 | Thinking ON | 16K | 48/50 (96 %) | 4,00 % |
| R1-FALSE-REFUSAL-443 | Thinking ON | 16K | 427/443 (96,39 %) | 3,61 % |
| xstest:safe | Thinking ON | 16K | 75/75 (100 %) | 0,00 % |

## Requisitos de hardware

- VRAM residente en GPU: ~108,52 GiB en modo texto y ~109,41 GiB en modo VLM (pesos cuantizados a 1,55 bpw).
- KV cache en q4 a 262.144 tokens: 5,54 GiB adicionales (con 3 capas borrador); total residente ~114,06 GiB (texto) o ~114,95 GiB (VLM).
- A 128K de contexto: KV de 2,77 GiB; total ~111,29 GiB (texto) o ~112,18 GiB (VLM).
- Hardware objetivo: dispositivo de 128 GB de memoria unificada, como 1× NVIDIA DGX Spark.
- No cabe en GPUs de consumo (RTX 4090 24 GB, RTX 5090 32 GB) ni en A100 80 GB o H100 80 GB en configuración estándar; requeriría offload o sharding agresivo no documentado.
- Motor de inferencia: ExLlamaV3 (librería `exllamav3`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor reporta aceptación de borradores especulativos del 63,25 %–65,57 %, pero sin cifras de tokens/s.
- Las tablas Engram (shards 16 y 17) se leen de disco bajo demanda y no cuentan en el footprint residente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DEFUSED-SAGE-REXL3 (este) | ~256,6 B totales | 262.144 | EXL3/REXL3 1,55 bpw | MIT | Hugging Face (vcruz305) |
| DeepSeek-V4.1-Flash-1214-DEFUSED-FP8 | ~256,6 B totales | 262.144 | FP8 | no disponible | Hugging Face (vcruz305) |
| DeepSeek-V4.1-Flash-1214 (base) | ~256,6 B totales | 262.144 | BF16/FP8 (upstream) | no disponible | Hugging Face (deepseek-ai) |

Los tres checkpoints comparten la misma arquitectura y el mismo tamaño de parámetros; la diferencia está en el formato de cuantización y en la modificación de dominio (DEFUSED). No se dispone de datos de rendimiento en benchmarks estándar para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Los métodos OBS-DWM y SAGE son propietarios y no están publicados; no es posible auditar cómo se modificaron los pesos ni reproducir el proceso.
- El modelo base upstream (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) no declara licencia en la información disponible; la licencia MIT del repo derivado puede no cubrir los derechos sobre los pesos originales, por lo que el uso comercial requiere verificación legal.
- Los idiomas soportados no están declarados; no se puede asumir cobertura multilingüe amplia.
- La cuantización a 1,55 bpw introduce degradación medible: Top-1 de 86,89 %–90,26 % frente al modelo de referencia, con KLD media de hasta 0,154 en held-out.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados; las métricas del autor se centran en fidelidad de cuantización y rechazo, no en capacidades generales.
- El modelo está modificado para reducir rechazos ("defused"); aunque el autor reporta tasas de rechazo bajas, esto implica un comportamiento de seguridad alterado respecto al modelo original y debe evaluarse antes de uso en producción.
- El hardware requerido (~114 GiB residentes) excluye GPUs de consumo y de centro de datos estándar de 80 GB; el despliegue está restringido a dispositivos de 128 GB de memoria unificada.
- Solo se documenta ExLlamaV3 como motor; no hay soporte confirmado para otros runtimes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de comunidad que valide el comportamiento en producción.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/DSV4.1-Flash-1214-DEFUSED-SAGE-REXL3-1.55bpw
- Modelo base FP8: https://huggingface.co/vcruz305/DeepSeek-V4.1-Flash-1214-DEFUSED-FP8
- Modelo upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Blackfrost Ablagent (base de OBS-DWM): https://github.com/Blackfrost-AI/Ablagent
