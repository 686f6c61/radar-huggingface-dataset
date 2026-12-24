# ProjectEuphoria/Euphoria-9B-GGUF

## Resumen

Euphoria-9B-GGUF es la edición cuantizada en formato GGUF de Euphoria-9B, un modelo de lenguaje de 9.000 millones de parámetros (8.953.803.264 pesos según los metadatos del Hub) desarrollado por ProjectEuphoria, una iniciativa independiente y no comercial. Está especializado en escritura creativa, con énfasis explícito en la generación de contenido NSFW, y se publica principalmente para inferencia local, investigación y discusión. El repositorio ocupa 50,6 GB e incluye múltiples niveles de cuantización del modelo base.

El punto de partida es **Qwen3.5**, sobre el que se aplicó un preentrenamiento continuado con 70 millones de artículos del corpus `Euphoria-Writing-Pretrain-Corpus-70M`, seguido de un aprendizaje por refuerzo guiado por rúbricas sobre 15.000 indicaciones únicas repartidas en 14 tareas de escritura. No se especifica la longitud de contexto en la información disponible.

El interés del modelo radica en su enfoque metodológico: combina preentrenamiento continuado con optimizador Muon y RL con recompensas definidas por rúbricas ponderadas (requisitos binarios de idioma, longitud y punto de vista, y calidad de escritura de 0 a 4 en coherencia narrativa, motivación de personajes y ritmo). No se han publicado datos de benchmarks, licencia ni idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (familia no disponible en detalle); detalles de atención, capas y dimensiones no disponibles |
| Parametros totales | 8.953.803.264 (unos 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en varios niveles (el repo ocupa 50,6 GB, lo que sugiere múltiples cuantizaciones; niveles concretos no especificados) |
| Idiomas soportados | no disponibles (las rúbricas de RL incluyen requisitos de idioma, pero no se enumeran idiomas) |
| Licencia | no disponible (el autor declara que la iniciativa es no comercial y se comparte solo para investigación, aprendizaje y discusión) |
| Formato de pesos | GGUF (cuantizado desde los pesos originales de ProjectEuphoria/Euphoria-9B) |

## Arquitectura y entrenamiento

La arquitectura no se describe en detalle en la ficha del modelo; el autor indica únicamente que el modelo base se construye sobre Qwen3.5, una familia de transformers. El preentrenamiento continuado se realizó mediante predicción del siguiente token (next-token prediction) sobre 70 millones de artículos del corpus `Euphoria-Writing-Pretrain-Corpus-70M`, empleando el optimizador Muon con warmup del learning rate seguido de decaimiento coseno. Las curvas de pérdida de preentrenamiento se publican para Euphoria-9B-Base y Euphoria-27B-Base, con medias móviles de 100 pasos.

La segunda fase fue un RL guiado por rúbricas sobre `Euphoria-Writing-RL-15k`: 15.000 indicaciones únicas que cubren 14 tareas de escritura y que incluyen alguna frase explícita o sensible. Cada indicación tiene entre 15 y 20 criterios ponderados que se evalúan como recompensa sobre el texto generado: requisitos binarios (0 o 1) sobre idioma, longitud y punto de vista, y criterios de calidad de escritura (0–4) sobre coherencia narrativa, motivación de personajes y ritmo. Las curvas de recompensa de RL se muestran hasta el paso 306 en el caso de 9B y el paso 64 en el de 27B. No se menciona DPO, RLHF clásico ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional y creativo, con foco declarado en ficción y contenido NSFW.
- Escritura larga guiada por requisitos explícitos de idioma, longitud y punto de vista, así como de coherencia narrativa, motivación de personajes y ritmo.
- Capacidad de seguir indicaciones estructuradas por rúbricas, coherente con el entrenamiento por RL guiado por rúbricas.
- Etiquetas del Hub: `text-generation`, `conversational`, `creative-writing`, `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se enumeran idiomas).
- Visión, audio, modo pensamiento y otras capacidades especiales: no disponibles.

## Casos de uso

- Generación de ficción larga por capítulos: el modelo puede redactar narrativa encadenada manteniendo voz y punto de vista, gracias a que su RL incluye requisitos binarios sobre lengua, longitud y punto de vista, y recompensas de 0 a 4 sobre coherencia y motivación de personajes.
- Escritura de escenas con contenido adulto en entornos de investigación: el entrenamiento tiene énfasis explícito en NSFW, por lo que es adecuado para estudiar cómo datos y recompensas moldean este tipo de salida, uso investigador declarado por el autor.
- Redacción asistida de relatos con restricciones estrictas de formato: la naturaleza rubric-guided del RL permite construir plantillas de evaluación con requisitos de longitud, idioma y punto de vista, y usarlas para guiar la generación.
- Generación creativa de prompts y sinopsis: el modelo conoce estilos narrativos y puede producir sinopsis, fichas de personaje o esquemas de escena coherentes con continuaciones futuras.
- Estudio comparativo de metodologías de RL: al publicarse curvas de recompensa y el dataset de 15k indicaciones con 15–20 criterios ponderados, es útil como caso de estudio para investigar recompensas por rúbricas frente a RLHF clásico.
- Inferencia local privada: el formato GGUF permite desplegar el modelo en equipos con GPU de consumo para prototipado, sin depender de servicios en la nube, algo relevante dado el carácter no comercial y los contenidos sensibles.
- Experimentación con adaptación de estilo (LoRA/fine-tuning): al ser un modelo Qwen3.5 de 9B con pesos GGUF y safetensors originales, es viable como base para ajustes de estilo o género.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta curvas de pérdida de preentrenamiento y de recompensa de RL, sin cifras numéricas de MMLU, HumanEval, GSM8K ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; por tamaño (8,95B parámetros), una cuantización de 4 bits ocuparía aproximadamente 5–6 GB de pesos, y una de 8 bits en torno a 9–10 GB, más caché KV y overhead (no confirmado por el autor).
- GPU recomendadas: no disponibles; por tamaño, cabría en GPU de consumo con 8–24 GB de VRAM en cuantizaciones bajas, y en A100/H100 para cuantizaciones superiores o contexto amplio (estimación no confirmada).
- Cabe en GPU de consumo: sí, según estimación de tamaño en GGUF de baja precisión; el repo de 50,6 GB sugiere varios niveles que abarcan desde cuantizaciones ligeras hasta más pesadas.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp, Ollama y motores que consuman GGUF; la etiqueta `endpoints_compatible` indica compatibilidad con endpoints gestionados. vLLM y TGI requieren pesos en otro formato, no confirmado para este repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible en la información proporcionada. No se han incluido comparaciones con modelos de escritura creativa similares (por ejemplo, otros modelos Qwen3.5 ajustados para creative writing), ni datos propios de benchmarks que permitan una comparativa fiable. Como único dato cruzado, el propio autor menciona un Euphoria-27B de la misma familia (GGUF también), con el mismo enfoque de preentrenamiento continuado y RL por rúbricas.

## Limitaciones y advertencias

- Licencia no especificada: el autor describe la iniciativa como no comercial y comparte los modelos solo para investigación, aprendizaje y discusión; el uso comercial no está autorizado de forma explícita y no hay término de licencia formal disponible.
- Contenido sensible: algunos prompts del RL contienen material explícito; el modelo está entrenado con énfasis en NSFW, lo que puede producir salidas inapropiadas en contextos no filtrados.
- Sesgos conocidos: no disponibles; no se documentan evaluaciones de sesgo, toxicidad ni seguridad.
- Riesgo de alucinación: no evaluado; no hay benchmark ni análisis de fidelidad factual, por lo que en usos no creativos el riesgo es desconocido.
- Contexto: la longitud de contexto no está documentada, lo que limita planificar usos que dependan de ventanas largas.
- Idiomas: no se enumeran los idiomas soportados; las rúbricas de RL incluyen requisitos de idioma, pero no hay garantía de cobertura multilingüe.
- Producción: sin benchmarks, sin datos de licencia y sin tests de seguridad, no se recomienda su uso en entornos productivos expuestos al público sin filtros adicionales.
- El formato GGUF introduce pérdida por cuantización; conviene comparar cada nivel con el modelo base original (ProjectEuphoria/Euphoria-9B) antes de fijar un nivel en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ProjectEuphoria/Euphoria-9B-GGUF
- Modelo base (no cuantizado): https://huggingface.co/ProjectEuphoria/Euphoria-9B
- Dataset de preentrenamiento: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Otros enlaces (paper, blog, demo, repo): no disponibles en la información proporcionada.
