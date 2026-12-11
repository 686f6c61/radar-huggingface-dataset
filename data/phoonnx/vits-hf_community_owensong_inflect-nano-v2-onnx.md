# Phoonnx/vits-hf_community_owensong_inflect-nano-v2-onnx

## Resumen

`vits-hf_community_owensong_inflect-nano-v2-onnx` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el usuario owensong (repositorio upstream `owensong/inflect-nano-v2-onnx`) y reempaquetado por Phoonnx para su uso con la libreria ONNX `phoonnx`. El modelo convierte texto en ingles estadounidense (`en-us`) en audio, tomando como entrada fonemas en alfabeto IPA generados mediante espeak-ng.

El modelo no es un LLM ni un modelo de lenguaje: es un sistema TTS neuronal de tipo end-to-end que combina un codificador de texto, un predictor de duracion y un decodificador de audio (tipico de VITS). Su relevancia radica en que esta empaquetado en formato ONNX para inferencia ligera y su integracion directa en el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, lo que lo hace util para asistentes de voz locales.

La informacion disponible es muy limitada: no se especifican parametros, contexto (no aplica a TTS), dataset de entrenamiento ni benchmarks. El repositorio tiene un tamano de 0.0 GB (probablemente por metadatos incompletos o pesos no alojados en el repo principal), 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (formato ONNX, probablemente FP32/FP16) |
| Idiomas soportados | ingles estadounidense (`en-us`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Libreria de inferencia | phoonnx (Python) / phoonnx.js (navegador) |
| Autor upstream | owensong |
| Empaquetador | Phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema TTS neuronal end-to-end que integra un codificador de texto basado en transformers, un predictor de duracion estocastico, un flujo normalizador y un decodificador generativo (tipicamente HiFi-GAN) en un unico modelo entrenado de forma adversarial condicionada. VITS es conocida por producir voz de alta calidad con inferencia rapida al evitar el pipeline en dos etapas (Tacotron + vocoder).

No se dispone de informacion sobre el numero de parametros, el volumen ni la composicion del dataset de entrenamiento, ni sobre si se aplicaron tecnicas de fine-tuning o alineacion. La unica innovacion documentada es el empaquetado en ONNX para ejecucion multiplataforma (Python y navegador via phoonnx.js) y la integracion con el front-end de texto `scriptconv`, que normaliza el texto y lo convierte a fonemas espeak-ng antes de la sintesis. El nombre "nano-v2" sugiere un modelo de tamano reducido (orientado a dispositivos de bajos recursos), pero no se confirma con cifras.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles estadounidense.
- Conversion texto-a-fonemas mediante espeak-ng (alfabeto IPA) como front-end.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Ejecucion en Python (libreria phoonnx) y en navegador (phoonnx.js).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un LLM).
- Capacidades multilingues: solo `en-us`.
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS (`ovos-tts-plugin-phoonnx`) configurando `"voice": "inflect/nano-en"` en `mycroft.conf`, permitiendo sintesis de respuestas en ingles sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en sistemas embebidos: al ser un modelo "nano" empaquetado en ONNX, es adecuado para dispositivos con recursos limitados que necesitan anunciar texto corto.
- Sintesis en el navegador: mediante phoonnx.js se puede generar voz en cliente sin enviar texto a un servidor, util para aplicaciones web de accesibilidad.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan un TTS rapido en ingles para validar flujos de dialogo antes de invertir en voces comerciales.
- Generacion de audiolibros o contenido narrado en ingles: para frases y parrafos en `en-us` con licencia Apache 2.0 que permite uso comercial.
- Automatizacion de pruebas de pipelines de voz: al ser ONNX y de licencia permisiva, sirve como voz de referencia en tests de integracion de sistemas TTS.
- Educacion y demos de TTS: ejemplo didactico de como empaquetar un modelo VITS con front-end de fonemas espeak para la comunidad open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MOS (Mean Opinion Score), inteligibilidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al ser un modelo "nano" en ONNX es probable que quepa en CPU y en GPUs de gama baja, pero no se confirma.
- GPU recomendadas: no disponible; por el perfil del modelo, cualquier GPU consumer moderna (GTX 1060 o superior) deberia ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: probablemente si, pero no confirmado.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin OVOS (`ovos-tts-plugin-phoonnx`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS VITS).
- Latencia y throughput: no disponibles.
- Dependencia externa: requiere espeak-ng instalado (`apt install espeak-ng`) o el extra `phoonnx[espeak]` con el port espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-hf_community_owensong_inflect-nano-v2-onnx | VITS | en-us | Apache 2.0 | ONNX | Empaquetado por Phoonnx, integracion OVOS |
| Piper (voces VITS) | VITS | multi | MIT | ONNX | Ecosistema amplio, muchas voces, orientado a dispositivos |
| Coqui TTS (VITS) | VITS | multi | MPL 2.0 / varias | PyTorch | Framework completo, mas pesado |
| Kokoro TTS | StyleTTS2 | multi | Apache 2.0 | ONNX/PyTorch | Modelo pequeno de alta calidad, mas reciente |

No se dispone de datos de rendimiento comparativo (MOS, latencia) para este modelo concreto, por lo que la comparativa se limita a parametros estructurales y de licencia.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (`en-us`); no hay capacidades multilingues.
- Depende de espeak-ng para la fonemizacion; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No es un LLM: no genera texto, no razona, no soporta tool calling ni agentes.
- No se dispone de informacion sobre sesgos, calidad de voz (MOS) ni robustez ante texto fuera de dominio.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si puede producir prosodia incorrecta o pronunciaciones erroneas en palabras no vistas.
- El repositorio muestra 0 descargas y 0 likes, y tamano de 0.0 GB, lo que sugiere baja adopcion o metadatos incompletos; conviene verificar la disponibilidad real de los pesos ONNX antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo upstream (`owensong/inflect-nano-v2-onnx`) y de espeak-ng, que tiene su propia licencia (GPL para el binario, aunque el modelo en si es Apache 2.0).
- La fecha de creacion indicada (2026-11-14) es futura respecto a la fecha habitual de consulta; verificar la validez de los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_owensong_inflect-nano-v2-onnx
- Modelo upstream: https://huggingface.co/owensong/inflect-nano-v2-onnx
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js (navegador): https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- espeak-ng: https://github.com/espeak-ng/espeak-ng
