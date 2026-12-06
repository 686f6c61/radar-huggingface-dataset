# Phoonnx/glowtts-en_us-cmu_ljm

## Resumen

Glow-TTS es un modelo de sintesis de voz (text-to-speech) basado en arquitectura Glow-TTS, originalmente desarrollado por Rhasspy dentro del proyecto Larynx y empaquetado por Phoonnx para su libreria ONNX de TTS. Convierte texto en ingles estadounidense en un espectrograma que posteriormente es transformado en audio por el vocoder HiFi-GAN multi-VCTK small. El modelo no es un LLM ni un modelo de lenguaje: es un sistema acustico especializado en generar habla a partir de fonemas IPA.

El modelo resuelve el problema de sintesis de voz local y ligera: al estar exportado a ONNX y tener un tamano de repositorio de 0,1 GB, puede ejecutarse en entornos con recursos limitados, como asistentes de voz embebidos, dispositivos de borde o pipelines de OVOS (Open Voice OS). Su relevancia actual radica en su integracion con el ecosistema phoonnx y scriptconv, que gestionan la normalizacion de texto y la fonemizacion mediante gruut.

La voz concreta empaquetada es `en-us-cmu_ljm-glow_tts`, derivada del release v1.0 de Larynx. El modelo trabaja exclusivamente con fonemas gruut en alfabeto IPA como entrada, por lo que requiere un front-end de texto que realice la conversion antes de la sintesis. No se dispone de datos publicados sobre numero de parametros, contexto ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que modela la distribucion conjunta de texto y espectrogramas mediante un alignment monotono y una transformacion invertible. A diferencia de los sistemas autoregresivos como Tacotron 2, Glow-TTS permite sintesis paralela, lo que reduce la latencia de generacion del espectrograma. El modelo aqui publicado es la version de Rhasspy del proyecto Larynx, exportada a ONNX para su uso con phoonnx.

El pipeline completo consta de dos etapas: el modelo Glow-TTS genera un espectrograma mel a partir de los fonemas de entrada, y el vocoder HiFi-GAN multi-VCTK small convierte ese espectrograma en forma de onda de audio. phoonnx descarga automaticamente el vocoder junto con la voz. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning, ya que la model card no los detalla.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de texto plano.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut de scriptconv.
- Generacion de espectrogramas mel y conversion a audio WAV mediante el vocoder HiFi-GAN.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion local en Python a traves de la libreria phoonnx.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso.
- No es multilingue: solo en-US.
- No dispone de modo thinking ni capacidades de generacion de codigo o matematicas.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en OVOS para sintetizar respuestas habladas en ingles dentro de asistentes domesticos, gracias a su formato ONNX y su bajo peso (0,1 GB).
- Lectura de notificaciones y alertas: en sistemas de monitorizacion o domotica, el modelo puede convertir mensajes de texto en audio para notificar eventos al usuario sin depender de servicios en la nube.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz para leer contenido de pantalla o documentos en ingles, ejecutandose localmente en el dispositivo.
- Pruebas de integracion en pipelines de TTS: desarrolladores que trabajan con phoonnx o scriptconv pueden usar esta voz como referencia para validar la fonemizacion gruut y la cadena modelo acustico + vocoder.
- Generacion de audio para prototipos de interfaces conversacionales: util para crear respuestas de voz en demos de chatbots o asistentes antes de migrar a voces mas avanzadas.
- Sistemas de borde con recursos limitados: al ser un modelo ONNX pequeno, puede desplegarse en dispositivos con poca memoria o sin GPU, siempre que se acepte la calidad de una voz Glow-TTS clasica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que quepa en memoria de CPU, pero no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX permite ejecucion en CPU y potencialmente en GPU, pero no se especifica.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/glowtts-en_us-cmu_ljm | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Hugging Face, 85 descargas |
| Otras voces Larynx (Rhasspy) | Glow-TTS | multi (varias voces) | tar.gz / ONNX | segun release upstream | GitHub rhasspy/larynx |
| Piper TTS | VITS | multi | ONNX | MIT (segun proyecto) | GitHub, Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- La licencia figura como "other" y no hay licencia registrada para este modelo; es imprescindible consultar el release upstream de Rhasspy antes de cualquier uso comercial.
- El modelo solo soporta ingles estadounidense (en-US); no es multilingue.
- Requiere un front-end de fonemizacion gruut para convertir texto a IPA; sin el, no puede procesar texto directamente.
- Al ser un modelo TTS clasico (Glow-TTS), la calidad de voz y la naturalidad pueden ser inferiores a las de modelos neuronales mas recientes.
- No se dispone de informacion sobre sesgos, alucinaciones (no aplica en el sentido de LLM) ni limitaciones de contexto, ya que no es un modelo de lenguaje.
- El repositorio tiene solo 85 descargas y 0 likes, lo que sugiere una adopcion muy limitada y poca validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-11-14) es futura respecto a la fecha actual; conviene verificar la integridad de los metadatos.
- Para produccion, es necesario validar la calidad del vocoder HiFi-GAN multi-VCTK small y el rendimiento en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_ljm
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_ljm-glow_tts.tar.gz
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS en phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
