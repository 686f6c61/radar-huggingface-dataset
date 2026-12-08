# veripazari/bert-base-turkish-128k-uncased

## Resumen

BERTurk es un modelo de lenguaje basado en la arquitectura BERT (Bidirectional Encoder Representations from Transformers) desarrollado originalmente por el equipo de la Biblioteca Estatal de Baviera (dbmdz) para el procesamiento del idioma turco. La versión alojada en el repositorio `veripazari/bert-base-turkish-128k-uncased` es una réplica archivada y documentada en turco por la plataforma VeriPazarı, que mantiene los pesos y la licencia originales intactos. Se trata de un modelo encoder-only, no generativo, pensado para tareas de comprensión del lenguaje (clasificación, etiquetado de secuencias, extracción de características) y no para generación de texto libre.

El modelo emplea un vocabulario de 128.000 tokens, significativamente mayor que el de los BERT multilingües estándar (aproximadamente 110.000-119.000), lo que reduce la fragmentación de palabras turcas —una lengua aglutinante con alta productividad morfológica— y mejora la eficiencia en la tokenización. Cuenta con 185.067.010 parámetros totales, lo que lo sitúa en la categoría "base" de BERT. Fue preentrenado sobre un corpus de 35 GB y 44.049.766.662 tokens en una TPU v3-8 durante 2 millones de pasos.

Su relevancia actual radica en que sigue siendo una referencia sólida y ligera para tareas de NLP en turco (NER, POS tagging, clasificación de sentimientos, búsqueda semántica), con un coste computacional muy bajo en comparación con los LLM generativos. La licencia MIT facilita su uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (Transformer encoder bidireccional) |
| Parametros totales | 185.067.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (estándar BERT; no especificado explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (pesos PyTorch estándar; admite cuantización INT8/FP16 vía herramientas externas) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (pytorch_model.bin); también compatible con TF y JAX según los tags del repositorio |
| Vocabulario | 128.000 tokens (uncased) |
| Tamaño del repositorio | 3.4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura canónica de BERT-base: una pila de 12 capas de transformer encoder con atención multi-cabeza bidireccional, dimensión oculta de 768 y 12 cabezas de atención (no confirmado explícitamente en la model card, pero consistente con el recuento de 185M de parámetros y la designación "base"). El tokenizador es WordPiece con vocabulario de 128.000 tokens y normalización uncased (todo en minúsculas).

El preentrenamiento se realizó sobre un corpus final de 35 GB y 44.049.766.662 tokens, compuesto por una versión filtrada y segmentada en frases del corpus OSCAR en turco, un volcado actualizado de Wikipedia, diversos corpus OPUS y un corpus privado cedido por Kemal Oflazer. El entrenamiento se llevó a cabo en una TPU v3-8 durante 2 millones de pasos, con el apoyo del programa TensorFlow Research Cloud (TFRC) de Google. No se documenta en la model card el uso de RLHF, DPO ni ajuste fino supervisado posterior; se trata de un modelo exclusivamente preentrenado (masked language modeling y next sentence prediction, estándar en BERT).

## Capacidades

- Extracción de representaciones contextuales bidireccionales para texto en turco.
- Clasificación de secuencias (sentimiento, temas, detección de spam, etc.) mediante fine-tuning con una cabeza de clasificación.
- Etiquetado de secuencias: reconocimiento de entidades nombradas (NER) y etiquetado gramatical (POS tagging), con resultados documentados en el repositorio `stefan-it/turkish-bert`.
- Question answering extractivo (SQuAD-style) tras ajuste fino.
- Búsqueda semántica y similitud entre frases mediante embeddings del token [CLS] o pooling.
- Tokenización eficiente de turco gracias al vocabulario de 128.000 tokens, que reduce la fragmentación morfológica.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales (visión, audio).

## Casos de uso

- **Reconocimiento de entidades nombradas en turco**: ajuste fino con una cabeza token-classification para extraer personas, organizaciones y lugares de noticias o documentos legales. El vocabulario amplio ayuda a preservar sufijos turcos que de otro modo se fragmentarían.
- **Análisis de sentimiento en reseñas de comercio electrónico**: clasificación de secuencias con un dataset etiquetado; el modelo base de 185M se entrena en pocas horas en una GPU consumer.
- **Etiquetado gramatical (POS tagging)**: útil en pipelines de lingüística computacional y en la construcción de correctores o analizadores morfológicos para turco.
- **Búsqueda semántica en catálogos turcos**: generación de embeddings de documentos y consultas para motores de recuperación; su bajo coste permite indexar grandes volúmenes en CPU.
- **Moderación de contenido en turco**: clasificación de toxicidad o spam en foros y redes sociales, con latencia baja y despliegue en CPU.
- **Extracción de información en documentos administrativos**: question answering extractivo sobre formularios o contratos en turco, integrado en pipelines de digitalización.
- **Sistema de recomendación basado en texto**: embeddings de descripciones de productos para similitud y clustering.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio `stefan-it/turkish-bert` para resultados de PoS y NER, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- **VRAM para inferencia**: aproximadamente 0,75 GB en FP32 (185M parámetros × 4 bytes) y unos 0,4 GB en FP16. En la práctica, con overhead de activaciones y tokenizador, se recomienda al menos 1-2 GB de VRAM.
- **GPU recomendadas**: cualquier GPU con ≥4 GB de VRAM es suficiente (RTX 3060, RTX 4060, T4, etc.). Para entrenamiento con batches grandes se recomienda A100, H100 o RTX 4090.
- **Consumer GPU**: sí, cabe holgadamente en cualquier GPU consumer moderna e incluso en CPU para inferencia en lote.
- **Opciones de despliegue**: Hugging Face Transformers (PyTorch/TF/JAX), ONNX Runtime, TorchScript, vLLM (soporte limitado para encoder-only), TGI (no orientado a encoders), llama.cpp (no aplica, no es un modelo generativo). Para producción en CPU, ONNX Runtime o `optimum` son las opciones más eficientes.
- **Latencia y throughput**: no disponibles en la información proporcionada; en la práctica, un encoder de 185M procesa cientos de secuencias por segundo en una GPU moderna y decenas en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `veripazari/bert-base-turkish-128k-uncased` | 185M | 512 | Turco | MIT | Hugging Face |
| `dbmdz/bert-base-turkish-128k-uncased` (original) | 185M | 512 | Turco | MIT | Hugging Face |
| `dbmdz/bert-base-turkish-cased` | 110M aprox. | 512 | Turco | MIT | Hugging Face |
| `bert-base-multilingual-cased` (Google) | 178M | 512 | 104 idiomas | Apache 2.0 | Hugging Face |

El modelo original de dbmdz y esta réplica son idénticos en pesos y arquitectura; la diferencia es únicamente la documentación en turco y el alojamiento. Frente a `bert-base-multilingual-cased`, el modelo específico para turco ofrece mejor tokenización y, presumiblemente, mejor rendimiento en tareas turcas, a costa de no cubrir otros idiomas.

## Limitaciones y advertencias

- **Modelo encoder-only**: no genera texto; no debe usarse como LLM ni para tareas de generación, razonamiento o agentes.
- **Idioma único**: solo turco; su rendimiento en otros idiomas es marginal o nulo.
- **Contexto limitado a 512 tokens**: insuficiente para documentos largos sin estrategias de chunking.
- **Riesgo de sesgos**: el corpus OSCAR y Wikipedia pueden contener sesgos de género, geográficos o culturales; no se documenta ninguna mitigación.
- **Alucinación**: al no ser generativo, no "alucina" en el sentido de los LLM, pero puede producir clasificaciones erróneas o extracciones incorrectas en dominios fuera de distribución.
- **Licencia MIT**: permite uso comercial sin restricciones, pero se recomienda conservar la atribución a dbmdz y a VeriPazarı según buenas prácticas.
- **Repositorio réplica**: la model card original está en turco y ha sido traducida; para soporte técnico o issues, conviene acudir al repositorio original de dbmdz.
- **Sin garantías de mantenimiento**: el repositorio tiene pocas descargas (51) y ningún "like"; no hay evidencia de mantenimiento activo por parte de VeriPazarı.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/bert-base-turkish-128k-uncased
- Modelo original: https://huggingface.co/dbmdz/bert-base-turkish-128k-uncased
- Repositorio de resultados PoS/NER: https://github.com/stefan-it/turkish-bert
- Organización dbmdz en Hugging Face: https://huggingface.co/dbmdz
- Issues de los modelos BERT de dbmdz: https://github.com/dbmdz/berts/issues/new
- Corpus OSCAR: https://traces1.inria.fr/oscar/
- Corpus OPUS: http://opus.nlpl.eu/
- Plataforma VeriPazarı: https://veripazari.com.tr
