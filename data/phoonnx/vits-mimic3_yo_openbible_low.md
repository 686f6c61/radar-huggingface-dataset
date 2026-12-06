# Phoonnx/vits-mimic3_yo_openbible_low

## Resumen

`vits-mimic3_yo_openbible_low` es un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por Mycroft AI dentro del proyecto Mimic3 y empaquetado por Phoonnx en formato ONNX para su uso con la librería `phoonnx`. El modelo sintetiza voz en yoruba (`yo`), una lengua nigeriana, y su nombre interno es `vits-yo-openbible-low-epitran`, lo que indica que fue entrenado sobre un corpus basado en la Open Bible y que su variante es de calidad "low" (modelo ligero, presumiblemente con menor número de parámetros o menor frecuencia de muestreo).

La relevancia de este modelo radica en dos factores. Por un lado, cubre una lengua de bajos recursos en el ecosistema TTS, donde la oferta de voces neuronales abiertas es escasa. Por otro, su empaquetado como ONNX y su integración con el stack OVOS (Open Voice OS) lo hacen directamente desplegable en asistentes de voz autoalojados, sin depender de servicios en la nube. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que se trata de un modelo compacto.

El modelo no está pensado como un sistema TTS generalista ni multilingüe: es una voz concreta para yoruba, con un front-end fonemizador basado en Epitran que convierte el texto a fonemas IPA antes de la síntesis. Su licencia CC-BY-SA-4.0 permite uso comercial con atribución y compartir-al-igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | yoruba (`yo`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas Epitran en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional condicionado por alineamientos monotónicos (MAS, Monotonic Alignment Search), un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas GAN, además de una pérdida de reconstrucción espectral y una pérdida de duración. El resultado es un modelo que genera waveforms directamente a partir de fonemas, sin necesidad de un vocoder externo.

En este caso concreto, el modelo procede del repositorio `mimic3-voices` de Mycroft AI, en la ruta `voices/yo/openbible_low`. El sufijo "openbible" sugiere que el corpus de entrenamiento se basa en grabaciones de la Biblia abierta en yoruba, y "low" indica una variante de calidad reducida (probablemente menor resolución o menor tamaño que las variantes "high" o "medium" del mismo proyecto). No se dispone de información sobre el número de horas de audio, el número de tokens de entrenamiento ni la composición exacta del dataset. El front-end de texto no forma parte del modelo: `phoonnx` delega la normalización y la conversión a fonemas en la librería `scriptconv`, usando `EpitranPhonemizer` del módulo `scriptconv.phonemizers.mul` (extra `scriptconv[epitran]`).

## Capacidades

- Síntesis de voz en yoruba a partir de texto escrito, con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante Epitran como paso previo a la síntesis.
- Integración nativa con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionable desde `mycroft.conf`.
- Uso programático en Python a través de `TTSModelManager` y el método `synthesize_wav`.
- Ejecución sobre ONNX Runtime, lo que permite inferencia en CPU sin GPU dedicada.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo TTS.
- No dispone de modo "thinking", visión, audio de entrada ni capacidades multimodales más allá de la síntesis.
- Cobertura multilingüe limitada a una única lengua (`yo`).

## Casos de uso

- Asistentes de voz autoalojados en yoruba: integración en OVOS como módulo TTS para responder a comandos de voz y consultas en esta lengua, sin enviar texto a servicios externos.
- Lectura de contenido escrito en yoruba: conversión de artículos, documentación o textos religiosos (dado el origen Open Bible del corpus) a audio para consumo pasivo.
- Accesibilidad para personas con discapacidad visual: narración de interfaces o documentos en yoruba en entornos de escritorio o dispositivos de bajo consumo, gracias a la ejecución en CPU vía ONNX.
- Sistemas de información pública: anuncios automatizados en yoruba en estaciones, aeropuertos o servicios municipales, donde se requiere una voz sintética consistente y desplegable localmente.
- Investigación en lenguas de bajos recursos: uso como línea base para experimentos de TTS en yoruba, comparación de arquitecturas o evaluación de fonemizadores Epitran frente a alternativas.
- Prototipado de aplicaciones de aprendizaje de idiomas: generación de ejemplos de pronunciación en yoruba para materiales educativos, con la salvedad de que la calidad "low" puede limitar la fidelidad prosódica.
- Integración en pipelines de generación de audiolibros o pódcasts en yoruba: síntesis por lotes de capítulos completos mediante scripts en Python con `phoonnx`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (~0,1 GB) se espera un consumo de memoria muy reducido, del orden de cientos de MB, ejecutable en CPU.
- GPU recomendadas: no es necesario GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, una GTX 1060 o superior sería más que suficiente, aunque no aporta ventajas claras frente a CPU para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1 GB de memoria libre, e incluso en dispositivos embebidos tipo Raspberry Pi (sujeto a pruebas).
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime directamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput: no disponibles. La variante "low" sugiere tiempos de síntesis reducidos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto / entrada | Disponibilidad |
|---|---|---|---|---|---|---|
| `Phoonnx/vits-mimic3_yo_openbible_low` | VITS | yoruba | CC-BY-SA-4.0 | ONNX | fonemas IPA (Epitran) | Hugging Face, phoonnx, OVOS |
| Otras voces Mimic3 de Mycroft AI (p. ej. `en_US`, `sw`) | VITS | varias | CC-BY-SA-4.0 (segun repo upstream) | ONNX | fonemas / texto normalizado | Hugging Face, phoonnx |
| Coqui TTS (voces multilingües) | VITS / Tacotron2 | múltiples | MPL-2.0 / CPML | PyTorch, ONNX | texto | Coqui, Hugging Face |
| Piper TTS | VITS | múltiples | MIT (mayoría de voces) | ONNX | fonemas | Hugging Face, GitHub |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) entre estos modelos en la información proporcionada. La comparación se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Modelo mono-idioma: solo sintetiza yoruba; introducir texto en otro idioma producirá una salida incorrecta o ininteligible.
- Calidad "low": la variante está pensada para recursos limitados, por lo que la naturalidad y prosodia serán inferiores a las de voces "high" o "medium" del mismo proyecto.
- Dependencia del fonemizador Epitran: errores en la conversión a IPA (por ejemplo, con neologismos, siglas o préstamos) se traducirán directamente en una pronunciación incorrecta.
- Sesgos del corpus: al estar entrenado sobre Open Bible, el modelo puede reflejar el estilo, el registro y la distribución léxica de ese texto, con posible degradación en dominios muy distintos (lenguaje técnico, coloquial o moderno).
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos, ruidos o prosodia anómala en entradas fuera de distribución.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribución y que las obras derivadas se compartan bajo la misma licencia; conviene revisar las implicaciones para productos propietarios que incorporen el modelo o sus salidas.
- Sin garantías de producción: no se documentan métricas de calidad, latencia ni pruebas de estrés; se recomienda evaluar en el dominio objetivo antes de desplegar.
- Fecha de creación del repositorio (2026-11-14) y actualización (2026-11-17): verificar que la versión descargada coincide con la esperada, dado el corto intervalo entre ambas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-mimic3_yo_openbible_low
- Repositorio upstream (MycroftAI/mimic3-voices, voz `yo/openbible_low`): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/yo/openbible_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS empaquetada para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
