# Phoonnx/vits-mimic3_gu_IN_cmu-indic_low

## Resumen

El modelo `vits-mimic3_gu_IN_cmu-indic_low` es un sintetizador de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su proyecto Mimic3 y empaquetado por Phoonnx en formato ONNX para su librería de inferencia TTS. El modelo convierte texto en gujarati (`gu-IN`) en audio inteligible, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA en lugar de texto crudo.

La relevancia de este modelo reside en su naturaleza ligera (repositorio de 0,1 GB) y su empaquetado ONNX, que permite ejecutarlo en entornos con recursos limitados, como asistentes de voz embebidos o sistemas OVOS (Open Voice OS). Es una voz de baja calidad ("low"), pensada para priorizar velocidad y huella de memoria sobre fidelidad acústica.

Se trata de un modelo especializado y de nicho: una única voz para un único idioma, sin capacidades de razonamiento, generación de texto ni visión. Su utilidad práctica se limita a la síntesis de voz en gujarati dentro de pipelines TTS concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; la entrada es texto/fonemas) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | gujarati (`gu-IN`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es un modelo generativo end-to-end que combina un encoder de texto, un predictor de duración basado en alineamiento monotónico, un decoder basado en normalizing flows y un discriminador adversarial entrenado con pérdidas GAN, además de un vocoder integrado. Esta arquitectura permite sintetizar audio directamente desde fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

El modelo original fue entrenado por Mycroft AI como parte del conjunto de voces Mimic3, concretamente la voz `gu_IN/cmu-indic_low`, derivada del corpus CMU Indic. La variante "low" indica una configuración de menor calidad o menor tamaño orientada a eficiencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). Phoonnx se limita a empaquetar los pesos en ONNX y a proporcionar la integración con espeak-ng para la fonemización.

## Capacidades

- Síntesis de voz (text-to-speech) en gujarati a partir de fonemas espeak-ng en alfabeto IPA.
- Generación de audio en formato WAV mediante la API de phoonnx.
- Integración con el asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador a través de phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No dispone de capacidades multilingües más allá del gujarati.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz embebidos en gujarati: el modelo puede integrarse en OVOS para responder oralmente a consultas de usuarios, gracias a su reducido tamaño (0,1 GB) y a su ejecución ONNX sin GPU dedicada.
- Lectura de notificaciones y mensajes: en aplicaciones de accesibilidad o domótica, el modelo puede convertir texto en audio para usuarios gujarati-parlantes con latencia baja.
- Sistemas de información pública: kioscos o paneles que anuncien información en gujarati mediante síntesis local, sin depender de servicios en la nube.
- Pruebas de integración TTS en pipelines de desarrollo: al ser un modelo ligero y de licencia abierta, sirve para validar flujos de fonemización espeak-ng y conversión a audio antes de desplegar voces de mayor calidad.
- Generación de audiolibros o contenido educativo de bajo coste: para prototipos o material interno donde la fidelidad acústica no es crítica.
- Investigación en TTS de bajos recursos: como línea base para comparar calidad, latencia y huella de memoria frente a otras voces VITS o modelos más recientes en gujarati.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que se espera un consumo de memoria muy reducido (inferencia en CPU viable).
- GPU recomendadas: no se especifican; el modelo está empaquetado en ONNX y puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque no se dispone de cifras oficiales.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-mimic3_gu_IN_cmu-indic_low (este) | VITS | gu-IN | 0,1 GB | CC-BY-SA-4.0 | ONNX |
| Otras voces Mimic3 gu_IN | VITS | gu-IN | no disponible | CC-BY-SA-4.0 | ONNX |
| Coqui TTS (voces multilingues) | VITS / otros | varios | variable | MPL-2.0 / otras | varios |
| Piper TTS | VITS | varios | variable | MIT / otras | ONNX |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Calidad de voz "low": la variante está optimizada para eficiencia, no para naturalidad, por lo que la prosodia y claridad pueden ser limitadas.
- Dependencia de espeak-ng: la fonemización se realiza con espeak-ng; si se usa el port espyak, algunos fonemas difieren y pueden producir palabras mal pronunciadas.
- Idioma único: solo soporta gujarati (`gu-IN`); no es multilingüe.
- Riesgo de alucinación acústica: como todo TTS, puede generar pronunciaciones incorrectas ante texto no normalizado o fuera de dominio.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribución y compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para productos propietarios.
- Sin datos de benchmarks ni de sesgos: no se dispone de evaluaciones publicadas sobre sesgos o calidad objetiva.
- Proyecto de nicho con pocas descargas (100) y sin likes: soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-mimic3_gu_IN_cmu-indic_low
- Repositorio upstream (MycroftAI mimic3-voices): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/gu_IN/cmu-indic_low
- phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo phoonnx.js: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
