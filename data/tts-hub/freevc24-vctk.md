# tts-hub/freevc24-vctk

## Resumen

FreeVC24-VCTK es un modelo de conversion de voz (voice conversion) entrenado sobre el conjunto de datos VCTK y publicado en formato compatible con Coqui TTS. Convierte una grabacion de voz de un hablante origen en la misma locucion pero con la identidad vocal de un hablante objetivo, manteniendo el contenido linguistico y la prosodia. El modelo original fue desarrollado por OlaWod y presentado en el articulo "FreeVC: Towards High-Quality Text-Free One-Shot Voice Conversion" (arXiv:2210.15418).

Esta variante concreta, alojada en el repositorio `tts-hub/freevc24-vctk`, es una conversion del checkpoint oficial de Coqui TTS v0.13.0 con un cambio relevante: se han eliminado los pesos congelados de WavLM-Large del checkpoint principal, de modo que Coqui TTS los carga por separado desde `tts-hub/wavlm-large`. El resto de pesos permanece inalterado. El resultado es un repositorio de 0,2 GB, mas ligero y facil de integrar en pipelines de Coqui TTS.

El modelo trabaja a 24 kHz de frecuencia de muestreo y esta pensado para tareas de audio-a-audio, especialmente clonacion de voz y conversion entre hablantes. Su licencia MIT facilita el uso comercial, aunque conviene revisar las implicaciones eticas de la clonacion de voz. Es relevante para desarrolladores que necesitan un componente de conversion de voz listo para usar dentro del ecosistema Coqui, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FreeVC (conversion de voz sin texto, basada en VITS con encoder de contenido WavLM-Large) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre VCTK, corpus mayoritariamente en ingles) |
| Licencia | MIT |
| Formato de pesos | checkpoint de Coqui TTS (requiere WavLM-Large cargado por separado) |

## Arquitectura y entrenamiento

FreeVC es un sistema de conversion de voz "text-free" de un solo disparo (one-shot). La arquitectura parte de VITS y sustituye el encoder de contenido por representaciones extraidas de WavLM-Large, un modelo auto-supervisado de reconocimiento de voz. Esto permite desacoplar el contenido linguistico de la identidad del hablante sin necesidad de transcripciones ni de un modelo ASR explicito durante la inferencia. El modelo genera directamente la forma de onda a 24 kHz, evitando etapas intermedias de vocoder separadas.

El entrenamiento se realizo sobre el corpus VCTK (CSTR-Edinburgh/vctk), un conjunto de grabaciones multi-hablante en ingles con acentos variados. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o ajuste fino adicional. En esta variante, los pesos de WavLM-Large se han separado del checkpoint para reducir el tamano del repositorio; Coqui TTS los descarga y carga desde `tts-hub/wavlm-large`. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Conversion de voz audio-a-audio: transforma una locucion origen en la voz de un hablante objetivo manteniendo contenido y prosodia.
- Conversion one-shot: no requiere entrenamiento previo sobre el hablante objetivo, basta con un audio de referencia.
- Salida a 24 kHz, adecuada para aplicaciones de voz de calidad media-alta.
- Integracion nativa con Coqui TTS mediante la API `TTS.api`.
- Soporte de conversion a fichero (`voice_conversion_to_file`) y en memoria.
- No incluye capacidades de texto, razonamiento, codigo, vision ni tool calling.
- No se documenta soporte multilingue explicito; el entrenamiento se limita a VCTK.
- No dispone de modo "thinking", agentes ni razonamiento multi-paso.

## Casos de uso

- Clonacion de voz para doblaje: dado un audio de referencia de un actor, convertir las locuciones de otro hablante a la voz del actor, manteniendo la sincronizacion y la prosodia original.
- Anonimizacion de voz en grabaciones sensibles: convertir la voz de un informante a una identidad sintetica o de referencia antes de publicar entrevistas o audios medicos.
- Prototipado de asistentes de voz personalizados: generar muestras con la voz de marca de un producto a partir de un unico audio de referencia, sin entrenar un TTS desde cero.
- Postproduccion de podcast y audiolibros: unificar la voz de distintos locutores hacia una voz consistente o corregir tomas con identidad vocal no deseada.
- Investigacion en privacidad y biometria: evaluar sistemas de verificacion de hablante frente a ataques de conversion de voz, usando el modelo como generador de muestras adversarias.
- Generacion de datos sinteticos para entrenamiento: aumentar corpus de voz con variaciones de hablante a partir de grabaciones existentes, respetando la licencia MIT.
- Integracion en pipelines de Coqui TTS: incorporar la conversion como etapa previa o posterior a un TTS dentro de un flujo de produccion de audio ya basado en Coqui.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 0,2 GB, pero requiere ademas los pesos de WavLM-Large cargados por separado, lo que incrementa el consumo.
- GPU recomendadas: no disponible. Por el tamano del modelo, es probable que funcione en GPU consumer, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: no confirmado; depende del consumo de WavLM-Large y de la implementacion de Coqui TTS.
- Opciones de despliegue: Coqui TTS (libreria `coqui`), con carga de WavLM-Large desde `tts-hub/wavlm-large`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreeVC24-VCTK (este) | no disponible | no aplica | no disponible | MIT | Hugging Face, Coqui TTS |
| FreeVC original (OlaWod) | no disponible | no aplica | no disponible | MIT (segun repo original) | GitHub OlaWod/FreeVC |
| Checkpoint Coqui TTS v0.13.0 freevc24 | no disponible | no aplica | no disponible | MIT | GitHub coqui-ai/TTS releases |

No se dispone de datos de rendimiento ni de parametros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de uso malintencionado: la clonacion de voz puede emplearse para suplantacion, fraude o desinformacion; es responsabilidad del integrador aplicar controles y consentimiento.
- Sesgos del corpus: entrenado sobre VCTK, con hablantes y acentos mayoritariamente ingleses; el rendimiento puede degradarse en otros idiomas o acentos no representados.
- Calidad dependiente del audio de referencia: la fidelidad de la conversion depende de la duracion y calidad del audio objetivo; no se documentan minimos oficiales.
- Dependencia externa: requiere cargar WavLM-Large por separado, lo que anade complejidad y consumo de recursos frente al checkpoint original.
- Sin datos de benchmarks: no hay metricas publicadas de similitud de hablante, inteligibilidad o naturalidad en esta variante.
- Licencia MIT: permite uso comercial, pero no exime del cumplimiento de normativas de proteccion de datos y derechos de imagen o voz.
- Sin soporte documentado de cuantizacion ni de despliegue en entornos de alto throughput.
- Fecha de creacion del repositorio posterior a la fecha actual indicada en el contexto; conviene verificar la vigencia del enlace.

## Enlaces

- Hugging Face: https://huggingface.co/tts-hub/freevc24-vctk
- WavLM-Large requerido: https://huggingface.co/tts-hub/wavlm-large
- Paper FreeVC: https://arxiv.org/abs/2210.15418
- Repositorio original: https://github.com/OlaWod/FreeVC
- Release Coqui TTS v0.13.0: https://github.com/coqui-ai/TTS/releases/v0.13.0_models/
- Documentacion Coqui TTS: https://coqui-tts.readthedocs.io
- Dataset VCTK: https://datashare.ed.ac.uk/handle/10283/3443
