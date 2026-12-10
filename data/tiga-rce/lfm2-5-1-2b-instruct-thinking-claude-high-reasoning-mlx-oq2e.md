# TiGa-RCE/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ2e

## Resumen

LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ2e es una cuantizacion mixta de precision del modelo LFM2.5-1.2B-Instruct en su variante Thinking, publicada por el usuario TiGa-RCE en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado del modelo base de Liquid AI (familia LFM2.5), reconvertido al formato MLX y comprimido mediante la herramienta oQ de oMLX (v0.8.6rc1) para su ejecucion en hardware Apple Silicon. El resultado es un artefacto de 0,4 GB con un promedio efectivo de 3,001 bits por peso, pensado para inferencia local en Mac.

El modelo conserva los 1.170.340.608 parametros del checkpoint original y anade un modo de razonamiento (Thinking) con etiquetas think, orientado a tareas que requieren cadenas de pensamiento extensas. La cuantizacion mezcla bloques de 2 y 3 bits con distintos tamanos de grupo (64 y 128), lo que permite mantener una huella de memoria muy reducida a costa de cierta perdida de fidelidad numerica. Es relevante para desarrolladores que quieran ejecutar un modelo conversacional con capacidad de razonamiento en equipos con memoria unificada limitada, sin depender de GPUs dedicadas.

La ficha se basa unicamente en los metadatos y la model card disponibles en Hugging Face; no hay informacion publicada sobre el proceso de entrenamiento, los datos utilizados ni los resultados de evaluacion del checkpoint cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 (transformer, segun la familia base; detalles no disponibles) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixta: affine 2-bit grupo 64, affine 3-bit grupo 128, affine 3-bit grupo 64, BF16 residual; promedio 3,001 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base LFM2.5-1.2B-Instruct ni su proceso de entrenamiento. Por la nomenclatura de la familia LFM2.5 se trata de un transformer, pero no se dispone de datos sobre numero de capas, dimensiones ocultas, mecanismo de atencion ni vocabulario. Tampoco hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica documentada es exclusivamente la cuantizacion: oQ aplica precision mixta asignando 2 bits (grupo 64) al 37,272 % de los pesos, 3 bits (grupo 128) al 51,249 %, 3 bits (grupo 64) al 11,468 % y dejando un 0,011 % en BF16. El checkpoint completo ocupa 0,409 GiB y el modelo de lenguaje concentra la totalidad de los 1,170B parametros logicos. La variante Thinking incorpora etiquetas think para separar el razonamiento de la respuesta final, aunque la model card no detalla como se entreno esa capacidad.

## Capacidades

- Generacion de texto conversacional e instructiva, heredada del modelo base LFM2.5-1.2B-Instruct.
- Modo de razonamiento explicito mediante etiquetas think, orientado a problemas de varios pasos.
- Razonamiento multi-paso y cadenas de pensamiento extensas (variante "High-Reasoning").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el checkpoint solo contiene pesos del modelo de lenguaje.
- Ejecucion nativa en Apple Silicon a traves de MLX.

## Casos de uso

- Prototipado local en Mac: el checkpoint de 0,4 GB permite cargar el modelo en un Mac con memoria unificada modesta y probar flujos de razonamiento sin conexion, usando la libreria MLX.
- Asistentes conversacionales offline: al caber en memoria de un portatil Apple, se puede desplegar un chatbot de uso personal o interno que no envie datos a la nube.
- Experimentacion con cuantizacion extrema: util para investigadores que quieran medir el impacto de 2-3 bits por peso en la calidad del razonamiento frente al checkpoint original en BF16.
- Generacion de borradores de razonamiento: el modo Thinking con etiquetas think sirve para producir trazas de razonamiento que luego se revisan o se usan como material de entrenamiento.
- Educacion y demostraciones: permite mostrar en un aula o taller como funciona un modelo con modo de razonamiento en hardware de consumo, sin GPU dedicada.
- Evaluacion de pipelines MLX: sirve como banco de pruebas para validar integraciones con oMLX y comparar latencia y calidad frente a otras cuantizaciones del mismo modelo base.
- Filtrado y clasificacion de texto ligera: para tareas de bajo coste donde la precision absoluta no es critica y prima la velocidad en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,4 GB para los pesos cuantizados; el consumo real depende del runtime MLX y del contexto, pero deberia mantenerse por debajo de 2 GB en escenarios tipicos.
- GPU recomendadas: hardware Apple Silicon (serie M1, M2, M3, M4) con memoria unificada; el formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; no aplica a GPUs discretas convencionales por el formato.
- Opciones de despliegue: libreria MLX y oMLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ2e | 1,17B | no disponible | oQ mixta ~3 bits | no disponible | MLX safetensors |
| LFM2.5-1.2B-Instruct (base, BF16) | 1,17B | no disponible | BF16 | no disponible | safetensors |
| Otras cuantizaciones oQ del mismo modelo | 1,17B | no disponible | variable | no disponible | MLX safetensors |

No se dispone de datos de rendimiento ni de modelos comparables alternativos documentados en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a un promedio de 3,001 bits por peso, con bloques de 2 bits, puede degradar la coherencia y la calidad del razonamiento frente al checkpoint original en BF16; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- La licencia no esta indicada en los metadatos ni en la model card, por lo que no se puede confirmar el uso comercial; conviene consultar la licencia del modelo base LFM2.5-1.2B-Instruct de Liquid AI antes de cualquier despliegue en produccion.
- Riesgo de alucinacion inherente a los modelos de 1,2B parametros, probablemente acentuado por la compresion agresiva.
- No hay informacion sobre sesgos, idiomas soportados ni cobertura linguistica; no se debe asumir un rendimiento multilingue solido.
- El checkpoint esta atado al ecosistema MLX y a hardware Apple Silicon; no es portable directamente a otros runtimes sin conversion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-09), lo que sugiere que no ha pasado por validacion de la comunidad.
- El autor indica que se re-cuantizo con oMLX v0.8.6rc1 y pide volver a descargar versiones anteriores; verificar la integridad del checkpoint antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ2e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
