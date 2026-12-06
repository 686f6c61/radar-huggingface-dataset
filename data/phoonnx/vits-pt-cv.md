# Phoonnx/vits-pt-cv

## Resumen

vits-pt-cv es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS y entrenado originalmente por Coqui para el idioma portugués. El modelo ha sido empaquetado por Phoonnx en formato ONNX para su uso con su librería de TTS homónima, lo que permite ejecutar inferencia sin depender del stack original de Coqui TTS. El checkpoint original procede del release v0.8.0 de Coqui TTS, bajo el identificador `tts_models--pt--cv--vits`, y emplea un front-end basado en grafemas (sin fonemización explícita).

El modelo está pensado para convertir texto en portugués directamente a audio WAV, con una entrada de texto carácter a carácter normalizada mediante la librería scriptconv. Su tamaño de repositorio es de aproximadamente 0,1 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para despliegue en CPU o GPU de gama baja. La licencia BSD-3-Clause permite uso comercial con atribución.

Es relevante para desarrolladores que necesitan un TTS en portugués integrable en asistentes de voz (por ejemplo, el ecosistema OVOS/Mycroft) o en pipelines propios en Python, sin requerir infraestructura pesada. No obstante, la información pública disponible es limitada: no se detallan métricas de calidad, número de parámetros ni composición exacta del dataset más allá de la referencia a Common Voice.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada de texto variable) |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | portugués (pt) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | grafemas (caracteres) |
| Front-end | GraphemePhonemizer de scriptconv |
| Tamaño del repositorio | ~0,1 GB |
| Librería de inferencia | phoonnx |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en normalizing flows y un discriminador adversarial para generar waveforms directamente a partir de texto, sin necesidad de un vocoder separado. El modelo fue entrenado por Coqui y publicado en el release v0.8.0 de su toolkit TTS.

El dataset de entrenamiento se referencia como Common Voice (según la tabla de licencias de Coqui), aunque no se especifican horas totales, número de hablantes ni composición exacta en la información disponible. El front-end utiliza grafemas en lugar de fonemas, lo que simplifica el pipeline pero puede afectar a la naturalidad en palabras con pronunciación irregular. No se dispone de información sobre si se aplicaron técnicas de RLHF, DPO u otras optimizaciones posteriores.

## Capacidades

- Síntesis de voz en portugués a partir de texto, generando audio WAV.
- Entrada basada en grafemas: el texto se normaliza y convierte mediante `GraphemePhonemizer` de scriptconv.
- Integración con la librería phoonnx para inferencia en Python.
- Soporte como plugin de TTS en el ecosistema OVOS/Mycroft (`ovos-tts-plugin-phoonnx`).
- Ejecución mediante pesos ONNX, lo que facilita el despliegue multiplataforma.
- No se documentan capacidades de clonación de voz, control de emoción, multi-hablante ni tool calling.

## Casos de uso

- Asistentes de voz en portugués: integración como motor TTS en OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz `coqui/pt-cv-vits` en `mycroft.conf`. Adecuado por su licencia permisiva y su bajo peso.
- Lectura de contenido en aplicaciones de accesibilidad: convertir artículos o notificaciones en audio para usuarios con discapacidad visual, usando la API de phoonnx en Python con salida WAV.
- Generación de avisos pregrabados: producir locuciones para sistemas de megafonía o atención telefónica en portugués, dado el tamaño reducido del modelo (~0,1 GB) que permite ejecución en servidores modestos.
- Prototipado rápido de interfaces conversacionales: usar el modelo en notebooks o scripts de Python para validar flujos de voz antes de invertir en motores comerciales.
- Integración en pipelines de CI/CD para pruebas de regresión de audio: generar muestras de referencia de forma determinista y comparar waveforms en tests automatizados.
- Despliegue en dispositivos de borde: al distribuirse en ONNX y ocupar poco espacio, puede ejecutarse en Raspberry Pi o contenedores ligeros para aplicaciones de domótica con voz en portugués.
- Educación y aprendizaje de idiomas: generar pronunciaciones de texto portugués para ejercicios de escucha, aunque la calidad depende del dataset Common Voice subyacente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (~0,1 GB) se estima un consumo bajo, inferior a 1 GB en FP32.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, GTX 1650, RTX 3060, A100) debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin OVOS (`ovos-tts-plugin-phoonnx`). No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamaño | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/vits-pt-cv | VITS | pt | BSD-3-Clause | ONNX | ~0,1 GB | Hugging Face |
| Coqui tts_models--pt--cv--vits (original) | VITS | pt | BSD-3-Clause | Checkpoint Coqui | no disponible | GitHub Coqui TTS |
| Otros VITS de la colección Phoonnx | VITS | varios | según upstream | ONNX | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan parámetros, métricas de calidad (MOS), ni detalles del dataset de entrenamiento.
- Front-end basado en grafemas: puede producir pronunciaciones incorrectas en palabras con ortografía irregular o extranjerismos.
- Idioma limitado al portugués; no soporta otros idiomas.
- Riesgo de alucinación acústica: como todo TTS, puede generar artefactos o prosodia incorrecta en textos largos o con puntuación atípica.
- Sesgos potenciales derivados del dataset Common Voice (posible sobrerrepresentación de determinados acentos o géneros), no documentados.
- Licencia BSD-3-Clause: permite uso comercial, pero requiere mantener el aviso de copyright y la cláusula de exención de responsabilidad; conviene verificar la cadena de atribución hasta Coqui.
- Dependencia del ecosistema phoonnx/scriptconv para el preprocesado; cambios en estas librerías pueden afectar al comportamiento.
- No apto para clonación de voz ni control expresivo; es un TTS de un solo hablante (según la información disponible).

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-pt-cv
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Checkpoint original Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--pt--cv--vits.zip
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
