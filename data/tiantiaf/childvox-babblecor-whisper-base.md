# tiantiaf/childvox-babblecor-whisper-base

## Resumen

ChildVox BabbleCor Whisper Base es un clasificador de audio derivado de OpenAI Whisper Base, ajustado por Tiantian Feng y colaboradores (University of Southern California y otras instituciones) para clasificar la madurez de vocalizaciones infantiles. El modelo es parte del benchmark ChildVox, presentado en el artículo aceptado en EMNLP 2026, que evalúa sistemas de voz, audio y modelos de audio-lenguaje en la comprensión de sonidos durante la infancia.

El modelo resuelve una tarea muy concreta: dado un segmento corto de audio (hasta 1 segundo, 16 kHz, mono), asignarlo a una de cinco categorías de vocalización infantil: Canonical (sílabas maduras con transición consonante-vocal), Non-Canonical (vocalizaciones inmaduras como vocales o consonantes aisladas), Crying (llanto), Laughing (risa) y Junk (ruido, habla adulta o audio no inteligible). Está entrenado sobre el corpus BabbleCor, un conjunto a gran escala de vocalizaciones infantiles de múltiples lenguas.

Es relevante para investigadores en desarrollo del lenguaje y análisis acústico infantil, no para aplicaciones de producción general. Se distribuye con licencia OpenRAIL, pero la propia model card restringe explícitamente el uso comercial y cualquier aplicación clínica o de vigilancia, lo que limita su alcance a investigación con supervisión ética.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Whisper Base) con cabeza de clasificación; wrapper `WhisperWrapper` con soporte de folds |
| Parametros totales | no disponible (Whisper Base tiene aproximadamente 74 millones, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio limitada a 1 segundo, 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingüe (etiqueta genérica; no se detallan idiomas concretos) |
| Licencia | OpenRAIL |
| Formato de pesos | safetensors (librería transformers, con `model_hub_mixin` y `pytorch_model_hub_mixin`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-base`, un encoder-decoder transformer entrenado originalmente para reconocimiento y traducción de voz. En este ajuste se emplea como extractor de características acústicas: el wrapper `WhisperWrapper` procesa la señal de audio y produce logits de clasificación junto con embeddings (`return_feature=True`). El modelo se distribuye con cinco folds (índices 1 a 5), lo que permite validación cruzada y evaluación robusta sobre el corpus.

El entrenamiento se realiza sobre BabbleCor, un corpus a gran escala de vocalizaciones infantiles de múltiples lenguas, con segmentos cortos (la model card indica que los segmentos de entrenamiento son breves y se recortan a 1 segundo). No se especifican en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF/DPO (no procede en una tarea de clasificación). La innovación principal es el propio benchmark ChildVox y la adaptación de un modelo de voz generalista a una taxonomía de madurez vocal infantil.

## Capacidades

- Clasificación de audio en cinco categorías de vocalización infantil: Canonical, Non-Canonical, Crying, Laughing y Junk.
- Extracción de embeddings acústicos (`return_feature=True`) reutilizables para análisis posteriores o modelos aguas abajo.
- Procesamiento de audio mono a 16 kHz con recorte a 1 segundo.
- Soporte de validación cruzada mediante cinco folds predefinidos.
- Capacidad multilingüe declarada (etiqueta `multilingual`), aunque sin lista de idiomas concreta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Investigación en desarrollo del lenguaje: clasificar automáticamente segmentos de grabaciones domésticas (LENA u otras) en vocalizaciones canónicas y no canónicas para estudiar la transición hacia el balbuceo maduro.
- Análisis acústico a gran escala: procesar corpus de horas de audio infantil y obtener distribuciones de categorías por edad, lengua o contexto, usando los embeddings para análisis estadísticos posteriores.
- Filtrado de datos para otros modelos: usar la categoría Junk para descartar ruido, habla adulta o audio no inteligible antes de alimentar pipelines de reconocimiento de voz infantil.
- Estudios de prosodia emocional temprana: separar llanto y risa de vocalizaciones lingüísticas para analizar correlatos acústicos de estados afectivos en bebés.
- Validación de anotaciones manuales: comparar las etiquetas de anotadores humanos con las predicciones del modelo en estudios de fiabilidad entre evaluadores.
- Reproducibilidad de benchmarks: emplear los cinco folds para replicar los resultados de ChildVox y comparar nuevos modelos de audio en la misma taxonomía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara las métricas F1 y accuracy como métricas de evaluación, pero no incluye valores numéricos ni comparaciones.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño de Whisper Base, la inferencia cabe holgadamente en GPUs de consumo (menos de 2 GB en fp32 para los pesos, más overhead de activaciones).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para esta tarea.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs modernas e incluso en CPU para lotes pequeños.
- Opciones de despliegue: el código oficial usa PyTorch con el wrapper `WhisperWrapper` del repositorio `childvox-release`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos generativos, no para este clasificador).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChildVox BabbleCor Whisper Base | Clasificación de madurez vocal infantil (5 clases) | no disponible (base Whisper Base) | audio de 1 s | OpenRAIL con restricción de uso comercial | Hugging Face |
| openai/whisper-base | ASR y traducción multilingüe | aprox. 74 M | audio de 30 s | MIT (según el modelo original) | Hugging Face |
| Clasificadores acústicos específicos de vocalización infantil | Clasificación binaria o multiclase | variable | variable | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Uso clínico o diagnóstico explícitamente fuera de alcance: no debe emplearse para cribado de trastornos del desarrollo o del lenguaje.
- Evaluación individual sin revisión de expertos humanos desaconsejada por el autor.
- Prohibido el uso para vigilancia y aplicaciones invasivas de la privacidad.
- Restricción de uso comercial: la model card indica "No commercial use", lo que prevalece sobre la etiqueta OpenRAIL y limita su explotación en productos.
- Datos infantiles altamente sensibles: requiere consentimiento de las familias, aprobación de un comité de ética/IRB y cumplimiento de la normativa aplicable.
- Ventana de audio muy corta (1 segundo), lo que impide analizar vocalizaciones más largas sin segmentación previa.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en audio ruidoso o solapado.
- Idiomas concretos no especificados; el rendimiento por lengua no está documentado.
- Sesgos potenciales derivados de la composición del corpus BabbleCor (no detallada) que pueden afectar a poblaciones subrepresentadas.
- Popularidad muy baja (11 descargas, 1 like) y repo de tamaño 0.0 GB, lo que sugiere que los pesos pueden requerir descarga bajo demanda o que el repo aún no está completamente poblado.

## Enlaces

- Hugging Face: https://huggingface.co/tiantiaf/childvox-babblecor-whisper-base
- Paper ChildVox (arXiv): https://arxiv.org/abs/2605.29257
- Repositorio GitHub: https://github.com/tiantiaf0627/childvox-release
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset BabbleCor (referencia): https://doi.org/10.1111/desc.13090
- Contacto del autor: tiantiaf@usc.edu
