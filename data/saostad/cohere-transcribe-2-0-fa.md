# saostad/cohere-transcribe-2.0-fa

## Resumen

`saostad/cohere-transcribe-2.0-fa` es un ajuste fino (fine-tune) en persa (farsi) del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0`, publicado por el usuario saostad. El modelo base combina un codificador FastConformer con un decodificador Transformer y se distribuye bajo licencia Apache 2.0. El fine-tune convierte un modelo originalmente multilingüe (14 idiomas) en un sistema especializado exclusivamente en transcripción de persa.

El problema que resuelve es concreto: el modelo base obtiene tasas de error de palabra (WER) superiores al 100 % en persa, lo que lo hace inutilizable en ese idioma. Tras el ajuste fino con unas 134,2 horas de audio persa transcrito por humanos (más de 3.900 hablantes), el WER normalizado baja al 6,59 % en el conjunto Neyshekar y al 15,17 % en Common Voice 26, lo que lo sitúa como una opción práctica para transcripción en persa.

El modelo tiene 2.147 millones de parámetros (unos 2,15 B), un repositorio de 4,3 GB en formato safetensors y se integra en la librería `transformers` mediante la arquitectura `cohere_asr_v2`. Es relevante ahora porque demuestra que un fine-tune ligero sobre un modelo abierto con licencia permisiva puede llevar un ASR de calidad prácticamente nula en un idioma a un rendimiento competitivo, sin necesidad de redimensionar embeddings ni reentrenar el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) + Transformer (decodificador), tipo `cohere_asr_v2` |
| Parametros totales | 2.147.268.983 (~2,15 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por fragmentos; el chunking automático de audio largo se gestiona vía `language=None`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | persa (farsi, `fa`) únicamente; los 14 idiomas del modelo base no se conservan |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: un codificador FastConformer, variante de Conformer optimizada para secuencias de audio largas con atención por bloques, acoplado a un decodificador Transformer autorregresivo. El tokenizador original se mantiene intacto: el vocabulario ya incluía el token preasignado `<|fa|>` y un mecanismo de fallback por bytes UTF-8, de modo que no fue necesario redimensionar la matriz de embeddings. Se conserva además una cabeza separada de alineación de palabras (`alignment_head`), que quedó congelada durante el entrenamiento.

El ajuste fino se realizó sobre aproximadamente 134,2 horas de audio persa limpio y transcrito por humanos, procedente de dos fuentes: el corpus `shekar-ai/Neyshekar` (licencia CC0-1.0, persa nativo formal e informal, con particiones disjuntas por hablante) y `pymmdrza/Common-Voice-Speech-26.0-Persian-Clean` (Mozilla Common Voice v26.0 limpiado). El conjunto abarca más de 3.900 hablantes. El modelo se entrenó con doble prompt: tanto con `language=None` (token `<|unklang|>`, que activa el chunking automático de audio largo en `transformers`) como con `language="fa"` (token `<|fa|>`). No se documenta en la información disponible el uso de RLHF, DPO ni datos sintéticos.

## Capacidades

- Transcripción de voz a texto en persa (farsi) con alta fidelidad, incluyendo puntuación y espaciado razonables.
- Manejo de audio largo mediante chunking automático cuando se usa `language=None`.
- Soporte de prompt explícito de idioma (`language="fa"`) para clips de hasta 35 segundos.
- Procesamiento de habla formal e informal nativa persa (según la composición del corpus Neyshekar).
- Compatibilidad con el pipeline `automatic-speech-recognition` de `transformers` y con endpoints compatibles.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá de la transcripción ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingüe: limitada al persa; el fine-tune no retiene los 14 idiomas del modelo base.

## Casos de uso

- Transcripción de reuniones y entrevistas en persa: el modelo gestiona audio largo mediante el chunking automático de `transformers` con `language=None`, lo que permite procesar grabaciones de decenas de minutos sin segmentación manual.
- Subtitulado automático de vídeo en persa: con un WER normalizado del 6,59 % en habla nativa (Neyshekar), la salida es suficientemente limpia para generar subtítulos que requieran solo revisión ligera.
- Atención al cliente y centros de llamadas: transcripción de llamadas en persa para análisis de calidad, búsqueda de texto completo y generación de actas, aprovechando el bajo CER (2,00 %) que preserva la ortografía de términos clave.
- Archivado y digitalización de contenido audiovisual: conversión de archivos de audio históricos o de radio a texto indexable, dado que el modelo tolera habla formal e informal.
- Investigación lingüística y sociolingüística: generación de corpus transcritos a partir de grabaciones de campo con múltiples hablantes (el corpus de entrenamiento cubre más de 3.900 hablantes).
- Integración en aplicaciones de accesibilidad: dictado y transcripción en tiempo real para usuarios persa-hablantes, desplegable con `transformers` y `device_map="auto"`.
- Preprocesado para pipelines de NLP en persa: la transcripción sirve como entrada para resumen, traducción o análisis de sentimiento en sistemas que operan sobre audio.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados, `verified: false`):

| Conjunto (split test) | Prompt | WER norm. base | WER norm. fine-tune | CER norm. fine-tune | WER bruto fine-tune |
|---|---|---|---|---|---|
| Neyshekar (speaker-disjoint) | auto | 105,64 % | 6,59 % | 2,00 % | 30,11 % |
| Neyshekar (speaker-disjoint) | fa | 106,00 % | 6,57 % | 1,98 % | 30,09 % |
| Common Voice 26 Persian Clean | auto | 107,00 % | 15,17 % | 3,72 % | 18,35 % |
| Common Voice 26 Persian Clean | fa | 114,08 % | 15,17 % | 3,72 % | 18,39 % |

La diferencia entre WER bruto y normalizado (por ejemplo, 30,11 % frente a 6,59 % en Neyshekar) indica que la normalización elimina diferencias de espaciado y puntuación, lo que sugiere que el modelo tiende a omitir o alterar espacios en compuestos persas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión nativa (fp16/bf16) los 2,15 B parámetros ocupan aproximadamente 4,3 GB de pesos; con activaciones y buffers de audio, se recomienda entre 6 y 8 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegue de alta concurrencia; RTX 4090, RTX 3090 o RTX A6000 para uso individual o por lotes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 y superiores) usando fp16/bf16.
- Opciones de despliegue: `transformers` (requiere versión de `main` o la release que incluya `cohere_asr_v2`, Python 3.11+), endpoints compatibles de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER persa (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saostad/cohere-transcribe-2.0-fa | ~2,15 B | solo `fa` | 6,59 % (Neyshekar) / 15,17 % (CV26) | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 (base) | ~2,15 B | 14 idiomas | 105,64 % (Neyshekar) / 107,00 % (CV26) | Apache 2.0 | Hugging Face |
| Whisper large-v3 (referencia de la categoría) | ~1,55 B | multilingüe (incluye `fa`) | no disponible en esta ficha | MIT | Hugging Face / OpenAI |

No se dispone de resultados de benchmarks de Whisper large-v3 en persa dentro de la información proporcionada, por lo que la comparación cuantitativa con alternativas externas queda como no disponible. La comparación más sólida y documentada es frente al modelo base, donde el fine-tune reduce el WER normalizado en más de 90 puntos porcentuales.

## Limitaciones y advertencias

- El modelo solo transcribe persa; no conserva los 14 idiomas del base, por lo que no debe usarse como ASR multilingüe.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados (`verified: false`); conviene validarlos en un conjunto propio antes de producción.
- El WER bruto es notablemente superior al normalizado (30,11 % frente a 6,59 % en Neyshekar), lo que indica errores en espaciado y puntuación que pueden afectar a tareas sensibles al formato exacto.
- Riesgo de alucinación: como todo modelo generativo de secuencias, puede producir texto plausible en segmentos de audio con ruido, silencios o solapamiento de hablantes.
- Sesgos conocidos: no documentados en la información disponible; el corpus de entrenamiento (Neyshekar y Common Voice) condiciona el dominio y el acento cubiertos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- Requiere `transformers` desde `main` (o la release con `cohere_asr_v2`) y Python 3.11+, lo que puede complicar despliegues con versiones fijadas.
- La cabeza de alineación de palabras quedó congelada durante el fine-tune, por lo que los timestamps por palabra pueden no estar calibrados para persa.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saostad/cohere-transcribe-2.0-fa
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Dataset Neyshekar: https://huggingface.co/datasets/shekar-ai/Neyshekar
- Dataset Common Voice 26 Persian Clean: https://huggingface.co/datasets/pymmdrza/Common-Voice-Speech-26.0-Persian-Clean
- Repositorio de `transformers`: https://github.com/huggingface/transformers
