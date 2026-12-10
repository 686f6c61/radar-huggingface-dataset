# tiantiaf/childvox-percept_r-whisper-base

## Resumen

ChildVox-percept_r-whisper-base es un clasificador de audio derivado de openai/whisper-base, ajustado por Tiantian Feng (University of Southern California) para la clasificación fonética del sonido /ɹ/ en grabaciones de habla infantil. Forma parte del benchmark ChildVox, presentado en el artículo "ChildVox: A Speech, Audio, and Large Audio-Language Model Benchmark in Understanding and Characterizing Sound across Childhood" (EMNLP 2026 Main). El modelo resuelve una tarea muy concreta: distinguir entre producciones róticas correctas (Rhotic) y producciones con errores de rotacismo (Derhotic) en segmentos cortos de habla de niños.

El modelo se construye sobre el encoder de Whisper-base (arquitectura transformer encoder-decoder, aunque aquí se emplea únicamente como extractor de representaciones con una cabeza de clasificación superpuesta) y se entrena mediante fine-tuning sobre el corpus PERCEPT-R, un conjunto de datos abierto de inglés americano infantil y clínico especializado precisamente en la clasificación de /ɹ/. La entrada se limita a segmentos de 2 segundos a 16 kHz mono, lo que refleja la naturaleza corta de las emisiones infantiles de lectura de palabras.

Es relevante porque cubre un nicho poco atendido por los modelos de voz generalistas: el análisis de vocalizaciones infantiles con fines de investigación fonética y logopédica. Su licencia CC BY-NC-SA 3.0 y las restricciones explícitas del autor (prohibición de uso clínico, diagnóstico o comercial) lo sitúan como herramienta de investigación, no como producto. El repositorio es de tamaño mínimo (0,0 GB reportados) y tiene un uso muy reducido (13 descargas, 1 like), lo que indica un modelo de nicho recién publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Whisper-base) con cabeza de clasificación de audio |
| Parametros totales | no disponible (heredados de openai/whisper-base, ~74 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2 segundos de audio (32 000 muestras a 16 kHz), truncado explícito en el código de ejemplo |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | multilingüe declarado, pero el corpus de entrenamiento es inglés americano infantil |
| Licencia | CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors (librería transformers, con model_hub_mixin y pytorch_model_hub_mixin) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-base, un transformer encoder-decoder de aproximadamente 74 millones de parámetros. En esta implementación, el wrapper `WhisperWrapper` del repositorio childvox-release utiliza el encoder de Whisper para extraer representaciones del audio y añade una cabeza de clasificación que produce logits sobre dos clases: `Derhotic` y `Rhotic`. El modelo devuelve tanto los logits como los embeddings (`return_feature=True`), lo que permite reutilizar las representaciones en tareas posteriores. Se distribuyen cinco variantes correspondientes a otros tantos folds de validación cruzada (`fold_idx` de 1 a 5), lo que sugiere un esquema de cross-validation sobre el corpus, habitual en datasets pequeños.

El entrenamiento consiste en un fine-tuning supervisado sobre PERCEPT-R, un corpus de inglés americano infantil y clínico alojado en PhonBank/TalkBank. No se documentan en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en una tarea de clasificación). El preprocesado es explícito: audio a 16 kHz, mono, y recorte o padding a 2 segundos, coherente con la duración de los segmentos de lectura de palabras del corpus. La innovación técnica principal no está en la arquitectura sino en la adaptación de un modelo de reconocimiento de voz generalista a la clasificación fonética fina de habla infantil, un dominio con alta variabilidad acústica y escasez de datos anotados.

## Capacidades

- Clasificación binaria de audio en dos categorías: `Derhotic` (producción con error de /ɹ/) y `Rhotic` (producción correcta).
- Extracción de embeddings de audio mediante `return_feature=True`, útil para análisis posteriores o aprendizaje por transferencia.
- Procesamiento de segmentos cortos de habla infantil (hasta 2 segundos) a 16 kHz mono.
- Funcionamiento en CPU y GPU (selección automática de dispositivo en el código de ejemplo).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni agentes: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio generativo.
- Capacidad multilingüe declarada en los metadatos, pero el entrenamiento es específico de inglés americano infantil; el rendimiento en otros idiomas no está documentado.

## Casos de uso

- Investigación fonética sobre rotacismo infantil: el modelo permite etiquetar automáticamente grandes volúmenes de grabaciones de lectura de palabras y cuantificar la proporción de producciones róticas frente a derróticas en cohortes de niños, sustituyendo anotaciones manuales costosas.
- Estudios longitudinales de desarrollo del habla: al disponer de cinco folds, se puede aplicar validación cruzada y comparar la evolución de la precisión articulatoria de /ɹ/ en distintas edades dentro de un mismo corpus.
- Evaluación de pipelines de análisis de habla infantil: sirve como componente de referencia para comparar con modelos más grandes de audio-lenguaje dentro del benchmark ChildVox, tal y como propone el artículo.
- Filtrado y curación de corpus: clasificar segmentos como róticos o derhóticos para construir subconjuntos equilibrados de entrenamiento o para descartar muestras mal etiquetadas en PERCEPT-R.
- Extracción de features para modelos aguas abajo: los embeddings devueltos por el wrapper pueden alimentar clasificadores de madurez del habla o modelos de detección de hitos fonológicos, siempre en contexto de investigación.
- Docencia y formación en lingüística clínica: uso en entornos académicos para ilustrar técnicas de fine-tuning de Whisper en dominios especializados y con datos sensibles, respetando los protocolos éticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara las métricas `f1` y `accuracy` como métricas de evaluación, pero no incluye valores numéricos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los ~74 M de parámetros de Whisper-base más la cabeza de clasificación; en la práctica, unos 300-400 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100 o RTX 4090 están sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 o superiores; también funciona en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el código de referencia usa PyTorch y el wrapper propio del repositorio childvox-release; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y al ser un clasificador con cabeza personalizada no es directamente desplegable en esos motores sin adaptación.
- Latencia y throughput estimados: no disponibles; para segmentos de 2 segundos el coste por muestra es bajo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiantiaf/childvox-percept_r-whisper-base | ~74 M (Whisper-base) | 2 s de audio | Clasificación /ɹ/ infantil | CC BY-NC-SA 3.0 | Hugging Face, 13 descargas |
| openai/whisper-base | ~74 M | 30 s de audio | ASR multilingüe | MIT | Hugging Face, ampliamente usado |
| Modelos del benchmark ChildVox | no disponible | no disponible | Varias tareas de audio infantil | no disponible | Repositorio childvox-release |

La comparación directa con otros clasificadores de /ɹ/ no está disponible en la información proporcionada. Frente a Whisper-base original, la diferencia clave es la especialización: este modelo no transcribe, clasifica una distinción fonética concreta, y su licencia es más restrictiva (no comercial).

## Limitaciones y advertencias

- Uso clínico o diagnóstico explícitamente fuera de alcance: el autor prohíbe aplicaciones de cribado de trastornos del desarrollo, evaluación individual sin revisión de un experto, vigilancia y cualquier uso invasivo de la privacidad.
- Prohibición de uso comercial: la licencia CC BY-NC-SA 3.0 y las condiciones de TalkBank impiden explotación comercial.
- Sesgos y generalización limitada: entrenado sobre inglés americano infantil de PERCEPT-R; el rendimiento en otros idiomas, acentos o edades no está documentado pese a la etiqueta "multilingual".
- Riesgo de clasificación errónea en segmentos ruidosos o con solapamiento de habla adulta; el propio corpus define una categoría `Junk` para audio no infantil, pero el modelo publicado solo expone dos clases.
- Ventana de entrada muy corta (2 segundos): no apto para analizar conversaciones o palabras largas sin segmentación previa.
- Datos sensibles: las grabaciones de voz infantil requieren consentimiento, aprobación ética/IRB y cumplimiento normativo; el autor lo subraya en la model card.
- Sin datos de benchmarks ni de robustez: no se puede estimar la precisión esperada en producción sin evaluación propia.
- Requiere citar tanto el artículo ChildVox como el paper de PERCEPT-R si se usa el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiantiaf/childvox-percept_r-whisper-base
- Repositorio GitHub: https://github.com/tiantiaf0627/childvox-release
- Paper ChildVox (arXiv): https://arxiv.org/abs/2605.29257
- Paper PERCEPT-R (Interspeech 2022): https://doi.org/10.21437/Interspeech.2022-10785
- PhonBank / TalkBank: https://talkbank.org/phon/
- Reglas de TalkBank: https://talkbank.org/0share/rules.html
- Licencia CC BY-NC-SA 3.0: https://creativecommons.org/licenses/by-nc-sa/3.0/
- Modelo base: https://huggingface.co/openai/whisper-base
