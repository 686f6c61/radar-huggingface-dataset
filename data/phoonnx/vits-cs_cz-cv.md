# Phoonnx/vits-cs_cz-cv

## Resumen

Phoonnx/vits-cs_cz-cv es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS de Coqui, empaquetado en formato ONNX por el proyecto Phoonnx para su uso con su librería de TTS. El modelo original procede de Coqui TTS v0.8.0 y fue entrenado sobre el corpus Common Voice en checo (cs-CZ), lo que lo convierte en una opción específica para la síntesis de voz en ese idioma.

El modelo resuelve el problema de la generación de audio de voz natural a partir de texto en checo, con una entrada basada en grafemas (caracteres del texto) en lugar de fonemas, lo que simplifica el front-end de texto. Su empaquetado en ONNX y la integración con phoonnx y OVOS lo orientan a despliegues ligeros, asistentes de voz y entornos embebidos.

Es relevante para desarrolladores que necesitan un TTS en checo con licencia permisiva (BSD-3-Clause), sin dependencias de frameworks pesados y con una huella de repositorio reducida (0,1 GB). No es un modelo de lenguaje generativo ni un sistema multimodal: su alcance se limita a la conversión texto-a-voz en un único idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por caracteres) |
| Tipos de cuantización | no disponible (pesos ONNX empaquetados; no se documentan variantes) |
| Idiomas soportados | checo (cs-CZ) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un decoder de audio (HiFi-GAN) en un único modelo entrenado de forma adversarial condicionada. Este modelo concreto es el checkpoint `tts_models--cs--cv--vits` de Coqui TTS v0.8.0, entrenado sobre el corpus Common Voice en checo.

La entrada de texto es a nivel de grafemas: phoonnx delega la normalización en la librería scriptconv, que usa `GraphemePhonemizer` para convertir el texto en la secuencia de entrada del modelo. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables habitualmente a TTS). Tampoco se detallan innovaciones técnicas adicionales más allá de las propias de VITS.

## Capacidades

- Síntesis de voz a partir de texto en checo (cs-CZ).
- Entrada basada en grafemas, sin necesidad de un diccionario fonético externo.
- Generación de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integración como plugin de OVOS (`ovos-tts-plugin-phoonnx`) para asistentes de voz.
- Ejecución sobre runtime ONNX, sin dependencia del framework original de Coqui en producción.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No es multilingüe: únicamente checo.

## Casos de uso

- Asistentes de voz en checo: integración como motor TTS en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz `coqui/cs-cv-vits` en `mycroft.conf` para respuestas habladas.
- Lectura de contenido en aplicaciones checas: conversión de artículos, notificaciones o mensajes a audio WAV con la API de phoonnx para su reproducción o almacenamiento.
- Sistemas de accesibilidad: síntesis de texto a voz para lectores de pantalla o interfaces para personas con discapacidad visual en checo, aprovechando la licencia permisiva.
- Despliegue en entornos embebidos o de bajos recursos: el empaquetado ONNX y el tamaño reducido del repositorio (0,1 GB) facilitan su ejecución en dispositivos sin GPU dedicada.
- Generación de avisos automatizados: locuciones para transporte público, domótica o sistemas de megafonía en checo, donde se requiere un TTS local y sin dependencias de la nube.
- Pruebas y prototipado de pipelines de voz: uso como motor TTS de referencia en checo dentro de flujos de desarrollo con phoonnx y scriptconv antes de escalar a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo VITS de tamaño reducido y ejecutarse vía ONNX, es previsible que quepa en CPU y en GPU de gama baja, pero no se documentan cifras.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no documentada; el tamaño del repositorio (0,1 GB) sugiere que es viable en hardware modesto, sin confirmación oficial.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS y runtime ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/vits-cs_cz-cv | VITS (Coqui) | Checo (cs-CZ) | no aplica | BSD-3-Clause | ONNX | Hugging Face |
| Coqui TTS `tts_models--cs--cv--vits` | VITS (Coqui) | Checo (cs-CZ) | no aplica | BSD-3-Clause | Checkpoint Coqui | GitHub releases de Coqui |
| Otros modelos VITS de la colección Phoonnx | VITS (Coqui) | Varios idiomas | no aplica | Según modelo | ONNX | Hugging Face |

El modelo empaquetado y el checkpoint original de Coqui son funcionalmente equivalentes; la diferencia principal es el formato (ONNX frente a checkpoint nativo) y la integración con phoonnx/OVOS. No se dispone de datos de rendimiento comparativo entre alternativas.

## Limitaciones y advertencias

- Modelo monolingüe: solo sintetiza checo; el texto en otros idiomas no se procesará correctamente.
- Entrada por grafemas: la calidad de pronunciación depende de la normalización de scriptconv y puede degradarse con abreviaturas, números o texto no estándar.
- Riesgo de artefactos de audio y pronunciaciones incorrectas en palabras fuera del dominio de Common Voice.
- Sesgos potenciales derivados del corpus Common Voice (variedad de hablantes, acentos y calidad de grabación limitadas).
- No es un modelo generativo de texto: no razona, no responde preguntas ni soporta tool calling.
- Licencia BSD-3-Clause: permite uso comercial, pero conviene conservar el aviso de copyright y verificar las condiciones del corpus Common Voice subyacente.
- No se documentan métricas de calidad (MOS, WER) ni garantías de rendimiento en producción.
- El modelo fue creado y actualizado en noviembre de 2026 según los metadatos; verificar la vigencia del empaquetado y de la librería phoonnx.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-cs_cz-cv
- Checkpoint original de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--cs--cv--vits.zip
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
