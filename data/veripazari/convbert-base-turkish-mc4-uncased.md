# veripazari/convbert-base-turkish-mc4-uncased

## Resumen

ConvBERT base para turco es un modelo de lenguaje de tipo encoder puro, derivado del trabajo original de dbmdz (Stefan Schweter) y reempaquetado por veripazari bajo licencia MIT. Emplea la arquitectura ConvBERT, una variante de transformer que sustituye parte de las cabezas de atención por bloques convolucionales con el objetivo de reducir el coste computacional manteniendo la calidad de representación. Cuenta con 106.816.136 parámetros totales y un vocabulario de 32.000 tokens, sin cambios respecto al tokenizador original.

El modelo fue preentrenado sobre la porción turca del corpus mC4 (AllenAI), tras filtrar documentos con codificación defectuosa, alcanzando un total de 31.240.963.926 tokens y un tamaño de corpus de 242 GB. El entrenamiento se realizó con una longitud de secuencia de 512 tokens durante 1 millón de pasos sobre un TPU v3-32. Es un modelo "uncased", es decir, insensible a mayúsculas y minúsculas.

Su relevancia actual es la de un encoder turco ligero y listo para fine-tuning en tareas de comprensión del lenguaje (clasificación, NER, extracción de respuestas, similitud semántica), no un modelo generativo. Al ser un reempaquetado de un modelo de 2020, su interés práctico reside en disponer de pesos en safetensors y en una licencia permisiva para integraciones en producción con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvBERT (encoder transformer con atención por convolución) |
| Parametros totales | 106.816.136 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en fp32/fp16 estándar; no se documentan GGUF ni otras) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (pytorch_model.bin), TensorFlow (tf_model.h5) |

## Arquitectura y entrenamiento

ConvBERT es una arquitectura de encoder basada en transformer en la que se introduce un mecanismo de atención por convolución (span-based dynamic convolution) que sustituye parte de las cabezas de self-attention. Esta modificación reduce el número de parámetros y el coste de atención en comparación con BERT base, manteniendo una capacidad de modelado del contexto local equiparable. El modelo aquí descrito es la variante "base" adaptada al turco, con vocabulario original de 32.000 tokens y sin reentrenamiento del tokenizador.

El preentrenamiento se realizó sobre el subconjunto turco de mC4 tras eliminar documentos con codificación corrupta: 242 GB de texto y 31.240.963.926 tokens. Se usó una longitud de secuencia de 512 y 1 millón de pasos de entrenamiento sobre TPU v3-32. No se documentan fases de RLHF, DPO ni ajuste por instrucciones; es un modelo de preentrenamiento puro pensado para fine-tuning supervisado. No se especifican en la información disponible detalles sobre la función de pérdida MLM ni sobre técnicas de decodificación especulativa.

## Capacidades

- Generación de representaciones contextuales de texto en turco (encoder, no generativo).
- Fine-tuning para clasificación de secuencias (sentimiento, temas, spam).
- Reconocimiento de entidades nombradas (NER) en turco.
- Extracción de respuestas (question answering extractivo) sobre pasajes de hasta 512 tokens.
- Similitud semántica y búsqueda por embeddings (requiere pooling y, opcionalmente, fine-tuning).
- Etiquetado de tokens (POS tagging, chunking).
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni modo "thinking".
- No dispone de capacidades de visión ni audio.
- Multilingüe limitado: solo turco; no se documenta transferencia a otras lenguas.

## Casos de uso

- Clasificación de reseñas y tickets de soporte en turco: se añade una cabeza de clasificación sobre el pooler y se entrena con un conjunto etiquetado; el modelo es adecuado por su tamaño reducido y su dominio del turco.
- Extracción de entidades en documentos legales o financieros turcos: fine-tuning sobre datasets NER turcos (p. ej. WikiANN-tr) para detectar personas, organizaciones y localidades.
- Búsqueda semántica en catálogos turcos: generar embeddings de productos o artículos y usar similitud coseno para recuperación; el límite de 512 tokens obliga a trocear documentos largos.
- Moderación de contenido en foros turcos: clasificador binario o multiclase de toxicidad entrenado sobre el encoder, con inferencia en CPU viable por el bajo número de parámetros.
- Question answering extractivo sobre FAQs: emparejar preguntas de usuarios con respuestas en una base documental turca, extrayendo el span relevante del pasaje.
- Etiquetado de datos para pipelines de NLP: usar el modelo como anotador débil o para preetiquetar corpus antes de revisión humana en proyectos de datos turcos.
- Análisis de sentimiento en redes sociales: fine-tuning sobre tweets turcos; conviene normalizar el texto por ser un modelo uncased.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 430 MB solo para pesos (106,8 M de parámetros × 4 bytes), más activaciones; en fp16 aproximadamente 215 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fine-tuning en batch pequeño; A100/H100 solo si se entrena con batches grandes o se compara con modelos mayores.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3060, RTX 4090 y similares; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers (PyTorch y TensorFlow), ONNX Runtime, TorchScript; no se documenta soporte nativo en vLLM, llama.cpp ni Ollama por ser un encoder no generativo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/convbert-base-turkish-mc4-uncased | 106,8 M | 512 | turco | MIT | Hugging Face |
| dbmdz/bert-base-turkish-cased | ~110 M | 512 | turco | MIT | Hugging Face |
| dbmdz/electra-base-turkish-mc4-cased-discriminator | ~110 M | 512 | turco | MIT | Hugging Face |
| dbmdz/distilbert-base-turkish-cased | ~66 M | 512 | turco | MIT | Hugging Face |

La comparativa se limita a parámetros, contexto, idioma y licencia; no se dispone de resultados de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Es un encoder de preentrenamiento, no un modelo generativo: no produce texto libre ni conversa.
- Ventana de contexto fija de 512 tokens; los documentos más largos deben trocearse.
- Solo turco; el rendimiento en otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de sesgos en las representaciones aprendidas de mC4 (texto web sin filtrar por calidad más allá de la codificación).
- No se documentan evaluaciones de sesgo, toxicidad ni robustez; conviene auditar antes de uso en producción sensible.
- Licencia MIT permite uso comercial, pero el autor del reempaquetado no ofrece garantías; se recomienda citar el trabajo original de dbmdz/Schweter.
- El repositorio tiene muy pocas descargas (27) y ningún "like"; es un espejo, no el artefacto canónico, por lo que para producción conviene valorar el modelo original de dbmdz.
- No se documentan versiones cuantizadas (GGUF, ONNX precompilado) ni pipelines de despliegue optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/convbert-base-turkish-mc4-uncased
- Modelo original: https://huggingface.co/dbmdz/convbert-base-turkish-mc4-uncased
- Repositorio BERTurk: https://github.com/stefan-it/turkish-bert
- Corpus mC4 (AllenAI): https://github.com/allenai/allennlp/discussions/5265
- DOI del proyecto BERTurk: https://doi.org/10.5281/zenodo.3770924
- Plataforma del reempaquetado: https://veripazari.com.tr
