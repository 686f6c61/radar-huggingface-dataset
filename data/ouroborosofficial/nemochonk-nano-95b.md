# ouroborosofficial/nemochonk-nano-95b

## Resumen

NemoChonk-Nano-95B-A7B es un modelo de lenguaje de arquitectura mixta de expertos (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token. Segun la model card, se trata de una cuantizacion comunitaria de Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), empaquetada en el formato propietario `.basalt` para el motor de inferencia CUDA nemochonk-engine, desarrollado por el mismo autor del repositorio (ouroborosofficial).

El paquete publicado, `nemochonk-q3k2k-q8d.basalt`, ocupa 45,72 GB frente a los 63,32 GB del empaquetado sin perdida, y aplica cuantizacion Q3_K/Q2_K a los expertos enrutados y Q8 a los tensores densos. Incluye de forma nativa la cabeza de decodificacion especulativa MTP (multi-token prediction). El autor reporta que el modelo completo cabe y se sirve en una unica GPU de consumo (RTX 5080 de 16 GB) con contexto de 262.144 tokens, sin acceso a NVMe durante el servicio. Es relevante porque propone una via para ejecutar un MoE de 95B en hardware de consumo mediante cuantizacion agresiva combinada con decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con cabeza MTP de decodificacion especulativa |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | 262.144 tokens (segun mediciones del autor) |
| Tipos de cuantizacion | Q3_K/Q2_K para expertos enrutados, Q8 para tensores densos (pack `q3k2k-q8d`) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license_name: mistral-5-ecosystem-open-weight-license) |
| Formato de pesos | `.basalt` (formato propietario de nemochonk-engine); tamano del pack: 45,72 GB |

## Arquitectura y entrenamiento

La model card describe el modelo base como Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), un MoE de 95B de parametros totales con unos 7B activos por token. No se detalla en la informacion disponible el numero de expertos, el mecanismo de enrutamiento, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se especifica si la arquitectura emplea atencion lineal, atencion completa o una combinacion hibrida.

La innovacion tecnica destacable de este repositorio no esta en el entrenamiento, sino en la cuantizacion y el runtime: los expertos enrutados se comprimen a Q3_K/Q2_K mientras los tensores densos se mantienen en Q8, y se conserva la cabeza MTP para decodificacion especulativa. El autor reporta una puerta de calidad frente al empaquetado sin perdida con KL media de 0,069 nats, similitud coseno de 0,978 y acuerdo top-1 del 89,8% en conjuntos de prosa, codigo, JSON y matematicas fuera de muestra.

## Capacidades

- Generacion de texto en prosa y codigo, segun los workloads medidos por el autor.
- Razonamiento y matematicas: el autor evalua la calidad en conjuntos de matematicas, JSON y codigo, aunque no publica resultados por benchmark.
- Decodificacion especulativa nativa mediante cabeza MTP (flag `--spec 8` en el motor).
- Procesamiento de contexto largo: hasta 262.144 tokens segun las mediciones reportadas.
- Salida estructurada en JSON (incluida en la evaluacion de calidad del autor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Servicio local de generacion de codigo en una unica GPU de consumo: el autor reporta 131,94 tok/s en decodificacion de codigo con `--spec 8` sobre una RTX 5080 de 16 GB, lo que permite usar el modelo como asistente de programacion local sin depender de la nube.
- Analisis de repositorios y documentos extensos: con 262.144 tokens de contexto, el modelo puede ingerir codebases completos o contratos largos en una sola pasada, util para revision de codigo y extraccion de requisitos.
- Generacion de JSON estructurado para pipelines de datos: el autor incluye JSON en la evaluacion de calidad, lo que lo hace adecuado para tareas de extraccion y transformacion con salida estructurada.
- Prototipado de agentes con razonamiento multi-paso en estaciones de trabajo: la decodificacion especulativa MTP reduce la latencia por token, algo critico en bucles de agente donde se encadenan muchas llamadas cortas.
- Inferencia por lotes en servidor pequeno: el prefill medido alcanza 1.712,7 tok/s con lotes de 1.024 tokens y 1.274,0 tok/s con 4.096 tokens, suficiente para tareas de resumen o clasificacion por lotes.
- Investigacion en cuantizacion y motores de inferencia: el pack sirve como referencia reproducible para estudiar el compromiso entre compresion (63,32 GB a 45,72 GB) y calidad (KL 0,069 nats, acuerdo top-1 del 89,8%).
- Despliegue en entornos con presupuesto de memoria ajustado: al evitar el acceso a NVMe durante el servicio, el modelo es adecuado para equipos con un solo SSD y una GPU de 16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de rendimiento del motor y de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Decodificacion de codigo (`--spec 8` MTP) | 131,94 tok/s (pico 145,63) |
| Decodificacion de prosa (`--spec 8` MTP) | 94,45 tok/s (pico 104,73) |
| Decodificacion sin especulacion | 77,24-77,86 tok/s |
| Prefill por lotes, 1.024 tokens | 1.712,7 tok/s |
| Prefill por lotes, 4.096 tokens | 1.274,0 tok/s |
| KL media frente al pack sin perdida | 0,069 nats |
| Similitud coseno frente al pack sin perdida | 0,978 |
| Acuerdo top-1 frente al pack sin perdida | 89,8% |

Hardware de medida: RTX 5080 de 16 GB y Ryzen 9 9950X3D, contexto de 262.144 tokens.

## Requisitos de hardware

- VRAM estimada: el pack `nemochonk-q3k2k-q8d.basalt` ocupa 45,72 GB en disco; el autor afirma que el modelo completo se sirve en una RTX 5080 de 16 GB con KV cache cuantizada a q4 (`--kv q4`), lo que implica descarga de pesos bajo demanda desde memoria del sistema o estrategia equivalente no detallada.
- GPU recomendadas: RTX 5080 de 16 GB (medida por el autor); no se proporcionan datos para A100, H100 u otras GPU de datacenter.
- GPU de consumo: si, segun el autor cabe en una RTX 5080 de 16 GB; no se indica si cabe en GPU con menos VRAM.
- Opciones de despliegue: nemochonk-engine (`basalt serve --model nemochonk-q3k2k-q8d.basalt --kv q4`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.basalt` es propietario.
- Latencia y throughput: 131,94 tok/s en codigo y 94,45 tok/s en prosa con decodificacion especulativa; 77,24-77,86 tok/s sin especulacion; prefill de 1.712,7 tok/s (1.024 tokens) y 1.274,0 tok/s (4.096 tokens).

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas de los modelos comparables en la informacion proporcionada. La tabla siguiente recoge solo los datos disponibles del modelo descrito y marca como no disponible el resto.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B (q3k2k-q8d) | 95B totales / ~7B activos | 262.144 | Mistral 5 Ecosystem Open-Weight License | `.basalt` | 131,94 tok/s en codigo (RTX 5080) |
| Mistral 5 Nano (modelo base) | 95B / ~7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; la cuantizacion agresiva (Q2_K en parte de los expertos) introduce una degradacion medible (acuerdo top-1 del 89,8% frente al pack sin perdida), por lo que puede aumentar errores en tareas sensibles.
- Limitaciones de contexto o idioma: el contexto reportado es de 262.144 tokens, pero no se documenta su comportamiento efectivo en el extremo de la ventana; los idiomas soportados no estan disponibles.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License permite redistribucion con atribucion, pero restringe el uso comercial para operadores de Model-as-a-Service y organizaciones con ingresos superiores a 1.000 millones de dolares, que requieren licencia comercial de Mistral. El modelo y las salidas se proporcionan tal cual, sin garantias.
- Dependencia de un runtime propietario: el formato `.basalt` solo es utilizable con nemochonk-engine; no hay conversion documentada a GGUF ni a safetensors.
- Madurez del repositorio: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no hay pipeline declarado y la fecha de creacion es 2026-12-18, por lo que la validacion externa es inexistente.
- Trazabilidad: el modelo base se denomina "Preview" en la model card; no se detalla el proceso de cuantizacion ni los scripts reproducibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ouroborosofficial/nemochonk-nano-95b
- Motor de inferencia nemochonk-engine: https://github.com/ouroborosofficial/nemochonk-engine
- Licencia (LICENSE.md en el repositorio de Hugging Face): https://huggingface.co/ouroborosofficial/nemochonk-nano-95b/blob/main/LICENSE.md
