# tie-wan88/whisper-base-vi-accent

## Resumen

whisper-base-vi-accent es un ajuste fino mediante LoRA del modelo de reconocimiento automatico del habla openai/whisper-base, publicado por el usuario tie-wan88 en Hugging Face. El objetivo declarado por el autor es mejorar la transcripcion de prestamos tecnicos (loanwords) en vietnamita, un caso problematico para Whisper porque estos terminos suelen aparecer con grafias y pronunciaciones mixtas entre vietnamita e ingles. El modelo se distribuye bajo licencia MIT y es compatible con la libreria transformers y con endpoints compatibles.

Se trata de un modelo de tamano pequeno (la variante base de Whisper, con alrededor de 74 millones de parametros), disenado para transcripcion de audio a texto. El autor reporta una eval loss de 0,86, pero no publica detalles sobre el conjunto de evaluacion, el numero de pasos de entrenamiento ni la composicion del dataset. No se indican los idiomas soportados de forma explicita ni se han publicado resultados de benchmarks en la informacion disponible.

Su relevancia es limitada y experimental: se trata de un ajuste LoRA de un modelo base pequeno, con cero descargas y cero likes en el momento de la consulta, y con una model card muy escueta. Resulta util como referencia para quienes trabajen en adaptaciones de Whisper a variedades dialectales o a terminologia tecnica en vietnamita, pero no debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ajuste fino con LoRA |
| Parametros totales | no disponible (modelo base Whisper base, ~74 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper base procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a vietnamita segun la model card) |
| Licencia | MIT |
| Formato de pesos | no disponible (compatible con transformers; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-base, un transformer encoder-decoder con atencion estandar disenado para transcripcion de audio. Sobre esta base se aplica un ajuste fino con LoRA (Low-Rank Adaptation), una tecnica de adaptacion eficiente en parametros que congela los pesos originales e introduce matrices de bajo rango entrenables. La model card no especifica el rango de LoRA, las capas adaptadas ni si los adaptadores se fusionaron con los pesos base.

No se dispone de informacion sobre el numero de tokens de audio utilizados, la composicion del dataset, el uso de RLHF o DPO, ni la duracion o el hardware del entrenamiento. El unico dato de entrenamiento publicado es una eval loss de 0,86, sin contexto sobre el conjunto de validacion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Transcripcion de audio a texto (automatic speech recognition) mediante el pipeline de transformers.
- Enfoque especifico en la transcripcion de prestamos tecnicos en vietnamita, segun la model card.
- Compatible con endpoints compatibles (tag endpoints_compatible).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el ajuste parece orientado a vietnamita.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones tecnicas en vietnamita: el modelo puede transcribir audio de reuniones donde aparezcan terminos tecnicos en ingles o prestamos, aunque su tamano base limita la precision frente a variantes mayores de Whisper.
- Subtitulado de contenido educativo: util para generar subtitulos de clases o tutoriales tecnicos en vietnamita, con revision humana posterior dada la falta de benchmarks publicados.
- Prototipado de pipelines ASR: al ser un modelo pequeno y con licencia MIT, sirve para experimentar con pipelines de transcripcion en entornos de desarrollo sin coste de licencia.
- Investigacion en adaptacion LoRA para ASR: sirve como ejemplo de ajuste eficiente de Whisper a variedades dialectales o terminologia especializada.
- Transcripcion de notas de voz en aplicaciones moviles: el tamano reducido del modelo base facilita su despliegue en entornos con recursos limitados, aunque requiere cuantizacion y validacion previa.
- Evaluacion comparativa de prestamos tecnicos: util como punto de partida para medir la mejora en la transcripcion de loanwords frente a Whisper base, siempre que se construya un conjunto de evaluacion propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato reportado es una eval loss de 0,86, sin especificar el conjunto de evaluacion ni la metrica exacta (posiblemente cross-entropy sobre tokens de texto), por lo que no es comparable con resultados publicos de WER en vietnamita.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~74 M de parametros en fp32 se estiman alrededor de 0,3 GB de pesos, y en fp16 alrededor de 0,15 GB, mas el consumo de activaciones y del procesador de audio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU para cargas ligeras.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), endpoints compatibles; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base-vi-accent | ~74 M (base) | ventanas de 30 s | no disponible (vietnamita) | MIT | Hugging Face |
| openai/whisper-base | ~74 M | ventanas de 30 s | multilingue | MIT | Hugging Face |
| openai/whisper-small | ~244 M | ventanas de 30 s | multilingue | MIT | Hugging Face |
| openai/whisper-large-v3 | ~1550 M | ventanas de 30 s | multilingue | MIT | Hugging Face |

La comparativa se limita a variantes de la familia Whisper, ya que no se dispone de datos de rendimiento del modelo ajustado que permitan compararlo con alternativas especializadas en vietnamita. El ajuste LoRA no cambia el numero de parametros del modelo base.

## Limitaciones y advertencias

- Model card muy escueta: no se documentan datos de entrenamiento, conjunto de evaluacion ni hiperparametros de LoRA.
- Sin resultados de benchmarks publicados: no hay evidencia de mejora medible frente a whisper-base en WER.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion por parte de la comunidad.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible que no corresponde al audio, especialmente en silencios o ruido.
- Sesgos conocidos: no documentados; los sesgos del modelo base pueden persistir o amplificarse con el ajuste.
- Limitaciones de idioma: el ajuste parece orientado a vietnamita, pero no se especifican los idiomas soportados ni el alcance dialectal.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Fecha de creacion inusual (2026-12-07): conviene verificar la integridad y procedencia de los pesos antes de usarlos en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tie-wan88/whisper-base-vi-accent
- Modelo base: https://huggingface.co/openai/whisper-base
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
