# Phoonnx/wavenext-ca-bsc_lt-22khz

## Resumen

wavenext-ca-bsc_lt-22khz es un vocoder neuronal para sístesis de voz en catalán, empaquetado en formato ONNX por Phoonnx a partir del modelo original BSC-LT/wavenext-mel desarrollado por el Barcelona Supercomputing Center (BSC-LT). Su función es convertir espectrogramas mel en formas de onda de audio a 22 kHz, actuando como la etapa final de un pipeline de text-to-speech de dos etapas. No es un modelo de lenguaje ni un TTS completo: es el componente generador de audio que se sitúa después del modelo acústico.

El modelo se distribuye exclusivamente en formato ONNX dentro de la librería phoonnx, una biblioteca de TTS en Python y OVOS mantenida por TigreGotico. En la práctica, phoonnx descarga este vocoder automáticamente junto con las voces que lo utilizan, por lo que el usuario final no necesita invocarlo de forma explícita. Está asociado a la voz matcha-ca-multispeaker_acoustic-espeak y al paquete OpenVoiceOS/matxa-cat-multispeaker-wavenext-2stage.

La relevancia de esta ficha es acotada: se trata de un artefacto de infraestructura para TTS en catalán, con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB. No hay métricas de rendimiento publicadas ni información sobre datos de entrenamiento en la model card, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vocoder neuronal (WaveNeXt), empaquetado ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vocoder; procesa espectrogramas mel) |
| Tipos de cuantización | no disponible (pesos ONNX; el repo no detalla variantes) |
| Idiomas soportados | catalán (ca) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Frecuencia de muestreo de salida | 22 kHz |
| Entrada | espectrograma mel |
| Salida | forma de onda de audio |
| Tamaño del repositorio | 0,1 GB |
| Librería | phoonnx |
| Pipeline | text-to-speech |
| Modelo upstream | BSC-LT/wavenext-mel |

## Arquitectura y entrenamiento

La arquitectura es un vocoder de la familia WaveNeXt, según declara el autor upstream BSC-LT en el modelo BSC-LT/wavenext-mel. El vocoder toma espectrogramas mel como entrada y genera audio a 22 kHz. El empaquetado de Phoonnx convierte el modelo a ONNX para su ejecución en la librería phoonnx, que lo integra en pipelines de TTS de dos etapas (modelo acústico seguido de vocoder).

No se dispone de información sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura WaveNeXt. Toda esta información debe considerarse no disponible en la documentación proporcionada.

## Capacidades

- Conversión de espectrogramas mel a formas de onda de audio a 22 kHz.
- Integración automática en pipelines de TTS de phoonnx: se descarga junto con las voces compatibles sin paso adicional.
- Soporte de voces multispeaker a través del modelo acústico asociado (matcha-ca-multispeaker_acoustic-espeak).
- Ejecución en formato ONNX, lo que facilita el despliegue en entornos Python y OVOS.
- Idioma: catalán, limitado a las voces que lo referencian.
- No realiza generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni capacidades de audio de entrada (solo salida).

## Casos de uso

- Sístesis de voz en catalán para asistentes de voz: el vocoder convierte los espectrogramas generados por el modelo acústico Matcha en audio reproducible, permitiendo respuestas habladas en catalán en asistentes domésticos basados en OVOS.
- Integración en OpenVoiceOS: al estar empaquetado para phoonnx y asociado al paquete OpenVoiceOS/matxa-cat-multispeaker-wavenext-2stage, se usa directamente en despliegues de OVOS que requieran TTS en catalán.
- Lectura de contenido en catalán: conversión de texto a voz para aplicaciones de accesibilidad, como lectores de pantalla o narración de documentos, usando el pipeline de dos etapas con este vocoder como etapa final.
- Generación de audio para audiolibros o pódcasts en catalán: el vocoder produce audio a 22 kHz adecuado para narración sintética, siempre que se combine con el modelo acústico correspondiente.
- Prototipado de pipelines TTS: al ser un componente ONNX de 0,1 GB, permite probar la etapa de vocoder en pipelines de investigación sin depender de infraestructura pesada.
- Desarrollo de voces multispeaker: junto con el modelo acústico multispeaker asociado, permite generar audio para distintas voces dentro de un mismo sistema TTS en catalán.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere un modelo ligero, pero no se detalla el consumo en ejecución.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, es probable que funcione en GPU de gama consumer, pero no hay datos que lo confirmen.
- ¿Cabe en GPU consumer? No confirmado; el tamaño del repo (0,1 GB) es compatible con GPUs de gama baja, pero no se especifica.
- Opciones de despliegue: phoonnx (Python y OVOS) mediante ONNX Runtime; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un vocoder.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Contexto | Rendimiento |
|---|---|---|---|---|---|---|
| wavenext-ca-bsc_lt-22khz | Vocoder WaveNeXt | ca | ONNX | Apache 2.0 | no aplica | no disponible |
| BSC-LT/wavenext-mel (upstream) | Vocoder WaveNeXt | ca | no disponible | Apache 2.0 | no aplica | no disponible |
| Otros vocoders de la colección Phoonnx | Vocoders varios | varios | ONNX | según modelo | no aplica | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo limitado a la conversión de espectrogramas mel a audio; no genera texto ni realiza tareas de razonamiento.
- Solo soporta catalán (ca) en las voces que lo utilizan; no es multilingüe.
- No se documentan sesgos conocidos, pero al ser un vocoder entrenado con datos de habla catalana, puede heredar sesgos acústicos del corpus de entrenamiento.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero pueden aparecer artefactos acústicos si la entrada mel es anómala.
- Requiere el modelo acústico correspondiente (Matcha) para funcionar en un pipeline TTS completo; no es autónomo.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream BSC-LT/wavenext-mel y de los datos de entrenamiento originales.
- No hay información sobre latencia, throughput ni requisitos de hardware, lo que dificulta planificar despliegues en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación por parte de la comunidad.

## Enlaces

- [Hugging Face: Phoonnx/wavenext-ca-bsc_lt-22khz](https://huggingface.co/Phoonnx/wavenext-ca-bsc_lt-22khz)
- [Modelo upstream: BSC-LT/wavenext-mel](https://huggingface.co/BSC-LT/wavenext-mel)
- [Colección de vocoders de Phoonnx](https://huggingface.co/collections/Phoonnx/vocoders-6af8eab202014765d7fce3c9)
- [Voz asociada: Phoonnx/matcha-ca-multispeaker_acoustic-espeak](https://huggingface.co/Phoonnx/matcha-ca-multispeaker_acoustic-espeak)
- [Paquete OpenVoiceOS: matxa-cat-multispeaker-wavenext-2stage](https://huggingface.co/OpenVoiceOS/matxa-cat-multispeaker-wavenext-2stage)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
