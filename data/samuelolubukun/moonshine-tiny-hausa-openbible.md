# samuelolubukun/moonshine-tiny-hausa-openbible

## Resumen

Moonshine-tiny-hausa-openbible es un ajuste fino del modelo de reconocimiento automatico del habla UsefulSensors/moonshine-tiny (aproximadamente 27 millones de parametros) adaptado al idioma hausa. Lo desarrolla el usuario samuelolubukun y resuelve un problema concreto: la mayoria de los sistemas ASR estan optimizados para ingles y otras lenguas mayoritarias, dejando desatendidas lenguas africanas con ortografias complejas como el hausa, que emplea consonantes glotales y eyectivas representadas con caracteres especiales (ɓ, ɗ, ƙ, ƴ).

El modelo parte de la arquitectura encoder-decoder de Moonshine, disenada para ser eficiente en dispositivos de bajos recursos, y la especializa mediante un ajuste fino sobre el corpus multilingual-tts/open-bible en su configuracion hausa, con unas 30.600 grabaciones de audio de estudio a 16 kHz. Ademas de los pesos, el repositorio incluye un vocabulario ampliado con nueve tokens especificos para la ortografia hausa y evaluaciones sobre un conjunto de test reservado.

Su relevancia actual radica en que demuestra que es posible adaptar modelos ASR muy pequenos (27M de parametros) a lenguas de bajos recursos con resultados razonables: un WER del 27,09 % sobre texto normalizado y un CER del 10,23 % en su conjunto de evaluacion, con cero alucinaciones de cita. Es un ejemplo de ajuste fino asequible (entrenado en una sola GPU A10G) para comunidades linguisticas desatendidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Moonshine) |
| Parametros totales | 27.095.616 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | hausa (ha) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura encoder-decoder de Moonshine, un transformer disenado por Useful Sensors para reconocimiento del habla con un coste computacional reducido en comparacion con Whisper. El ajuste fino se realizo sobre el checkpoint UsefulSensors/moonshine-tiny, ampliando el tokenizador con nueve tokens adicionales para las consonantes hausa con gancho (ɓ, ɗ, ƙ, ƴ en minuscula y mayuscula) y un token de idioma (<|ha|>).

El entrenamiento se llevo a cabo sobre 30.676 segmentos WAV preprocesados a 16 kHz del dataset multilingual-tts/open-bible (configuracion hausa), durante 5.000 pasos (aproximadamente 2,92 epocas), con batch efectivo de 16 (8 x 2 de acumulacion de gradiente), learning rate de 5e-5 con warmup lineal de 100 pasos y precision mixta FP16. Todo el proceso se ejecuto en una unica NVIDIA A10G de 24 GB. La perdida de entrenamiento descendio de 2,1450 en el paso 0 a 0,3012 en el paso 5.000, sin senales de sobreajuste segun el autor. No se menciona el uso de RLHF ni DPO; se trata de un ajuste fino supervisado convencional.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hausa sobre audio mono a 16 kHz.
- Transcripcion de habla continua con distincion de consonantes glotales y eyectivas propias de la ortografia hausa (ɓ, ɗ, ƙ, ƴ).
- Manejo de nombres propios y terminos poco frecuentes en el dominio biblico (por ejemplo, «filistiyawa»).
- Generacion de transcripciones con puntuacion y mayusculas en modo verbatim, o normalizadas en modo estandarizado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada exclusivamente al hausa.
- No dispone de modo thinking, vision ni audio generativo; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de sermonones y material religioso: el ajuste se realizo sobre el corpus open-bible en hausa, por lo que es especialmente adecuado para transcribir audio de contenido biblico y eclesiastico con vocabulario y estilo similares.
- Subtitulado automatico de contenido audiovisual en hausa: el modelo puede generar transcripciones con marcas de tiempo integradas en pipelines de postproduccion, gracias a su bajo coste computacional.
- Archivado y busqueda de audio en hausa: convertir grabaciones historicas o de campo en texto indexable para su consulta posterior, con un CER del 10,23 % sobre texto normalizado.
- Asistentes de voz para dispositivos de bajos recursos: con 27M de parametros, el modelo puede ejecutarse en hardware modesto para comandos de voz o dictado en hausa.
- Investigacion linguistica y documentacion de lenguas africanas: permite generar transcripciones de corpus orales en hausa para analisis fonetico y lexico, con soporte explicito de la ortografia con gancho.
- Educacion y alfabetizacion: transcripcion de lecciones orales o materiales didacticos en hausa para su reutilizacion en plataformas de aprendizaje.
- Evaluacion de calidad de ASR en lenguas de bajos recursos: sirve como referencia o baseline para comparar futuros ajustes finos de modelos ASR en hausa.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 muestras de test reservadas (hablantes y capitulos no vistos), con beam search (num_beams=4, repetition_penalty=1.3, no_repeat_ngram_size=3):

| Metrica | Texto verbatim | Texto normalizado |
|---|---|---|
| Word Error Rate (WER) | 36,88 % | 27,09 % |
| Character Error Rate (CER) | 13,33 % | 10,23 % |
| Alucinaciones de cita | 0 % | 0 % |

No se han publicado comparaciones con otros modelos ASR en hausa en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16, dado el tamano del modelo (27M de parametros, repositorio de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una NVIDIA A10G de 24 GB, pero la inferencia es mucho mas ligera.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: Transformers (pipeline automatic-speech-recognition), integracion en pipelines de Hugging Face; no se documentan variantes para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | WER (normalizado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonshine-tiny-hausa-openbible | 27M | hausa | 27,09 % | cc-by-nc-sa-4.0 | Hugging Face |
| UsefulSensors/moonshine-tiny (base) | ~27M | ingles | no disponible | no disponible en la informacion | Hugging Face |
| Whisper small (referencia) | 244M | multilingue | no disponible para hausa en la informacion | MIT (segun conocimiento general) | Hugging Face / OpenAI |

No se dispone de datos de benchmarks de modelos alternativos especificos para hausa en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- El modelo solo soporta hausa; no es multilingue y fallara en otros idiomas.
- El WER del 27,09 % sobre texto normalizado indica que aproximadamente una de cada cuatro palabras puede contener errores, lo que limita su uso en produccion sin revision humana.
- El conjunto de evaluacion es pequeno (100 muestras) y proviene del mismo dominio (open-bible), por lo que el rendimiento fuera de ese dominio puede degradarse.
- La licencia cc-by-nc-sa-4.0 prohibe el uso comercial y exige compartir las obras derivadas bajo la misma licencia.
- Riesgo de alucinacion: aunque el autor reporta 0 % de alucinaciones de cita en su evaluacion, otros tipos de error (compounding en fronteras de palabras rapidas) aparecen en las muestras cualitativas.
- Sesgos potenciales derivados del corpus de entrenamiento (texto biblico), que puede no representar el hausa coloquial contemporaneo.
- No se documentan limitaciones de longitud de contexto ni de duracion maxima de audio.
- El modelo tiene muy pocas descargas (21) y no cuenta con validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuelolubukun/moonshine-tiny-hausa-openbible
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/multilingual-tts/open-bible
