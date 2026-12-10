# tiantiaf/childvox-speechocean762-prosody-whisper-large

## Resumen

ChildVox SpeechOcean762 Prosody Whisper Large es un clasificador de audio derivado de openai/whisper-large-v3, ajustado por Tiantian Feng y colaboradores (University of Southern California y otros centros) para evaluar la madurez prosódica en habla infantil. El modelo toma un segmento de audio de hasta 10 segundos y lo asigna a una de tres categorías de entonación: pobre, casi correcta o correcta, derivadas de las puntuaciones originales de prosodia del corpus SpeechOcean762. Forma parte del benchmark ChildVox, aceptado en EMNLP 2026 Main, que evalúa la comprensión de sonido infantil en modelos de audio y audio-lenguaje.

El problema que aborda es la escasez de herramientas automáticas para caracterizar la calidad prosódica del habla de niños, un dominio con características acústicas muy distintas al habla adulta (tono fundamental más alto, formantes desplazados, mayor variabilidad). El modelo reutiliza el encoder de Whisper large-v3 y añade una cabeza de clasificación, entrenada sobre SpeechOcean762, un corpus de evaluación de pronunciación con mitad de hablantes infantiles y mitad adultos.

Es relevante por su carácter de referencia reproducible dentro de ChildVox: se distribuyen cinco particiones (folds 1 a 5) para permitir validación cruzada, y el paquete de inferencia está publicado en GitHub. El tamaño del repositorio es de 0,3 GB, con pesos en safetensors compatibles con la librería transformers y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer de Whisper large-v3 con cabeza de clasificación (3 clases) |
| Parametros totales | no disponible (el repo ocupa 0,3 GB; el backbone Whisper large-v3 tiene ~1550 M, pero no se confirma el total del clasificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 segundos de audio (16 kHz, mono); la model card indica que Whisper soporta 15 s pero el entrenamiento se limita a 10 s |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | multilingual (etiqueta genérica; el corpus de entrenamiento es inglés no nativo) |
| Licencia | openrail (con restricción explícita de no uso comercial en la model card) |
| Formato de pesos | safetensors, PyTorch (model_hub_mixin, pytorch_model_hub_mixin) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3, un transformer encoder-decoder entrenado originalmente para reconocimiento de voz. Para esta tarea se conserva el encoder como extractor de representaciones acústicas y se sustituye la decodificación por una cabeza de clasificación lineal que produce logits sobre tres clases de prosodia. La inferencia devuelve tanto los logits como el embedding de features (`return_feature=True`), lo que permite reutilizar las representaciones para análisis posteriores.

El ajuste fino se realiza sobre SpeechOcean762, corpus de evaluación de pronunciación de inglés no nativo con anotaciones a nivel de palabra y de frase, incluyendo puntuaciones de prosodia. Las etiquetas se agrupan en tres categorías: "Poor intonation" (puntuación original ≤ 6), "Nearly correct intonation" (7-8) y "Correct intonation" (> 8). El audio se trunca a 10 segundos, se remuestrea a 16 kHz y se fuerza a mono. Se publican cinco folds para validación cruzada, seleccionables mediante el argumento `fold_idx`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de prosodia en habla infantil en tres niveles de corrección de entonación.
- Extracción de embeddings acústicos del encoder de Whisper large-v3 para tareas derivadas.
- Procesamiento de audio multilingüe en la medida en que el backbone lo permite, aunque el ajuste se realizó sobre inglés no nativo.
- Entrada de audio de hasta 10 segundos a 16 kHz, mono.
- Selección de partición de validación cruzada mediante `fold_idx` (1 a 5).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Evaluación automática de pronunciación en herramientas educativas: el modelo puntúa la entonación de grabaciones infantiles y permite generar retroalimentación sobre prosodia en aplicaciones de aprendizaje de idiomas, usando los tres niveles como señal de progreso.
- Investigación en adquisición del lenguaje: los embeddings devueltos por `return_feature=True` sirven como features para estudios de desarrollo prosódico, comparando poblaciones infantiles y adultas dentro del marco ChildVox.
- Validación cruzada de pipelines de evaluación del habla: los cinco folds publicados permiten reproducir experimentos y comparar clasificadores de prosodia bajo particiones controladas.
- Filtrado y curación de corpus de habla infantil: el modelo puede etiquetar automáticamente segmentos de 10 segundos para priorizar muestras con entonación correcta o detectar anomalías prosódicas en un conjunto de datos.
- Benchmarking de modelos de audio: como componente del benchmark ChildVox, sirve de referencia para medir la capacidad de modelos de audio-lenguaje en la caracterización del sonido infantil.
- Análisis de calidad en grabaciones de evaluación de pronunciación: integrado en un pipeline previo a la anotación humana, reduce el volumen de revisión manual al preclasificar segmentos por calidad de entonación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara las métricas f1 y accuracy como métricas de evaluación, pero no incluye valores numéricos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El backbone Whisper large-v3 en fp16 requiere aproximadamente 3-4 GB; el repositorio completo ocupa 0,3 GB, lo que sugiere pesos posiblemente en precisión reducida, pero no se confirma.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente para el encoder en fp16; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con 6 GB o más, aunque no se documenta oficialmente.
- Opciones de despliegue: el modelo requiere el paquete `childvox` del repositorio GitHub (instalación con `pip install -e .`) y la clase `WhisperWrapper`; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de clasificación de prosodia infantil ni resultados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Uso clínico o diagnóstico explícitamente fuera de alcance: no debe emplearse para cribado de trastornos del desarrollo o del lenguaje.
- Evaluación individual del desarrollo sin revisión humana experta desaconsejada.
- Prohibido el uso comercial según la model card, pese a la licencia openrail.
- Prohibidos los usos de vigilancia y las aplicaciones invasivas de la privacidad.
- Los datos de habla infantil son altamente sensibles: se exige consentimiento de las familias, aprobación de un comité de ética/IRB y cumplimiento de la legislación aplicable.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en audio fuera de dominio (otros idiomas, ruido, edades no representadas).
- Entrenado sobre inglés no nativo de SpeechOcean762; el rendimiento en otros idiomas no está validado.
- Ventana de audio limitada a 10 segundos; segmentos más largos deben truncarse, con posible pérdida de información prosódica.
- Solo tres clases de salida, lo que limita la granularidad frente a puntuaciones continuas.
- El modelo requiere código externo (`WhisperWrapper`) no incluido en el repositorio de Hugging Face, lo que añade dependencia del repositorio GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiantiaf/childvox-speechocean762-prosody-whisper-large
- Repositorio GitHub de ChildVox: https://github.com/tiantiaf0627/childvox-release
- Paper ChildVox (arXiv): https://arxiv.org/abs/2605.29257
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset SpeechOcean762 (Interspeech 2021): https://doi.org/10.21437/Interspeech.2021-1259
- Contacto del autor: tiantiaf@usc.edu
