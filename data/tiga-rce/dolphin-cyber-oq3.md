# TiGa-RCE/dolphin-cyber-oQ3

## Resumen

dolphin-cyber-oQ3 es una cuantizacion de un modelo de lenguaje de 8.030 millones de parametros, publicada por el usuario TiGa-RCE en Hugging Face. Se trata de un checkpoint derivado del modelo dolphin-cyber, convertido al formato MLX mediante la herramienta oQ (oMLX v0.8.6rc1), que aplica cuantizacion de precision mixta. El resultado es un artefacto de 3.8 GB con un promedio efectivo de 3.800 bits por peso, pensado para su ejecucion en hardware Apple Silicon.

El modelo base pertenece a la familia Dolphin, una serie de modelos ajustados por Eric Hartford (Cognitive Computations) caracterizada por eliminar el sesgo de rechazo y priorizar la utilidad en tareas abiertas. El sufijo "cyber" sugiere una especializacion en ciberseguridad o contenido tecnico ofensivo/defensivo, aunque la model card no documenta el dataset ni el proceso de ajuste del modelo original.

La relevancia de esta ficha es limitada pero concreta: ofrece un checkpoint de 8B en 3.8 GB ejecutable en Macs con memoria unificada modesta, a costa de una perdida de precision notable (3.8 bits medios, con el 85% de los pesos a 3 bits). No hay informacion publicada sobre calidad, benchmarks ni licencia, lo que exige cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia llama, segun tags) |
| Parametros totales | 8.030.277.632 (8.030B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 3-bit (85.4%), 4-bit (6.5%), 5-bit (0.7%), 6-bit (7.3%), BF16 (0.003%); grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Bits efectivos por peso | 3.800 |
| Tamano del repositorio | 3.8 GB (3.553 GiB de pesos) |

## Arquitectura y entrenamiento

El checkpoint es una conversion de pesos, no un entrenamiento. La arquitectura subyacente es un transformer decoder-only de 8.030B parametros, coherente con un modelo de la familia Llama de escala 8B. El tag `llama` en Hugging Face confirma esta adscripcion, aunque no se detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el tipo de atencion (MHA, GQA).

La innovacion tecnica reside en el esquema de cuantizacion oQ de oMLX: en lugar de aplicar una precision uniforme, asigna 3 bits al 85.4% de los pesos, 6 bits al 7.3%, 4 bits al 6.5% y 5 bits al 0.7%, manteniendo el resto en BF16. La distribucion por grupos de 64 permite una compresion agresiva preservando las capas presumiblemente mas sensibles. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva en el formato del modelo base dolphin-cyber.
- Razonamiento y conversacion multi-turno, sujeto a la ventana de contexto del modelo original (no documentada).
- Generacion de codigo y contenido tecnico, presumiblemente reforzada por el ajuste "cyber" del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Ejecucion nativa en Apple Silicon mediante MLX.

## Casos de uso

- Prototipado local en Mac: el checkpoint de 3.8 GB permite cargar un modelo de 8B en un MacBook con 16 GB de memoria unificada, util para experimentar con generacion de texto sin GPU dedicada.
- Asistente de codigo en el portatil: con 3 bits medios, el modelo puede autocompletar y explicar fragmentos de codigo en un entorno de desarrollo local, aunque con mayor riesgo de error que una cuantizacion de 4 o 5 bits.
- Generacion de documentacion tecnica: redaccion de READMEs, comentarios de codigo y explicaciones de APIs en un flujo de trabajo offline.
- Analisis de texto sobre seguridad: dado el origen "cyber" del modelo base, puede emplearse para resumir informes de vulnerabilidades o explicar conceptos de ciberseguridad, siempre con revision humana.
- Chatbot de soporte interno en una pyme: despliegue en un Mac mini como servicio de preguntas frecuentes, con la ventaja de no requerir infraestructura cloud.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la degradacion de calidad entre un 8B en BF16 y su version a 3.8 bits medios en tareas de generacion abierta.
- Filtrado y clasificacion de texto: tareas de etiquetado o resumen sobre lotes pequenos en local, donde la latencia no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 4 GB para los pesos (3.553 GiB) mas overhead de MLX y cache KV; en la practica, 6-8 GB de memoria unificada son un minimo razonable.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El formato MLX no es compatible con GPUs NVIDIA ni AMD de forma nativa.
- Cabe en consumer: si, en cualquier Mac con 16 GB o mas de memoria unificada; en modelos de 8 GB puede ser ajustado segun la longitud de contexto.
- Opciones de despliegue: `mlx_lm` (generate, server), `mlx-lm-lora` para adaptadores, y el ecosistema oMLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| dolphin-cyber-oQ3 | 8.030B | no disponible | oQ mixta 3.8 bits | no disponible | MLX safetensors |
| Llama 3.1 8B (Meta) | 8.030B | 128K | varias (GGUF, MLX) | Llama 3.1 Community | safetensors, GGUF |
| Mistral 7B (Mistral AI) | 7.24B | 32K | varias | Apache 2.0 | safetensors, GGUF |
| Qwen2.5 7B (Alibaba) | 7.62B | 128K | varias | Apache 2.0 | safetensors, GGUF |

La comparativa es orientativa: el checkpoint oQ3 no publica contexto, licencia ni resultados, por lo que la comparacion se limita a escala y formato. Frente a las alternativas, la ventaja es el tamano reducido (3.8 GB) y la integracion nativa con MLX; la desventaja es la ausencia de garantias de calidad y de licencia clara.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial. Verificar la licencia del modelo base dolphin-cyber antes de cualquier despliegue productivo.
- Cuantizacion agresiva: el 85.4% de los pesos a 3 bits implica perdida de calidad no medida; esperar degradacion en razonamiento, matematicas y codigo frente al modelo original.
- Sin benchmarks: no hay evidencia publicada de rendimiento, lo que impide validar su utilidad frente a alternativas.
- Riesgo de alucinacion: inherente a los modelos de 8B y probablemente amplificado por la cuantizacion a 3 bits.
- Modelo base "dolphin": los ajustes Dolphin eliminan el sesgo de rechazo, lo que puede producir contenido sensible o inapropiado sin filtros; requiere moderacion externa.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingue ni una ventana de contexto concreta.
- Dependencia de Apple Silicon: el formato MLX limita el despliegue a hardware Apple; no hay ruta directa a GPU NVIDIA sin reconversion.
- Repositorio sin descargas ni likes: sin validacion de la comunidad, conviene tratar el checkpoint como experimental.
- Fecha de creacion futura (2026-12-10): metadato anomalo que sugiere que el repositorio puede ser de prueba o generado automaticamente.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/dolphin-cyber-oQ3
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
- Modelo base dolphin-cyber: no disponible en la informacion proporcionada
- Paper o documentacion del modelo base: no disponible en la informacion proporcionada
- Demo o blog: no disponible en la informacion proporcionada
