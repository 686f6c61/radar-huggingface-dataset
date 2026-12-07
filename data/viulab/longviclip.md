# viulab/LongViCLIP

## Resumen

LongViCLIP es un modelo de recuperación vídeo-texto (video-text retrieval) desarrollado por el grupo viulab. Su función es calcular la similitud entre secuencias de vídeo y descripciones textuales mediante el producto escalar del coseno entre los embeddings CLS de texto y vídeo, lo que permite tareas como la ordenación de subtítulos candidatos para un vídeo dado o la búsqueda de vídeos a partir de una consulta en lenguaje natural.

El modelo se distribuye en dos variantes, `base` y `large`, con pesos en formato PyTorch (`.pth`) y una librería de carga propia (`longviclip`) que expone funciones como `load_from_hub`, `preprocess_video` y `score`. El repositorio ocupa 6,9 GB y se publica bajo licencia MIT, lo que facilita su uso comercial y su integración en pipelines de investigación.

La información pública disponible es limitada: no se detallan la arquitectura interna exacta, el número de parámetros, la longitud de contexto temporal ni los datos de entrenamiento. La model card se centra en el uso práctico del modelo, que procesa ocho fotogramas RGB muestreados en orden temporal como tensor uint8 de forma `[8, 3, height, width]`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de recuperación vídeo-texto con embeddings CLS de texto y vídeo) |
| Parametros totales | no disponible (variantes `base` y `large`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa 8 fotogramas RGB por muestra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`); pesos `longviclip_base.pth` y `longviclip_large.pth` |
| Tamano del repositorio | 6,9 GB |
| Libreria | pytorch |
| Tarea | video-text-retrieval |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Por el nombre y la tarea declarada (video-text-retrieval) y por el uso de embeddings CLS para texto y vídeo, se trata de un modelo de alineamiento bimodal del tipo CLIP adaptado al dominio del vídeo, con dos torres (una visual y otra textual) cuyas representaciones se comparan mediante similitud del coseno.

El pipeline de inferencia descrito en la model card toma ocho fotogramas RGB muestreados en orden temporal, los preprocesa con `preprocess_video` y calcula puntuaciones de similitud frente a una lista de subtítulos candidatos mediante la función `score`. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Recuperación vídeo-texto: ordena un conjunto de subtítulos candidatos según su similitud con un vídeo dado, devolviendo la lista ordenada por puntuación.
- Búsqueda texto-a-vídeo y vídeo-a-texto: al puntuar pares vídeo-texto con similitud del coseno, permite construir índices de búsqueda multimodal.
- Procesamiento de vídeo temporal: trabaja con ocho fotogramas RGB muestreados en orden temporal, lo que captura información de la evolución de la escena.
- Soporte de dos variantes de tamaño (`base` y `large`) para ajustar el equilibrio entre coste computacional y precisión.
- Carga desde Hugging Face Hub con opción de fijar una revisión concreta mediante `revision` (commit hash).
- Carga de checkpoints locales mediante `load_model`.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica de vídeo en archivos audiovisuales: indexar los embeddings de vídeo de una videoteca y recuperar los clips más relevantes para una consulta textual puntuando con similitud del coseno.
- Generación automática de subtítulos y descripciones: ordenar candidatos generados por otro modelo de lenguaje y seleccionar el que mejor se ajusta al contenido visual del clip.
- Moderación y etiquetado de contenido: comparar un vídeo con un conjunto de descripciones de categorías predefinidas y asignar la etiqueta con mayor puntuación para clasificación zero-shot.
- Sistemas de recomendación basados en contenido: representar vídeos y descripciones de usuario en el mismo espacio de embeddings para recomendar clips afines a los intereses expresados en texto.
- Análisis de material de vigilancia o deportivo: recuperar segmentos concretos de un vídeo largo a partir de descripciones textuales de eventos, muestreando ocho fotogramas por consulta.
- Evaluación de modelos generativos de vídeo: medir la coherencia entre un vídeo generado y su prompt textual mediante la puntuación de similitud del modelo.
- Investigación en visión-lenguaje: servir como extractor de características congelado para tareas posteriores de clasificación, recuperación o alineamiento multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 6,9 GB, por lo que la variante `base` o `large` en precisión completa podría requerir varios GB de memoria, pero no se especifica la distribución por checkpoint.
- GPU recomendadas: no disponible; el código admite ejecución en CUDA o CPU (`device = "cuda" if torch.cuda.is_available() else "cpu"`).
- Compatibilidad con GPU de consumo: no confirmada; al no conocerse el número de parámetros, no puede determinarse si cabe en tarjetas como RTX 4090 o RTX 3090.
- Opciones de despliegue: la librería propia `longviclip` con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable al no ser un modelo generativo de texto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni rendimiento de LongViCLIP que permitan una comparación cuantitativa rigurosa con alternativas como CLIP, VideoCLIP o InternVideo. Se indica a continuación lo que puede afirmarse con la información disponible.

| Modelo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|
| LongViCLIP | Recuperación vídeo-texto | MIT | Hugging Face (viulab/LongViCLIP) |
| Alternativas comparables | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse presumiblemente con datos audiovisuales, puede heredar sesgos de representación de los mismos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las puntuaciones de similitud pueden favorecer descripciones genéricas o poco específicas.
- Limitación temporal: el modelo procesa únicamente ocho fotogramas por muestra, lo que puede perder eventos breves o dependencias de largo alcance en vídeos extensos.
- Idiomas: no se especifican los idiomas soportados por la torre textual; debe validarse antes de usarlo en producción con idiomas distintos del inglés.
- Licencia: MIT, permisiva para uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (no documentadas).
- Documentación escasa: no se publican detalles de arquitectura, parámetros ni benchmarks, lo que dificulta la evaluación previa a producción.
- Madurez: el repositorio tiene muy pocas descargas y ningún "like", por lo que debe considerarse un modelo de investigación con validación limitada por la comunidad.
- Preprocesado obligatorio: es necesario usar `preprocess_video` para que la entrada coincida con la distribución de entrenamiento; un preprocesado incorrecto degrada las puntuaciones.

## Enlaces

- Hugging Face: https://huggingface.co/viulab/LongViCLIP
- Repositorio de pesos: https://huggingface.co/viulab/LongViCLIP/tree/main
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
