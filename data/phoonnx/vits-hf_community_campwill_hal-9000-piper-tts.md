# Phoonnx/vits-hf_community_campwill_HAL-9000-Piper-TTS

## Resumen

El modelo `vits-hf_community_campwill_HAL-9000-Piper-TTS` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el usuario campwill bajo el nombre `campwill/HAL-9000-Piper-TTS` y empaquetado por Phoonnx para su librería ONNX de TTS. El modelo toma fonemas IPA generados por espeak-ng como entrada de texto y produce audio en inglés estadounidense (en-US). Su nombre hace referencia a HAL 9000, el ordenador de la película 2001: una odisea del espacio, lo que sugiere una voz sintética con un timbre característico.

La relevancia de esta ficha es doble: por un lado, documenta un modelo VITS de nicho con muy poca tracción (114 descargas en el momento de la consulta) y, por otro, sirve como ejemplo del ecosistema Phoonnx, una librería que empaqueta voces Piper/VITS para su uso en Python y en el asistente de voz OVOS. El modelo no está pensado como un LLM ni como un sistema de razonamiento: es un componente de síntesis de voz que se integra en pipelines de asistentes conversacionales.

El repositorio ocupa 0,1 GB, lo que es coherente con un modelo VITS pequeño (típicamente entre 20 y 80 millones de parámetros) en formato ONNX. No se dispone de información sobre el número exacto de parámetros, la longitud de contexto (no aplica en TTS) ni los datos de entrenamiento utilizados por el autor original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no generativo de texto) |
| Tipos de cuantización | no disponible (se distribuye en ONNX, presumiblemente float32 o float16) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de dominio temporal y espectral. El modelo genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado. La entrada de texto se procesa mediante espeak-ng para obtener fonemas en alfabeto IPA, que son los que consume el modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino. La model card original de `campwill/HAL-9000-Piper-TTS` no detalla el proceso de entrenamiento. El empaquetado de Phoonnx se limita a convertir el modelo a ONNX y a integrarlo en su pipeline de phonemización mediante la librería `scriptconv`, usando el fonemizador `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`. No hay innovaciones técnicas destacables más allá de las propias de VITS.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (en-US).
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite un control preciso de la pronunciación.
- Generación de audio en formato WAV mediante la API de phoonnx (`voice.synthesize_wav`).
- Integración con el asistente de voz OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en Python y en el navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un LLM).
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada al inglés estadounidense.

## Casos de uso

- Asistente de voz doméstico con OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx` y proporciona respuestas habladas en inglés con una voz concreta (HAL-9000), adecuado para entornos de domótica y asistentes personales.
- Síntesis de voz en aplicaciones Python: mediante `TTSModelManager` y `voice.synthesize_wav`, se puede integrar en scripts de generación de audio para audiolibros, avisos o contenido pregrabado en inglés.
- Pruebas de integración de pipelines TTS: al ser un modelo pequeño (0,1 GB) y en ONNX, es útil para validar cadenas de phonemización (espeak-ng + scriptconv) antes de desplegar voces más grandes.
- Generación de voz para prototipos de videojuegos o demos: la voz HAL-9000 tiene un timbre reconocible que puede usarse en maquetas o pruebas de concepto.
- Síntesis en el navegador con phoonnx.js: permite generar audio en el cliente sin backend, útil para demos interactivas o aplicaciones web ligeras.
- Evaluación comparativa de voces Piper/VITS: al estar en la colección VITS de Phoonnx, sirve para comparar calidad y latencia frente a otras voces del mismo ecosistema.
- Automatización de locuciones en inglés para sistemas de megafonía o notificaciones: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB), es probable que quepa en menos de 1 GB de VRAM en FP32 y menos de 500 MB en FP16.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) es más que suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), OVOS mediante `ovos-tts-plugin-phoonnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles. Para un VITS de este tamaño, la latencia típica en CPU suele ser de decenas a cientos de milisegundos por frase, pero no hay datos confirmados en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-hf_community_campwill_HAL-9000-Piper-TTS | VITS | en-US | Apache 2.0 | ONNX (phoonnx) | Hugging Face, 114 descargas |
| campwill/HAL-9000-Piper-TTS (upstream) | VITS | en-US | Apache 2.0 | Piper (ONNX) | Hugging Face |
| Otras voces de la colección VITS de Phoonnx | VITS | varios | según modelo | ONNX (phoonnx) | Hugging Face (colección VITS) |
| Voces Piper estándar (p. ej. en_US-amy) | VITS | en-US | según modelo | ONNX (Piper) | Hugging Face, rhasspy/piper-voices |

No se dispone de datos de rendimiento (MOS, latencia, WER) para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo solo soporta inglés estadounidense; no es multilingüe.
- La calidad de pronunciación depende de espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí puede producir prosodia o pronunciación incorrecta en palabras fuera del dominio de entrenamiento.
- No se dispone de información sobre sesgos de voz (género, acento, edad) ni sobre la composición del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream (`campwill/HAL-9000-Piper-TTS`) por si hubiera condiciones adicionales no reflejadas en el empaquetado.
- El modelo tiene muy poca tracción (0 likes, 114 descargas) y no hay evidencia de validación en producción.
- El nombre "HAL-9000" puede implicar connotaciones culturales; no hay advertencias legales conocidas, pero conviene revisar el uso de marcas si se comercializa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_campwill_HAL-9000-Piper-TTS
- Modelo upstream: https://huggingface.co/campwill/HAL-9000-Piper-TTS
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
