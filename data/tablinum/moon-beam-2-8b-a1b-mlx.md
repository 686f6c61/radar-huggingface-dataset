# tablinum/Moon-Beam-2-8B-A1B-MLX

## Resumen

Moon-Beam 2 · 8B-A1B · MLX 4-bit mix es una cuantizacion en formato MLX del modelo MoE Moon-Beam 2 8B-A1B, publicada por el usuario tablinum. El modelo base emplea una arquitectura de mezcla de expertos con 7.893.392.800 parametros totales y aproximadamente 1000 millones de parametros activos por token, lo que lo situa en la categoria de modelos eficientes en computo durante la inferencia. Esta version concreta esta pensada para ejecutarse en Apple Silicon mediante el framework MLX y el backend Metal.

La relevancia de esta ficha radica en que se trata de una cuantizacion mixta: los expertos enrutados usan cuantizacion afina de 4 bits, mientras que la atencion, los expertos compartidos, la primera capa densa, los embeddings y la cabeza de salida emplean cuantizacion afina de 8 bits, todo con tamano de grupo 64. El fichero de pesos ocupa 4,92 GB, lo que permite desplegar un modelo de casi 8000 millones de parametros en equipos con memoria unificada moderada.

El modelo esta etiquetado con la arquitectura bailing_hybrid y declara soporte unicamente para ingles. La licencia es MIT, lo que facilita su uso comercial. No obstante, la model card advierte de que el rendimiento en Apple Silicon y la precision en contexto largo aun no se han medido para esta build, y que la validacion se realizo en Linux con el backend CPU de MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (mezcla de expertos, MoE) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | aproximadamente 1B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afina (expertos enrutados) y 8-bit afina (atencion, expertos compartidos, primera capa densa, embeddings y cabeza de salida), grupo 64 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos denominada bailing_hybrid, con 8B de parametros totales y aproximadamente 1B activos por token. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la innovacion tecnica concreta que justifica la etiqueta hybrid, mas alla de la propia naturaleza MoE.

La model card del modelo base menciona un proceso de entrenamiento en tres etapas (Stage 3 como checkpoint final) y una implementacion de bucle de dos pasadas (two-pass loop) disponible en la release fuente. Esta cuantizacion MLX se genera en una sola pasada a partir de ese checkpoint final. No se dispone de informacion adicional sobre datos de entrenamiento ni sobre el proceso de alineacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento aritmetico basico: la validacion de la model card muestra que el modelo responde correctamente a una multiplicacion simple (17 x 23 = 391) dentro de los 128 tokens de prueba.
- Ejecucion eficiente en Apple Silicon mediante MLX y el backend Metal.
- Capacidad de ejecucion en CPU mediante el backend CPU de MLX, segun la validacion realizada en Linux.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles Apple Silicon: gracias a su fichero de 4,92 GB y a la cuantizacion mixta 4/8 bits, el modelo puede cargarse en equipos con memoria unificada de 8 GB o superior, permitiendo generar texto sin conexion y sin GPU dedicada.
- Prototipado rapido de asistentes conversacionales en macOS: la integracion con mlx-lm permite lanzar el modelo con un solo comando (`mlx_lm.generate`) y evaluar respuestas conversacionales en ingles antes de invertir en infraestructura.
- Pruebas de concepto de arquitecturas MoE en entornos de investigacion: al tener solo ~1B de parametros activos por token, el coste computacional por token es bajo, lo que facilita experimentar con tecnicas de enrutamiento y cuantizacion en hardware de consumo.
- Validacion de pipelines de cuantizacion MLX: el modelo sirve como caso de estudio para comparar la calidad de la cuantizacion mixta 4/8 bits frente a la version de 8 bits completa (Moon-Beam-2-8B-A1B-MLX-8bit) en tareas de generacion.
- Educacion y demostraciones: su tamano contenido y su licencia MIT permiten usarlo en talleres y cursos sobre modelos MoE y despliegue en Apple Silicon sin restricciones de licencia.
- Generacion de texto en ingles para tareas auxiliares (resumenes, reescritura, respuestas cortas) en entornos donde no se dispone de GPU NVIDIA y se prefiere evitar servicios en la nube por privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica validacion reportada es funcional: el modelo cargo y genero texto en Linux con el backend CPU de MLX 0.32.4 y mlx-lm 0.32.2, alcanzo la respuesta 391 en su razonamiento y se detuvo en el limite de prueba de 128 tokens, con un pico de memoria de 4,99 GB. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput en Apple Silicon.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el fichero de pesos ocupa 4,92 GB; la validacion reporta un pico de 4,99 GB en CPU, por lo que se recomienda al menos 6-8 GB de memoria disponible para margen de contexto y cache KV.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con backend Metal; tambien funciona en CPU con el backend CPU de MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de 8 GB o superior; no esta pensado para GPUs NVIDIA consumer, ya que el formato es MLX.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), libreria MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; la model card indica que el rendimiento en Apple Silicon aun no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Moon-Beam-2-8B-A1B-MLX (este) | 7.893.392.800 | ~1B | no disponible | MIT | MLX safetensors 4/8-bit |
| Moon-Beam-2-8B-A1B-MLX-8bit | no disponible | ~1B | no disponible | MIT | MLX safetensors 8-bit |
| Moon-Beam-2-8B-A1B (completo) | 7.893.392.800 | ~1B | no disponible | MIT | safetensors |
| Moon-Beam-2-8B-A1B-GGUF | no disponible | ~1B | no disponible | MIT | GGUF |

Las alternativas comparadas son variantes del mismo modelo base publicadas por el mismo autor, por lo que comparten arquitectura y licencia; las diferencias principales son el formato y el nivel de cuantizacion. No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No se han publicado mediciones de precision en contexto largo para esta build, segun advierte la propia model card.
- El rendimiento en Apple Silicon (Metal) no se ha medido; la validacion se realizo en CPU, por lo que las cifras de latencia y throughput en equipos Mac son desconocidas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad factual.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre calidad o idoneidad para produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-04; se trata de una publicacion muy reciente y sin validacion comunitaria.
- Al ser una cuantizacion, puede presentar degradacion de calidad respecto al checkpoint completo, especialmente en tareas de razonamiento complejo.
- El formato MLX limita su despliegue a entornos Apple o a MLX en CPU; no es directamente compatible con ecosistemas NVIDIA (vLLM, TGI) sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Version GGUF y builds de bucle: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Version NVFP4: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4
- Version MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit
- Digests de pesos (SHA256SUMS): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX/blob/main/SHA256SUMS
