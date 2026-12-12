# SevenDays3D/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). El repositorio analizado, SevenDays3D/Qwen4-35B-A3B, es una cuantización en formato GGUF del modelo original Qwen/Qwen4-35B-A3B, publicada por el usuario SevenDays3D para facilitar la inferencia local en hardware de consumo. El modelo resuelve el problema de equilibrar capacidad y eficiencia: con unos 57 mil millones de parámetros totales pero solo unos 3,8 mil millones activos por token, ofrece un rendimiento propio de modelos mucho mayores con un coste de cómputo reducido.

La arquitectura combina atención híbrida (Gated DeltaNet y Qwen Sparse Attention a lo largo de 40 capas), una ventana de contexto nativa de 1.048.576 tokens, embeddings N-gram por capa (PLE) y un módulo de predicción multi-token (MTP) para decodificación especulativa. Además integra un Vision Transformer para procesar imágenes y vídeo de forma nativa, y expone un parámetro `reasoning_effort` para controlar la profundidad del razonamiento antes de generar.

Es relevante ahora porque permite desplegar un modelo de clase 35B activos con contexto de un millón de tokens y capacidades multimodales y agénticas en entornos locales, con licencia Apache 2.0 y compatibilidad con los principales motores de inferencia (vLLM, SGLang, llama.cpp, Ollama, MLX).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal multimodal con MoE y atención híbrida (Gated DeltaNet + Qwen Sparse Attention), 40 capas |
| Parametros totales | ~56.376.690.560 (según safetensors); ~57 mil millones según model card |
| Parametros activos | ~3,8 mil millones por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF (el repo es una cuantización GGUF; niveles concretos no disponibles) |
| Idiomas soportados | Ruso declarado en la model card; cobertura multilingüe del modelo base no detallada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantización); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal con mezcla de expertos. La red MoE principal concentra unos 35 mil millones de parámetros, a los que se suman unos 20,5 mil millones correspondientes a la tabla de embeddings N-gram por capa (PLE), que codifica bigramas y trigramas en la segunda capa del decodificador, y entre 1 y 2 mil millones del módulo de predicción multi-token (MTP). En cada token se activan 8 expertos enrutados más uno compartido de un total de 256. Las 40 capas alternan Gated DeltaNet y Qwen Sparse Attention, lo que reduce el tamaño del KV-cache y acelera el procesamiento de secuencias largas mediante muestreo disperso de tokens.

El módulo MTP actúa como decodificación especulativa para acelerar la generación. El modelo incorpora un Vision Transformer para el procesamiento nativo de imágenes y vídeo. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card del repositorio cuantizado remite a la card oficial del modelo base para estos detalles.

## Capacidades

- Generación de texto de gran extensión y conversación multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento controlable mediante el parámetro `reasoning_effort` con niveles `xhigh`, `high`, `low` y `off`.
- Procesamiento multimodal nativo de imágenes y vídeo mediante Vision Transformer integrado.
- Generación de imágenes en formato SVG según la model card.
- Capacidades agénticas y de razonamiento multi-paso orientadas a tareas complejas.
- Compatibilidad con tool calling y function calling a través de los motores de inferencia soportados (vLLM, SGLang, Transformers).
- Decodificación especulativa mediante el módulo MTP para reducir latencia.
- Soporte declarado de ruso; cobertura de otros idiomas no detallada en la información disponible.

## Casos de uso

- Análisis de documentación extensa: con un millón de tokens de contexto, el modelo puede ingerir manuales técnicos, expedientes o bases de código completas en una sola pasada sin fragmentación, lo que resulta adecuado para resumen y extracción de información sobre corpus muy largos.
- Asistentes de código en producción: su soporte de tool calling y su integración con vLLM y SGLang permiten conectarlo a pipelines de CI/CD para revisión automática de cambios, generación de tests y explicación de errores.
- Atención al cliente automatizada: la ventana de contexto larga y el modo conversacional permiten mantener historiales de conversación extensos y consultar bases de conocimiento internas en la misma sesión.
- Procesamiento de vídeo e imagen: el Vision Transformer integrado habilita tareas de descripción, moderación de contenido o extracción de información de material audiovisual sin un modelo auxiliar.
- Agentes autónomos multi-paso: el control de `reasoning_effort` permite ajustar la profundidad de razonamiento según el coste aceptable, útil en orquestación de tareas con planificación y ejecución de herramientas.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF y ser compatible con llama.cpp, Ollama y MLX, puede ejecutarse en equipos con GPU de consumo para prototipado y entornos con requisitos de privacidad.
- Generación de diagramas y recursos vectoriales: la capacidad declarada de generar SVG permite producir esquemas y gráficos directamente en formato vectorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 260,2 GB, lo que corresponde a la suma de los ficheros GGUF publicados; el tamaño de cada cuantización individual no está detallado en la información disponible.
- VRAM estimada: no disponible con precisión. Para un modelo de ~57 mil millones de parámetros, una cuantización de 4 bits requeriría del orden de 30-35 GB de VRAM, y una de 8 bits en torno a 60 GB; estas cifras son estimaciones orientativas y no proceden de la model card.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un despliegue completo en precisión reducida encajaría en A100 80 GB o H100; las cuantizaciones más agresivas podrían caber en configuraciones multi-GPU de consumo.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; dependerá del nivel de cuantización concreto.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed, llama.cpp, Ollama y MLX, según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo, GGUF) | ~57B | ~3,8B | 1.048.576 | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | ~57B | ~3,8B | 1.048.576 | Apache 2.0 | safetensors |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de otros modelos comparables de la misma categoría, por lo que la comparación con alternativas externas se indica como no disponible.

## Limitaciones y advertencias

- La model card declara únicamente ruso como idioma; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación.
- Los sesgos conocidos del modelo no se detallan en la información disponible.
- El repositorio es una cuantización de terceros (SevenDays3D): puede introducir degradación respecto al modelo base, y su calidad no está avalada por el equipo Qwen.
- No se especifican los niveles de cuantización GGUF incluidos ni sus métricas de perdigón, lo que dificulta elegir el fichero adecuado.
- La ventana de contexto de un millón de tokens exige memoria considerable para el KV-cache; en la práctica el contexto efectivo dependerá del hardware y del motor de inferencia.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base original antes de un despliegue en producción.
- La model card cita como fuente la card de Qwen/Qwen3.6-35B-A3B, lo que genera ambigüedad sobre la correspondencia exacta entre la documentación y los pesos publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SevenDays3D/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
