# Phoonnx/coqui-vits-bg-cv-vits

## Resumen

Phoonnx/coqui-vits-bg-cv-vits es un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, originalmente entrenado por Coqui y empaquetado por Phoonnx en formato ONNX para su uso con la librería phoonnx. El modelo sintetiza habla en búlgaro (bg-BG) a partir de texto de entrada representado como grafemas, es decir, sin un paso intermedio de fonemización basado en diccionario fonético. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja el tamaño compacto típico de los modelos VITS orientados a inferencia en tiempo real.

El modelo procede del paquete oficial `tts_models--bg--cv--vits` publicado en la release v0.8.0 de Coqui TTS, y se ha reconvertido a ONNX para integrarse en el ecosistema phoonnx, que incluye un plugin para OVOS. Su relevancia radica en que ofrece una voz búlgara lista para desplegar en asistentes de voz y sistemas embebidos sin depender del stack original de Coqui, con una licencia permisiva BSD-3-Clause.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos exactos de entrenamiento más allá de que la voz se entrenó sobre el corpus Common Voice en búlgaro. La ficha se completa con los datos disponibles y se marca explícitamente como no disponible todo aquello que la model card no documenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por frase) |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | búlgaro (bg-BG) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | grafemas (GraphemePhonemizer de scriptconv) |
| Tamaño del repositorio | ~0,1 GB |
| Librería de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotónico, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo entrenado con pérdidas de dominio temporal y espectral. El resultado es un modelo que genera formas de onda directamente a partir de la secuencia de entrada, sin necesidad de un vocoder externo, lo que reduce la latencia y simplifica el despliegue.

Según la model card, el modelo se entrenó sobre el corpus Common Voice en búlgaro y emplea una entrada basada en grafemas mediante el `GraphemePhonemizer` de scriptconv, en lugar de una fonemización con diccionario. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o ajuste fino posteriores. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz en búlgaro (bg-BG) a partir de texto escrito.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Procesamiento de entrada por grafemas, sin dependencia de un lexicón fonético específico.
- Integración con OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en Python mediante `TTSModelManager` y carga de voces por identificador (`coqui/bg-cv-vits`).
- Inferencia en formato ONNX, adecuada para despliegue ligero.
- No se documentan capacidades de clonación de voz, control de emoción, multilingüismo ni tool calling.

## Casos de uso

- Asistentes de voz en búlgaro: el modelo puede integrarse en OVOS como motor TTS para responder a comandos y consultas en búlgaro, gracias al plugin oficial y a la configuración mediante `mycroft.conf`.
- Lectura de contenido en aplicaciones móviles o de escritorio: al ser un modelo ONNX de aproximadamente 0,1 GB, puede empaquetarse en aplicaciones que necesiten síntesis de voz local sin conexión a servicios en la nube.
- Accesibilidad para personas con discapacidad visual: permite convertir texto de interfaces, documentos o notificaciones en audio búlgaro en tiempo real.
- Sistemas de información pública: anuncios automatizados en estaciones, aeropuertos o edificios donde se requiera locución en búlgaro con bajo coste de infraestructura.
- Prototipado de productos de voz: la licencia BSD-3-Clause y el formato ONNX facilitan la experimentación y la integración en pipelines de desarrollo sin restricciones comerciales severas.
- Investigación en TTS: sirve como referencia de una voz VITS entrenada sobre Common Voice para comparaciones y estudios de calidad en lenguas eslavas del sur.
- Generación de audiolibros o pódcast de bajo coste: para contenidos en búlgaro donde se priorice la disponibilidad local frente a la naturalidad máxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (~0,1 GB), es plausible ejecutarlo en CPU y en GPUs de gama baja, pero no se confirma en la documentación.
- GPU recomendadas: no disponible. Dado el tamaño del modelo, cualquier GPU consumer moderna debería ser suficiente, aunque no se aportan cifras oficiales.
- ¿Cabe en GPU consumer? No confirmado, pero el tamaño del artefacto sugiere que sí.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecución mediante ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/coqui-vits-bg-cv-vits | VITS | bg-BG | no aplica | BSD-3-Clause | ONNX | Hugging Face |
| Coqui tts_models--bg--cv--vits | VITS | bg-BG | no aplica | BSD-3-Clause | PyTorch (upstream) | GitHub releases de Coqui |
| Otras voces VITS de la colección Phoonnx | VITS | varios | no aplica | según modelo | ONNX | Hugging Face (colección VITS) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta búlgaro (bg-BG); no se documentan otros idiomas.
- La entrada se realiza por grafemas, lo que puede reducir la precisión de pronunciación en palabras con ortografía irregular o extranjerismos.
- No se documentan sesgos específicos, pero al entrenarse sobre Common Voice puede heredar sesgos de género, edad o acento presentes en el corpus.
- Riesgo de alucinación en TTS: puede producir pronunciaciones incorrectas o artefactos en texto no visto durante el entrenamiento.
- No se especifican limitaciones de longitud de entrada; se recomienda procesar por frases.
- La licencia BSD-3-Clause permite uso comercial, pero conviene revisar las condiciones del corpus Common Voice y del modelo upstream de Coqui.
- El modelo está empaquetado para phoonnx; su uso fuera de esa librería requiere convertir o cargar el ONNX manualmente.
- No se documentan métricas de calidad (MOS, WER) ni comparativas objetivas con otras voces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-bg-cv-vits
- Modelo upstream de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--bg--cv--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
