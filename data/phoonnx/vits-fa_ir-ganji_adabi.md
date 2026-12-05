# Phoonnx/vits-fa_ir-ganji_adabi

## Resumen

vits-fa_ir-ganji_adabi es un modelo de síntesis de voz (text-to-speech) en formato ONNX, basado en la arquitectura VITS y empaquetado por Phoonnx para su uso con la librería homónima. El modelo original fue entrenado por SadeghK dentro del proyecto persian-text-to-speech, en la variante de voz "ganji-adabi", y Phoonnx lo ha adaptado al formato ONNX y a su pipeline de inferencia, de modo que puede ejecutarse tanto en Python como en el ecosistema OVOS.

El modelo resuelve la conversión de texto en persa (fa-IR) a audio inteligible, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. Su relevancia radica en que cubre un idioma con escasa representación en el ecosistema TTS open source y lo hace con una licencia permisiva (Apache 2.0) y un tamaño de repositorio reducido (0,1 GB), lo que facilita su despliegue en entornos con recursos limitados.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos exactos de entrenamiento en la documentación proporcionada. El modelo está pensado exclusivamente para inferencia de TTS, no para generación de texto ni otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa-IR) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. VITS genera audio de forma directa a partir de fonemas sin necesidad de un vocoder separado, lo que simplifica el despliegue y reduce la latencia respecto a pipelines en cascada.

El modelo original fue desarrollado por SadeghK dentro del repositorio persian-text-to-speech, en la carpeta farsi/ganji-adabi. Phoonnx lo ha convertido a ONNX y lo ha integrado en su librería, añadiendo una etapa de front-end textual basada en scriptconv, que normaliza el texto y lo convierte en fonemas espeak. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino específicas.

## Capacidades

- Síntesis de voz en persa (fa-IR) a partir de texto escrito.
- Generación de audio en formato WAV mediante la API de phoonnx.
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que permite control preciso de la pronunciación.
- Integración con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecución en navegador a través de phoonnx.js, con demo disponible en tigregotico.pt/demo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Capacidad multilingüe limitada exclusivamente al persa.

## Casos de uso

- Asistentes de voz en persa: el modelo puede integrarse en un asistente doméstico basado en OVOS para leer respuestas en voz alta, aprovechando el plugin ovos-tts-plugin-phoonnx y la configuración mediante mycroft.conf.
- Lectura de contenidos web en persa: un servicio backend puede recibir texto de un artículo y generar un archivo WAV con phoonnx para su reproducción o descarga, gracias al reducido tamaño del modelo (0,1 GB).
- Audiolibros y narración automatizada: la entrada por fonemas IPA permite ajustar la pronunciación de términos concretos, útil para narraciones largas donde la consistencia fonética es importante.
- Accesibilidad para personas con discapacidad visual: integración en aplicaciones de lectura de pantalla que necesiten una voz persa con licencia permisiva y sin dependencia de servicios en la nube.
- Pruebas de concepto y prototipos de TTS: el formato ONNX y la instalación mediante pip permiten montar un pipeline de síntesis en pocos minutos en entornos de desarrollo.
- Investigación en fonética persa: la posibilidad de alimentar fonemas IPA directamente facilita experimentos controlados sobre pronunciación y prosodia.
- Generación de avisos y notificaciones habladas: en sistemas de mensajería o domótica que operen en persa, el modelo puede sintetizar mensajes cortos con baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere que el modelo es ligero y probablemente quepa en GPUs de gama baja o incluso en CPU.
- GPU recomendadas: no disponibles; por el tamaño, es probable que funcione en GPUs consumer como GTX 1660, RTX 3060 o superiores, aunque no hay datos confirmados.
- Cabe en GPU consumer: probablemente sí, dado el tamaño reducido del repositorio, aunque no se confirma en la documentación.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, otros modelos TTS open source como Piper o Coqui TTS cubren múltiples idiomas, pero no se han encontrado datos concretos para comparar parámetros, contexto o rendimiento con este modelo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vits-fa_ir-ganji_adabi | no disponible | no disponible | Apache 2.0 | Hugging Face, ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta persa (fa-IR); no es multilingüe.
- La entrada debe proporcionarse como fonemas espeak-ng en IPA; sin espeak-ng instalado, el modelo no funciona correctamente.
- Si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No se dispone de información sobre sesgos, riesgo de alucinación o calidad de la prosodia en dominios específicos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento originales de SadeghK.
- No apto para tareas de generación de texto, razonamiento, código o visión.
- No se han publicado métricas objetivas de calidad (MOS, WER) en la documentación disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-fa_ir-ganji_adabi
- Modelo upstream: https://huggingface.co/SadeghK/persian-text-to-speech/tree/main/farsi/ganji-adabi
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
