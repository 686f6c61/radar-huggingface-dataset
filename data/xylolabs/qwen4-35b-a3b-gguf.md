# Xylolabs/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Qwen4-35B-A3B, publicado por el usuario Xylolabs. Se trata de una compilacion de pesos optimizada para llama.cpp que anade projectores de vision (`mmproj`), pesos auxiliares MTP para decodificacion especulativa, presets de reparto VRAM+RAM y tablas de engrama `--ple` intercambiables. El modelo base es un transformer multimodal de tipo image-text-to-text desarrollado por el equipo Qwen, con licencia Apache 2.0.

El modelo base combina una arquitectura de mezcla de expertos (MoE) con capacidades de vision, lo que permite procesar entradas de imagen y texto de forma conjunta. La nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque el dato de parametros reales reportado en safetensors es de 20.480.458.752 (unos 20.500 millones), lo que indica una discrepancia entre el nombre comercial y el recuento efectivo de pesos. Esta ficha se centra en la distribucion GGUF y en sus caracteristicas de cuantizacion.

La relevancia de esta publicacion radica en que ofrece un abanico muy amplio de cuantizaciones (desde Q8_0 de 59 GB hasta IQ1_S de 21 GB), con presets especificos para GPUs de 12, 16, 24 y 32 GB de VRAM, e incluye herramientas poco habituales como el offload de tablas de engrama a RAM del sistema y un drafter especulativo MTP. Esto facilita el despliegue del modelo en hardware de consumo con compromisos controlados de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), segun nomenclatura del modelo base; detalles no disponibles |
| Parametros totales | 20.480.458.752 (dato real de safetensors); el nombre comercial indica 35B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, ademas de presets VRAM+engrama (32GB/24GB/16GB/12GB-VRAM-Q8E) y tablas `ple` Q8_0 e IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con projectores mmproj en BF16/Q8_0 y sidecars MTP en BF16/Q8_0/Q4_K_M |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B mas alla de su caracter multimodal (image-text-to-text) y su naturaleza MoE inferida del nombre. El repositorio GGUF documenta que la cuantizacion se realizo con Full-Hessian Block-OBS combinado con Intra-Block GPTQ sobre los expertos enrutados, las proyecciones densas y la cabeza de salida, manteniendo en precision completa los tensores de control (`norms`, `router`, `conv1d`). Se incluye una matriz de importancia (imatrix) de 389 MB para guiar las cuantizaciones de tipo IQ.

La distribucion incorpora tres componentes tecnicos destacables: projectores de vision (`mmproj`) para procesar imagenes, pesos sidecar MTP (Multi-Token Prediction) que actuan como drafter para decodificacion especulativa, y tablas de engrama `--ple` (per-layer engram) que pueden mantenerse en RAM del sistema a mayor precision mientras el cuerpo del modelo se cuantiza mas agresivamente. Esta ultima tecnica permite, por ejemplo, combinar un cuerpo Q3_K_M (30,85 GB) con una tabla `ple` Q8_0 (21,76 GB) en RAM de sistema, reduciendo el uso de VRAM sin degradar tanto la calidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline image-text-to-text indica soporte para entradas combinadas de imagen y texto.
- Procesamiento de vision: incluye projectores `mmproj` en BF16 y Q8_0 para integrar imagenes en el contexto del modelo.
- Decodificacion especulativa: los sidecars MTP permiten acelerar la generacion mediante un drafter de tokens multiple.
- Soporte de plantillas de chat via `--jinja` en llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada, aunque la evaluacion menciona chunks en coreano, lo que sugiere cobertura de al menos ese idioma ademas del ingles.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Modo de razonamiento explicito (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo de 12 GB: usando el preset `12GB-VRAM-Q8E` (32,10 GB) con `-ot per_layer_token_embd=CPU`, se puede ejecutar el modelo manteniendo el cuerpo en VRAM y la tabla de engrama en RAM del sistema, lo que permite aprovechar un equipo con RTX 3060/4070 y 32 GB de RAM.
- Inferencia multimodal en estaciones de trabajo: con el projector `mmproj-BF16` (903 MB) o `mmproj-Q8_0` (614 MB) se pueden procesar imagenes junto con texto para tareas de descripcion, extraccion de informacion o respuesta a preguntas visuales.
- Servicio de chat de baja latencia: combinando un cuerpo Q4_K_M (35,17 GB) con el drafter `mtp-Q4_K_M` (1,30 GB) se activa decodificacion especulativa, reduciendo el tiempo por token en entornos con GPU de 24-48 GB.
- Evaluacion de calidad frente a tamano: la tabla de precision del repositorio (KL en WikiText-2, chat y chunks held-out) permite elegir la cuantizacion adecuada segun el presupuesto de memoria; por ejemplo, IQ4_XS (31,95 GB) mantiene un top-1 del 90,12% en WikiText-2 frente al 93,21% de Q8_0.
- Investigacion en cuantizacion: la inclusion de imatrix, tablas `ple` intercambiables y presets VRAM permite estudiar el impacto del offload selectivo de tensores en la calidad final, con metricas KL documentadas por cuantizacion.
- Prototipado en CPU: la cuantizacion IQ1_S (21,27 GB) permite ejecutar el modelo en un servidor con 32 GB de RAM sin GPU, a costa de una degradacion notable (top-1 del 80,66% en IQ2_XXS, el dato mas bajo publicado).
- Pipelines de agentes con contexto largo: aunque el contexto no esta documentado, el soporte `--jinja` y la decodificacion especulativa lo hacen apto para flujos multi-turno donde la latencia importa.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de cuantizacion frente a la referencia BF16, evaluadas en GPU completa (`-ngl 99`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 59,078 GB | 0,029014 | 93,21% | 0,014375 | 0,031739 | 93,90% | 7/7 |
| Q6_K | 51,751 GB | 0,031585 | 92,77% | 0,013721 | 0,032931 | 93,73% | 7/7 |
| Q5_K_M | 42,063 GB | 0,034930 | 92,56% | 0,018715 | 0,041523 | 92,78% | 7/7 |
| Q4_K_M | 35,174 GB | 0,045978 | 91,76% | 0,024647 | 0,058253 | 91,85% | 7/7 |
| Q4_K_S | 33,997 GB | 0,051783 | 90,89% | 0,025724 | 0,063460 | 91,49% | 7/7 |
| IQ4_NL | 32,961 GB | 0,053540 | 90,66% | 0,027098 | 0,066892 | 91,07% | 7/7 |
| IQ4_XS | 31,954 GB | 0,060692 | 90,12% | 0,032506 | 0,075309 | 91,17% | 7/7 |
| Q3_K_M | 30,851 GB | 0,068516 | 89,33% | 0,033526 | 0,082097 | 90,22% | 7/7 |
| IQ3_S | 29,769 GB | 0,080187 | 88,59% | 0,038845 | 0,097043 | 89,48% | 7/7 |
| IQ3_XXS | 28,695 GB | 0,094902 | 87,76% | 0,041497 | 0,111441 | 89,01% | 7/7 |
| Q2_K | 27,646 GB | 0,117958 | 86,95% | 0,053734 | 0,139842 | 87,29% | 7/7 |
| IQ2_M | 26,579 GB | 0,134092 | 85,87% | 0,064952 | 0,161943 | 86,28% | 7/7 |
| IQ2_S | 25,515 GB | 0,160142 | 84,02% | 0,076956 | 0,186577 | 85,14% | 7/7 |
| IQ2_XS | 24,449 GB | 0,198857 | 82,27% | 0,092359 | 0,219902 | 83,70% | 7/7 |
| IQ2_XXS | 23,396 GB | 0,244090 | 80,66% | 0,117616 | 0,279945 | 81,63% | 7/7 |
| IQ1_M | 22,316 GB | 0,298541 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: desde 12 GB con el preset `12GB-VRAM-Q8E` (cuerpo en VRAM, engrama en RAM) hasta 59 GB para Q8_0 completo en GPU. Las cuantizaciones intermedias requieren aproximadamente su tamano en VRAM mas overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/IQ4_XS; A100 40 GB o RTX 6000 Ada (48 GB) para Q6_K; A100 80 GB o H100 para Q8_0 completo. Para 12-16 GB, usar los presets `-VRAM-Q8E` con offload de engrama a CPU.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 o IQ4; en RTX 3060/4070 (12 GB) solo con los presets de offload.
- Opciones de despliegue: llama.cpp (build b12969 o superior, imprescindible para soporte `--ple`), llama-cli, y por extension cualquier frontend basado en llama.cpp (Ollama, LM Studio) siempre que soporte la version requerida. No se menciona soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa via MTP deberia reducir el tiempo por token, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base Qwen4-35B-A3B no cuenta con datos de rendimiento publicados en esta ficha, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- El nombre comercial "35B-A3B" no coincide con el recuento real de parametros en safetensors (20.480.458.752), lo que puede inducir a error al estimar requisitos de memoria.
- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M e inferiores) estan marcadas por el autor como "for memory-limited use" y muestran degradacion significativa: IQ2_XXS cae al 80,66% de top-1 en WikiText-2 frente al 93,21% de Q8_0.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que no se puede validar el rendimiento real en tareas.
- La longitud de contexto no esta documentada; no se debe asumir una ventana concreta sin verificacion.
- Los idiomas soportados no estan declarados; la evaluacion menciona coreano, pero no hay lista oficial.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan datos especificos de mitigacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener terminos adicionales que no se detallan aqui.
- Requiere llama.cpp build b12969 o superior; versiones anteriores no soportan `--ple` ni los sidecars MTP, lo que puede provocar fallos de carga.
- El repositorio ocupa 1.299,8 GB, por lo que la descarga completa no es practica; conviene descargar solo la cuantizacion y los sidecars necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Commit del modelo base referenciado: `849378c8db0d4537b7c6731738147378729d8920`
