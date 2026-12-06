# Phoonnx/coqui-vits-hu-css10-vits

## Resumen

Phoonnx/coqui-vits-hu-css10-vits es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, originalmente entrenado por Coqui y empaquetado en formato ONNX por Phoonnx para su uso con la librería phoonnx. El modelo está especializado en húngaro (hu-HU) y se distribuye como un artefacto listo para inferencia dentro del ecosistema phoonnx y OVOS.

La relevancia de este modelo radica en su empaquetado: no se trata de un modelo nuevo, sino de una conversión del checkpoint original de Coqui TTS (v0.8.0, dataset CSS10) a ONNX, lo que facilita su despliegue en entornos Python y en asistentes de voz basados en OVOS sin depender del framework original de Coqui. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto orientado a inferencia en CPU o GPU modesta.

Se trata de un modelo de un solo hablante, con entrada basada en grafemas (caracteres del texto) y sin información publicada sobre número de parámetros, ventana de contexto o composición del dataset de entrenamiento más allá de la referencia a CSS10.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por grafemas) |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | húngaro (hu-HU) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. El modelo original fue entrenado por Coqui sobre el corpus CSS10 para húngaro, un dataset público de audio de un solo hablante. La entrada textual se procesa mediante grafemas (caracteres), sin fonemización explícita, según indica la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). La innovación principal de este artefacto es el empaquetado en ONNX para la librería phoonnx, que permite inferencia sin dependencias del framework Coqui TTS original y su integración con el front-end de normalización de texto scriptconv.

## Capacidades

- Síntesis de voz a partir de texto en húngaro (hu-HU).
- Entrada basada en grafemes: el texto se normaliza y convierte mediante `GraphemePhonemizer` de scriptconv.
- Generación de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Modelo de un solo hablante (no se documentan voces múltiples).
- No se documentan capacidades de clonación de voz, control de emociones, tool calling ni razonamiento multi-paso (no aplicables a un modelo TTS).

## Casos de uso

- Asistentes de voz en húngaro sobre OVOS: el modelo se integra como plugin de TTS y permite respuestas habladas en un asistente doméstico o de escritorio, seleccionándolo en `mycroft.conf` mediante la clave `coqui/hu-css10-vits`.
- Lectura de contenido en húngaro: conversión de artículos, notificaciones o mensajes a audio mediante la API `synthesize_wav`, adecuado por su tamaño compacto (~0,1 GB) y su formato ONNX.
- Accesibilidad: generación de audio para personas con discapacidad visual en aplicaciones húngaras, usando la inferencia ONNX sin necesidad de GPU dedicada.
- Pruebas y prototipado de pipelines TTS: al ser un artefacto ONNX ligero, sirve para validar integraciones de phoonnx y scriptconv antes de escalar a otros idiomas o voces.
- Integración en aplicaciones de escritorio o embebidas: el formato ONNX y el tamaño reducido permiten desplegar el modelo en entornos con recursos limitados.
- Localización de interfaces: generación de avisos y mensajes de sistema en húngaro dentro de aplicaciones que ya usan el ecosistema phoonnx/OVOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (~0,1 GB) es probable que quepa en GPU consumer, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada; el formato ONNX sugiere posibilidad de ejecución en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/coqui-vits-hu-css10-vits | VITS | húngaro (hu-HU) | no disponible | BSD-3-Clause | ONNX | Hugging Face (phoonnx) |
| Coqui TTS tts_models--hu--css10--vits (original) | VITS | húngaro (hu-HU) | no disponible | BSD-3-Clause | Checkpoint Coqui | GitHub Releases Coqui |
| Otros modelos VITS de la colección Phoonnx | VITS | varios | no disponible | según modelo | ONNX | Hugging Face (colección Phoonnx) |

La comparativa se limita a variantes del mismo modelo original y a otros empaquetados VITS de Phoonnx; no se dispone de datos de rendimiento para comparar con alternativas de otros frameworks.

## Limitaciones y advertencias

- Modelo de un solo hablante y un solo idioma (húngaro); no soporta otros idiomas ni cambio de voz.
- Entrada basada en grafemas: la calidad puede degradarse con texto no normalizado, abreviaturas o números, que dependen del front-end scriptconv.
- No se han publicado métricas de calidad (MOS, WER) ni benchmarks; el rendimiento real no está documentado.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí puede producir pronunciaciones incorrectas o artefactos en audio ante entradas fuera de distribución.
- Licencia BSD-3-Clause permite uso comercial con atribución; debe conservarse el aviso de copyright y las condiciones de la licencia.
- El modelo es un empaquetado de un checkpoint de Coqui v0.8.0; posibles sesgos del corpus CSS10 (un solo hablante, dominio limitado) se heredan.
- No se documentan limitaciones de contexto porque la entrada es texto corto por síntesis; no obstante, no hay información sobre longitud máxima de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-hu-css10-vits
- Modelo original Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--hu--css10--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
