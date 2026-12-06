# Phoonnx/styletts2-gl_es-brais

## Resumen

StyleTTS2-gl_es-brais es un modelo de síntesis de voz (text-to-speech) en gallego, empaquetado en formato ONNX por Phoonnx a partir del modelo original Nos_StyleTTS2-Brais-GL desarrollado por Proxecto Nós. El modelo implementa la arquitectura StyleTTS2, un sistema TTS basado en difusión y aprendizaje adversarial que permite generar voz con control de estilo y clonación de hablante a partir de audio de referencia. Resuelve la necesidad de voces sintéticas de calidad en gallego, un idioma con recursos limitados en el ecosistema TTS.

El empaquetado de Phoonnx está pensado para su uso mediante su librería de inferencia ONNX, que integra el front-end de texto a través de `scriptconv` y el fonemizador Cotovia para gallego. Esto facilita el despliegue en entornos Python y en el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`. El repositorio ocupa 0,8 GB y se distribuye bajo licencia Apache 2.0.

La relevancia actual del modelo radica en su carácter práctico: ofrece una voz gallega (identificada como `gl-ES`) lista para producción vía ONNX, con soporte de clonación de hablante y una ruta de integración clara en pipelines de TTS. No obstante, la información pública disponible es escasa en cuanto a arquitectura detallada, datos de entrenamiento y métricas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS neuronal con difusión y control de estilo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica contexto de texto largo) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repositorio no detalla variantes) |
| Idiomas soportados | gallego (`gl`, `gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (empaquetado para la libreria phoonnx) |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura de síntesis de voz que combina un codificador de estilo, un decodificador basado en difusión y un discriminador adversarial para generar audio de alta calidad. El modelo permite la clonación de hablante a partir de audio de referencia, lo que se refleja en la model card al indicar que la voz "clona un hablante a partir de audio de referencia". El front-end de texto utiliza fonemas Cotovia y el alfabeto Cotovia para gallego, gestionados por `scriptconv` mediante `CotoviaPhonemizer`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF/DPO. El modelo original proviene de Proxecto Nós (`proxectonos/Nos_StyleTTS2-Brais-GL`), pero la model card del empaquetado no detalla el proceso de entrenamiento ni las innovaciones técnicas específicas más allá de la arquitectura StyleTTS2 de referencia.

## Capacidades

- Síntesis de voz (text-to-speech) en gallego a partir de texto con fonemización Cotovia.
- Clonación de hablante mediante audio de referencia (speaker cloning).
- Control de estilo implícito en la arquitectura StyleTTS2 (no detallado en la model card).
- Integración con `phoonnx` para inferencia ONNX en Python.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalización y conversión de texto a fonemas vía `scriptconv` con el extra `scriptconv[gl]`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia para clonación.

## Casos de uso

- Asistentes de voz en gallego: el modelo puede integrarse en OVOS mediante `ovos-tts-plugin-phoonnx` para dotar de voz sintética a asistentes domésticos o aplicaciones conversacionales en gallego, aprovechando el fonemizador Cotovia para una pronunciación correcta.
- Lectura de contenido accesible: conversión de artículos, noticias o documentos a audio en gallego para usuarios con discapacidad visual o para consumo en movilidad, con salida WAV mediante `voice.synthesize_wav`.
- Localización de aplicaciones y videojuegos: generación de voces en gallego para doblaje o narración de contenido interactivo, usando la clonación de hablante para mantener una identidad de voz consistente.
- Audiolibros y pódcast automatizados: síntesis de textos largos en gallego con una voz clonada a partir de una muestra del narrador, adecuada para producción de contenido editorial.
- Sistemas de megafonía y avisos públicos: generación de anuncios hablados en gallego para transporte, aeropuertos o comercios, con despliegue ONNX ligero y sin dependencia de servicios en la nube.
- Prototipado de interfaces de voz: investigadores que necesiten una voz gallega rápida de integrar en experimentos de TTS, diálogo o evaluación perceptual, gracias al empaquetado ONNX y la API de `phoonnx`.
- Investigación en fonética y prosodia del gallego: uso del modelo y del front-end Cotovia para estudiar la relación entre fonemas y realización acústica en un entorno reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,8 GB, por lo que es plausible su ejecución en GPU consumer con pocos GB de VRAM, aunque no se confirma en la model card.
- GPU recomendadas: no disponible. Por el tamaño del paquete, cabría esperar compatibilidad con GPUs consumer (p. ej. RTX 3060 o superiores), pero no se documenta.
- ¿Cabe en GPU consumer? Probablemente sí, dado el tamaño del repositorio, pero no se confirma oficialmente.
- Opciones de despliegue: `phoonnx` (inferencia ONNX en Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/styletts2-gl_es-brais | StyleTTS2 | Gallego | Apache 2.0 | ONNX | Hugging Face |
| proxectonos/Nos_StyleTTS2-Brais-GL | StyleTTS2 | Gallego | Apache 2.0 | no disponible | Hugging Face (upstream) |
| Otros modelos StyleTTS2 de la colección Phoonnx | StyleTTS2 | Varios | Apache 2.0 (segun coleccion) | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, RTF, etc.) para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Información técnica muy limitada: no se publican parámetros, datos de entrenamiento ni métricas de evaluación.
- Riesgo de alucinación o artefactos acústicos inherente a los modelos TTS; no se documentan evaluaciones de calidad.
- Limitación de idioma: el modelo está entrenado únicamente para gallego (`gl`), por lo que no se espera un rendimiento adecuado en otros idiomas.
- Dependencia del front-end Cotovia: la calidad de la síntesis depende de la fonemización correcta del texto de entrada.
- La clonación de hablante requiere audio de referencia; no se detallan requisitos de duración o calidad de la muestra.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream y de las dependencias (`scriptconv`, fonemizador Cotovia).
- Uso responsable: la clonación de voz puede emplearse para suplantación; se debe obtener consentimiento del hablante clonado.
- No se documentan limitaciones de contexto porque el modelo no procesa texto largo de forma nativa; los textos deben segmentarse.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/styletts2-gl_es-brais
- Modelo upstream: https://huggingface.co/proxectonos/Nos_StyleTTS2-Brais-GL
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
