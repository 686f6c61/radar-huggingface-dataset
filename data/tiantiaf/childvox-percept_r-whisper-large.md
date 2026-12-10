# tiantiaf/childvox-percept_r-whisper-large

## Resumen

ChildVox-Percept-R-Whisper-Large es un modelo de clasificación de audio derivado de openai/whisper-large-v3 mediante fine-tuning supervisado sobre el corpus PERCEPT-R. Lo desarrolla Tiantian Feng (University of Southern California) en el marco del proyecto ChildVox, un benchmark de habla, audio y modelos de audio-lenguaje centrado en la caracterización del sonido durante la infancia, publicado en EMNLP 2026. El modelo resuelve una tarea muy concreta: clasificar la producción infantil de la consonante rótica /ɹ/ en inglés americano en dos categorías, «Rhotic» (articulación correcta) y «Derhotic» (articulación distorsionada o vocalizada).

La relevancia es acotada pero clara para investigación en fonética clínica y logopedia computacional: automatiza un etiquetado que tradicionalmente requiere transcripción experta, sobre un corpus abierto de habla infantil y clínica. No es un modelo generativo ni un asistente conversacional; es un clasificador de clips cortos (hasta 2 segundos, 16 kHz, mono) que expone logits y embeddings a partir del encoder de Whisper.

El repositorio ocupa 0,3 GB y la licencia CC BY-NC-SA 3.0 restringe explícitamente el uso comercial. El modelo base aporta el conocimiento acústico multilingüe de Whisper-large-v3, pero la cabeza de clasificación se ha entrenado únicamente sobre datos de habla infantil en inglés americano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-large-v3) con cabeza de clasificación sobre el encoder |
| Parametros totales | no disponible (el modelo base Whisper-large-v3 tiene 1,55 mil millones; el recuento exacto de este fine-tuning no se publica) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | audio de entrada limitado a 2 segundos (32 000 muestras a 16 kHz); ventana nativa de Whisper-large-v3 de 30 segundos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | multilingüe en el modelo base; el fine-tuning está entrenado sobre habla infantil en inglés americano |
| Licencia | CC BY-NC-SA 3.0 (prohibido el uso comercial) |
| Formato de pesos | safetensors; requiere el paquete `childvox` para cargar `WhisperWrapper` |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3, un transformer encoder-decoder con 1,55 mil millones de parámetros y ventana de 30 segundos. El fine-tuning sustituye la cabeza de decodificación de texto por una cabeza de clasificación binaria que consume las representaciones del encoder. La carga se realiza mediante la clase `WhisperWrapper` del repositorio `childvox-release`, que acepta un parámetro `fold_idx` (1 a 5) porque se publican cinco particiones de validación cruzada del mismo entrenamiento.

Los datos provienen de PERCEPT-R, corpus de inglés americano infantil y clínico especializado en la clasificación de /ɹ/, alojado en PhonBank y distribuido bajo las reglas de TalkBank. Los segmentos de lectura de palabras son cortos, de ahí el recorte a 2 segundos documentado en la model card. No se detalla en la información disponible el número de tokens de audio, la composición exacta del split ni si hubo aumentación de datos; tampoco se menciona RLHF, DPO ni destilación. La innovación técnica es modesta por diseño: reutilización de un encoder acústico fuerte y una cabeza ligera, evaluada con validación cruzada de cinco folds para estimar robustez en un dominio de datos pequeño y sensible.

## Capacidades

- Clasificación binaria de la producción de /ɹ/ en habla infantil: etiquetas «Rhotic» y «Derhotic».
- Extracción de embeddings acústicos del encoder mediante el flag `return_feature=True`, útil para análisis posteriores o modelos auxiliares.
- Procesamiento de clips cortos de hasta 2 segundos a 16 kHz y canal mono.
- Inferencia sobre CPU o GPU (CUDA) con PyTorch.
- Evaluación con validación cruzada de cinco folds, lo que permite estimar varianza del rendimiento.
- Soporte de audio multilingüe heredado del encoder de Whisper, aunque sin garantías de calibración fuera del dominio inglés infantil.
- No soporta tool calling, agentes, generación de texto, visión ni modo de razonamiento.

## Casos de uso

- Investigación en fonética clínica: etiquetar automáticamente producciones de /ɹ/ en grabaciones de niños para construir cohortes de estudio, reduciendo el coste de transcripción manual experta sobre corpus de miles de clips.
- Logopedia asistida por ordenador: generar feedback inmediato sobre la articulación de la rótula en ejercicios de lectura de palabras, siempre con revisión humana y sin uso diagnóstico.
- Control de calidad de corpus: detectar y filtrar segmentos mal etiquetados en PERCEPT-R u otros corpus de habla infantil antes de reutilizarlos en entrenamiento.
- Extracción de características para modelos aguas abajo: usar los embeddings devueltos por el encoder como entrada de clasificadores de madurez articulatoria o de trayectorias de desarrollo fonológico.
- Reproducibilidad de benchmarks: servir como línea base fija en ChildVox para comparar modelos de audio-lenguaje grandes frente a un encoder acústico especializado en una tarea cerrada.
- Estudio longitudinal de desarrollo del habla: aplicar el clasificador a grabaciones periódicas de un mismo sujeto para medir la proporción de producciones róticas correctas a lo largo del tiempo, con consentimiento y aprobación ética.
- Docencia en procesamiento de habla: ejemplo didáctico de fine-tuning de Whisper para clasificación de audio con validación cruzada y manejo de datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara las métricas F1 y accuracy como criterios de evaluación, pero no incluye cifras concretas ni comparaciones numéricas con otros sistemas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,3 GB, por lo que la inferencia en fp16 requiere aproximadamente 1 GB de VRAM o menos; en fp32, alrededor de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para clips de 2 segundos el cuello de botella es la latencia de arranque, no la memoria.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores.
- Despliegue: el paquete `childvox` sobre PyTorch es la vía documentada; no se ofrecen instrucciones para vLLM, llama.cpp, Ollama ni TGI, y al tratarse de un clasificador con cabeza personalizada esas herramientas no son directamente aplicables sin adaptación.
- Latencia y throughput: no disponibles. Para estimación, un encoder de 1,55 mil millones de parámetros sobre 2 segundos de audio es una carga ligera; el procesamiento por lotes de cientos de clips es viable en una sola GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChildVox-Percept-R-Whisper-Large | no disponible (base 1,55 B) | 2 s (recorte de uso) | Clasificación binaria de /ɹ/ infantil | CC BY-NC-SA 3.0 | Hugging Face, 21 descargas |
| openai/whisper-large-v3 | 1,55 B | 30 s | Reconocimiento de voz y traducción | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos de clasificación de habla clínica basados en wav2vec 2.0 | variable (95 M a 1 B) | variable | Clasificación fonética o patológica | variable según checkpoint | Depende del autor |

La comparación directa con alternativas especializadas en /ɹ/ no está disponible en la información proporcionada. Frente a Whisper-large-v3, la diferencia clave es la tarea (clasificación frente a transcripción) y la licencia (no comercial frente a permisiva). Frente a encoders auto-supervisados tipo wav2vec 2.0, el modelo de ChildVox parte de un encoder supervisado multilingüe, lo que puede ayudar en condiciones acústicas ruidosas pero no garantiza mejor calibración en habla infantil.

## Limitaciones y advertencias

- Uso clínico o diagnóstico explícitamente fuera de alcance: no debe emplearse para cribado de trastornos del desarrollo ni para evaluación individual sin revisión de un experto.
- Prohibido el uso comercial por la licencia CC BY-NC-SA 3.0, heredada de las reglas de TalkBank y del corpus PERCEPT-R.
- Datos de habla infantil altamente sensibles: se exige consentimiento, aprobación de un comité de ética o IRB y cumplimiento de la normativa aplicable en cada jurisdicción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea sistemática en acentos, edades o condiciones de grabación poco representadas en PERCEPT-R.
- Dominio restringido a inglés americano infantil; el rendimiento fuera de ese dominio no está documentado y el etiquetado multilingüe del modelo base no implica calibración.
- Entrada limitada a 2 segundos y 16 kHz mono; clips más largos deben segmentarse, lo que puede cortar la consonante y degradar la predicción.
- Cinco folds publicados: es necesario fijar `fold_idx` y documentarlo, ya que los resultados pueden variar entre particiones.
- Repositorio con muy poca adopción (21 descargas, 1 like) y sin benchmarks publicados; la validación independiente es inexistente.
- La carga requiere el paquete `childvox` desde GitHub, no basta con `transformers` estándar, lo que añade dependencia de mantenimiento externo.
- Riesgo de sesgo demográfico y de sobrerrepresentación de determinados perfiles clínicos en el corpus original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiantiaf/childvox-percept_r-whisper-large
- Repositorio GitHub de ChildVox: https://github.com/tiantiaf0627/childvox-release
- Paper ChildVox (arXiv): https://arxiv.org/abs/2605.29257
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper de PERCEPT-R (Interspeech 2022): https://doi.org/10.21437/Interspeech.2022-10785
- PhonBank / TalkBank: https://talkbank.org/phon/
- Reglas de compartición de TalkBank: https://talkbank.org/0share/rules.html
- Licencia CC BY-NC-SA 3.0: https://creativecommons.org/licenses/by-nc-sa/3.0/
