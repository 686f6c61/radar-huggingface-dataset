# Othmanqw12/fluent-kurdish-large

## Resumen

Fluent Kurdish Large es una conversión a formato CTranslate2 del modelo de reconocimiento automático de voz (ASR) `rzgar/whisper-large-v3-sorani-kurdish-ckb-v2`, publicado por el usuario Othmanqw12. Se trata, por tanto, de una redistribución de pesos de Whisper Large v3 ajustados para kurdo sorani (ckb) y optimizados para inferencia con faster-whisper, no de un modelo entrenado desde cero por este autor. Los pesos son idénticos al modelo original salvo por el cambio de formato, según indica la propia model card.

El interés práctico del artefacto reside en que permite ejecutar ASR de kurdo sorani con la pila de faster-whisper/CTranslate2, lo que reduce requisitos de memoria y mejora el throughput frente a la inferencia estándar de Whisper en PyTorch. El repositorio ocupa 3,1 GB y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial sin restricciones adicionales más allá de las de dicha licencia.

No obstante, la información publicada es mínima: no se detallan métricas de error (WER/CER), composición del dataset de ajuste, ni parámetros de entrenamiento del modelo base. Cualquier evaluación de calidad debe remitirse al modelo original de rzgar y validarse empíricamente sobre el dominio de interés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3), convertido a CTranslate2 |
| Parámetros totales | no disponible (Whisper Large v3: aproximadamente 1550 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Large v3: ventana de audio de 30 s) |
| Tipos de cuantización | no disponible (CTranslate2 admite float32, float16, int8_float16, int8; el repo no especifica la usada) |
| Idiomas soportados | kurdo sorani (ckb) según la model card; lista completa no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (model.bin y ficheros auxiliares) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Large v3, un transformer encoder-decoder con atención estándar diseñado para transcripción y traducción de voz. La variante aquí publicada ha sido ajustada para kurdo sorani por el autor original (rzgar) y posteriormente convertida a CTranslate2 por Othmanqw12, que declara explícitamente que los pesos no se han modificado más allá del cambio de formato. No se dispone de información sobre el número de horas de audio empleadas en el ajuste, la procedencia de los datos, ni si se aplicaron técnicas de aumento de datos o regularización.

La conversión a CTranslate2 habilita inferencia optimizada (posible cuantización a int8, gestión eficiente de memoria y decodificación por lotes) mediante la librería faster-whisper. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal; se trata de una conversión de formato estándar.

## Capacidades

- Transcripción de audio a texto en kurdo sorani (ckb).
- Detección y procesamiento de segmentos de audio de hasta 30 segundos por ventana (herencia de Whisper).
- Posible traducción al inglés desde kurdo, si el ajuste conserva esa capacidad multitarea de Whisper (no confirmado en la información disponible).
- Inferencia optimizada mediante faster-whisper/CTranslate2, con soporte de decodificación por lotes y cuantización int8.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; no es un modelo de lenguaje conversacional.
- No se documentan capacidades de visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado automático de vídeo en kurdo sorani: el modelo puede transcribir pistas de audio y generar ficheros de subtítulos (SRT/VTT) en pipelines de postproducción, gracias a la integración con faster-whisper.
- Generación de subtítulos en directo para emisiones o reuniones en kurdo sorani: la conversión a CTranslate2 permite latencias menores que la inferencia estándar de Whisper, adecuada para streaming con segmentación de audio.
- Indexación y búsqueda de archivos de audio: transcripción masiva de archivos de audio para construir índices de texto buscables en archivos periodísticos o de investigación.
- Atención al cliente en kurdo: transcripción de llamadas o mensajes de voz para su posterior análisis y enrutamiento, siempre que se valide la calidad en el dominio concreto.
- Investigación lingüística y corpus: generación de transcripciones para estudios de lingüística computacional en kurdo sorani, con la advertencia de que debe revisarse manualmente.
- Accesibilidad: conversión de contenido hablado en kurdo a texto para personas con discapacidad auditiva, integrado en reproductores o aplicaciones web mediante faster-whisper.
- Preprocesamiento para pipelines de NLP: transcripción de audio en kurdo como paso previo a tareas de resumen, traducción o análisis de sentimiento con modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se proporcionan métricas de WER, CER ni comparativas con otros modelos de ASR en kurdo sorani.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Para Whisper Large v3 en float16 se requieren aproximadamente 10 GB de VRAM; con cuantización int8 en CTranslate2 puede reducirse a unos 4-6 GB, pero el repositorio no especifica el tipo de cuantización incluido.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base, cabría esperar funcionamiento en GPU con al menos 8-10 GB de VRAM en float16, y en GPUs de consumo como RTX 3060/4060/4090 con cuantización int8, aunque esto no está confirmado por el autor.
- Despliegue: faster-whisper (CTranslate2) es la vía natural; también podría usarse con servidores compatibles con CTranslate2. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Fluent Kurdish Large (este) | Whisper Large v3 + CTranslate2 | Kurdo sorani | Apache-2.0 | CTranslate2 | Hugging Face |
| rzgar/whisper-large-v3-sorani-kurdish-ckb-v2 | Whisper Large v3 | Kurdo sorani | Apache-2.0 | safetensors/PyTorch | Hugging Face |
| openai/whisper-large-v3 | Whisper Large v3 | Multilingüe (incluye kurdo, rendimiento limitado) | Apache-2.0 | safetensors/PyTorch | Hugging Face |

No se dispone de datos de rendimiento comparativo (WER) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de calidad (WER/CER) ni detalles del conjunto de evaluación; la calidad real en kurdo sorani debe validarse empíricamente.
- Al ser una conversión de formato, hereda los sesgos y limitaciones del modelo original de rzgar, que no están documentados en esta ficha.
- Riesgo de alucinación y de transcripciones incorrectas en audio con ruido, acentos no representados en el ajuste o vocabulario técnico.
- Ventana de contexto de audio limitada a 30 segundos por segmento (herencia de Whisper); requiere segmentación para audios largos.
- No se especifica qué variante de cuantización contiene el repositorio, lo que puede afectar a la precisión y a los requisitos de memoria.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de atribución al modelo original y a OpenAI Whisper.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Othmanqw12/fluent-kurdish-large
- Modelo original: https://huggingface.co/rzgar/whisper-large-v3-sorani-kurdish-ckb-v2
- Whisper Large v3 (OpenAI): https://huggingface.co/openai/whisper-large-v3
- faster-whisper (CTranslate2): https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
