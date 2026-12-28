# Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1

## Resumen

Kuih TTS Yvonneta es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, orientado a Singlish y a la alternancia de idiomas (code-switching) entre inglés de Singapur, malayo, mandarín y tamil. Se distribuye como un único fichero ONNX cuantizado en int8 de 9,3 MB, con salida mono a 24 kHz, y está diseñado para ejecutarse en CPU sin GPU dedicada. La arquitectura y el número de parámetros no están detallados en la model card; el autor lo describe como un «modelo estudiante pequeño» destilado a partir de una voz de referencia clonada.

El problema que resuelve es específico: los motores TTS comerciales suelen fallar al cambiar de idioma dentro de una misma frase, un fenómeno cotidiano en Singapur y Malasia («Can or not? Can lah, no problem»). El modelo cubre inglés de Singapur, malayo, mandarín y tamil, incluyendo tamil romanizado. Es relevante por su huella mínima (9,3 MB en disco, sin requisitos de VRAM), su licencia Apache-2.0 y su formato ONNX portable, que permite integrarlo en aplicaciones de escritorio, móviles o servidores sin infraestructura de inferencia pesada.

La versión v0.1 se publicó el 28 de diciembre de 2026 bajo la librería `onnx`, con soporte declarado para inglés, malayo, chino y tamil. El modelo incluye ocho muestras de audio públicas y una evaluación automática sobre 120 frases no vistas en entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (descrito por el autor como «modelo estudiante pequeño» entrenado sobre clips de una voz clonada) |
| Parámetros totales | No disponible (peso del fichero: 9,3 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-speech, no autoregresivo de texto) |
| Tipos de cuantización | int8 (ONNX) |
| Idiomas soportados | Inglés (Singlish), malayo, chino (mandarín), tamil |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX cuantizado int8 |
| Frecuencia de salida | 24 kHz, mono |
| Librería | onnxruntime |
| Dependencias | `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin` |
| Tamaño del repositorio | 0,0 GB (fichero de modelo de 9,3 MB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (no se especifica si es un modelo acústico basado en transformer, un vocoder neuronal o una combinación, ni se documenta el número de capas o parámetros). Lo que sí se indica es el procedimiento de construcción: se clonó una voz de referencia a partir de líneas en inglés de Singapur, malayo, mandarín y tamil romanizado, y sobre esos clips se entrenó un modelo estudiante pequeño. El resultado se exportó a ONNX y se cuantizó a int8, lo que explica el peso final de 9,3 MB y la capacidad de ejecución en CPU.

La elección de entrenar tamil a partir de texto romanizado es una decisión técnica relevante: el script tamil se convierte a forma romanizada antes de la síntesis, lo que simplifica el frontend de texto pero introduce pérdida en las diferencias fonéticas propias del tamil. No se documentan en la model card datos sobre número de tokens, composición del dataset, uso de RLHF/DPO ni técnicas de decodificación especulativa.

## Capacidades

- Síntesis de voz femenina en inglés de Singapur (Singlish) con salida mono a 24 kHz.
- Alternancia de idiomas (code-switching) dentro de una misma frase entre inglés, malayo, mandarín y tamil.
- Soporte de malayo con vocabulario coloquial de Malasia (manglish), con ejemplos como «boleh» o «makan».
- Soporte de mandarín con particulado de texto chino (dependencias `jieba` y `pypinyin`).
- Soporte de tamil, tanto en script tamil como en forma romanizada.
- Ejecución en CPU mediante `onnxruntime`, sin necesidad de GPU.
- Interfaz de línea de comandos simple: `python synth.py "texto" out.wav`.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada; es exclusivamente un modelo text-to-speech.

## Casos de uso

- Asistentes de voz para el sudeste asiático: el modelo permite generar respuestas habladas que mezclan inglés y malayo o mandarín en la misma frase, algo habitual en atención al cliente en Singapur y Malasia, sin cambiar de motor TTS.
- Audiolibros y contenidos de podcast en Singlish: la voz femenina y la naturalidad media-alta en inglés de Singapur (3,24/5 en UTMOS22) permiten narrar guiones informales con expresiones locales.
- Notificaciones y avisos de voz en aplicaciones móviles: al caber en 9,3 MB y ejecutarse en CPU, el modelo puede incrustarse en apps Android o iOS (vía ONNX Runtime Mobile) para leer recordatorios, confirmaciones de citas o alertas de transporte.
- Sistemas de megafonía y avisos públicos en comercios o transporte: las muestras incluyen frases de confirmación de cita y avisos de tráfico («jam gila kat Federal Highway»), adecuadas para mensajes pregenerados o semidinámicos.
- Prototipado rápido de interfaces conversacionales: el script `synth.py` permite generar audios de prueba en local con una sola línea de comando, útil para validar guiones de voz antes de invertir en un TTS de mayor calidad.
- Investigación en code-switching y TTS multilingüe: el modelo sirve como línea base ligera para comparar estrategias de síntesis que alternan idiomas sin cambiar de modelo, y como caso de estudio de cuantización int8 en TTS.
- Generación de contenido para redes sociales en manglish: permite locutar vídeos cortos con jerga local («Enna machan, jam gila...») manteniendo una voz coherente entre idiomas.

## Benchmarks y rendimiento

La model card publica una evaluación automática sobre 120 frases no utilizadas en entrenamiento. La naturalidad es una estimación automática con UTMOS22 (escala 1-5) y el error de caracteres procede de reconocimiento automático de voz (mediana).

| Líneas | Naturalidad (UTMOS22) | Error de caracteres |
|---|---|---|
| Todas (120) | 3,14 | 0,11 |
| Singlish (60) | 3,24 | 0,09 |
| Mandarín (18) | 3,24 | 0,15 |
| Tamil (23) | 2,91 | 0,29 |

No se han publicado comparativas con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU con `onnxruntime`.
- Peso en disco: 9,3 MB (fichero ONNX int8), más las dependencias de Python (`misaki`, `jieba`, `pypinyin`).
- GPU recomendadas: no requeridas. Funciona en cualquier CPU x86-64 o ARM con soporte de ONNX Runtime.
- Compatibilidad con GPU de consumo: el modelo cabe sin problema en cualquier GPU (RTX 4090, RTX 3060, etc.) si se desea acelerar, pero no es necesario.
- Opciones de despliegue: `onnxruntime` (Python), ONNX Runtime Mobile para Android/iOS, o integración en servidores ligeros. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. Al ser un modelo de 9,3 MB en int8, se espera latencia baja en CPU, pero no hay cifras publicadas.
- Memoria RAM estimada: no disponible; el peso del modelo y las dependencias de tokenización son mínimos.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos TTS en la información proporcionada. Los modelos comparables en el espacio de TTS multilingüe (por ejemplo, motores como XTTS, Bark o MMS-TTS) no tienen cifras de parámetros, contexto ni rendimiento recogidas en esta ficha, por lo que no es posible establecer una comparativa cuantitativa fiable. Se indica «no disponible».

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yvonneta v0.1 | No disponible (9,3 MB int8) | No aplica | UTMOS22 3,14 global | Apache-2.0 | Hugging Face (Suarify) |
| Alternativas TTS multilingües | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El tamil es el idioma más débil: naturalidad de 2,91 y error de caracteres de 0,29, y no ha sido revisado por un hablante nativo de tamil.
- El tamil se aprendió a partir de texto romanizado; el script tamil se convierte a forma romanizada antes de la síntesis, por lo que se pierden diferencias fonéticas propias del tamil.
- Algunas expresiones coloquiales (slang) y nombres propios pueden pronunciarse incorrectamente.
- Riesgo de alucinación acústica no cuantificado: no hay evaluación de inteligibilidad en condiciones de ruido ni de frases fuera del dominio de entrenamiento.
- La naturalidad media (3,14 sobre 5) indica una calidad aceptable pero no comercial de gama alta; conviene validar en el caso de uso concreto antes de producción.
- No se documentan sesgos de voz más allá de que la voz es femenina; no hay datos sobre variedad de acentos o edades.
- La licencia Apache-2.0 permite uso comercial, pero los términos completos y créditos están en el repositorio `suarify/kuih-tts` (ficheros `LICENSE` y `NOTICE`), que conviene revisar antes de desplegar.
- La versión publicada es v0.1, con fecha de creación y actualización del 28 de diciembre de 2026 y cero descargas; es un modelo muy reciente y poco validado por la comunidad.
- No hay información sobre el proceso de entrenamiento (datos, consentimiento de la voz clonada, composición del dataset), lo que limita la evaluación de riesgos legales y éticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio:
  - https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1/resolve/main/samples/01.wav
  - https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1/resolve/main/samples/02.wav
  - https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1/resolve/main/samples/03.wav
  - https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1/resolve/main/samples/04.wav
  - https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1/resolve/main/samples/05.wav
  - https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1/resolve/main/samples/06.wav
  - https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1/resolve/main/samples/07.wav
  - https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1/resolve/main/samples/08.wav
