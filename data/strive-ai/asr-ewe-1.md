# Strive-ai/asr-ewe-1

## Resumen

Strive-ai/asr-ewe-1 es un modelo de reconocimiento automático del habla (ASR) especializado en la lengua ewe, desarrollado por Strive-ai y publicado en Hugging Face bajo licencia CC BY 4.0. Deriva de la arquitectura Whisper Small y se ha entrenado sobre el corpus WAXAL, un conjunto de datos de habla espontánea en ewe, con el objetivo de cubrir una lengua africana de bajos recursos que prácticamente carece de sistemas ASR de calidad.

El modelo cuenta con 241.734.912 parámetros y unos pesos de 3,9 GB en el repositorio (formato safetensors). Es un fine-tuning de un modelo Whisper Small, por lo que hereda la cabecera de encoder-decoder sobre espectrogramas log-mel y un tokenizador multilingüe, aunque su uso previsto se restringe a la transcripción de ewe.

Su relevancia actual radica en que ofrece una alternativa abierta y entrenada específicamente para una lengua africana de bajos recursos, con métricas de error publicadas sobre el conjunto de test de WAXAL (WER 32,3 %, CER 10,6 %). La disponibilidad de pesos en safetensors y la compatibilidad con `transformers` facilitan su integración en pipelines de ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (encoder-decoder transformer sobre log-mel) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Small usa 30 s de audio y 448 tokens de texto; no se detalla en la ficha) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; sin versiones GGUF publicadas) |
| Idiomas soportados | ewe (único idioma declarado en la model card) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (+ tokenizer.json, config.json, generation_config.json, preprocessor_config.json) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper Small: un encoder que procesa espectrogramas log-mel del audio y un decoder autoregresivo que genera tokens de texto. El número de parámetros declarado en el Hub (241,7 M) corresponde al tamaño típico de Whisper Small. La model card no detalla la configuración interna (número de capas, cabezas de atención, dimensiones) ni innovaciones técnicas adicionales; se confirma únicamente el uso de safetensors como formato de pesos.

Sobre el entrenamiento, la información disponible indica que se ha realizado un fine-tuning sobre el dataset WAXAL, descrito en la model card como un corpus de habla espontánea en ewe. No se publican datos sobre número de tokens de audio, composición del dataset, número de horas, hiperparámetros ni si se aplicó RLHF/DPO. El repositorio incluye `training_args.bin` y un directorio `last-checkpoint/`, lo que indica que el artefacto de entrenamiento se conserva, aunque no se exponen los detalles numéricos. No se mencionan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Reconocimiento automático del habla en lengua ewe (`automatic-speech-recognition` en el pipeline del Hub).
- Transcripción de audio a texto mediante el pipeline de `transformers` (`pipeline("automatic-speech-recognition", ...)`), con uso tanto local como desde el Hub.
- Soporte de entrada de audio procesada por el processor de Whisper (preprocessor_config.json y processor_config.json incluidos).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada adicional.
- No se documenta una capacidad de "thinking mode" ni etiquetas think.
- Capacidad multilingüe limitada al ewe; el tag de idioma y la model card solo declaran `ewe`.

## Casos de uso

- Transcripción de informes y notas de voz en ewe: el modelo puede pasar audio grabado a texto mediante `pipeline` de `transformers`, útil para digitalizar contenido oral de comunidades ewe.
- Subtitulado y accesibilidad de vídeo y radio en ewe: generación de transcripciones para contenido audiovisual en una lengua con escasos recursos tecnológicos, con WER del 32,3 % sobre el test de WAXAL como referencia de precisión.
- Archivo y documentación lingüística: entrada en un pipeline de preservación de lenguas, convirtiendo grabaciones de campo de habla espontánea en texto procesable para corpus.
- Asistentes de voz y atención ciudadana en ewe: integración en interfaces habladas para servicios locales en regiones donde se habla ewe, teniendo en cuenta el error todavía elevado.
- Generación de datos etiquetados para otros modelos: transcripción de audio en ewe para crear datasets de entrenamiento de modelos de mayor calidad o de traducción.
- Automatización de actas y reuniones: transcripción de reuniones o entrevistas en ewe, combinada posteriormente con extracción de información mediante otro modelo de texto.
- Investigación en ASR de bajos recursos: uso como línea base reproducible para comparar métodos de adaptación, fine-tuning o destilación en lenguas africanas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de WAXAL:

| Metrica | Score |
|---|---|
| WER | 32.3 % |
| CER | 10.6 % |

No se han publicado comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2,5-3 GB considerando ~242 M de parámetros más buffers de inferencia. En fp16/bf16 o cuantización a 8 bits, el peso baja a ~0,5 GB y ~0,25 GB respectivamente, por lo que el modelo cabe en la mayoría de GPUs consumer.
- GPUs recomendadas: RTX 3060/4060, RTX 4090, A100, H100; cualquier GPU con al menos 4 GB de VRAM puede ejecutarlo en fp16 sin problema.
- Compatible con GPU consumer de gama media y también con CPU; no requiere hardware de datacenter.
- Opciones de despliegue: pipeline de `transformers` (documentado en la model card) y servidores tipo TGI o vLLM que soporten Whisper; para llama.cpp/Ollama no hay conversión GGUF publicada en el repo.
- Latencia y throughput estimados: no disponibles. Dado el tamaño de Whisper Small y la ventana de 30 s de audio, se espera latencia de fracciones de segundo en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strive-ai/asr-ewe-1 | 241,7 M | 30 s (Whisper Small) | WER 32,3 %, CER 10,6 % (test WAXAL) | CC BY 4.0 | Hugging Face |
| Whisper Small original (OpenAI) | 241,7 M | 30 s | No disponible (idioma ewe no es el foco principal) | MIT / Apache 2.0 (según variante) | Hugging Face / OpenAI |
| Otros modelos ASR en ewe | no disponible | no disponible | no disponible | no disponible | no disponible |

Los comparables concretos en ewe no están disponibles en la información proporcionada, por lo que la comparativa cuantitativa no puede completarse. El modelo base Whisper Small es el referente arquitectónico directo.

## Limitaciones y advertencias

- WER del 32,3 % sobre el test de WAXAL: la tasa de error en palabras es elevada, lo que limita su uso en aplicaciones donde se exija alta precisión sin revisión humana.
- Contexto y dominio limitados: entrenado sobre un único dataset (WAXAL) de habla espontánea en ewe; puede degradar en acentos, ruido, dominios técnicos o audio no representativo del corpus.
- Idioma único: no se declara soporte para otras lenguas, aunque la arquitectura Whisper Small es multilingüe en origen. El fine-tuning específico para ewe puede haber degradado la transcripción de otros idiomas.
- Riesgo de alucinación: como modelo Whisper, puede generar texto inexistente o repetir frases en segmentos con silencio, ruido o ininteligibles. No se documentan mecanismos de mitigación.
- Sesgos: no se documentan análisis de sesgo demográfico ni de grabaciones; la calidad puede variar entre hablantes y acentos.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución y no hay garantía explícita; conviene verificar si hay restricciones derivadas del dataset WAXAL o del modelo base Whisper Small.
- No hay versiones cuantizadas (GGUF, ONNX, etc.) ni resultados en CPU o despliegues de producción declarados; el repo incluye `training_args.bin` y `last-checkpoint/`, artefactos que conviene revisar antes de ponerlo en producción.
- Descargas: 0 y 1 "like" en el Hub; no hay evidencia de validación externa ni de adopción comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Strive-ai/asr-ewe-1
- Dataset citado (WAXAL): https://huggingface.co/datasets?search=WAXAL (no se enlaza una URL concreta en la model card)
- Whitepaper de Whisper (modelo base): https://arxiv.org/abs/2212.04356
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
