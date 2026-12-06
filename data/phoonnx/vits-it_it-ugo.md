# Phoonnx/vits-it_it-ugo

## Resumen

vits-it_it-ugo es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx en formato ONNX para su uso con la librería phoonnx. El modelo original fue entrenado por Einrich99 como parte del proyecto PiperTTS-UGO-Italian (variante medium) y está diseñado específicamente para la síntesis de voz en italiano (it-IT). Su propósito es convertir texto en audio de forma local y ligera, sin depender de servicios en la nube.

La relevancia de este modelo radica en su naturaleza compacta (el repositorio ocupa aproximadamente 0,1 GB) y su integración con el ecosistema phoonnx/OVOS, lo que lo hace adecuado para asistentes de voz embebidos, sistemas domóticos y aplicaciones de accesibilidad que requieran TTS offline en italiano. Al estar en formato ONNX, puede ejecutarse tanto en Python como en el navegador mediante phoonnx.js.

El modelo emplea fonemas espeak/IPA como entrada de texto, lo que requiere la instalación de espeak-ng o del port espyak incluido en phoonnx. Su licencia CC-BY-4.0 permite uso comercial con atribución. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), una arquitectura generativa condicional que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado de forma conjunta. VITS produce audio de forma end-to-end a partir de fonemas, sin necesidad de un vocoder separado en tiempo de inferencia.

La entrada de texto se procesa mediante fonemización con espeak-ng (fonemas en alfabeto IPA), gestionada por la librería scriptconv a través del componente `EspeakPhonemizer`. El modelo es una conversión del checkpoint original de Einrich99 (PiperTTS-UGO-Italian, variante medium) al formato ONNX para su ejecución con phoonnx. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en italiano a partir de texto escrito.
- Generación de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Ejecución local en Python y en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- Fonemización mediante espeak-ng o el port espyak integrado en phoonnx.
- Integración con el gestor de voces de phoonnx (`TTSModelManager`), que permite cargar y combinar voces.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz domésticos (OVOS/Mycroft): el modelo se integra como plugin TTS en `mycroft.conf`, permitiendo respuestas habladas en italiano en un asistente local sin conexión a Internet.
- Aplicaciones de accesibilidad: lectura en voz alta de textos en italiano para personas con discapacidad visual, ejecutándose de forma local en el dispositivo gracias al reducido tamaño del modelo (0,1 GB).
- Sistemas de navegación o información al viajero: anuncios de voz dinámicos en italiano generados en tiempo real en dispositivos embebidos con recursos limitados.
- Audioguías y contenido turístico: generación de narraciones en italiano para museos o puntos de interés, pregenerando audio o sintetizándolo bajo demanda.
- Integración web mediante phoonnx.js: síntesis de voz en el navegador para aplicaciones de e-learning o interfaces conversacionales en italiano, sin enviar texto a servidores externos.
- Prototipado de interfaces de voz: desarrollo rápido de demos y pruebas de concepto de TTS en italiano usando la API de Python de phoonnx y el gestor de voces.
- Automatización de avisos y notificaciones: generación de mensajes de voz en italiano en pipelines de CI/CD o sistemas de alertas, aprovechando la naturaleza offline y ligera del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere un modelo muy ligero que puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; por su tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente, y probablemente también la CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido tamaño de los pesos ONNX.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-it_it-ugo (este modelo) | VITS | it-IT | CC-BY-4.0 | ONNX | Hugging Face (Phoonnx) |
| PiperTTS-UGO-Italian (Einrich99) | VITS | it-IT | CC-BY-4.0 | no disponible | Hugging Face (Einrich99) |
| Otras voces VITS de la colección Phoonnx | VITS | varios | según modelo | ONNX | Hugging Face (colección VITS) |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente TTS: no realiza comprensión de texto, razonamiento ni generación de lenguaje; solo convierte fonemas en audio.
- Dependencia de espeak-ng: la fonemización requiere espeak-ng instalado o el port espyak; este último puede producir fonemas distintos y hacer que el modelo pronuncie mal algunas palabras.
- Idioma limitado al italiano (it-IT); no soporta otros idiomas.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí puede producir pronunciaciones incorrectas ante texto no normalizado o fonemas atípicos.
- Sesgos: no se documentan sesgos específicos, pero al derivar de un corpus de voz concreto puede reflejar las características del hablante o hablantes originales.
- Licencia CC-BY-4.0: permite uso comercial siempre que se atribuya la autoría; es necesario conservar la atribución a Einrich99 y Phoonnx.
- No se dispone de información sobre la calidad objetiva (MOS) ni sobre el rendimiento en producción; se recomienda evaluar la inteligibilidad y naturalidad antes de desplegar.
- El modelo está empaquetado para phoonnx; su uso fuera de ese ecosistema requeriría adaptar la inferencia ONNX manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-it_it-ugo
- Modelo upstream (Einrich99/PiperTTS-UGO-Italian): https://huggingface.co/Einrich99/PiperTTS-UGO-Italian/tree/main/medium
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
