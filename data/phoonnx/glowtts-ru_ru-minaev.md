# Phoonnx/glowtts-ru_ru-minaev

## Resumen

GlowTTS-ru_ru-minaev es un modelo de sintesis de voz (text-to-speech) para ruso que implementa la arquitectura Glow-TTS original de Kim et al. (2020), empaquetado en formato ONNX por el proyecto Phoonnx. El modelo procede de la familia Larynx de Rhasspy, un conjunto de voces TTS de codigo abierto pensadas para asistentes de voz offline, y ha sido reconvertido para funcionar con la libreria phoonnx, que lo integra tanto en Python como en el ecosistema OVOS (Open Voice OS).

El modelo no es un transformer generativo de texto: es un sistema acustico que transforma fonemas IPA (obtenidos mediante el fonemizador gruut) en un espectrograma mel, que posteriormente es convertido a audio por el vocoder HiFi-GAN multi-VCTK-small. Esta separacion en dos etapas (modelo acustico + vocoder) es la habitual en los sistemas TTS neuronales de tipo no autorregresivo y permite una sintesis rapida y determinista.

Su relevancia actual es limitada pero concreta: cubre la necesidad de sintesis de voz en ruso dentro de pipelines de asistentes de voz locales, sin dependencia de servicios en la nube. El repositorio ocupa solo 0,1 GB y esta pensado para despliegue ligero en CPU o GPU modesta. La licencia no esta registrada de forma explicita, lo que constituye una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase, sin ventana definida) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | ruso (ru-RU) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acustico basado en normalizing flows que aprende una transformacion invertible entre fonemas y marcos de espectrograma mel. A diferencia de los TTS autorregresivos tipo Tacotron, Glow-TTS emplea un mecanismo de alineamiento monotono (Monotonic Alignment Search) que permite sintesis paralela, lo que reduce la latencia de inferencia de forma notable. El modelo no genera audio directamente: produce un espectrograma que un vocoder HiFi-GAN (en este caso la variante multi-VCTK-small) convierte en forma de onda.

El modelo original fue entrenado por Rhasspy como parte del proyecto Larynx v1.0, orientado a voces de calidad aceptable para asistentes de voz offline. No se dispone de informacion sobre el numero de tokens de audio, la composicion exacta del dataset ni si hubo etapas de RLHF o ajuste fino adicional. El front-end de texto utiliza el fonemizador gruut, que normaliza el texto ruso y lo convierte a fonemas IPA antes de la inferencia. La innovacion tecnica principal es el empaquetado ONNX para phoonnx, que permite ejecutar el modelo sin el stack original de Larynx y con integracion directa en OVOS.

## Capacidades

- Sintesis de voz en ruso (ru-RU) a partir de texto plano.
- Conversion texto a fonemas IPA mediante gruut, con normalizacion previa del texto.
- Generacion de espectrograma mel y conversion a audio WAV mediante vocoder HiFi-GAN integrado.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Uso programatico en Python a traves de `phoonnx.model_manager.TTSModelManager`.
- Ejecucion offline, sin llamadas a servicios externos.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento.
- Capacidad multilingue limitada exclusivamente al ruso.

## Casos de uso

- Asistentes de voz offline en ruso: el modelo se integra en OVOS y permite respuestas habladas sin conexion, adecuado para dispositivos con recursos limitados gracias a su tamano de 0,1 GB.
- Lectura de notificaciones y alertas en sistemas embebidos: la sintesis por frase y la baja latencia de Glow-TTS permiten generar avisos cortos en tiempo real en una Raspberry Pi o similar.
- Accesibilidad para personas con discapacidad visual: lectura de texto en pantalla en ruso dentro de aplicaciones de escritorio o moviles con soporte ONNX.
- Generacion de audiolibros o contenido narrado por lotes: el caracter determinista y no autorregresivo del modelo facilita la sintesis masiva de fragmentos de texto.
- Prototipado de interfaces conversacionales en ruso: permite validar flujos de voz antes de invertir en voces comerciales de mayor calidad.
- Pruebas de regresion en pipelines de TTS: al ser un modelo pequeno y ONNX, sirve como referencia estable para comparar cambios en el front-end de texto o en el vocoder.
- Educacion y aprendizaje de ruso: sintesis de frases para ejercicios de pronunciacion, aunque la calidad depende del vocoder y del fonemizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 0,1 GB, por lo que la huella en memoria es muy reducida (inferencia en CPU viable).
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no requiere A100 ni H100. Una GTX 1650 o superior es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles en la informacion proporcionada; Glow-TTS es paralelo y por tanto de baja latencia en comparacion con TTS autorregresivos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| GlowTTS-ru_ru-minaev (este) | no disponible | no disponible | ru | other (sin registrar) | ONNX |
| Otras voces Larynx (Rhasspy) | no disponible | no disponible | varios | segun upstream | tarball / ONNX |
| Piper TTS | no disponible | no disponible | multilingue | MIT (segun proyecto) | ONNX |
| Coqui TTS (VITS) | no disponible | no disponible | multilingue | MPL 2.0 (segun proyecto) | varios |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a aspectos de disponibilidad y licencia.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card indica explicitamente que no hay licencia registrada; es imprescindible revisar la release upstream de Rhasspy antes de cualquier uso comercial.
- Solo soporta ruso; no hay capacidades multilingues.
- La calidad de sintesis depende del vocoder HiFi-GAN multi-VCTK-small, que es una variante pequena y puede producir artefactos en voces fuera del dominio de entrenamiento.
- El front-end gruut puede fallar o producir fonemas incorrectos con texto no normalizado, abreviaturas o numeros mal formateados.
- No hay informacion sobre sesgos de genero, acento o dialecto en la voz entrenada.
- Riesgo de alucinacion acustica: el modelo puede generar prosodia incorrecta en frases largas o con puntuacion atipica.
- No es adecuado para clonacion de voz ni para control fino de emocion o estilo.
- El repo tiene muy pocas descargas (92) y ningun "like", lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-ru_ru-minaev
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/ru-ru_minaev-glow_tts.tar.gz
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS en Hugging Face: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Paper Glow-TTS: https://arxiv.org/abs/2005.11129
