# Phoonnx/coqui-vits-cs-cv-vits

## Resumen

El modelo `coqui-vits-cs-cv-vits` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx en formato ONNX para su uso con la librería `phoonnx`. Está entrenado para checo (`cs-CZ`) sobre el corpus Common Voice y su función es convertir texto en audio inteligible para aplicaciones de lectura en voz alta, asistentes y sistemas de accesibilidad.

La relevancia de este modelo reside en su empaquetado ligero (0,1 GB), su licencia permisiva BSD-3-Clause y su integración directa con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`. Frente a modelos TTS neuronales de gran tamaño, este VITS ofrece una inferencia rápida en CPU con una huella de memoria reducida, lo que lo hace adecuado para dispositivos de borde y asistentes locales.

Se trata de un modelo de voz única, con entrada basada en grafemas (sin fonemización compleja) y sin capacidades multilingües más allá del checo. No se dispone de información sobre parámetros totales ni longitud de contexto, ya que no son magnitudes aplicables a un modelo TTS de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por grafemas) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | checo (`cs-CZ`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | grafemas (caracteres) mediante `GraphemePhonemizer` |
| Voz | única (modelo de un solo hablante) |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en normalizing flows y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. Este enfoque permite generar audio de forma directa desde texto sin necesidad de un vocoder externo, lo que simplifica el despliegue y reduce la latencia.

El modelo fue entrenado por Coqui sobre el corpus Common Voice en checo, según se desprende del nombre del checkpoint (`tts_models--cs--cv--vits`). No se dispone de información sobre el número de tokens, horas de audio, composición exacta del dataset ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). La innovación principal del empaquetado de Phoonnx es la conversión a ONNX para inferencia multiplataforma y su integración con la librería `scriptconv` para normalización de texto y conversión a grafemas.

## Capacidades

- Síntesis de voz en checo (`cs-CZ`) a partir de texto escrito.
- Entrada basada en grafemas: no requiere fonemización manual, lo que simplifica el pipeline.
- Generación de audio en formato WAV mediante la API de `phoonnx`.
- Integración con OVOS/Mycroft como plugin TTS (`ovos-tts-plugin-phoonnx`).
- Inferencia en CPU y GPU mediante ONNX Runtime.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo thinking.
- No es multilingüe: únicamente checo.

## Casos de uso

- Lectura en voz alta de artículos y documentos: el modelo convierte texto checo en audio WAV de forma directa, adecuado para aplicaciones de accesibilidad y lectores de pantalla en checo.
- Asistentes de voz locales (OVOS/Mycroft): se integra como plugin TTS en `mycroft.conf`, permitiendo respuestas habladas en checo sin depender de servicios en la nube.
- Sistemas de navegación y anuncios por voz: su bajo consumo de memoria (0,1 GB) permite ejecutarlo en dispositivos embebidos o Raspberry Pi para generar avisos hablados en checo.
- Automatización de locuciones para vídeos y podcasts: generación por lotes de audio a partir de guiones de texto, con inferencia rápida en CPU.
- Pruebas de integración continua para pipelines TTS: al ser ONNX y ligero, se puede usar en tests automatizados que verifiquen la síntesis de frases checas sin necesidad de GPU.
- Prototipado de interfaces conversacionales en checo: permite validar flujos de voz en etapas tempranas de desarrollo con una licencia permisiva y sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (modelo de 0,1 GB en ONNX); puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier GPU compatible con ONNX Runtime (por ejemplo, GTX 1050, RTX 3060) para acelerar la inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU de un solo núcleo para frases cortas.
- Opciones de despliegue: `phoonnx` (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se distribuye en formato GGUF ni es compatible con llama.cpp, vLLM o TGI (no son aplicables a modelos TTS de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| coqui-vits-cs-cv-vits (este) | VITS | Checo | 0,1 GB | BSD-3-Clause | ONNX |
| Coqui VITS cs-cv (original) | VITS | Checo | no disponible | BSD-3-Clause | PyTorch |
| Piper (voces checas) | VITS | Checo | ~0,06-0,1 GB | MIT (mayoría) | ONNX |
| MMS-TTS (Meta) | VITS | Checo | no disponible | CC-BY-NC | PyTorch |

La comparativa con Piper y MMS-TTS se basa en conocimiento general de la categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo de un solo hablante: no permite cambiar de voz ni clonar voces.
- Entrada por grafemas: la pronunciación puede ser menos precisa que en modelos con fonemización completa, especialmente en palabras extranjeras o siglas.
- Únicamente checo: no soporta otros idiomas ni code-switching.
- Riesgo de artefactos y prosodia limitada en frases largas o con puntuación compleja, habitual en VITS entrenados con Common Voice.
- Posibles sesgos derivados del corpus Common Voice (distribución demográfica de los hablantes, acentos y calidad de grabación variable).
- Licencia BSD-3-Clause: permite uso comercial, pero se recomienda revisar las condiciones del corpus Common Voice original y del checkpoint de Coqui.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta agentes.
- La fecha de creación indicada (2026) es anterior a la fecha actual en algunos contextos; verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-cs-cv-vits
- Checkpoint original de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--cs--cv--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
