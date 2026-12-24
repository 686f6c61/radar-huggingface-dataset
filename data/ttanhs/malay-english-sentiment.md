# ttanhs/malay-english-sentiment

## Resumen

Malay-English sentiment es un modelo de clasificación de sentimiento ajustado (fine-tuned) para comentarios en malayo, inglés y texto mixto de ambos idiomas (code-mixed), etiquetándolos como negativo, neutral o positivo. Lo publica el usuario ttanhs como proyecto de estudiante de un curso de aprendizaje profundo, partiendo del modelo base cardiffnlp/twitter-xlm-roberta-base.

El modelo parte de la arquitectura XLM-RoBERTa en su variante "twitter" de CardiffNLP (278.045.955 parámetros de pesos en safetensors) y se ha entrenado con el corpus de comentarios de M. S. Md Suhaimin y M. H. Ahmad Hijazi publicado en Zenodo en 2024 (CC BY 4.0), centrado en seguridad pública en Malasia. En las 816 muestras de test obtuvo un macro-F1 de 0,698 y una exactitud de 0,699.

Es relevante para el análisis del discurso en redes sociales en contextos bilingües malayo-inglés, donde los clasificadores monolingües suelen fallar por la mezcla de idiomas, aunque su alcance es reducido: un único dominio temático y métricas moderadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder), base cardiffnlp/twitter-xlm-roberta-base; pipeline text-classification |
| Parametros totales | 278.045.955 (según metadatos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base Twitter XLM-R; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | ms (malayo), en (inglés), y texto code-mixed malayo-inglés |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño de repo 1,1 GB) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino del encoder XLM-RoBERTa twitter (cardiffnlp/twitter-xlm-roberta-base) para una tarea de clasificación multiclase de tres etiquetas (negative, neutral, positive). Al ser un encoder, no genera texto ni razonamiento: produce una etiqueta y su distribución de probabilidad a partir de la representación contextual del comentario.

Los datos provienen del corpus de M. S. Md Suhaimin y M. H. Ahmad Hijazi alojado en Zenodo (2024, CC BY 4.0, doi:10.5281/zenodo.11642494), formado por comentarios de redes sociales sobre seguridad pública en Malasia; los autores indican que se limpiaron los comentarios y se separaron por publicación (split by post). La model card no detalla número de épocas, hiperparámetros, tamaño de entrenamiento ni si hubo técnicas como DPO o RLHF, y no se describe ninguna innovación arquitectónica más allá del ajuste fino. Se requiere preprocesar el texto con el script `preprocessing.py` que acompaña al repositorio, exactamente como en el entrenamiento.

## Capacidades

- Clasificación de sentimiento en tres clases: negativo, neutral y positivo.
- Procesamiento de social media y comentarios con ruido típico (emojis, abreviaturas, erratas) gracias al dominio de preentrenamiento del base twitter.
- Manejo de texto code-mixed malayo-inglés, coincidencia de idioma clave para el contexto del sureste asiático.
- Soporte de text-embeddings-inference y endpoints compatibles (tags de Hugging Face).
- No es un modelo generativo: no produce respuestas ni explicaciones, solo etiquetas.
- No se documentan tool calling, function calling, razonamiento multi-paso ni capacidades multilingües fuera de ms y en.

## Casos de uso

- Monitorización de comentarios en redes sociales en Malasia: clasificar automáticamente comentarios malayo-inglés como negativos, neutrales o positivos sobre campañas de comunicación pública, aprovechando el modelo base XLM-RoBERTa twitter adaptado al dominio.
- Análisis de sentimiento en seguridad ciudadana: el modelo se entrenó con comentarios del corpus Zenodo sobre seguridad pública en Malasia, por lo que encaja en estudios de percepción ciudadana sobre ese objetivo.
- Estudios académicos sobre fenómenos lingüísticos code-mixed: comparar el rendimiento de clasificadores con preprocesamiento basado en `preprocessing.py` frente a soluciones sin limpieza.
- Clasificación de comentarios en foros y plataformas bilingües: filtrar feed-backs o quejas en publicaciones de marcas locales que mezclan malayo e inglés y posteriormente escalar a un modelo de mayor tamaño.
- Procesamiento por lotes en pipelines de investigación: el tamaño del modelo (278M parámetros) permite ejecutar lotes grandes en GPU consumer o incluso en CPU con cuantización, para explorar corpus de comentarios recientes.
- Sistema de alertas de reputación digital en cpmo/medios: usar la etiqueta "negative" como señal para priorizar comentarios que requieran revisión humana, con la advertencia de que el modelo puede confundir sarcasmo y falsos negativos.
- Anotación semi-automática de datasets: generar etiquetas provisionales que luego se corrigen manualmente, reduciendo el coste de etiquetado y aprovechando su F1 ~0,7.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 | 0,698 (IC 95%: 0,657 a 0,725) | Test de 816 comentarios |
| Accuracy | 0,699 | Test de 816 comentarios |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la información disponible; esos benchmarks no aplican a este tipo de modelo de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp16/fp32 (pesos safetensors del repo son de 1,1 GB), por debajo de 1,5 GB en la práctica.
- GPU recomendadas: RTX 4090, A100, H100 sobran para esta tarea; cualquier GPU con ≥2 GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, incluso en modelos antiguos (GTX 1650, RTX 3060) y en CPU para cargas moderadas.
- Opciones de despliegue: transformers, text-embeddings-inference (tag oficial), endpoints compatibles; no hay formato GGUF/Ollama listado, aunque puede convertirse.
- Latencia y throughput: no disponibles; con 278M parámetros la inferencia por lotes en GPU es en principio sub-milisegundo por muestra, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttanhs/malay-english-sentiment | 278M (XLM-R base) | no disponible | Macro-F1 0,698 / Accuracy 0,699 | no disponible | Hugging Face |
| cardiffnlp/twitter-xlm-roberta-base (base) | 278M (XLM-R base) | no disponible | No entrenado para esta tarea | no disponible en la ficha | Hugging Face |
| XLM-RoBERTa base (Facebook) | 278M | no disponible | no disponible | no disponible en la ficha | Hugging Face |

No disponemos de información detallada de modelos comparables específicos para sentimiento code-mixed malayo-inglés; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado con comentarios sobre seguridad pública en Malasia, su dominio temático limitado; el rendimiento en otros temas puede ser inferior.
- Riesgo de alucinación: no aplica como modelo generativo, pero hay errores de clasificación; el propio autor advierte que puede malinterpretar el sarcasmo.
- Falsos negativos: aproximadamente uno de cada cinco comentarios neutrales y positivos del test se etiquetó como negativo.
- Limitaciones de idioma: solo malayo, inglés y mezcla de ambos; otros idiomas sin soporte documentado.
- Contexto más allá del de XLM-R base (no especificado en la model card).
- Licencia no disponible: no se ha publicado una licencia explícita, lo que bloquea el uso comercial sin aclaración con el autor; no usar para juzgar o castigar a personas individuales según indica el propio autor.
- Requiere preprocesamiento con `preprocessing.py` antes de la inferencia; no hacerlo degrada la fiabilidad.
- Sin métricas de validación cruzada publicadas; el único resultado es sobre un test de 816 comentarios.

## Enlaces

- Hugging Face: https://huggingface.co/ttanhs/malay-english-sentiment
- Modelo base: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base
- Dataset (Zenodo, 2024, CC BY 4.0): https://doi.org/10.5281/zenodo.11642494
