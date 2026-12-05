# Phoonnx/fastpitch-en_us-ljspeech

## Resumen

FastPitch en_us_ljspeech es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura FastPitch, desarrollado originalmente por Coqui a partir de su toolkit TTS (v0.6.1) y empaquetado en formato ONNX por Phoonnx para su uso con la librería `phoonnx`. El modelo convierte texto en inglés estadounidense en representaciones acústicas (espectrogramas mel) que posteriormente son convertidas en audio por el vocoder HiFi-GAN v2, también distribuido por Phoonnx. Su relevancia radica en que ofrece una alternativa ligera, de licencia permisiva y ejecutable localmente para síntesis de voz en inglés, sin dependencia de servicios en la nube.

El modelo está entrenado sobre el corpus LJSpeech, un conjunto de dominio público compuesto por lecturas de una única hablante femenina, lo que condiciona su timbre y estilo. La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados mediante el fonemizador gruut, que Phoonnx integra a través de su librería de normalización `scriptconv`. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

Con 183 descargas y sin likes, se trata de un modelo de nicho orientado al ecosistema OVOS (Open Voice OS) y a aplicaciones que necesitan TTS embebido en Python. No es un modelo de lenguaje generativo: es un componente acústico determinista que depende de un vocoder externo para producir audio final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastPitch (transformer no autorregresivo para TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase; no disponible la longitud máxima de entrada) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Vocoder asociado | hifigan-en_us-ljspeech-v2 |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,3 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

FastPitch es una arquitectura de síntesis de voz no autorregresiva basada en transformer que predice duraciones de fonemas y genera un espectrograma mel de forma paralela, lo que permite una inferencia más rápida que los modelos autorregresivos tipo Tacotron. El modelo original fue entrenado por Coqui sobre el dataset LJSpeech, compuesto por aproximadamente 24 horas de audio de una única hablante en inglés. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineamiento o regularización adicionales más allá de las propias de FastPitch.

La innovación principal de esta ficha no está en el entrenamiento sino en el empaquetado: Phoonnx convierte los pesos originales de Coqui TTS a ONNX para ejecución portable, y delega la normalización de texto y la fonemización en `scriptconv` con el fonemizador gruut. El modelo produce espectrogramas que deben pasar por el vocoder HiFi-GAN v2 para obtener la forma de onda final. No se documentan técnicas de RLHF, DPO ni decodificación especulativa, ya que no aplican a un modelo acústico de este tipo.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense, con salida en fichero WAV mediante `synthesize_wav`.
- Conversión de texto a fonemas IPA mediante el fonemizador gruut integrado en `scriptconv`.
- Generación de espectrogramas mel que se combinan con el vocoder HiFi-GAN v2 para producir audio.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución local en Python sin dependencia de API externa.
- Voz única (hablante femenina de LJSpeech); no soporta cambio de hablante ni clonación.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No es multilingüe: solo inglés estadounidense.

## Casos de uso

- Asistentes de voz embebidos en OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz `coqui/en-ljspeech-fast_pitch` en `mycroft.conf` y sintetizar respuestas del asistente en local, sin enviar texto a servicios externos.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: el modelo puede sintetizar frases cortas en inglés con baja latencia al ejecutarse en ONNX, adecuado para avisos del sistema.
- Generación de audiolibros o narraciones de contenido en inglés: al estar entrenado sobre LJSpeech (lectura de textos), su timbre es adecuado para narración monótona de párrafos largos, troceando el texto en frases.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla que necesiten una voz local en inglés sin conexión.
- Pruebas automatizadas de pipelines de audio: al ser determinista y ligero (0,3 GB), sirve para generar audios de referencia en tests de integración de sistemas TTS.
- Prototipado de interfaces conversacionales: permite validar flujos de voz en inglés antes de invertir en modelos comerciales o de mayor calidad, gracias a su licencia Apache 2.0 y ejecución local.
- Educación y demostraciones de TTS: útil en entornos docentes para ilustrar el funcionamiento de FastPitch y HiFi-GAN con un stack reproducible en Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,3 GB) y la naturaleza de FastPitch, es previsible que quepa en GPUs con 2-4 GB, aunque no se confirma en la model card.
- GPU recomendadas: no disponibles; el modelo se distribuye en ONNX y está pensado para ejecución en CPU, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, aunque no se documentan cifras.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; el formato ONNX permite usar ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Vocoder | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/fastpitch-en_us-ljspeech | FastPitch | en-US | Apache 2.0 | ONNX | HiFi-GAN v2 | Hugging Face |
| Coqui TTS fast_pitch (upstream) | FastPitch | en-US | Apache 2.0 | PyTorch | HiFi-GAN | GitHub releases Coqui |
| Phoonnx/hifigan-en_us-ljspeech-v2 | HiFi-GAN (vocoder) | en-US | no disponible | ONNX | no aplica | Hugging Face |

La comparativa se limita al upstream de Coqui y al vocoder asociado, ya que no se dispone de datos de benchmarks ni de otros modelos FastPitch empaquetados en la información proporcionada. No se dispone de comparación cuantitativa de calidad (MOS) ni de latencia frente a alternativas.

## Limitaciones y advertencias

- Voz única: solo reproduce la hablante de LJSpeech; no permite selección de hablante ni clonación.
- Idioma restringido a inglés estadounidense; no soporta otros idiomas ni acentos.
- Dependencia de fonemización externa: errores en gruut o en `scriptconv` afectan directamente a la pronunciación.
- Requiere un vocoder separado (HiFi-GAN v2) para producir audio; el modelo por sí solo genera espectrogramas.
- Riesgo de artefactos y prosodia monótona en frases largas o con puntuación compleja, habitual en modelos entrenados sobre LJSpeech.
- No apto para aplicaciones que requieran expresividad, emoción o múltiples estilos.
- Licencia Apache 2.0 permite uso comercial, pero la model card indica que la licencia upstream se declara en la lista de modelos de Coqui TTS; conviene verificar los términos del dataset LJSpeech (dominio público) antes de un despliegue comercial.
- Sin datos publicados de benchmarks, MOS ni evaluaciones subjetivas; no se puede garantizar calidad frente a alternativas.
- Proyecto de nicho con pocas descargas (183) y sin likes; soporte comunitario limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/fastpitch-en_us-ljspeech
- Upstream Coqui TTS (release v0.6.1): https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--ljspeech--fast_pitch.zip
- Vocoder HiFi-GAN v2: https://huggingface.co/Phoonnx/hifigan-en_us-ljspeech-v2
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección FastPitch de Phoonnx: https://huggingface.co/collections/Phoonnx/fastpitch-6af8ea827005c1385348ed60
