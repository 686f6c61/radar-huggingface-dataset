# w-run/mimi-0.5B-alpha

## Resumen

mimi-0.5B-alpha es un modelo de lenguaje conversacional en chino desarrollado por el usuario w-run, entrenado desde cero y publicado en Hugging Face bajo licencia Apache 2.0. Con 530.654.464 parámetros reales (aproximadamente 0,53 mil millones), se posiciona como un modelo pequeno orientado a diálogo cotidiano en chino, con un enfasis explicito en funcionar en CPU sin necesidad de GPU. Su nombre comercial interno es "小喵" (Xiaomiao).

El modelo emplea una arquitectura Transformer propia, no derivada de LLaMA, con 34 capas, dimensión de 1024, atención GQA con 16 cabezas de consulta y 4 de clave-valor, SwiGLU, RMSNorm y RoPE. Dispone de una ventana de contexto de hasta 32768 posiciones y un vocabulario BPE chino de 32k tokens. Los pesos se distribuyen en fp16 con un tamano aproximado de 1,06 GB, aunque el repositorio completo ocupa 4,2 GB.

Su relevancia radica en ser un ejercicio de entrenamiento desde cero de un modelo conversacional pequeno y ligero, pensado para despliegue en entornos sin acelerador hardware. No obstante, el propio autor delimita con claridad sus capacidades: charla cotidiana, presentación personal y rechazo de preguntas de privacidad, con carencias notables en matemáticas, código, traducción y conocimiento de actualidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer propio (no derivado de LLaMA), 34 capas, dimension 1024, GQA (16 cabezas Q / 4 cabezas KV), SwiGLU, RMSNorm, RoPE |
| Parametros totales | 530.654.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32768 posiciones |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16, ~1,06 GB) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 34 capas con dimensión oculta de 1024 y atención con query grouping (GQA) de 16 cabezas de consulta frente a 4 cabezas de clave-valor, lo que reduce el coste de memoria del KV cache. Incorpora SwiGLU en las capas feed-forward, normalización RMSNorm y codificación posicional rotatoria RoPE, lo que permite extender la ventana de contexto hasta 32768 posiciones. El vocabulario es un BPE chino de 32k tokens. La arquitectura es de autoría propia y requiere `trust_remote_code=True` para cargarse con Transformers, ya que no sigue el esquema estándar de LLaMA.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. La model card únicamente indica que el modelo fue entrenado "desde cero" (从零训练) y que está orientado a conversación. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en chino: saludos, agradecimientos, despedidas y respuestas emocionales, con una longitud media de respuesta de unas 40 palabras.
- Presentación personal: responde de forma natural a preguntas sobre su nombre, apariencia, edad y capacidades.
- Rechazo de preguntas de privacidad: declina explícitamente preguntas sobre ubicación, teléfono o dirección.
- Conversación multi-turno dentro de una misma sesión, aunque sin memoria entre sesiones (el estado se pierde al refrescar).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No soporta visión, audio ni modo de razonamiento explícito.
- No traduce ni genera código.

## Casos de uso

- Chatbot de compania en chino para entornos sin GPU: el modelo puede ejecutarse en CPU y mantener conversaciones cotidianas de baja complejidad, lo que lo hace adecuado para prototipos, demos o asistentes embebidos en dispositivos modestos.
- Asistente conversacional de acompanamiento emocional: responde a mensajes como "estoy cansado" con empatía y sugerencias prácticas, útil en aplicaciones de bienestar o compania digital.
- Pruebas de concepto de entrenamiento desde cero: sirve como referencia educativa para quienes quieran estudiar una arquitectura Transformer propia de 0,5B parámetros con GQA, RoPE y SwiGLU.
- Filtro de privacidad en interfaces conversacionales: su capacidad de rechazar preguntas sensibles puede aprovecharse como capa de ejemplo en sistemas que requieran respuestas controladas ante consultas personales.
- Generación de respuestas cortas en chino para formularios o FAQs: con temperaturas bajas (0,5) produce respuestas breves y estables, adecuadas para plantillas de atención básica.
- Base para fine-tuning ligero en dominio cerrado: al ser Apache 2.0 y pequeno, puede ajustarse con datasets específicos de diálogo en chino para tareas acotadas, siempre que no se requieran matemáticas ni código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta una estimación cualitativa: la precisión en operaciones aritméticas de enteros ronda el 60-70 %, con fallos en divisiones de varios dígitos y en algunas sumas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp16 ocupan aproximadamente 1,06 GB; en CPU no se requiere VRAM. Con cuantización a 8 bits o 4 bits (no publicada oficialmente) el consumo bajaría por debajo de 1 GB, pero no se ofrecen ficheros cuantizados.
- GPU recomendadas: no son necesarias; el autor indica que basta con CPU. Cualquier GPU consumer con 2 GB o más de VRAM podría alojar los pesos en fp16.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (por ejemplo, GTX 1050 Ti, RTX 3050, RTX 4060).
- Opciones de despliegue: Transformers con `trust_remote_code=True`; el repositorio incluye un script `infer.py` que requiere `torch` y `tokenizers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El modelo está pensado para ejecución en CPU, lo que sugiere latencias moderadas para respuestas de hasta 200 tokens nuevos.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría. A continuación se indican alternativas plausibles por tamano y tarea, con los datos públicos conocidos, marcando como "no disponible" lo que no se puede verificar:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mimi-0.5B-alpha | 530.654.464 | 32768 | Apache 2.0 | Chino, conversacional, CPU, arquitectura propia |
| Qwen2.5-0.5B | ~0,49B | 32768 | Apache 2.0 | Chino/multilingüe, ecosistema amplio, benchmarks públicos |
| SmolLM2-360M | ~0,36B | 8192 | Apache 2.0 | Inglés, orientado a eficiencia en dispositivo |
| TinyLlama-1.1B | ~1,1B | 2048 | Apache 2.0 | Inglés, basado en LLaMA |

La comparación directa de rendimiento no es posible porque mimi-0.5B-alpha no publica resultados de benchmarks estandarizados.

## Limitaciones y advertencias

- Matemáticas débiles: precisión estimada del 60-70 % en aritmética de enteros, con errores en divisiones de varios dígitos y algunas sumas.
- No genera código ni traduce.
- Sin conocimiento de actualidad: no dispone de información sobre eventos recientes.
- Sin memoria entre sesiones: el estado conversacional se pierde al refrescar.
- Temperatura alta problemática: por encima de 0,7 el modelo empieza a producir respuestas incoherentes; se recomienda 0,5.
- Sesgos conocidos: no documentados por el autor; al ser un modelo entrenado desde cero con datos no especificados, existe riesgo de sesgos no caracterizados.
- Riesgo de alucinación: presente, especialmente fuera del dominio conversacional cotidiano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- Cobertura lingüística limitada al chino; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Sin cuantizaciones oficiales publicadas, lo que limita su despliegue en entornos con restricciones de memoria más allá del fp16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w-run/mimi-0.5B-alpha
- Repositorio del autor en Hugging Face: https://huggingface.co/w-run
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web disponible.
