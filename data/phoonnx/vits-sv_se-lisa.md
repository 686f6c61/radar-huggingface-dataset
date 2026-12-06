# Phoonnx/vits-sv_se-lisa

## Resumen

vits-sv_se-lisa es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería ONNX de TTS. El modelo original procede de wezzmeister, dentro del repositorio de voces Piper (wezzmeister/piper-voices), y ha sido adaptado al formato y al pipeline de Phoonnx. Su función es convertir texto en sueco de Suecia (sv-SE) en audio inteligible, partiendo de fonemas espeak en alfabeto IPA como entrada.

El modelo es relevante para desarrolladores que necesitan una voz sueca ligera, ejecutable en local y con dependencias mínimas. Al estar empaquetado en ONNX y contar con solo 0,1 GB de tamaño de repositorio, es adecuado para despliegues en entornos con recursos limitados, asistentes de voz embebidos y sistemas OVOS/Mycroft. La licencia MIT facilita su integración comercial sin restricciones adicionales.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos exactos de entrenamiento en la documentación proporcionada. La model card se centra en el uso práctico del modelo y en su cadena de procesamiento de texto, no en detalles arquitectónicos internos más allá de la referencia a VITS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco de Suecia (sv-SE) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un enfoque end-to-end para síntesis de voz que combina inferencia variacional, normalización de flujo y aprendizaje adversarial para generar audio directamente a partir de fonemas. VITS es conocida por producir voz de calidad natural sin necesidad de un vocoder separado, integrando generación de mel-espectrograma y vocoder en un único modelo. La model card no detalla el número de parámetros ni la configuración exacta de capas.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no habituales en TTS). El modelo original fue entrenado por wezzmeister dentro del ecosistema Piper, y Phoonnx lo ha empaquetado para su ejecución con ONNX. La cadena de texto utiliza el fonemizador `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`, que depende de espeak-ng para generar los fonemas IPA.

## Capacidades

- Síntesis de voz a partir de texto en sueco de Suecia (sv-SE).
- Generación de audio en formato WAV mediante la API de Phoonnx.
- Entrada basada en fonemas espeak en alfabeto IPA, lo que permite un control fonético preciso.
- Integración con OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador a través de phoonnx.js (con entrada espeak o unicode).
- Normalización y conversión de texto mediante la librería scriptconv.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo exclusivamente TTS).
- No dispone de capacidades de visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en sueco: el modelo puede integrarse en OVOS/Mycroft para leer respuestas del asistente en sv-SE, gracias a su plugin oficial y a su reducido tamaño (0,1 GB), que permite ejecución en dispositivos de bajos recursos.
- Lectura de notificaciones y alertas: en sistemas embebidos o domóticos, el modelo puede sintetizar mensajes cortos en sueco con latencia baja al ejecutarse en ONNX sin necesidad de GPU dedicada.
- Accesibilidad para personas con discapacidad visual: conversión de texto a voz en sueco para lectores de pantalla o aplicaciones de lectura, con la ventaja de una licencia MIT que permite distribución libre.
- Aplicaciones web de aprendizaje de idiomas: phoonnx.js permite ejecutar la voz en el navegador, de modo que un sitio educativo puede ofrecer pronunciación sueca sin enviar texto a servidores externos.
- Generación de audiolibros o contenido narrado en sueco: el modelo puede procesar fragmentos de texto largos de forma secuencial, aunque la calidad y naturalidad dependerán del modelo VITS subyacente.
- Prototipado de interfaces conversacionales: al ser un modelo ligero y con licencia permisiva, es adecuado para pruebas de concepto de IVR o chatbots de voz en sueco antes de invertir en modelos comerciales.
- Sistemas de anuncios públicos o transporte: síntesis de mensajes pregrabados dinámicamente en sueco para paneles informativos, con despliegue en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB), es probable que quepa en GPUs con 2 GB o menos, e incluso en CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeño, cualquier GPU moderna (RTX 3060, RTX 4090, A100) puede ejecutarlo, pero no es necesario hardware dedicado.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador, y ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Parametros | Contexto |
|---|---|---|---|---|---|---|
| vits-sv_se-lisa (Phoonnx) | VITS | sv-SE | MIT | ONNX | no disponible | no aplica |
| Piper voices (wezzmeister) | VITS | sv-SE y otros | MIT (según upstream) | ONNX | no disponible | no aplica |
| Modelos TTS comerciales (p. ej. Azure TTS) | no disponible | multilingüe | propietaria | API | no disponible | no aplica |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La principal diferencia frente a alternativas comerciales es la licencia MIT y la ejecución local sin dependencia de API.

## Limitaciones y advertencias

- El modelo solo soporta sueco de Suecia (sv-SE); no está entrenado para otros idiomas ni variantes regionales.
- La entrada debe ser texto normalizado y fonemizado con espeak-ng; si se usa espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No se dispone de información sobre sesgos de género, acento o dialecto en la voz generada.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí puede producir pronunciaciones incorrectas o artefactos de audio en palabras fuera del dominio de entrenamiento.
- No se han publicado métricas objetivas (MOS, WER) ni benchmarks en la información disponible, lo que dificulta evaluar su calidad frente a alternativas.
- La licencia MIT permite uso comercial, pero se recomienda verificar los términos del release upstream (wezzmeister/piper-voices) por si hubiera condiciones adicionales.
- El modelo está empaquetado para phoonnx; su uso fuera de esa librería requiere adaptar el pipeline de fonemización y ejecución ONNX.
- No soporta SSML avanzado ni control de prosodia más allá de lo que permita la fonemización de espeak.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/vits-sv_se-lisa)
- [Repositorio upstream wezzmeister/piper-voices](https://huggingface.co/wezzmeister/piper-voices)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
- [Repositorio phoonnx en GitHub](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv en GitHub](https://github.com/TigreGotico/scriptconv)
- [Repositorio phoonnx.js en GitHub](https://github.com/TigreGotico/phoonnx.js)
- [Demo en vivo de phoonnx.js](https://tigregotico.pt/demo)
