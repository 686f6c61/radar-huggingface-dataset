# Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit

## Resumen

Sophon-Realtime-32B-Flash-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (MLX) del modelo base adventists-ai/Sophon-Realtime-32B-Flash-BF16, publicada por Xylolabs. El modelo original es un transformer de 32.762.123.264 parametros (aproximadamente 32,8 mil millones) orientado a generacion de texto conversacional, segun los tags de Hugging Face que lo asocian a la familia Qwen3. Esta version cuantizada reduce el peso del repositorio a 34,8 GB manteniendo una fidelidad muy alta respecto al modelo de referencia en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~32B en hardware Apple Silicon con memoria unificada, algo impensable en BF16 (que requeriria del orden de 65 GB solo para pesos). La cuantizacion 8-bit affine con grupo de 64 y normas/escalas/sesgos en BF16 conserva el 98,54 % de acuerdo top-1 en WikiText-2 y el 98,88 % en prosa reservada, con divergencia KL media de 0,001346 y 0,000927 respectivamente.

Se trata de un artefacto de cuantizacion, no de un modelo entrenado desde cero: hereda las capacidades, sesgos y limitaciones del modelo base. La licencia es Apache 2.0 y la libreria de despliegue es MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags; detalles del base no disponibles) |
| Parametros totales | 32.762.123.264 (~32,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine g=64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS mixta (4/6/8-bit) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repo | 34,8 GB |
| Modelo base | adventists-ai/Sophon-Realtime-32B-Flash-BF16 (commit 9a08b689) |
| Fecha de publicacion | 2026-12-03 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de los tags de Hugging Face, que lo etiquetan como qwen3. Por tanto, se infiere una arquitectura transformer densa de aproximadamente 32,8 mil millones de parametros, pero no se dispone de informacion sobre numero de capas, dimension oculta, cabezas de atencion ni si emplea atencion lineal u otras variantes. Tampoco se documentan en la informacion proporcionada los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO o SFT).

Lo que si documenta esta ficha es el proceso de cuantizacion: se aplica cuantizacion affine de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. El autor menciona que la calibracion OBS basada en Hessiano se uso para la variante 4-bit (mezcla 4/6/8-bit), no necesariamente para esta 8-bit. La evaluacion de fidelidad se realiza contra la referencia BF16 mediante divergencia KL media y acuerdo top-1 sobre WikiText-2 y un conjunto de prosa reservada, lo que constituye una innovacion metodologica destacable frente a cuantizaciones que solo reportan perplejidad.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: heredadas del modelo base Qwen3, aunque no se detallan en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado; la model card no menciona etiquetas think.
- Vision o audio: no disponible; el pipeline es exclusivamente text-generation.
- Ejecucion nativa en Apple Silicon via MLX, con soporte de contexto de 32K tokens.

## Casos de uso

- Asistente conversacional local en Mac: desplegar el modelo con `mlx_lm.generate` en un MacBook Pro o Mac Studio de 64 GB permite mantener conversaciones multi-turno con hasta 32K tokens de contexto sin depender de la nube, aprovechando la fidelidad del 98,88 % top-1 respecto a BF16.
- Prototipado de aplicaciones de texto en estaciones de trabajo Apple: investigadores que desarrollan pipelines de generacion pueden validar comportamiento y calidad usando esta cuantizacion antes de mover el modelo a GPUs con el BF16 original, gracias a la baja divergencia KL (0,000927 en prosa reservada).
- Generacion de codigo en local para entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, el modelo es adecuado para autocompletar y explicar codigo sobre repositorios privados sin enviar datos a terceros.
- Evaluacion comparativa de tecnicas de cuantizacion: el par 8-bit/4-bit publicado por Xylolabs con metricas KL y top-1 sirve como referencia para estudiar el compromiso entre tamano (34,81 GB vs 18,98 GB) y fidelidad en el ecosistema MLX.
- Educacion e investigacion en hardware de consumo: permite a estudiantes ejecutar un modelo de ~32B en un solo equipo Apple Silicon y experimentar con prompts, temperaturas y contextos largos sin infraestructura de datacenter.
- Redaccion y resumen de documentos largos: con 32K de contexto, el modelo puede resumir informes o articulos extensos en local, manteniendo la coherencia conversacional del modelo base.

## Benchmarks y rendimiento

La model card solo reporta metricas de fidelidad de cuantizacion frente al BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 34,81 GB | 18,98 GB |
| WikiText-2 KL media | 0,001346 | 0,019234 |
| WikiText-2 top-1 | 98,54 % | 94,64 % |
| Prosa reservada KL media | 0,000927 | 0,013142 |
| Prosa reservada top-1 | 98,88 % | 95,30 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 34,8 GB; se necesita margen adicional para KV cache y overhead, por lo que 64 GB de memoria unificada es el minimo practico recomendado por el autor.
- Hardware validado por el autor: MacBook Pro / Mac Studio con 64 GB (contexto 32K), Mac Studio con 128 GB (32K) y Mac Studio Ultra con 256 GB (32K).
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente; los pesos estan en formato MLX y estan pensados para Apple Silicon. Para GPUs NVIDIA habria que usar el BF16 original o generar una cuantizacion GGUF/AWQ propia.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 64 GB o mas de memoria unificada; en GPUs dedicadas de consumo (24 GB) no cabe en 8-bit.
- Opciones de despliegue: MLX (`mlx_lm.generate`, `mlx_lm.server`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Sophon-Realtime-32B-Flash-MLX-8bit (este) | ~32,8 B | 32K | 8-bit affine g=64 | Apache 2.0 | MLX / Apple Silicon |
| Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit | ~32,8 B | 32K | 4-bit OBS mixta | Apache 2.0 | MLX / Apple Silicon |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | ~32,8 B | no disponible | BF16 | Apache 2.0 | safetensors, multiplataforma |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion: cualquier sesgo, alucinacion o limitacion del modelo base se hereda sin cambios; la model card no documenta sesgos especificos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo de ~32B, puede producir contenido factualmente incorrecto.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera de los idiomas del modelo base.
- Contexto: la tabla de hardware limita el contexto a 32K tokens; no se documenta si el modelo base soporta ventanas mayores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- Dependencia de plataforma: los pesos MLX solo se ejecutan en Apple Silicon; no son portables a CUDA sin conversion.
- Sin benchmarks de tareas publicados: no se puede afirmar rendimiento en MMLU, HumanEval u otras pruebas sin datos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente nulo, lo que aumenta el riesgo en produccion.
- Fecha de publicacion futura respecto a la mayoria de referencias del ecosistema (2026-12-03): verificar que el modelo base y sus dependencias esten efectivamente disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
