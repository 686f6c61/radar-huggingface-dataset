# Phoonnx/vits-mimic3_fi_FI_harri-tapani-ylilammi_low

## Resumen

El modelo `vits-mimic3_fi_FI_harri-tapani-ylilammi_low` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI como parte de su colección de voces para el proyecto Mimic3. La voz concreta, identificada como `harri-tapani-ylilammi_low`, corresponde a un hablante finlandés y está pensada para producir audio en finlandés de Finlandia (fi-FI) a partir de texto. El modelo ha sido empaquetado por Phoonnx, un proyecto que distribuye voces VITS en formato ONNX para su uso con su propia librería de TTS.

La relevancia de este modelo radica en su integración con el ecosistema phoonnx y OVOS (Open Voice OS), lo que facilita su despliegue en asistentes de voz y aplicaciones de síntesis en entornos Python. Al estar en formato ONNX, puede ejecutarse de forma portable tanto en servidores como en dispositivos locales sin necesidad de frameworks de deep learning pesados. Su licencia CC-BY-SA-4.0 permite uso comercial con atribución y compartir bajo la misma licencia.

El modelo es de tamaño reducido (aproximadamente 0,1 GB en el repositorio) y está especializado exclusivamente en síntesis de voz en finlandés. No es un modelo de lenguaje general, sino un generador de audio condicionado por fonemas de entrada, lo que lo hace adecuado para aplicaciones de lectura en voz alta, asistentes y sistemas de accesibilidad en finlandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por fonemas) |
| Tipos de cuantizacion | no disponible (formato ONNX, posible cuantizacion posterior no documentada) |
| Idiomas soportados | finlandes de Finlandia (fi-FI) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. El modelo original fue entrenado por Mycroft AI para la colección Mimic3, utilizando datos de voz del hablante Harri Tapani Ylilammi. La entrada al modelo no es texto crudo, sino fonemas en alfabeto IPA generados por espeak-ng (o su implementación espyak), lo que implica que el front-end de texto debe fonemizar correctamente el finlandés antes de la inferencia.

El empaquetado de Phoonnx convierte los pesos originales a formato ONNX para su ejecución con la librería phoonnx, que gestiona la carga del modelo, la normalización de texto mediante scriptconv y la síntesis de audio. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables típicamente a TTS). La innovación principal es la integración de un pipeline completo de TTS en ONNX con soporte para phonemizer espeak y despliegue en OVOS.

## Capacidades

- Síntesis de voz en finlandés (fi-FI) a partir de texto fonemizado con espeak-ng.
- Generación de audio en formato WAV mediante la API de phoonnx.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en Python y en navegador (phoonnx.js) con entrada espeak o unicode.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingües más allá del finlandés.
- No dispone de modo thinking, visión ni audio de entrada.
- Soporta normalización de texto y conversión de script mediante scriptconv.

## Casos de uso

- Lectura en voz alta de textos en finlandés: el modelo puede sintetizar artículos, noticias o documentos para aplicaciones de accesibilidad, gracias a su especialización en fi-FI y su bajo requisito de recursos.
- Asistentes de voz locales: integrado en OVOS mediante el plugin phoonnx, permite construir asistentes que respondan en finlandés sin depender de servicios en la nube, al ejecutarse en ONNX de forma local.
- Sistemas de navegación o anuncios públicos: puede generar avisos hablados en finlandés para transporte público o aplicaciones de movilidad, con latencia baja al ser un modelo pequeño.
- Audiolibros y contenido educativo: síntesis de material didáctico o libros en finlandés, con la posibilidad de procesar lotes de texto mediante la API de phoonnx.
- Pruebas de integración continua para pipelines de TTS: al ser un modelo ONNX ligero, se puede usar en tests automatizados que verifiquen la generación de audio en finlandés sin necesidad de GPU.
- Prototipado de interfaces de voz en navegador: mediante phoonnx.js, se puede desplegar una demo web que sintetice finlandés en el cliente, útil para validar experiencias de usuario antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de ~0,1 GB, es probable que quepa en CPU y en GPUs de gama baja, pero no se especifica.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (GTX 1050, RTX 3060, etc.) sería suficiente, pero no hay datos oficiales.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 1 GB de VRAM, aunque no se confirma.
- Opciones de despliegue: phoonnx (Python), OVOS con `ovos-tts-plugin-phoonnx`, phoonnx.js (navegador), y potencialmente ONNX Runtime directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-mimic3_fi_FI_harri-tapani-ylilammi_low | VITS | fi-FI | no aplica | CC-BY-SA-4.0 | ONNX | Hugging Face (Phoonnx) |
| Otras voces Mimic3 fi_FI (p. ej. de MycroftAI) | VITS | fi-FI | no aplica | CC-BY-SA-4.0 | ONNX / otros | GitHub MycroftAI/mimic3-voices |
| Modelos TTS multilingües (p. ej. Coqui TTS) | VITS / otros | varios | no aplica | varía | varios | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo sintetiza finlandés de Finlandia; no soporta otros idiomas ni acentos regionales.
- La calidad de la síntesis depende de la fonemización con espeak-ng; el uso de espyak puede producir errores en algunas palabras, según advierte la model card.
- No es un modelo de lenguaje: no genera texto, no razona ni responde preguntas; su única función es convertir texto en audio.
- Riesgo de alucinación no aplica en el sentido de texto, pero puede producir pronunciaciones incorrectas si la entrada no está bien fonemizada.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a compartir obras derivadas bajo la misma licencia; es necesario revisar los términos exactos para producción.
- No se documentan sesgos específicos, pero al estar entrenado con una única voz, puede no representar diversidad de hablantes.
- El repositorio tiene pocas descargas (99) y ninguna estrella, lo que sugiere poca validación comunitaria; se recomienda probar exhaustivamente antes de usarlo en producción.
- No hay información sobre el número de parámetros ni sobre el dataset de entrenamiento, lo que limita la evaluación técnica.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-mimic3_fi_FI_harri-tapani-ylilammi_low
- Repositorio upstream (MycroftAI/mimic3-voices): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/fi_FI/harri-tapani-ylilammi_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS en Hugging Face: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
