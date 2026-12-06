# Phoonnx/vits-de_de-thorsten-low-mycroft_ai

## Resumen

El modelo `vits-de_de-thorsten-low-mycroft_ai` es un sistema de síntesis de voz (text-to-speech) en alemán basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su proyecto Mimic3 y empaquetado por Phoonnx como parte de su colección de voces VITS en formato ONNX. El modelo convierte texto en alemán estándar (`de-DE`) a audio inteligible, tomando como entrada fonemas IPA generados por el fonemizador gruut.

La relevancia de este modelo reside en su naturaleza compacta (repositorio de aproximadamente 0,1 GB) y su formato ONNX, que facilita el despliegue en entornos ligeros y sistemas embebidos, así como su integración con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`. No se trata de un modelo de lenguaje generativo, sino de un sintetizador acústico especializado en una única tarea y un único idioma.

La licencia CC-BY-SA-4.0 permite uso comercial con atribución y compartir-al-igual, lo que lo hace apto para integraciones en productos de asistente de voz, aunque impone obligaciones de licencia derivada. La información técnica pública disponible es limitada (no se especifican parámetros ni contexto), por lo que muchos datos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | aleman (`de-DE`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | ~0,1 GB |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura generativa end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas GAN y de reconstrucción. Este modelo concreto es una voz de baja calidad ("low") del catálogo Mimic3 de Mycroft AI, derivada del conjunto de datos Thorsten, un corpus de voz en alemán. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o fine-tuning adicional.

El modelo se distribuye como un artefacto ONNX listo para inferencia, sin pesos en safetensors ni GGUF. La innovación principal del empaquetado de Phoonnx es la integración del front-end de texto: el texto de entrada se normaliza mediante `scriptconv` y se convierte a fonemas IPA con el fonemizador gruut (`GruutPhonemizer` del módulo `scriptconv.phonemizers.mul`), que alimenta directamente al modelo VITS. No se documentan mecanismos de decodificación especulativa ni atención lineal.

## Capacidades

- Síntesis de voz en alemán estándar (`de-DE`) a partir de texto escrito.
- Conversión de texto a fonemas IPA mediante gruut como paso previo a la síntesis.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración con el ecosistema OVOS/Mycroft como plugin de TTS (`ovos-tts-plugin-phoonnx`).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo de razonamiento explícito.
- Capacidad multilingüe limitada a un único idioma (alemán).
- Voz de calidad "low", orientada a entornos con restricciones de recursos.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en dispositivos con recursos limitados (Raspberry Pi, sistemas OVOS) gracias a su tamaño reducido (~0,1 GB) y su formato ONNX, ofreciendo respuestas habladas en alemán sin depender de la nube.
- Lectura de notificaciones y alertas: en aplicaciones de domótica o monitorización, el modelo puede sintetizar mensajes cortos en alemán de forma local y con baja latencia, evitando enviar texto a servicios externos.
- Accesibilidad para personas con discapacidad visual: conversión de texto en pantalla a voz en alemán dentro de lectores de pantalla o aplicaciones de asistencia, con la ventaja de funcionar offline.
- Prototipado rápido de interfaces de voz: desarrolladores que necesiten una voz alemana funcional para validar un producto pueden desplegar este modelo con `pip install phoonnx` y unas pocas líneas de Python, sin entrenamiento previo.
- Sistemas de megafonía o anuncios automatizados: generación de locuciones pregrabadas en alemán para estaciones, aeropuertos o comercios, donde la calidad "low" es suficiente y prima el coste computacional.
- Pruebas de integración en pipelines de TTS: al ser un artefacto ONNX estandarizado, sirve como referencia para comparar y validar otras voces VITS de la colección Phoonnx en pruebas de regresión de audio.
- Educación y aprendizaje de idiomas: generación de pronunciaciones de ejemplo en alemán para aplicaciones didácticas, aunque la calidad limitada de la voz reduce su idoneidad para usos avanzados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (~0,1 GB) se estima un consumo de memoria muy bajo, apto para CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU y entornos embebidos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (incluso integradas), aunque no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft; al ser ONNX, puede ejecutarse con ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-de_de-thorsten-low-mycroft_ai (este) | VITS | de-DE | ONNX | CC-BY-SA-4.0 | Hugging Face / phoonnx |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | ONNX | variable | Hugging Face / phoonnx |
| Voces Mimic3 originales (Mycroft AI) | VITS | varios | varios | CC-BY-SA-4.0 | GitHub MycroftAI/mimic3-voices |

No se dispone de datos de benchmarks para establecer una comparación cuantitativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Calidad de voz "low": la fidelidad y naturalidad del audio es limitada en comparación con voces de mayor calidad del mismo catálogo.
- Idioma único: solo sintetiza alemán (`de-DE`); no admite otros idiomas ni cambio de voz.
- Dependencia del front-end: requiere el fonemizador gruut y la librería `scriptconv` para funcionar correctamente; un texto mal normalizado puede degradar la pronunciación.
- Sin datos de sesgos: no se documentan sesgos acústicos ni demográficos, pero al derivar del corpus Thorsten podría heredar características del hablante original.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos o pronunciaciones incorrectas en textos fuera de dominio (siglas, nombres propios, números).
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribución y a compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para productos propietarios.
- Sin garantías de soporte: el modelo es un empaquetado comunitario de Phoonnx sobre un upstream de Mycroft AI; no hay SLA ni mantenimiento garantizado.
- Sin información sobre parámetros ni contexto: no es posible estimar con precisión el coste computacional a partir de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-thorsten-low-mycroft_ai
- Repositorio upstream (MycroftAI/mimic3-voices, voz thorsten_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/de_DE/thorsten_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
