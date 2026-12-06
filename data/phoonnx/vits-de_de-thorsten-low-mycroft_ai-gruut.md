# Phoonnx/vits-de_de-thorsten-low-mycroft_ai-gruut

## Resumen

El modelo `vits-de_de-thorsten-low-mycroft_ai-gruut` es un sistema de síntesis de voz (text-to-speech) en alemán basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su suite de voces Mimic 3. Phoonnx lo ha reempaquetado en formato ONNX para integrarlo en su librería de TTS `phoonnx`, lo que permite su ejecución ligera en Python y en el asistente de voz OVOS.

La voz corresponde al hablante "thorsten" en su variante `low`, pensada para entornos con recursos limitados. El modelo recibe fonemas IPA generados por `gruut` a través de la librería `scriptconv`, lo que le permite sintetizar habla alemana a partir de texto normalizado. Su reducido tamaño (unos 0.1 GB en el repositorio) lo hace adecuado para despliegues en dispositivos de borde, asistentes domésticos y sistemas embebidos.

Es relevante ahora porque forma parte del ecosistema de voces Mimic 3 reempaquetadas para phoonnx, una alternativa abierta y ligera a los servicios de TTS en la nube, con licencia CC-BY-SA-4.0 y soporte nativo en el asistente OVOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX ya exportados) |
| Idiomas soportados | alemán (de-DE) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo para el entrenamiento. Permite generar audio de forma directa desde fonemas sin necesidad de un vocoder externo, lo que simplifica el despliegue y reduce la latencia.

El modelo original fue entrenado por Mycroft AI para la voz `de_DE/thorsten_low` dentro del repositorio `mimic3-voices`. No se dispone de información detallada sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La variante `low` sugiere un compromiso entre calidad y coste computacional, adecuada para dispositivos con recursos limitados. La entrada textual se convierte a fonemas IPA mediante `gruut` a través de `scriptconv`.

## Capacidades

- Síntesis de voz en alemán (de-DE) a partir de texto plano.
- Conversión de texto a fonemas IPA mediante el fonemizador `gruut`.
- Generación de audio en formato WAV a través de la API de `phoonnx`.
- Integración como plugin de TTS en el asistente OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución sobre ONNX Runtime, lo que permite despliegue en CPU y dispositivos de borde.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje, al ser un modelo estrictamente de síntesis de voz.

## Casos de uso

- Asistentes de voz domésticos: integración en OVOS mediante el plugin `ovos-tts-plugin-phoonnx` para dar respuestas habladas en alemán en dispositivos como Raspberry Pi, gracias a su reducido tamaño y ejecución ONNX.
- Lectura de notificaciones y alertas: síntesis de mensajes cortos en aplicaciones de domótica o sistemas de monitorización que necesiten anuncios verbales en alemán.
- Accesibilidad: conversión de texto a voz para personas con discapacidad visual en aplicaciones de escritorio o móviles que requieran una voz alemana ligera y offline.
- Sistemas embebidos sin conexión: despliegue en dispositivos con conectividad limitada o requisitos de privacidad, al no depender de servicios en la nube.
- Prototipado rápido de interfaces conversacionales: uso de la API de `phoonnx` para generar audio de prueba en pipelines de desarrollo de asistentes en alemán.
- Audiolibros o podcasts automatizados de bajo coste: generación de narraciones en alemán para contenidos de dominio público o internos, siempre respetando la licencia CC-BY-SA-4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de ~0.1 GB en ONNX, puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, una GTX 1050 o superior es más que suficiente.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde (Raspberry Pi 4 en adelante, según la carga).
- Opciones de despliegue: `phoonnx` con ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS, integración directa en Python mediante `TTSModelManager`.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la longitud del texto, pero al ser un modelo `low` se espera una latencia baja en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-de_de-thorsten-low-mycroft_ai-gruut | VITS | Alemán | ~0.1 GB | CC-BY-SA-4.0 | ONNX |
| Otras voces Mimic 3 (p. ej. thorsten_high) | VITS | Alemán | no disponible | CC-BY-SA-4.0 | ONNX |
| Piper (voces alemanas) | VITS | Alemán | ~0.05-0.1 GB | MIT / varias | ONNX |
| Coqui TTS (modelos alemanes) | VITS / Tacotron | Alemán | variable | MPL-2.0 / varias | PyTorch |

La comparación con Piper es la más directa, ya que ambos empaquetan VITS en ONNX para despliegue ligero; sin embargo, no se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en síntesis de voz; no realiza comprensión ni generación de texto.
- Solo soporta alemán (de-DE); no es multilingüe.
- La licencia CC-BY-SA-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario.
- Al ser una variante `low`, la calidad de audio puede ser inferior a la de modelos más grandes; no se dispone de métricas objetivas (MOS) en la información proporcionada.
- Requiere el fonemizador `gruut` y la librería `scriptconv` para el preprocesado, lo que añade dependencias al despliegue.
- No se dispone de información sobre sesgos del hablante ni sobre la composición del dataset de entrenamiento.
- No se han publicado benchmarks ni evaluaciones subjetivas en la información disponible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/vits-de_de-thorsten-low-mycroft_ai-gruut)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
- [Voces Mimic 3 de Mycroft AI (upstream)](https://github.com/MycroftAI/mimic3-voices/tree/master/voices/de_DE/thorsten_low)
