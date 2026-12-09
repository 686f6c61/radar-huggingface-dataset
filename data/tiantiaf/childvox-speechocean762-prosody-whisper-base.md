# tiantiaf/childvox-speechocean762-prosody-whisper-base

## Resumen
ChildVox SpeechOcean762 Prosody Whisper-Base es un modelo de clasificación de audio derivado de `openai/whisper-base` y ajustado por Tiantian Feng (University of Southern California) para evaluar la calidad de la prosodia en habla infantil. Forma parte del benchmark ChildVox, aceptado en EMNLP 2026, que mide la capacidad de modelos de audio y de audio-lenguaje para caracterizar el sonido durante la infancia. El modelo resuelve una tarea concreta: asignar un segmento de audio de 10 segundos a una de tres categorías de entonación derivadas de las puntuaciones del corpus SpeechOcean762.

El interés actual reside en que la evaluación automática de pronunciación y prosodia en niños es un problema poco cubierto por los modelos generalistas, que se entrenan mayoritariamente con habla adulta. Este modelo ofrece un punto de partida reproducible (con validación cruzada de 5 folds) para investigación en tecnología del habla infantil, con una licencia OpenRAIL que permite uso académico pero excluye explícitamente el uso comercial.

Arquitectura transformer encoder de Whisper-Base (unos 74 millones de parámetros), con entrada de audio a 16 kHz mono y salida de clasificación en tres clases. El repositorio es de tamaño mínimo (0,0 GB según Hugging Face, pesos en safetensors) y está pensado para integrarse mediante el paquete `childvox-release`, no mediante el pipeline estándar de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Whisper-Base) con cabeza de clasificación |
| Parametros totales | no disponible (Whisper-Base tiene aproximadamente 74 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 segundos de audio (entrada recortada; el modelo base admite 15 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingüe (según metadatos); el corpus de entrenamiento es inglés no nativo |
| Licencia | OpenRAIL |
| Formato de pesos | safetensors (librería transformers, con mixins de PyTorch) |

## Arquitectura y entrenamiento
El modelo parte del encoder de `openai/whisper-base`, un transformer con atención completa sobre espectrogramas mel, y sustituye la cabeza de transcripción por una cabeza de clasificación de tres clases. La entrada se procesa a 16 kHz, mono, con recorte a 10 segundos (160 000 muestras), aunque la arquitectura base admite 15 segundos. La salida incluye logits y embeddings cuando se invoca con `return_feature=True`, lo que permite reutilizar representaciones para tareas posteriores.

El ajuste fino se realiza sobre SpeechOcean762, un corpus de inglés no nativo con anotaciones de calidad de pronunciación y prosodia, con mitades de hablantes infantiles y adultos. Las etiquetas de prosodia se agrupan a partir de las puntuaciones originales: "Poor intonation" para puntuaciones menores o iguales a 6, "Nearly correct intonation" para 7-8 y "Correct intonation" para mayores que 8. El autor publica cinco folds independientes, lo que sugiere una validación cruzada de 5 pliegues; no se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO, algo esperable en una tarea de clasificación supervisada.

## Capacidades
- Clasificación de calidad prosódica en tres clases (entonación pobre, casi correcta y correcta) a partir de audio de 10 segundos.
- Extracción de embeddings del encoder Whisper para reutilización en tareas posteriores (por ejemplo, análisis o clustering de habla infantil).
- Procesamiento de habla infantil y adulta, dado que el corpus de entrenamiento contiene ambas mitades.
- Entrada de audio multilingüe potencial (el modelo base es multilingüe), aunque el ajuste se realizó sobre inglés no nativo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso
- Investigación en evaluación automática de pronunciación infantil: el modelo clasifica la entonación de grabaciones de 10 segundos y permite comparar sistemas de evaluación de prosodia en estudios académicos.
- Benchmarking de modelos de audio para habla infantil: al formar parte de ChildVox, se usa como referencia para medir cuánto entienden otros modelos del habla de niños.
- Herramientas de apoyo a logopedas (con supervisión humana): puede priorizar grabaciones con entonación pobre para revisión experta, nunca como diagnóstico.
- Análisis de corpus de habla infantil: extraer embeddings y etiquetas de prosodia para segmentar y estudiar grandes colecciones de grabaciones.
- Docencia e investigación en procesamiento del habla: ejemplo reproducible de ajuste fino de Whisper para clasificación con validación cruzada de 5 folds.
- Desarrollo de aplicaciones educativas de idiomas para niños: retroalimentación no clínica sobre entonación, siempre con consentimiento y cumplimiento normativo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card declara métricas F1 y accuracy, pero no incluye valores numéricos.

## Requisitos de hardware
- VRAM estimada para inferencia: menos de 1 GB en FP32 para Whisper-Base (aproximadamente 74 M de parámetros); en la práctica, 1-2 GB con overhead de PyTorch.
- GPU recomendadas: cualquier GPU con al menos 4 GB, incluidas GTX 1650, RTX 3060, RTX 4090, A100 y H100; también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: el paquete `childvox-release` con `WhisperWrapper.from_pretrained`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI al ser un clasificador con cabeza personalizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se han identificado en la información proporcionada modelos comparables de clasificación de prosodia infantil con la misma tarea y corpus.

## Limitaciones y advertencias
- Uso clínico o diagnóstico explícitamente fuera de alcance: no debe emplearse para cribado de trastornos del desarrollo o del lenguaje.
- Evaluación individual sin revisión de un experto humano desaconsejada por el autor.
- Prohibido el uso comercial según la model card ("No commercial use"), pese a la licencia OpenRAIL.
- Prohibidos la vigilancia y cualquier aplicación invasiva de la privacidad.
- Datos de habla infantil altamente sensibles: se requiere consentimiento de las familias y aprobación de un comité de ética o IRB.
- Entrada limitada a 10 segundos a 16 kHz mono; grabaciones más largas deben recortarse.
- Entrenado sobre inglés no nativo de SpeechOcean762, por lo que el rendimiento en otros idiomas no está validado.
- Riesgo de sesgo por la composición demográfica del corpus y por la agrupación de etiquetas en tres clases.
- Al ser un clasificador, no genera texto y no puede explicar sus decisiones.

## Enlaces
- Hugging Face: https://huggingface.co/tiantiaf/childvox-speechocean762-prosody-whisper-base
- Repositorio GitHub: https://github.com/tiantiaf0627/childvox-release
- Paper ChildVox (arXiv): https://arxiv.org/abs/2605.29257
- Paper SpeechOcean762 (Interspeech 2021): https://doi.org/10.21437/Interspeech.2021-1259
- Modelo base: https://huggingface.co/openai/whisper-base
