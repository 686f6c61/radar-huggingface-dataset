# saa938/presonance-emotionanalysis-lexical-v1

## Resumen

Presonance Xhosa and Nigerian Pidgin emotion reader es un modelo de clasificación de emociones publicado por el usuario saa938 bajo el identificador `saa938/presonance-emotionanalysis-lexical-v1`. Se distribuye como un paquete de `sentence-transformers` orientado a la tarea `emotion-classification` del benchmark MTEB, con el dataset `mteb/EmotionAnalysis` como referencia de entrenamiento y evaluación.

El modelo implementa dos clasificadores independientes, uno para xhosa (`xho`) y otro para nigerian pidgin (`pcm`), y devuelve seis probabilidades de emoción en el orden definido por el dataset publicado de MTEB. El usuario debe indicar el idioma mediante el parámetro `language='xho'` o `language='pcm'`; si se omite, el modelo promedia ambas cabezas, un comportamiento de reserva que queda fuera del benchmark reportado.

Su relevancia radica en cubrir dos idiomas de bajos recursos (xhosa y nigerian pidgin) dentro del ecosistema MTEB, con una licencia permisiva CC BY 4.0 y una metodología de selección basada en particiones agrupadas (*grouped holdouts*) del conjunto de entrenamiento original. El repositorio ocupa 0.0 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete `sentence-transformers` con dos cabezas clasificadoras, una por idioma) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Xhosa (`xh`/`xho`) y nigerian pidgin (`pcm`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | No disponible (tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

La model card describe un enfoque de clasificacion supervisada con clasificadores separados para xhosa y nigerian pidgin. Cada cabeza se ajusta exclusivamente sobre los conjuntos de entrenamiento originales del dataset `mteb/EmotionAnalysis`, y la seleccion de modelo se realiza mediante particiones agrupadas (*grouped holdouts*) derivadas de esos mismos conjuntos. La salida son seis probabilidades de emoción en el orden establecido por el dataset publicado de MTEB.

La evaluacion reportada utiliza los conjuntos de test oficiales de los dos subconjuntos de idioma, con una metrica de accuracy que exige coincidencia exacta en el conjunto completo de etiquetas de emoción. La model card advierte explicitamente que la comparacion incluye exposición a entrenamiento específico de la tarea, lo que debe tenerse en cuenta al interpretar los resultados frente a modelos de propósito general. No se proporcionan detalles sobre el encoder subyacente, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Clasificacion de emociones en xhosa y nigerian pidgin, con seis etiquetas de emoción por instancia.
- Seleccion explicita de idioma mediante el parametro `language` (`xho` o `pcm`) en `sentence-transformers`.
- Modo de reserva que promedia ambas cabezas cuando no se especifica idioma (fuera del benchmark reportado).
- Integracion con el ecosistema MTEB y `sentence-transformers` para evaluacion estandarizada.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No se documenta soporte multilingue fuera de los dos idiomas indicados.

## Casos de uso

- Moderacion de contenido en plataformas que operan en xhosa: el modelo permite clasificar mensajes de usuario en seis categorias emocionales para priorizar revision humana, aprovechando que cubre un idioma de bajos recursos poco atendido por modelos comerciales.
- Analisis de sentimiento en redes sociales en nigerian pidgin: util para monitorizar conversaciones informales en un idioma criollo con ortografia variable, donde los modelos multilingues generales suelen rendir peor.
- Investigacion en procesamiento de lenguaje de bajos recursos: sirve como linea base reproducible en MTEB para comparar avances en clasificacion emocional en xhosa y pidgin.
- Enrutamiento de tickets de soporte: en centros de atencion que reciben consultas en pidgin, el modelo puede etiquetar la emocion dominante para escalar casos de frustracion o queja.
- Anotacion asistida de corpus: permite pre-etiquetar grandes volumenes de texto en xhosa antes de una revision humana, reduciendo el coste de construir datasets emocionales.
- Monitorizacion de salud mental comunitaria: con la debida supervision clinica, puede emplearse para detectar senales de malestar emocional en foros en estos idiomas y derivar a recursos de ayuda.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona que se reportan los tests oficiales de los dos subconjuntos de idioma con accuracy de coincidencia exacta sobre el conjunto completo de etiquetas, pero no incluye las cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es 0.0 GB y no se detalla el encoder subyacente).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tipo de tarea (clasificacion de secuencias cortas) es probable que quepa en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: `sentence-transformers` (libreria declarada); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| `saa938/presonance-emotionanalysis-lexical-v1` | No disponible | No disponible | xh, pcm | CC BY 4.0 | No disponible |
| Modelos multilingues de sentence-transformers para clasificacion emocional | No disponible | No disponible | Multilingue | Variable | No disponible |
| Clasificadores especificos de emociones en idiomas de bajos recursos | No disponible | No disponible | Variable | Variable | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al entrenarse solo con los conjuntos de entrenamiento originales del dataset, hereda los sesgos de anotacion de dichos datos.
- Riesgo de alucinacion: no aplica directamente a una tarea de clasificacion, aunque las probabilidades pueden ser poco calibradas en dominios fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: solo cubre xhosa y nigerian pidgin; el modo sin idioma promedia ambas cabezas y queda fuera del benchmark reportado, por lo que no debe usarse como comportamiento validado.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; las anotaciones de entrenamiento tambien se publican bajo CC BY 4.0.
- Caveat para produccion: la model card advierte que la comparacion de resultados incluye exposicion a entrenamiento especifico de la tarea, lo que puede inflar la ventaja frente a modelos de proposito general; ademas, el repositorio no registra descargas ni valoraciones, lo que sugiere un modelo recien publicado y sin validacion comunitaria.
- No se documenta el encoder subyacente ni el formato de pesos, lo que dificulta estimar requisitos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saa938/presonance-emotionanalysis-lexical-v1
- Dataset MTEB EmotionAnalysis: https://huggingface.co/datasets/mteb/EmotionAnalysis
- BRIGHTER shared task (SemEval 2025 Task 11): https://github.com/emotion-analysis-project/SemEval2025-Task11
