# Sparkplugx1904/whisperid

## Resumen

whisperid es un ajuste fino (fine-tuning) de openai/whisper-base realizado por el usuario Sparkplugx1904 para reconocimiento automático del habla (ASR) en indonesio, con soporte específico para mezcla de código (code-mixing) indonesio-inglés en el estilo Jaksel, habitual en Yakarta. El modelo parte de la arquitectura encoder-decoder transformer de Whisper y se ha entrenado sobre las particiones train y validated del corpus Mozilla Common Voice en indonesio durante 57 épocas, con una pérdida de validación monitorizada de 3,9083 como mejor valor.

La característica técnica más destacada es la poda del vocabulario a únicamente caracteres latinos (aproximadamente 271 tokens de los 51.865 originales), lo que reduce drásticamente el tamaño de la matriz de embeddings y la cabeza de salida del decoder, y en consecuencia el consumo de memoria y el coste computacional en inferencia. El repositorio ocupa 52,0 GB, lo que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento intermedios además de los pesos finales. Los pesos declarados en los metadatos del Hub suman 46.177.792 parámetros, coherentes con la variante base de Whisper.

Es relevante ahora porque los modelos ASR multilingües genéricos como Whisper tienen un rendimiento desigual en lenguas de recursos medios como el indonesio, y especialmente en fenómenos de code-mixing urbano. Un ajuste fino especializado con vocabulario podado ofrece una alternativa ligera y desplegable en hardware modesto para aplicaciones de transcripción en indonesio, aunque el modelo carece de métricas WER publicadas y de validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | 46.177.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper base procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estándar) |
| Idiomas soportados | indonesio (id) e inglés (en) con code-mixing |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-base: un encoder que procesa espectrogramas log-Mel de 80 canales en ventanas de 30 segundos y un decoder autorregresivo de tipo transformer que genera tokens de texto. Sobre esta base, el ajuste fino aplica una poda del vocabulario a caracteres latinos (unos 271 tokens frente a los 51.865 originales), lo que reduce el tamaño de las capas de embedding y de la proyección de salida. El autor menciona además la posibilidad de podar capas del encoder y del decoder mediante puntuación de importancia basada en similitud coseno, aunque la configuración registrada indica `drop_enc_layers: 0` y `drop_dec_layers: 0`, es decir, no se eliminaron capas.

El entrenamiento se realizó sobre las particiones train y validated de Mozilla Common Voice en indonesio durante 57 épocas, con tasa de aprendizaje 3e-05, weight decay 0,01, batch efectivo objetivo de 256, optimizador AdamW con cosine annealing y warmup, gradient clipping de 1,0, precisión mixta FP16/BF16 (TF32 en Ampere o superior) y SpecAugment con probabilidad 0,05 en tiempo y frecuencia. El mejor valor de pérdida monitorizada fue 3,9083 en la época 53, con paciencia 4 y min_delta 0,003. No se documenta el número total de tokens de audio procesados ni si hubo etapas de RLHF o DPO (no aplicables en un modelo ASR). Las métricas de WER aparecen como "N/A" en todas las épocas registradas.

## Capacidades

- Transcripción de voz a texto en indonesio, incluyendo habla con mezcla de inglés (estilo Jaksel).
- Reconocimiento de voz con vocabulario restringido a caracteres latinos, suficiente para indonesio e inglés escritos en alfabeto latino.
- Inferencia mediante la librería transformers con WhisperForConditionalGeneration y WhisperProcessor.
- Procesamiento de audio a 16 kHz (frecuencia de muestreo estándar de Whisper).
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida ni modo thinking.
- No se documenta traducción entre idiomas ni detección de idioma explícita más allá del ajuste al par indonesio-inglés.

## Casos de uso

- Transcripción de reuniones y llamadas en indonesio: el modelo puede convertir audio de 16 kHz en texto para actas automáticas, aprovechando el ajuste específico al indonesio frente al Whisper base genérico.
- Subtitulado de contenido audiovisual indonesio: generación de subtítulos para vídeos, pódcast o streaming, con la ventaja de que el vocabulario podado reduce el riesgo de caracteres no latinos espurios en la salida.
- Atención al cliente en centros de contacto de Yakarta: transcripción de conversaciones donde los hablantes alternan indonesio e inglés, un fenómeno frecuente en el estilo Jaksel que los modelos genéricos suelen transcribir con errores.
- Análisis de encuestas de voz y feedback de usuarios: conversión de respuestas abiertas grabadas a texto para su posterior procesamiento con NLP en indonesio.
- Sistemas de accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo casi real en aplicaciones de mensajería o videollamada con hablantes indonesios.
- Investigación en ASR de lenguas de recursos medios: el modelo sirve como punto de partida para experimentos de poda de vocabulario y capas, y para comparar el impacto de la poda en el rendimiento de transcripción.
- Pipelines de datos para entrenamiento de modelos de lenguaje en indonesio: transcripción masiva de corpus de audio para construir datasets de texto en indonesio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de métricas de entrenamiento con pérdida de entrenamiento y pérdida monitorizada por época, pero la columna de WER figura como "N/A" en las 57 épocas registradas. El mejor valor de pérdida monitorizada es 3,9083 (época 53) y la pérdida de entrenamiento final es 0,6325 (época 57). No hay comparación con Whisper base ni con otros modelos ASR en indonesio.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 46,2 millones de parámetros en FP32, los pesos ocupan aproximadamente 185 MB; en FP16, unos 92 MB. Con el vocabulario podado, la memoria de activaciones y la matriz de salida son menores que en Whisper base estándar, por lo que la inferencia completa cabe holgadamente en menos de 1 GB de VRAM en FP16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU. Para lotes grandes o despliegue en servidor, A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU con latencia aceptable para audio corto.
- Opciones de despliegue: transformers (referencia de la model card), y en principio cualquier runtime compatible con Whisper como faster-whisper, whisper.cpp o contenedores de inferencia ASR; no se documenta compatibilidad explícita con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones de latencia ni de RTF (real-time factor) en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisperid (este modelo) | 46,2 M | Ventanas de 30 s (Whisper base) | indonesio + inglés (code-mixing) | MIT | Hugging Face, 364 descargas |
| openai/whisper-base | 74 M (sin podar) | Ventanas de 30 s | Multilingüe (99 idiomas) | MIT | Hugging Face, ampliamente usado |
| openai/whisper-small | 244 M | Ventanas de 30 s | Multilingüe (99 idiomas) | MIT | Hugging Face |
| whisper-large-v3 | 1.550 M | Ventanas de 30 s | Multilingüe (99 idiomas) | MIT | Hugging Face |

La comparativa se basa únicamente en datos públicos de los modelos de referencia; no hay métricas de WER de whisperid que permitan comparar rendimiento real. La ventaja de whisperid es su menor tamaño efectivo gracias a la poda del vocabulario y su especialización en indonesio con code-mixing; su desventaja es la falta de benchmarks publicados y la ausencia de soporte multilingüe más allá del par indonesio-inglés.

## Limitaciones y advertencias

- No se han publicado métricas de WER ni evaluaciones independientes; el rendimiento real en transcripción es desconocido y no puede asumirse superior al de Whisper base sin evidencia.
- El vocabulario está podado a caracteres latinos, por lo que el modelo no puede generar texto en otros alfabetos (árabe, cirílico, CJK, etc.) ni transcribir audio en idiomas que requieran esos caracteres.
- Aunque la model card declara soporte de code-mixing indonesio-inglés, no hay evaluación cuantitativa de la calidad en ese escenario.
- El entrenamiento se limita a Mozilla Common Voice en indonesio, un corpus con dominio y condiciones acústicas acotadas; el rendimiento puede degradarse en audio con ruido, acentos regionales no representados o vocabulario técnico.
- Riesgo de alucinación típico de los modelos Whisper en segmentos de silencio o audio de baja calidad, con posibles repeticiones o transcripciones inventadas.
- El repositorio ocupa 52,0 GB pese a que los pesos finales son de unos 185 MB en FP32, lo que sugiere la presencia de checkpoints intermedios; conviene revisar qué archivos se descargan antes de desplegar.
- La licencia MIT permite uso comercial y de investigación, pero el modelo deriva de openai/whisper-base, cuya licencia también es MIT; no hay restricciones adicionales documentadas.
- La fecha de creación y actualización del repositorio (diciembre de 2026) y el bajo número de descargas (364) y likes (0) indican que el modelo no cuenta con validación comunitaria significativa.
- No se documenta el pipeline de la tarea en el Hub ("no disponible"), lo que puede complicar el uso directo con la API de inferencia de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sparkplugx1904/whisperid
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
- Mozilla Common Voice: https://commonvoice.mozilla.org/
- Modelo base openai/whisper-base: https://huggingface.co/openai/whisper-base
