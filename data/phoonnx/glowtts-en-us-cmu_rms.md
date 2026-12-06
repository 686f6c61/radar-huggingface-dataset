# Phoonnx/glowtts-en-us-cmu_rms

## Resumen

GlowTTS en-US CMU RMS es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy como parte del proyecto Larynx y empaquetado posteriormente por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense, previamente fonemizado con gruut en alfabeto IPA, en un espectrograma que despues se transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small. No es un modelo de lenguaje generativo: es un sistema TTS acustico de proposito especifico.

La relevancia de este modelo radica en su caracter ligero y su empaquetado ONNX, que permite ejecutarlo en entornos Python y en el asistente de voz OVOS sin depender de frameworks de deep learning pesados. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues en dispositivos con recursos limitados, como asistentes de voz locales o sistemas embebidos.

Se trata de un modelo de voz concreta (en-us-cmu_rms), no de un modelo multilingue ni de un modelo de gran tamano. Su licencia figura como "other" y la model card advierte explicitamente de que no hay licencia registrada, por lo que es imprescindible verificar la licencia del release original de Larynx antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por frase) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en ONNX |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; verificar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acustico basado en normalizing flows que modela directamente la distribucion del espectrograma mel condicionada al texto, sin necesidad de alineamientos externos ni de atencion autoregresiva. La arquitectura emplea un encoder de texto y un decoder de flujos invertibles, lo que permite una sintesis rapida y paralela. En este caso concreto, la entrada no es texto crudo sino fonemas generados por el fonemizador gruut en alfabeto IPA, y la salida es un espectrograma que el vocoder HiFi-GAN multi-VCTK small convierte en forma de onda de audio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. La model card indica que el modelo procede del release v1.0 de Larynx de Rhasspy (fichero en-us_cmu_rms-glow_tts.tar.gz) y que Phoonnx se limita a empaquetarlo en ONNX para su libreria. La voz concreta (cmu_rms) corresponde a un corpus de voz etiquetado como CMU RMS dentro del ecosistema Larynx.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, mediante fonemizacion previa con gruut (IPA).
- Generacion de espectrogramas mel que se convierten en audio con el vocoder HiFi-GAN incluido.
- Integracion con la libreria phoonnx en Python y con el asistente de voz OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Normalizacion y conversion de texto a traves de scriptconv.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue: no; unicamente en-US.
- No es un modelo conversacional: sintetiza frases de forma independiente.

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS como motor TTS para responder a comandos de voz en ingles, seleccionandolo en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx, con la ventaja de que el repositorio es ligero y el formato ONNX facilita el despliegue.
- Lectura de notificaciones y alertas en sistemas embebidos: al ocupar aproximadamente 0,1 GB y ejecutarse sobre ONNX, es viable en dispositivos de bajos recursos que necesiten anunciar eventos por voz en ingles.
- Accesibilidad para personas con discapacidad visual: sintesis de texto de pantalla o documentos en ingles estadounidense para lectores de pantalla que requieran un motor TTS local sin dependencia de la nube.
- Prototipado rapido de interfaces de voz: investigadores que necesiten un TTS ligero para experimentar con pipelines de voz pueden cargarlo con phoonnx en pocas lineas de Python y obtener audio WAV de forma inmediata.
- Generacion de audiolibros o contenido narrado en ingles: para frases y parrafos independientes, el modelo produce audio inteligible con una voz concreta (cmu_rms), aunque sin control expresivo avanzado.
- Pruebas de integracion en pipelines de CI: al ser un modelo ONNX pequeno y determinista en su interfaz, puede usarse para validar sistemas de sintesis de voz en tests automatizados sin coste de GPU.
- Educacion y demostraciones de TTS: util como ejemplo docente de arquitectura Glow-TTS y de integracion con fonemizadores gruut, dado su empaquetado sencillo y su tamano reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (~0,1 GB) y el uso de ONNX, es previsible que quepa en CPU y en GPUs de gama baja, pero no se aportan cifras oficiales.
- GPU recomendadas: no disponible; al ser un modelo ligero, no requiere GPU dedicada para funcionar, aunque no se documenta latencia ni throughput.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano, pero no confirmado en la informacion disponible.
- Opciones de despliegue: libreria phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, y ejecucion via ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto / notas |
|---|---|---|---|---|---|
| GlowTTS en-US CMU RMS (este modelo) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | ~0,1 GB, integrado en phoonnx/OVOS |
| Piper (voces en-US) | VITS | en-US y otros | ONNX | MIT (segun proyecto) | Alternativa ligera muy extendida para TTS local |
| Coqui TTS (voces VITS/Glow-TTS) | VITS / Glow-TTS | multiidioma | PyTorch / ONNX | MPL-2.0 (segun proyecto) | Ecosistema mas amplio, mayor peso |
| Larynx (upstream) | Glow-TTS | varios | diversos | verificar upstream | Origen de este modelo; Rhasspy |

Los datos de licencia y formato de los modelos comparables se indican a modo orientativo y deben verificarse en sus repositorios oficiales; no se dispone de comparaciones de rendimiento (MOS, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con una voz concreta (cmu_rms), la salida queda limitada a esa identidad vocal y puede no representar diversidad de hablantes.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la sintesis puede producir pronunciaciones incorrectas ante entradas fuera del dominio o fonemizaciones erroneas de gruut.
- Limitaciones de contexto e idioma: solo en-US; no soporta otros idiomas ni cambios de voz. La entrada debe pasar por el fonemizador gruut, por lo que texto crudo sin ese preprocesado no funcionara correctamente.
- Restricciones de licencia: la licencia figura como "other" y la model card advierte de que no hay licencia registrada; es obligatorio revisar la licencia del release original de Larynx antes de uso comercial.
- Caveats para produccion: el modelo depende de la version preliminar de phoonnx (pip install --pre phoonnx) y del extra scriptconv[gruut]; la estabilidad de la API no esta garantizada. El vocoder se descarga junto con la voz, lo que anade una dependencia externa.
- Calidad de audio: no se documentan metricas MOS ni comparativas subjetivas, por lo que la calidad percibida no puede evaluarse a priori con los datos disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_rms
- Release original de Larynx (upstream): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_rms-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
