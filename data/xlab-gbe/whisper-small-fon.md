# xlab-gbe/whisper-small-fon

## Resumen

Whisper-small-fon es un modelo de reconocimiento automático del habla (ASR) para el idioma fon (también llamado fongbe), una lengua gbe hablada principalmente en Benín. Lo desarrolla el usuario xlab-gbe mediante un ajuste fino (fine-tuning) del modelo abierto openai/whisper-small, que cuenta con 241,7 millones de parámetros. El modelo transcribe audio mono a 16 kHz y devuelve texto en fon con marcas tonales, en minúsculas y sin puntuación.

El problema que aborda es la escasez de herramientas ASR para lenguas de bajos recursos como el fon, que no dispone de token de idioma propio en Whisper. Para resolverlo, el autor entrena el modelo usando el token de francés, que debe mantenerse en la inferencia. Una innovación destacable es la incorporación de ruido de fondo simulado (babble) durante el entrenamiento, lo que mejora la robustez cuando hay otras personas hablando cerca del micrófono, sin degradar el rendimiento en audio limpio.

El modelo se publica bajo licencia CC BY-SA 4.0, forma parte de un conjunto de modelos fon/francés (reconocimiento y traducción) y su artículo científico está en preparación. Es relevante ahora porque ofrece una base reproducible y documentada para ASR en fon, con evaluación en conjuntos independientes (JML y ALFFA) y con semillas múltiples para estimar la variabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parámetros totales | 241.734.912 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 s de audio por utterance |
| Tipos de cuantización | no disponible |
| Idiomas soportados | fon (entrenado con el token de francés) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (repo de 1.0 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de openai/whisper-small, un transformer encoder-decoder con 242 M de parámetros diseñado para ASR. La entrada es audio mono a 16 kHz de hasta 30 segundos por utterance, y la salida es texto en fon con marcas tonales. El entrenamiento utiliza el conjunto de datos JaimeMaLangue/JML-fon-speech-v1 (CC BY-SA 4.0).

Durante el entrenamiento se añadió ruido de fondo simulado (babble) mezclando otros hablantes del mismo conjunto, lo que reduce el CER en 4,0 puntos de media a 10 dB de babble (p < 0,01 por hablantes en cada semilla) sin pérdida en audio limpio. La decodificación es greedy (num_beams=1, do_sample=False) con un mecanismo de protección contra bucles (loop_guard.json) que limita el número de tokens nuevos a ceil(16,99 × segundos) + 10 y recorta grupos de 1 a 4 palabras repetidos más de 4 veces. El checkpoint publicado corresponde a la semilla 1 de entrenamiento; las semillas 2 y 3 muestran la dispersión.

## Capacidades

- Reconocimiento automático del habla en fon con marcas tonales.
- Transcripción de audio mono a 16 kHz de hasta 30 s por utterance.
- Robustez ante ruido de fondo tipo babble (otras voces cercanas al micrófono).
- Salida en minúsculas y sin puntuación.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingüe: solo fon (con token de francés en la inferencia).
- No dispone de modo thinking, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de entrevistas y grabaciones de campo en fon: el modelo procesa utterances de hasta 30 s y devuelve texto con tonos, adecuado para documentación lingüística.
- Subtitulado de contenido audiovisual en fon: cortando el audio en segmentos de 30 s, se pueden generar subtítulos con marcas tonales para vídeos educativos o divulgativos.
- Investigación lingüística y corpus: permite transcribir grandes volúmenes de audio de habla leída para construir corpus anotados, con un CER limpio de 6,72 % en el conjunto JML.
- Aplicaciones de accesibilidad: conversión de voz a texto para hablantes de fon en entornos con ruido moderado, gracias al entrenamiento con babble (CER de 9,95 % a 10 dB).
- Integración en pipelines de ASR con Hugging Face Transformers: el modelo es compatible con endpoints y puede desplegarse con la librería transformers para servicios de transcripción.
- Evaluación comparativa de recetas de entrenamiento: sirve como referencia reproducible (semillas 1/2/3) para investigar robustez al ruido en lenguas de bajos recursos.
- Preprocesamiento para traducción fon-francés: combinado con xlab-gbe/nllb-fon-fr-1.3b, permite construir un pipeline de transcripción y traducción.

## Benchmarks y rendimiento

CER (%) con tonos salvo indicación; menor es mejor. Conjuntos de test no usados en entrenamiento.

| Test | Condición | CER | Semillas 1/2/3 |
|---|---|---|---|
| JML held-out (876 utterances, 11 hablantes) | limpio | 6,72 | |
| mismo | babble 10 dB | 9,95 | |
| mismo | babble 5 dB | 14,33 | |
| JML muestra (X19, frases más difíciles) | limpio | 9,81 | 9,81 / 10,38 / 9,94 |
| ALFFA Fongbe test (sin tonos en referencias) | limpio, sin tonos | 10,97 | 10,97 / 11,12 / 10,90 |

WER con tonos en JML held-out limpio: 15,45. WER en ALFFA sin tonos: 33,10. Frente a la misma receta sin entrenamiento con babble, el CER a 10 dB baja 4,0 puntos de media en 3 semillas (p < 0,01). En ALFFA el modelo está a la par de su modelo anterior y de kanbior (11,07), y por detrás de finanfa-asr-v6 (8,58), cuyos datos de entrenamiento no están documentados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 242 M de parámetros en fp32 ocupa aproximadamente 1 GB de pesos, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; A100, H100, RTX 4090 y similares son más que suficientes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: transformers (WhisperForConditionalGeneration), endpoints compatibles de Hugging Face; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: aproximadamente 4 a 6 s por utterance en una CPU compartida de 4 núcleos; mucho más rápido en GPU (sin cifras concretas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (ALFFA, sin tonos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-fon (este) | 241,7 M | 30 s | 10,97 | CC BY-SA 4.0 | Hugging Face |
| kanbior | no disponible | no disponible | 11,07 | no disponible | no disponible |
| finanfa-asr-v6 | no disponible | no disponible | 8,58 | no disponible | no disponible |
| openai/whisper-small (base) | 242 M | 30 s | no disponible (sin ajuste en fon) | MIT (modelo base) | Hugging Face |

## Limitaciones y advertencias

- Entrenado con habla leída; el habla espontánea, grabaciones de mercado o teléfono, acentos y condiciones alejadas de los datos de entrenamiento producen tasas de error claramente mayores (sin tonos, el CER en ALFFA es aproximadamente el doble que en JML).
- Las marcas tonales son la fuente de error más frecuente, seguidas de los límites entre palabras.
- Números, precios y fechas no se evaluaron por separado.
- Procesa una utterance de hasta 30 s; el audio más largo debe cortarse previamente.
- Riesgo de bucles de repetición en Whisper, mitigado parcialmente por el loop_guard, que en audio limpio no cambió ninguna salida en las pruebas del autor.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige compartir las obras derivadas bajo la misma licencia y atribuir; conviene revisar las obligaciones antes de producción.
- No hay token de idioma fon; debe usarse el token de francés, lo que puede condicionar integraciones.
- No se documentan sesgos específicos más allá de los derivados de los datos de entrenamiento (habla leída y hablantes del conjunto JML).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xlab-gbe/whisper-small-fon
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/JaimeMaLangue/JML-fon-speech-v1
- Traductor asociado: https://huggingface.co/xlab-gbe/nllb-fon-fr-1.3b
