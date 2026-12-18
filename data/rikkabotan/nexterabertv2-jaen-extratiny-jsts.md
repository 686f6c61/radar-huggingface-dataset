# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts

## Resumen

NexteraBERTv2-JaEn-extratiny-jsts es un modelo encoder de 31,5 millones de parámetros desarrollado por RikkaBotan, investigador independiente japonés, obtenido mediante fine-tuning del encoder bilingüe japonés-inglés NexteraBERTv2-JaEn-extratiny sobre la tarea JSTS del benchmark JGLUE (Japanese General Language Understanding Evaluation). La tarea JSTS consiste en predecir la similitud semántica entre dos frases, por lo que el modelo se comporta como un regresor que devuelve una puntuación continua a partir de un par de textos.

El modelo es relevante por su relación entre tamaño y rendimiento: con solo 31,5 millones de parámetros y una longitud máxima de entrada de 128 tokens, alcanza un coeficiente de correlación de Pearson de 88,97 y de Spearman de 84,54 en el conjunto de test de JSTS (puntuaciones multiplicadas por 100). Esto lo convierte en una opción muy ligera para tareas de similitud semántica en japonés e inglés, desplegable en CPU o en GPUs de gama baja.

La arquitectura subyacente es un encoder propietario denominado NexteraBERT v2, con código personalizado que requiere `trust_remote_code=True` en `transformers`. Los pesos se publican bajo licencia CC BY-SA 4.0 (heredada del dataset JGLUE), mientras que el código del modelo es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NexteraBERT v2 (código personalizado, requiere `trust_remote_code=True`) |
| Parametros totales | 31.469.327 (31,5 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en el fine-tuning) |
| Tipos de cuantizacion | GGUF (conversión y cuantización disponibles en NexteraBERTv2.cpp); otros formatos no disponibles |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | CC BY-SA 4.0 para los pesos; MIT para el código del modelo |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado de cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERT v2, una arquitectura propia de RikkaBotan. La model card menciona un componente denominado "BGM2S mixer" con un kernel opcional de CPU (`bgm_kernels.py`), lo que sugiere un mecanismo de mezcla de tokens no estándar dentro del encoder, aunque no se detalla su funcionamiento interno. El repositorio incluye el código de modelado (`modeling_nexterabert_v2.py`, `modeling_nexterabert_v2_hf.py`) y la configuración correspondiente.

El fine-tuning se realizó sobre el dataset JSTS de JGLUE, que contiene 12.451 ejemplos de entrenamiento. La receta empleada fue: learning rate de 5e-5, 2 épocas, batch size de 32, weight decay de 0,01, optimizador AdamW con β = (0,9, 0,98), schedule de decaimiento lineal con 5% de warm-up, longitud máxima de 128 tokens y semilla 19. La selección de hiperparámetros se hizo maximizando la puntuación media de validación y se conservó la última época. El modelo publicado es el resultado de un entrenamiento adicional sobre todos los ejemplos de entrenamiento con la configuración seleccionada, mientras que la tabla JGLUE del modelo base reporta 84,06 de Spearman medio en test para los cinco modelos de una validación cruzada de 5 folds.

## Capacidades

- Predicción de similitud semántica entre pares de frases (tarea de regresión con puntuación continua).
- Clasificación de texto en el pipeline `text-classification` de `transformers`.
- Procesamiento bilingüe japonés-inglés.
- Extracción de representaciones de texto mediante el encoder subyacente.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio: es un encoder discriminativo, no un modelo generativo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Búsqueda semántica y deduplicación de documentos en japonés: el modelo puntúa pares de frases para ordenar resultados por similitud semántica; su tamaño de 31,5 M permite indexar y puntuar grandes volúmenes en CPU.
- Detección de duplicados en catálogos o bases de conocimiento: comparar títulos o descripciones con el regresor para identificar entradas redundantes antes de fusionarlas.
- Clasificación de pares pregunta-respuesta en sistemas de FAQ: puntuar la similitud entre la consulta del usuario y las preguntas candidatas de la base de conocimiento para seleccionar la más relevante.
- Filtrado de datos para entrenamiento: usar la puntuación de similitud para detectar pares casi idénticos en corpus bilingües japonés-inglés y evitar fugas entre splits.
- Evaluación de paráfrasis en pipelines de aumento de datos: comprobar que las frases generadas por un modelo generativo mantienen el significado original antes de incorporarlas al dataset.
- Moderación o agrupación de comentarios: agrupar mensajes con contenido semánticamente equivalente para reducir el coste de revisión manual.
- Servicio de inferencia en entornos con recursos limitados: al caber en CPU y en GPUs de gama baja, puede desplegarse como microservicio de similitud en entornos edge o contenedores pequeños.

## Benchmarks y rendimiento

Resultados publicados en la model card (puntuaciones multiplicadas por 100):

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | Pearson | 88,97 |
| test | Spearman | 84,54 |

La model card del modelo base reporta 84,06 de Spearman medio en test para los cinco modelos de la validación cruzada de 5 folds; el repositorio actual contiene la misma configuración entrenada una vez más sobre los 12.451 ejemplos de entrenamiento. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,13 GB en FP32 (31,5 M de parámetros × 4 bytes), unos 63 MB en FP16/BF16 y menos de 35 MB en cuantizaciones GGUF de 8 bits o inferiores.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares, aunque no necesita GPU dedicada.
- Cabe en consumer GPU y también en CPU: el repo de cuantizaciones GGUF y el proyecto NexteraBERTv2.cpp (basado en ggml) están pensados para ejecución en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; GGUF mediante NexteraBERTv2.cpp; no se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos comparables en la información disponible. Como referencia estructural, el modelo base NexteraBERTv2-JaEn-extratiny (mismo tamaño, 31,5 M de parámetros, licencia MIT en código) es el punto de partida del fine-tuning; no se dispone de comparativas con otros encoders japoneses como Tohoku-BERT o similares en la información proporcionada.

| Modelo | Parametros | Contexto | JSTS test Spearman | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jsts | 31,5 M | 128 tokens | 84,54 | CC BY-SA 4.0 (pesos) | Hugging Face + GGUF |
| NexteraBERTv2-JaEn-extratiny (base) | 31,5 M | no disponible | 84,06 (media CV 5 folds) | MIT (código) | Hugging Face |
| Otros encoders japoneses | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al entrenarse sobre JGLUE, puede heredar los sesgos del corpus japonés de origen.
- Riesgo de alucinación: al ser un modelo de regresión sobre pares de frases, no genera texto, por lo que el riesgo de alucinación se limita a puntuaciones imprecisas en pares fuera de la distribución de entrenamiento.
- Limitación de contexto: la longitud máxima de entrenamiento es de 128 tokens, por lo que frases más largas se truncan y pueden perder información relevante.
- Cobertura de idiomas: solo japonés e inglés; el rendimiento en otros idiomas no está documentado.
- Restricción de licencia: los pesos están bajo CC BY-SA 4.0, lo que obliga a compartir bajo la misma licencia las obras derivadas y exige atribución; para uso comercial es necesario cumplir esas condiciones. El código del modelo es MIT.
- Caveat de producción: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar los archivos `modeling_nexterabert_v2.py` y `bgm_kernels.py` antes de desplegar. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validación comunitaria es nula.
- La tarea es de regresión (puntuación continua), no de clasificación discreta, pese a que el pipeline declarado sea `text-classification`; hay que interpretar la salida como similitud, no como etiqueta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Cuantizaciones GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts-gguf
- Repositorio NexteraBERTv2.cpp (GGUF y cuantización): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
