# Phoonnx/matcha-ca-central_graphemes-v2

## Resumen

matcha-ca-central_graphemes-v2 es un modelo de síntesis de voz (text-to-speech) para catalán central, empaquetado en formato ONNX por Phoonnx a partir del modelo original BSC-LT/matxa-tts-v2-ca-central-graphemes desarrollado por el Barcelona Supercomputing Center (BSC-LT). El modelo emplea la arquitectura Matcha-TTS, un modelo de difusión condicionada por texto que genera mel-espectrogramas a partir de una secuencia de entrada, y que en esta variante trabaja directamente sobre grafemas (caracteres del texto) en lugar de fonemas, lo que simplifica el front-end de texto.

La relevancia de este paquete reside en su formato: los pesos se distribuyen como un modelo ONNX listo para inferencia con la librería phoonnx, lo que elimina la dependencia de PyTorch en producción y facilita el despliegue en entornos ligeros, incluidos dispositivos de bajos recursos y asistentes de voz como OpenVoiceOS (OVOS). El repositorio ocupa 0,3 GB, un tamaño contenido que refleja la naturaleza compacta de Matcha-TTS frente a otros sistemas TTS neuronales.

El modelo está especializado exclusivamente en catalán central y su entrada es texto en caracteres, normalizado y convertido por la librería scriptconv mediante un GraphemePhonemizer. No se dispone de información sobre el número de parámetros ni la longitud de contexto en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (difusión condicionada por texto, formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | catalán central (ca) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX |
| Entrada de texto | grafemas (caracteres) |
| Tamano del repositorio | 0,3 GB |
| Libreria de inferencia | phoonnx |
| Autor original | BSC-LT |

## Arquitectura y entrenamiento

Matcha-TTS es un modelo de síntesis de voz basado en difusión que predice mel-espectrogramas condicionados por una representación del texto de entrada. A diferencia de los modelos autorregresivos, emplea un proceso de difusión en tiempo continuo que permite una generación paralela y no secuencial del espectrograma, lo que se traduce en una inferencia más rápida y estable. La variante empaquetada aquí opera sobre grafemas, es decir, recibe directamente los caracteres del texto catalán sin necesidad de una conversión fonética previa, lo que reduce la complejidad del pipeline y los errores de conversión.

El modelo original fue desarrollado por BSC-LT y posteriormente empaquetado por Phoonnx para su ejecución con ONNX Runtime. La model card no proporciona detalles sobre el corpus de entrenamiento, el número de horas de audio, la composición del dataset ni si se aplicaron técnicas de alineamiento o ajuste fino adicional. Tampoco se documentan innovaciones específicas más allá de la propia arquitectura Matcha-TTS y el enfoque basado en grafemas. La licencia del modelo empaquetado es GPL-3.0, aunque la model card menciona que los pesos originales de la variante `cat-central-graphemes-v2` se declaran bajo Apache-2.0 en la tabla de licencias del proyecto.

## Capacidades

- Síntesis de voz a partir de texto en catalán central, generando audio WAV mediante la API de phoonnx.
- Entrada directa por grafemas: no requiere transcripción fonética manual, ya que scriptconv normaliza el texto y lo convierte en la secuencia de entrada del modelo.
- Integración con OpenVoiceOS (OVOS) mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- Ejecución en formato ONNX, compatible con ONNX Runtime y desplegable sin PyTorch.
- Generación de audio mediante el método `synthesize_wav`, que escribe directamente en un fichero WAV.
- Normalización de texto delegada a scriptconv (números, abreviaturas y conversión de script según la configuración de la librería).
- No se documentan capacidades de clonación de voz, control de estilo, emoción, multilingüismo ni tool calling.

## Casos de uso

- Asistentes de voz domésticos: integración en OpenVoiceOS como módulo TTS para leer respuestas del asistente en catalán central, aprovechando el plugin oficial y la configuración en `mycroft.conf`.
- Lectura de notificaciones y alertas: el modelo puede sintetizar mensajes cortos generados por sistemas de monitorización o domótica, con latencia baja gracias a la generación paralela de Matcha-TTS y al runtime ONNX.
- Accesibilidad para personas con discapacidad visual: conversión de texto de pantalla o documentos a audio en catalán, desplegable en entornos de escritorio ligeros sin GPU dedicada.
- Audiolibros y contenido editorial: generación por lotes de narración a partir de texto plano, con la ventaja de que la entrada por grafemas evita errores de conversión fonética en palabras poco frecuentes.
- Sistemas de información pública: anuncios automáticos en transporte, aeropuertos o edificios públicos en catalán central, donde el modelo puede ejecutarse en dispositivos embebidos por su tamaño reducido (0,3 GB) y formato ONNX.
- Prototipado de interfaces conversacionales: evaluación rápida de flujos de voz en catalán dentro de pipelines de desarrollo, usando la API de phoonnx para generar muestras sin infraestructura de GPU.
- Investigación en TTS: base para experimentos de síntesis en catalán con arquitecturas de difusión, al ser un modelo abierto y reproducible en ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de 0,3 GB sugiere un consumo de memoria moderado, apto para CPU.
- GPU recomendadas: no se especifican; al ejecutarse en ONNX Runtime, puede funcionar en CPU y en GPU compatibles con ONNX Runtime (CUDA, DirectML, CoreML).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se confirma en la documentación.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OpenVoiceOS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| Phoonnx/matcha-ca-central_graphemes-v2 | Matcha-TTS (difusión) | Catalán central | ONNX | GPL-3.0 | Grafemas |
| BSC-LT/matxa-tts-v2-ca-central-graphemes | Matcha-TTS (difusión) | Catalán central | PyTorch (upstream) | Apache-2.0 (según tabla de licencias) | Grafemas |
| Otros modelos Matcha-TTS de la colección Phoonnx | Matcha-TTS (difusión) | Varios | ONNX | Variable | Fonemas o grafemas |

No se dispone de datos de rendimiento comparativo ni de otros modelos TTS en catalán dentro de la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta catalán central; no se documenta cobertura de otras variantes dialectales del catalán ni de otros idiomas.
- La licencia GPL-3.0 impone obligaciones de copyleft: el uso comercial o la distribución de software que incorpore el modelo puede requerir la liberación del código fuente bajo la misma licencia. La model card menciona que los pesos originales se declaran bajo Apache-2.0, lo que genera una discrepancia que conviene verificar antes de un uso comercial.
- No se documentan sesgos específicos de voz (género, edad, acento) ni la composición del corpus de entrenamiento, por lo que no es posible evaluar la representatividad de las voces generadas.
- Riesgo de alucinación en TTS: ante entradas fuera de dominio, texto mal normalizado o caracteres no previstos, el modelo puede generar audio ininteligible o con pronunciación incorrecta.
- La entrada por grafemas puede producir errores de pronunciación en palabras homógrafas o extranjerismos que requieran conversión fonética contextual.
- No se especifican límites de longitud de texto por inferencia; textos muy largos podrían requerir fragmentación manual.
- El modelo está empaquetado para phoonnx y ONNX; no se garantiza compatibilidad con otros runtimes TTS sin conversión adicional.
- No se documentan mecanismos de control de prosodia, emoción ni velocidad más allá de los que ofrezca la API de phoonnx.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/matcha-ca-central_graphemes-v2
- Modelo upstream: https://huggingface.co/BSC-LT/matxa-tts-v2-ca-central-graphemes
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Matcha-TTS para phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
