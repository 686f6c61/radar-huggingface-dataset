# Phoonnx/coqui-vits-sl-cv-vits

## Resumen

El modelo `Phoonnx/coqui-vits-sl-cv-vits` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx para su uso mediante la librería ONNX `phoonnx`. Está entrenado específicamente para esloveno de Eslovenia (`sl-SI`), a partir del corpus Common Voice, y su propósito es convertir texto escrito en habla natural en ese idioma.

Se trata de un modelo de tamaño reducido (el repositorio ocupa aproximadamente 0,1 GB), lo que lo hace adecuado para despliegue en entornos con recursos limitados, incluidos dispositivos de consumo. La entrada de texto se procesa a nivel de grafemas mediante el fonemizador `GraphemePhonemizer` de la librería `scriptconv`, sin necesidad de un lexicón fonético complejo.

Su relevancia actual radica en que forma parte del ecosistema Phoonnx, que facilita la ejecución de modelos VITS en formato ONNX dentro de asistentes de voz como OVOS (Open Voice OS). Está publicado bajo licencia BSD-3-Clause, lo que permite uso comercial con atribución, y se distribuye como un único idioma, sin capacidades multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada a nivel de frase) |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX) |
| Idiomas soportados | esloveno de Eslovenia (`sl-SI`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Tamano del repositorio | ~0,1 GB |
| Entrada de texto | caracteres (grafemas) |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |
| Autor original | Coqui |
| Empaquetador | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotónico (MAS), un decoder generativo basado en flujos normalizadores y un discriminador adversarial multi-periodo. Este diseño permite generar audio de forma directa desde texto sin necesidad de un vocoder separado, produciendo muestras de alta calidad con inferencia rápida.

El modelo fue entrenado por Coqui sobre el corpus Common Voice en esloveno, según se desprende de la nomenclatura `sl-cv-vits` y de la nota de licencia incluida en la model card. No se especifican en la información disponible el número de tokens, horas de audio, composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La model card tampoco detalla innovaciones técnicas específicas más allá de las propias de VITS.

## Capacidades

- Síntesis de voz a partir de texto en esloveno de Eslovenia (`sl-SI`).
- Procesamiento de entrada a nivel de grafemas mediante `GraphemePhonemizer` de `scriptconv`, sin lexicón fonético.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración con OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en formato ONNX, lo que permite despliegue ligero y portátil.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No dispone de modo thinking ni capacidades multimodales.
- Monolingüe: no cubre otros idiomas distintos del esloveno.

## Casos de uso

- Asistentes de voz para esloveno en OVOS: el modelo se integra mediante el plugin `ovos-tts-plugin-phoonnx` y permite dotar de voz en esloveno a asistentes domésticos de código abierto, seleccionando la voz `coqui/sl-cv-vits` en la configuración `mycroft.conf`.
- Lectura de textos en aplicaciones de accesibilidad: al ser un modelo ONNX ligero (~0,1 GB), puede ejecutarse en dispositivos de baja potencia para convertir texto en voz para personas con discapacidad visual en esloveno.
- Generación de avisos y notificaciones habladas: adecuado para sistemas embebidos o domóticos que necesiten pronunciar mensajes cortos en esloveno sin depender de servicios en la nube.
- Síntesis para contenido educativo o audioguías: permite generar narraciones en esloveno de forma local, con licencia BSD-3-Clause que facilita su inclusión en productos comerciales.
- Pruebas y prototipado de pipelines TTS: sirve como modelo de referencia para validar flujos de phoonnx y scriptconv antes de escalar a otros idiomas o voces de la colección VITS.
- Integración en aplicaciones de lectura por voz offline: al no requerir conexión a internet, es apto para entornos con conectividad limitada o requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (~0,1 GB) se estima un consumo muy bajo, inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo está pensado para ejecución en CPU y entornos ligeros.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; el formato ONNX permite su uso con runtimes ONNX estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| Phoonnx/coqui-vits-sl-cv-vits | VITS | sl-SI | ONNX | BSD-3-Clause | Grafemas |
| Otros modelos de la colección VITS de Phoonnx | VITS | Varios (por modelo) | ONNX | Según modelo | Grafemas |
| Modelos TTS multilingües de Coqui (p. ej. XTTS) | VITS/otros | Multilingüe | Diversos | Según modelo | Caracteres/fonemas |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparación se limita a características estructurales y de licencia; para alternativas concretas del mismo idioma o tarea, los datos no están disponibles.

## Limitaciones y advertencias

- Modelo monolingüe: solo sintetiza esloveno de Eslovenia (`sl-SI`); no cubre otros idiomas ni variantes.
- Entrada basada en grafemas: la calidad de pronunciación depende de la correspondencia grafema-fonema del esloveno y puede fallar en palabras extranjeras, siglas o números no normalizados.
- Riesgo de artefactos y alucinaciones acústicas: como todo modelo TTS generativo, puede producir pronunciaciones incorrectas o ruidos en entradas atípicas.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre Common Voice puede reflejar las características demográficas y acústicas de dicho corpus.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones exactas de la licencia upstream de Coqui.
- Sin benchmarks publicados: no hay métricas objetivas de calidad (MOS, WER) en la información disponible, por lo que la evaluación debe hacerse empíricamente.
- Documentación limitada: la model card no detalla parámetros, dataset exacto ni condiciones de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-sl-cv-vits
- Repositorio upstream de Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--sl--cv--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
