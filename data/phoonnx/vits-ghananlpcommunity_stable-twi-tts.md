# Phoonnx/vits-ghananlpcommunity_stable-twi-tts

## Resumen

El modelo `Phoonnx/vits-ghananlpcommunity_stable-twi-tts` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por GhanaNLP bajo el nombre `ghananlpcommunity/stable-twi-tts` y empaquetado por Phoonnx en formato ONNX para su uso con la librería `phoonnx`. El modelo convierte texto en twi (idioma akan hablado en Ghana, código ISO `tw`) en audio inteligible, partiendo de fonemas generados por espeak-ng en alfabeto IPA.

El repositorio tiene un tamaño aproximado de 0,1 GB, lo que lo convierte en un modelo ligero apto para despliegue en entornos con recursos limitados, incluidos dispositivos de borde y navegadores (a través de `phoonnx.js`). Está pensado para integrarse en asistentes de voz y sistemas OVOS/Mycroft, así como en pipelines de TTS personalizados en Python.

Su relevancia radica en ser una de las pocas alternativas open source para síntesis de voz en twi, un idioma de bajos recursos, con una licencia que restringe el uso comercial (CC BY-NC 4.0). El modelo no está pensado para generar voz de alta fidelidad ni para clonación, sino para producir habla inteligible en un idioma con escasa cobertura tecnológica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repo declara formato ONNX) |
| Idiomas soportados | twi (`tw`) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. El resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado. En este caso, el modelo se distribuye en formato ONNX para su ejecución con `phoonnx`, que actúa como runtime y capa de gestión de voces.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La model card únicamente indica que el modelo procede de `ghananlpcommunity/stable-twi-tts` y que la entrada textual se procesa mediante espeak-ng (o el port espyak) para obtener fonemas IPA. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) en twi a partir de texto escrito en ese idioma.
- Conversión de texto a fonemas IPA mediante espeak-ng (o espyak como alternativa).
- Generación de audio en formato WAV a través de la API de `phoonnx`.
- Integración con asistentes de voz OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante `phoonnx.js` (demo disponible en tigregotico.pt/demo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada al twi; no se declaran otros idiomas.

## Casos de uso

- Asistentes de voz en twi para OVOS/Mycroft: el modelo se integra como plugin TTS y permite que un asistente doméstico responda en twi, usando la configuración `mycroft.conf` documentada en la model card.
- Lectura de contenido en twi para accesibilidad: convertir artículos, noticias o documentos en audio para usuarios con discapacidad visual o dificultades de lectura, aprovechando el tamaño reducido del modelo (~0,1 GB) para despliegue en dispositivos de bajo coste.
- Aplicaciones educativas en Ghana: generar pronunciaciones de ejemplo en twi para materiales de aprendizaje de idiomas, con la ventaja de ser un modelo open source adaptado a un idioma de bajos recursos.
- Integración en navegador con `phoonnx.js`: síntesis de voz en el cliente sin enviar texto a servidores, útil para aplicaciones web de lectura o interacción por voz en twi.
- Sistemas de información pública: anuncios automatizados en twi (por ejemplo, avisos meteorológicos o sanitarios) generados por lotes mediante la API de Python de `phoonnx`.
- Prototipado de interfaces conversacionales en twi: desarrolladores que necesiten validar un producto de voz en este idioma pueden usar el modelo como base sin coste de licencia para investigación y pruebas no comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; dado el tamaño del repositorio (~0,1 GB), es previsible que quepa en GPUs con pocos GB de VRAM, pero no se confirma.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado, pero el tamaño del modelo sugiere que sí en la mayoría de GPUs consumer modernas; no hay datos oficiales.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS/Mycroft), `phoonnx.js` (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-ghananlpcommunity_stable-twi-tts | VITS | twi | CC BY-NC 4.0 | ONNX | Hugging Face |
| ghananlpcommunity/stable-twi-tts (upstream) | VITS | twi | CC BY-NC 4.0 | no disponible | Hugging Face |
| Otros modelos VITS de la colección Phoonnx | VITS | varios | variable | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial sin autorización expresa; cualquier producto o servicio de pago que use este modelo requiere licencia adicional.
- Dependencia de espeak-ng: la calidad de la síntesis depende de la correcta fonemización; el uso de espyak en lugar de espeak-ng puede producir pronunciaciones incorrectas en algunas palabras, según advierte la model card.
- Cobertura limitada a twi: no soporta otros idiomas ni cambio de voz multilingüe.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos de un idioma de bajos recursos, es probable que tenga menor robustez ante variaciones dialectales o texto ruidoso; no hay datos oficiales al respecto.
- Riesgo de alucinación en TTS: puede generar pronunciaciones incorrectas o audio ininteligible ante texto fuera del dominio de entrenamiento, aunque no se cuantifica.
- No apto para clonación de voz ni para síntesis expresiva de alta fidelidad; es un modelo orientado a inteligibilidad.
- Sin datos de benchmarks ni de latencia, lo que dificulta evaluar su idoneidad para producción en tiempo real.

## Enlaces

- [Hugging Face: Phoonnx/vits-ghananlpcommunity_stable-twi-tts](https://huggingface.co/Phoonnx/vits-ghananlpcommunity_stable-twi-tts)
- [Modelo upstream: ghananlpcommunity/stable-twi-tts](https://huggingface.co/ghananlpcommunity/stable-twi-tts)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Repositorio phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo en navegador](https://tigregotico.pt/demo)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
