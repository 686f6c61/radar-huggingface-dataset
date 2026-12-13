# spock-oss/sel-qwen-0.8b

## Resumen

SEL Qwen 0.8B es un adaptador LoRA de rango 32 con una cabeza de selección densa, desarrollado por spock-oss sobre el modelo base Qwen/Qwen3.5-0.8B. No es un modelo generativo al uso: su tarea es puntuar posiciones dentro de una entrada (texto, imagen o mixta) para responder a una pregunta concreta, devolviendo máscaras de selección con offsets de caracteres o cajas de imagen. El pipeline declarado en Hugging Face es `feature-extraction`.

La relevancia del modelo reside en su planteamiento: trata la selección como una tarea de modelado propia en lugar de delegarla en la generación de texto. Esto permite obtener máscaras exactas sobre el material de origen, algo útil en tareas como localizar la línea de código que hay que modificar, identificar frases de apoyo en preguntas multi-salto o señalar regiones en una imagen. El adaptador se sirve con vLLM mediante el script `serve.py` del repositorio del autor.

El modelo es extremadamente pequeño (repo de 0,1 GB, base de 0,8B de parámetros) y está publicado con licencia MIT. La información pública es limitada: la model card no detalla la composición del dataset de entrenamiento ni las capacidades multilingües, y las métricas publicadas son moderadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 32 sobre Qwen/Qwen3.5-0.8B, con cabeza de selección densa |
| Parametros totales | no disponible (base de 0,8B; el adaptador LoRA añade un subconjunto de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens, incluyendo pregunta y parches visuales |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA + cabeza de selección) |

## Arquitectura y entrenamiento

El modelo se compone de un adaptador LoRA de rango 32 y una cabeza de selección densa montados sobre el modelo base Qwen/Qwen3.5-0.8B. La tarea se formula como puntuación por posición: dado un par (pregunta, fuente), el modelo emite una puntuación para cada posición del texto, para cada parche visual o para ambos en entradas mixtas. La ejecución procesa una pregunta por pase forward, con la pregunta situada antes de la fuente en la secuencia de entrada.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. Los ejemplos de la model card citan fuentes como SWE-Gym, Moto, HotpotQA y el videojuego LIMBO, lo que sugiere que el entrenamiento y la evaluación cubren tareas de selección en código, preguntas multi-salto y comprensión visual. Existe una revisión anterior con un adaptador en BF16 y su runner, disponible en el historial del repositorio.

## Capacidades

- Puntuación de posiciones en texto para responder a una pregunta, devolviendo offsets de caracteres.
- Puntuación de regiones en imágenes, devolviendo cajas delimitadoras.
- Manejo de entradas mixtas texto-imagen en un mismo pase forward.
- Selección de líneas de código relevantes para corregir un fallo reportado (ejemplo SWE-Gym).
- Selección de frases de apoyo en preguntas multi-salto (ejemplo HotpotQA).
- Selección de regiones en imágenes para tareas de razonamiento visual (ejemplo de laberinto y ejemplo del juego LIMBO).
- Una pregunta por invocación: no gestiona múltiples preguntas en un mismo pase.
- No se documentan capacidades de tool calling, agentes, generación de texto libre ni modo de razonamiento extendido.

## Casos de uso

- Localización de código a modificar en pipelines de revisión: dado un informe de incidencia y el fichero fuente, el modelo señala la línea candidata a cambiar, lo que permite acotar el contexto antes de pasarlo a un modelo generativo de mayor tamaño.
- Verificación de respuestas con recuperación (RAG): dada una pregunta y los pasajes recuperados, el modelo selecciona las frases que sustentan la respuesta, facilitando la trazabilidad de las citas.
- Anotación asistida de datasets: puntuar posiciones relevantes en corpus de texto e imagen para preetiquetar datos de entrenamiento de tareas de extracción o QA extractivo.
- Análisis de documentos con tablas o figuras: al aceptar entradas mixtas, puede señalar regiones de una página escaneada relevantes para una consulta concreta.
- Evaluación de agentes visuales: en entornos de juego o interfaces gráficas, el modelo puede indicar qué elemento de la pantalla es relevante para una pregunta dada, como en el ejemplo del juego LIMBO.
- Filtrado previo en sistemas de atención al cliente: seleccionar los fragmentos de una conversación larga que responden a la consulta del usuario antes de pasarlos a un modelo generativo, reduciendo el coste de inferencia.
- Depuración de trazas y logs: señalar las líneas de un log que corresponden a un error concreto para acelerar el diagnóstico.

## Benchmarks y rendimiento

| Evaluación | Task-macro F1 | Exact mask match |
|---|---:|---:|
| Validación (2.406 ejemplos) | 65,7 % | 672/2.406 |
| Test (3.136 ejemplos) | 63,7 % | 1.049/3.136 |
| Benchmark congelado de 100 problemas (umbrales por defecto) | 32,6 % F1 medio | 8/100 |

Las métricas de validación y test usan un umbral de 0,5. En el benchmark congelado de 100 problemas, todas las coincidencias exactas correspondieron a ejemplos de texto. No se han publicado comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- Al tratarse de un adaptador sobre una base de 0,8B, la inferencia cabe holgadamente en GPUs de consumo; el repo completo ocupa 0,1 GB.
- VRAM estimada: no disponible de forma explícita; por el tamaño de la base, es esperable que quepa en GPUs con 8 GB o menos, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible. El despliegue documentado se realiza con vLLM, que requiere GPU.
- Opciones de despliegue: vLLM mediante `serve.py` del repositorio del autor; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Límite de entrada: 2.048 tokens, incluyendo pregunta y parches visuales.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (selección por puntuación de posiciones sobre texto e imagen).

## Limitaciones y advertencias

- El contexto de entrada está limitado a 2.048 tokens, incluyendo la pregunta y los parches visuales, lo que restringe el tamaño de los documentos o imágenes procesables.
- Solo procesa una pregunta por pase forward; no admite lotes de preguntas en una misma invocación.
- El rendimiento en el benchmark congelado de 100 problemas es bajo (8/100 coincidencias exactas, 32,6 % de F1 medio), lo que desaconseja su uso sin verificación humana en producción.
- Las coincidencias exactas del benchmark congelado se limitaron a ejemplos de texto; el rendimiento en selección visual es incierto.
- No se documentan los idiomas soportados ni la composición del dataset de entrenamiento, por lo que se desconocen sesgos y cobertura lingüística.
- Riesgo de alucinación de selecciones: al puntuar posiciones, puede marcar regiones irrelevantes con alta confianza; se recomienda calibrar el umbral por caso de uso.
- Licencia MIT: permite uso comercial, pero conviene revisar también la licencia del modelo base Qwen/Qwen3.5-0.8B.
- El modelo no genera texto; requiere integrarse en un pipeline con otros componentes para producir respuestas finales.
- Los ejemplos visuales de la model card corresponden a SEL 9B, no necesariamente a esta variante de 0,8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spock-oss/sel-qwen-0.8b
- Repositorio de código y quickstart: https://github.com/spock-oss/sel
- Artículo de investigación y ejemplos mixtos: https://spock.one/blog/selection-is-a-model-shape
- Ejemplos interactivos: https://spock.one/blog/selection-is-a-model-shape#sel-examples
- Métricas completas de evaluación: https://huggingface.co/spock-oss/sel-qwen-0.8b/blob/main/eval_metrics.json
- Revisión anterior con adaptador BF16: https://huggingface.co/spock-oss/sel-qwen-0.8b/tree/0d840adfbb80e24cc2806db77b1e8475ecd1788d
- SWE-Gym: https://github.com/SWE-Gym/SWE-Gym
- Moto: https://github.com/getmoto/moto
- HotpotQA: https://hotpotqa.github.io/
- LIMBO (Playdead): https://playdead.com/games/limbo/
