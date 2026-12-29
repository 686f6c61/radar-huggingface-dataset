# SaiMaruthi/distilhubert-finetuned-gtzan

## Resumen

distilhubert-finetuned-gtzan es un modelo de clasificacion de audio obtenido mediante fine-tuning de ntu-spml/distilhubert, una version destilada de HuBERT, sobre un conjunto de datos que el autor identifica como GTZAN (el README lo describe como "unknown dataset"). Lo publica el usuario SaiMaruthi en Hugging Face con licencia Apache 2.0 y pipeline audio-classification.

El modelo cuenta con 23.691.402 parametros y un repositorio de 0,5 GB en formato safetensors, lo que lo situa en la gama ligera de modelos de audio y permite su ejecucion en CPU o en GPUs de consumo. Su relevancia practica reside en la clasificacion de generos musicales con un coste computacional bajo, aunque la documentacion publicada es minima y no detalla el conjunto de etiquetas, los idiomas ni el dataset exacto.

El autor reporta una exactitud de evaluacion de 0,7444 y una perdida de 0,9469 tras 4 epocas (paso 408). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT destilado (transformer sobre representaciones de audio; base ntu-spml/distilhubert) |
| Parametros totales | 23.691.402 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del muestreo de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de ntu-spml/distilhubert, una variante destilada de HuBERT que reduce el coste del extractor de caracteristicas de audio original manteniendo una arquitectura de tipo transformer sobre representaciones acusticas. Sobre esa base se ha realizado un fine-tuning supervisado para clasificacion de audio, con una cabeza de clasificacion adaptada al problema (presumiblemente generos musicales GTZAN, aunque el README no lo confirma).

Los hiperparametros documentados son: learning rate de 5e-05, batch de entrenamiento y evaluacion de 8, semilla 42, optimizador AdamW fused con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal con 100 pasos de calentamiento y 10 epocas configuradas. La evaluacion reportada corresponde a la epoca 4 (paso 408). El entrenamiento se realizo con Transformers 5.27.1, PyTorch 2.16.0, Datasets 5.2.0 y Tokenizers 0.23.3. No se documenta el numero de tokens, la composicion del dataset ni si hubo tecnicas de RLHF o DPO (no aplicables en un modelo de clasificacion).

## Capacidades

- Clasificacion de audio: asigna una etiqueta de clase a un fragmento de audio de entrada mediante el pipeline audio-classification de transformers.
- Clasificacion de generos musicales: el nombre del modelo indica fine-tuning sobre GTZAN, un dataset habitual de generos musicales, aunque el README no enumera las etiquetas.
- Extraccion de caracteristicas: al derivar de distilhubert, puede usarse como extractor de embeddings de audio si se accede a las capas ocultas.
- Inferencia ligera: 23,7 millones de parametros permiten ejecucion en CPU y en GPUs de consumo.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo.
- Capacidades multilingues: no aplicables ni documentadas (modelo de audio, no de texto).

## Casos de uso

- Clasificacion de generos musicales en catalogos: etiquetar automaticamente pistas de una biblioteca musical en generos para mejorar la busqueda y las recomendaciones, aprovechando el fine-tuning sobre GTZAN.
- Moderacion y filtrado de contenido audiovisual: clasificar fragmentos de audio en categorias para detectar o separar contenido por tipo antes de su publicacion.
- Segmentacion de emisoras de radio o podcasts: aplicar el clasificador por ventanas de audio para etiquetar bloques musicales frente a otros contenidos.
- Prototipado rapido de sistemas de recomendacion musical: usar los embeddings del modelo base destilado como caracteristicas en un sistema de similitud entre pistas.
- Investigacion academica en MIR (Music Information Retrieval): disponer de una linea base ligera y reproducible para comparar experimentos de clasificacion con modelos mas grandes.
- Despliegue en dispositivos con recursos limitados: al tener 23,7 millones de parametros y pesos en safetensors de 0,5 GB, puede integrarse en entornos sin GPU dedicada para inferencia por lotes.
- Pipeline de curacion de datasets de audio: preetiquetar grandes colecciones de audio antes de una revision humana, reduciendo el coste de anotacion manual.

## Benchmarks y rendimiento

El model-index publicado no contiene resultados y no se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion son los declarados en la model card:

| Metrica | Valor |
|---|---|
| eval_loss | 0,9469 |
| eval_accuracy | 0,7444 |
| eval_runtime | 135,3161 s |
| eval_samples_per_second | 0,665 |
| eval_steps_per_second | 0,089 |
| epoca | 4,0 |
| paso | 408 |

No hay comparativas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; con 23,7 millones de parametros en precision completa (fp32) los pesos ocupan aproximadamente 95 MB, por lo que la inferencia cabe holgadamente en cualquier GPU moderna y en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: transformers (pipeline audio-classification) es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de audio de este tipo.
- Latencia y throughput estimados: la evaluacion reporta 0,665 muestras por segundo y 0,089 pasos por segundo en el entorno del autor, con un runtime total de 135,3 segundos para el conjunto de evaluacion; no se detalla el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SaiMaruthi/distilhubert-finetuned-gtzan | 23,69 M | Clasificacion de audio (GTZAN) | no disponible | apache-2.0 | Hugging Face |
| ntu-spml/distilhubert | no disponible | Extraccion de caracteristicas de audio | no disponible | no disponible | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros clasificadores de generos musicales de forma cuantitativa.

## Limitaciones y advertencias

- Documentacion minima: el README indica "More information needed" en descripcion, usos previstos, limitaciones y datos de entrenamiento, por lo que no se conocen las clases, el dataset exacto ni el preprocesado.
- Riesgo de sobreajuste al dominio: el fine-tuning se limita a GTZAN (si se confirma), por lo que la generalizacion a otros generos, idiomas o tipos de audio no esta garantizada.
- Sesgos conocidos: no disponibles; los sesgos del dataset GTZAN (posibles duplicados y desequilibrios de clase) pueden heredarse.
- Riesgo de alucinacion: no aplica de forma directa al ser un clasificador, pero si puede producir etiquetas erroneas con alta confianza en audios fuera de distribucion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y manteniendo el aviso de licencia; conviene verificar la licencia del modelo base ntu-spml/distilhubert, no disponible en la informacion.
- Caveat para produccion: con eval_accuracy de 0,7444 y eval_loss de 0,9469, la precision es moderada; se recomienda validar con datos propios antes de usar las etiquetas en un sistema automatico.
- Idiomas: no aplicable; el modelo procesa audio, no texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SaiMaruthi/distilhubert-finetuned-gtzan
- Modelo base ntu-spml/distilhubert: https://huggingface.co/ntu-spml/distilhubert
