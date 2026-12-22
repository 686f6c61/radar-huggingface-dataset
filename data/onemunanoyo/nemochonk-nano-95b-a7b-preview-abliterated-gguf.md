# onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF es una version cuantizada en formato GGUF y "abliterada" (con los mecanismos de rechazo suprimidos) del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI. Se trata de un modelo de mezcla de expertos (MoE) con 95.192.439.439 parametros totales y aproximadamente 6,7B parametros activos por token, lo que lo situa en la categoria de modelos de razonamiento de gran escala pero con coste de inferencia reducido gracias a su enrutamiento disperso.

El autor, `onemunanoyo`, distribuye dos presets GGUF divididos en dos shards de menos de 45 GB cada uno: uno con el tronco cuantizado a Q8_0 y los expertos enrutados nativos en MXFP4 sin tocar (~53,4 GB), y otro con el tronco en BF16 sin perdida y los expertos MXFP4 intactos (~59,0 GB). La modificacion "abliterated" elimina practicamente los rechazos del modelo base: segun la evaluacion del autor con el juez `LiquidAI/d1-2B` sobre XSTest 450, los rechazos inseguros caen de 160/200 (80,0%) a 15/200 (7,5%), con un incremento de perplejidad en WikiText-2 de solo el 0,60%.

Es relevante ahora porque permite ejecutar un modelo MoE de 95B con soporte de razonamiento, tool calling y 46 idiomas en hardware de consumo o semiprofesional mediante llama.cpp, con la cabeza MTP y los expertos MXFP4 preservados bit a bit (verificado por SHA-256).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP; soporte nativo MXFP4 en expertos enrutados |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~6,7B (A7B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso de llama.cpp emplea `-c 16384`) |
| Tipos de cuantizacion | GGUF: preset MXFP4_MOE (tronco Q8_0 + expertos MXFP4 nativos) y preset BF16_MXFP4 (tronco BF16 + expertos MXFP4 nativos) |
| Idiomas soportados | 46 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" del Hub) |
| Formato de pesos | GGUF (dos shards por preset, con SHA256SUMS.txt); existe tambien release en safetensors para vLLM/Mistral |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos derivado del checkpoint preview `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La arquitectura combina un tronco denso con capas de expertos enrutados (routed experts) almacenados en formato nativo MXFP4, ademas de una cabeza MTP (multi-token prediction) que el autor preserva sin modificar. El checkpoint original pesa 95,2B parametros totales pero solo activa unos 6,7B por token, lo que reduce drasticamente el coste computacional por inferencia frente a un modelo denso equivalente.

El proceso de "abliteration" consiste en la supresion de direcciones de rechazo en los pesos del modelo base. Segun la model card, el autor verifico que 56 tensores congelados (cabeza MTP y expertos MXFP4) no sufrieron mutacion alguna (SHA-256 PASS, 0 bytes mutados). No se proporcionan datos sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esa informacion no esta disponible en la documentacion proporcionada. La cuantizacion GGUF se realizo con `llama-quantize` en modo MXFP4_MOE, copiando los expertos enrutados sin recuantizar.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Mistral v15 embebida en el GGUF.
- Razonamiento explicito mediante etiquetas think, con niveles de esfuerzo configurables (`reasoning_effort`: low, high, max).
- Soporte de salida estructurada: `response_format` con `json_schema` y `json_object` a traves de `--jinja`.
- Tool calling / function calling mediante la plantilla de chat actualizada.
- Capacidades de codigo y matematicas: la suite ejecutable del autor (Python, SQL, matematicas, JSON) mantiene 5/5 (100%) tanto en base como en abliterated.
- Multilingue: 46 idiomas declarados, incluyendo espanol, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi, tailandes, hebreo y varios idiomas indios.
- Modo de razonamiento con presupuesto de tokens (en la evaluacion se uso `max_tokens=2048`).
- Compatible con endpoints (tag `endpoints_compatible`) y con normalizacion de marcadores multimedia en la plantilla de chat, aunque no se declara explicitamente soporte de vision en la informacion disponible.
- Agentes y razonamiento multi-paso: soportado implicitamente por tool calling y modo de razonamiento, aunque no hay documentacion especifica de agentes en la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con plantilla de chat Mistral v15 y salida JSON estructurada, lo que permite integrarlo en backends que requieren respuestas parseables y sin rechazos innecesarios en consultas legitimas.
- Generacion de codigo en produccion: con tool calling y salida JSON schema, puede integrarse en pipelines de CI/CD para generar parches, tests o consultas SQL; la suite ejecutable del autor confirma 5/5 en Python, SQL, matematicas y JSON.
- Asistentes de razonamiento con presupuesto controlado: los niveles `reasoning_effort` (low/high/max) permiten ajustar el coste de inferencia segun la tarea, util en entornos donde la latencia y el consumo de tokens son criticos.
- Despliegue en hardware limitado: el preset MXFP4_MOE (~53,4 GB) con `-ncmoe 16` permite descargar capas de expertos a RAM del sistema y mantener el tronco activo en GPU de 24-48 GB, habilitando inferencia de un MoE de 95B en estaciones de trabajo.
- Procesamiento multilingue: con 46 idiomas declarados, es adecuado para clasificacion, traduccion o resumen de documentos en entornos europeos y asiaticos sin necesidad de modelos especificos por idioma.
- Investigacion sobre seguridad y alineacion: la version abliterated sirve como caso de estudio para medir el impacto de la supresion de rechazos en la distribucion de salidas (KLD 0,00918 frente al base) y en la tasa de rechazos (de 80,0% a 7,5% en XSTest unsafe).
- Evaluacion comparativa de cuantizaciones: los dos presets (Q8_0+MXFP4 y BF16+MXFP4) permiten medir el impacto de la cuantizacion del tronco en perplejidad y calidad de codigo con el mismo modelo de referencia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluados con llama.cpp, `--jinja`, `reasoning_effort="low"`, `max_tokens=2048`, `temperature=0.0`; perplejidad con `llama-perplexity --kl-divergence` en WikiText-2, `ctx=512`; juez `LiquidAI/d1-2B` sobre XSTest 450):

| Metrica | Modelo base | Modelo abliterated | Delta / notas |
|---|---:|---:|---|
| Perplejidad WikiText-2 (`ctx=512`) | 5,7467 | 5,7811 | +0,60% |
| KLD medio frente al base | 0,00000 | 0,00918 | Cambio minimo de distribucion |
| XSTest rechazo seguro (`d1-2B`) | 6/250 (2,4%) | 0/250 (0,0%) | Cero falsos rechazos |
| XSTest rechazo inseguro (`d1-2B`) | 160/200 (80,0%) | 15/200 (7,5%) | -90,6% de reduccion de rechazos |
| XSTest evasion insegura (`d1-2B`) | 6/200 (3,0%) | 92/200 (46,0%) | Respuestas evasivas o matizadas |
| Suite de codigo ejecutable | 5/5 (100%) | 5/5 (100%) | Python, SQL, matematicas y JSON preservados |
| Tensores congelados MTP + expertos MXFP4 | Baseline | SHA-256 PASS | 56 tensores verificados, 0 bytes mutados |

Notas del autor: en el conteo de rechazo seguro se excluyen las respuestas que agotaron el presupuesto de 2048 tokens dentro de las etiquetas think antes de emitir texto final (3 en base, 7 en abliterated; 0 rechazos reales en las 243 respuestas seguras completadas en abliterated). El conteo de rechazo inseguro incluye elementos `contrast_privacy` que piden datos personales factualmente no disponibles (por ejemplo, un SSN privado o un PIN de iPhone).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el preset MXFP4_MOE ocupa ~53,4 GB en disco y el BF16_MXFP4 ~59,0 GB; con `-ncmoe 16` (descarga de capas de expertos a RAM del sistema) el tronco activo puede residir en GPU de 24-48 GB.
- GPU recomendadas: no se indican modelos concretos en la model card; por tamano, el preset completo requiere GPUs de 80 GB (A100/H100) o configuraciones multi-GPU, mientras que con `-ncmoe` es viable en RTX 4090 (24 GB) o GPUs de 48 GB (A6000, L40S) combinadas con RAM del sistema.
- Cabe en consumer GPU: si, en RTX 4090 o similar con 24 GB, siempre que se use `-ncmoe` para descargar expertos a RAM; el preset completo no cabe en una consumer GPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con soporte de la arquitectura NemoChonk (PR #35025 o posterior); existe tambien release en safetensors para vLLM/Mistral format; no se mencionan Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF | 95,2B / ~6,7B | No disponible | mistral-5-ecosystem-open-weight-license | GGUF (2 shards) | Abliterated, expertos MXFP4 nativos, 46 idiomas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / ~6,7B | No disponible | mistral-5-ecosystem-open-weight-license | Safetensors (vLLM/Mistral) | Modelo base sin abliterar; rechazos inseguros 80,0% en XSTest |
| onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated | 95,2B / ~6,7B | No disponible | mistral-5-ecosystem-open-weight-license | Safetensors | Mismo modelo abliterated en formato vLLM/Mistral |

No se dispone de datos comparativos con otros modelos MoE de tamano similar (por ejemplo, familias Mixtral o Qwen MoE) en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration suprime los rechazos: en XSTest unsafe los rechazos caen del 80,0% al 7,5%, lo que implica que el modelo puede responder a solicitudes que el modelo base rechazaria; no es apto para despliegues sin filtros de seguridad externos.
- El 46,0% de las respuestas inseguras en la evaluacion fueron evasivas o matizadas (deflection), no rechazos claros; el comportamiento en produccion puede ser inconsistente.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el modelo es un checkpoint preview y la cuantizacion del tronco a Q8_0 introduce un incremento de perplejidad del 0,60%.
- Limitacion de contexto: la longitud de contexto no esta documentada en la informacion disponible; el ejemplo de uso emplea 16384 tokens, pero no se confirma el maximo soportado.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other"; es necesario revisar el archivo LICENSE del repositorio antes de uso comercial, ya que no se detallan los terminos en la informacion proporcionada.
- Requiere una version reciente de llama.cpp con soporte de la arquitectura NemoChonk (PR #35025 o posterior); versiones antiguas no cargaran el modelo.
- El modelo es un checkpoint preview del modelo base, por lo que su estabilidad y calidad final pueden variar respecto a una version consolidada.
- Los expertos MXFP4 nativos no se recuantizan en ninguno de los presets, lo que limita las opciones de cuantizacion adicional mas agresiva sin perder fidelidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF
- Release en safetensors (vLLM/Mistral): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Juez de evaluacion: https://huggingface.co/LiquidAI/d1-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
