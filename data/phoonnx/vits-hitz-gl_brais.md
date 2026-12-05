# Phoonnx/vits-hitz-gl_brais

## Resumen

vits-hitz-gl_brais es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el HiTZ Center (Universidad del País Vasco) a partir del modelo HiTZ/TTS-gl_brais. La versión aquí descrita ha sido empaquetada por Phoonnx para su uso con su librería de TTS sobre ONNX, lo que facilita su despliegue en entornos Python y en el asistente de voz OVOS.

El modelo está especializado en gallego (código de idioma `gl-ES`) y toma como entrada texto convertido a fonemas mediante el fonemizador Cotovia, incluido en la librería scriptconv. Resuelve el problema de generar voz sintética natural en gallego, un idioma con menor cobertura en el ecosistema TTS respecto a lenguas mayoritarias como el inglés o el castellano.

Su relevancia radica en que ofrece una alternativa ligera (repositorio de aproximadamente 0,1 GB) y con licencia Apache 2.0 para integrar síntesis de voz en gallego en aplicaciones de accesibilidad, asistentes domésticos y sistemas de lectura, sin depender de APIs propietarias. La información disponible no detalla el tamaño en parámetros ni la longitud de contexto, por lo que esos datos se indican como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end, generativa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gallego (`gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado de forma conjunta. Este diseño permite generar audio de forma directa a partir de fonemas, sin necesidad de un vocoder externo, lo que simplifica el despliegue y reduce la latencia frente a pipelines en cascada.

El modelo original fue entrenado por el HiTZ Center sobre datos de voz en gallego, aunque la información proporcionada no especifica el número de horas de audio, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en TTS). La versión de Phoonnx se distribuye en formato ONNX y utiliza el fonemizador Cotovia de scriptconv para normalizar y convertir el texto de entrada a fonemas antes de la síntesis.

## Capacidades

- Síntesis de voz a partir de texto en gallego (`gl-ES`).
- Conversión de texto a fonemas mediante el fonemizador Cotovia (alfabeto Cotovia).
- Generación de audio en formato WAV a través de la API de phoonnx (`synthesize_wav`).
- Integración como plugin de TTS en OVOS mediante `ovos-tts-plugin-phoonnx`.
- Uso en Python mediante `TTSModelManager` y carga de voces por identificador (`hitz/gl_brais-vits`).
- Ejecución sobre ONNX, lo que permite inferencia portable en CPU y GPU.
- No se documentan capacidades de clonación de voz, control de estilo, emoción ni multilingüismo.

## Casos de uso

- Lectura de textos en gallego para accesibilidad: el modelo puede convertir artículos, documentos o noticias a audio para personas con discapacidad visual, usando la API `synthesize_wav` de phoonnx.
- Asistentes de voz domésticos en OVOS: al integrarse como plugin `ovos-tts-plugin-phoonnx`, permite que un asistente configurado en `mycroft.conf` responda en gallego con voz sintética.
- Sistemas de navegación o avisos por voz en gallego: útil para aplicaciones que necesitan anuncios hablados en esta lengua sin depender de servicios en la nube.
- Audiolibros y contenido educativo: generación por lotes de narraciones en gallego a partir de texto, aprovechando el tamaño reducido del modelo (0,1 GB) para ejecución local.
- Integración en aplicaciones de aprendizaje de idiomas: pronunciación sintética de frases en gallego para ejercicios de escucha y repetición.
- Prototipado rápido de interfaces de voz: gracias a la instalación sencilla (`pip install --pre phoonnx "scriptconv[gl]"`) y al formato ONNX, se puede incorporar TTS en gallego en demos y pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de un modelo VITS empaquetado en ONNX con un repositorio de 0,1 GB, es previsible que quepa en GPU de consumo, aunque no se confirman cifras.
- GPU recomendadas: no disponible en la documentación.
- Compatibilidad con GPU de consumo: probable por el tamaño del repositorio, pero no confirmada por el autor.
- Opciones de despliegue: phoonnx (Python y OVOS) sobre runtime ONNX; también puede ejecutarse mediante ONNX Runtime directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamaño repo |
|---|---|---|---|---|---|
| Phoonnx/vits-hitz-gl_brais | VITS | Gallego (`gl-ES`) | Apache 2.0 | ONNX | ~0,1 GB |
| HiTZ/TTS-gl_brais (upstream) | VITS | Gallego (`gl-ES`) | Apache 2.0 | no disponible | no disponible |
| Otros modelos VITS de la colección Phoonnx | VITS | Diversos | Apache 2.0 (según modelo) | ONNX | variable |

La comparación con alternativas de otros autores para gallego no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta gallego (`gl-ES`); no se documenta cobertura multilingüe.
- No se dispone de información sobre sesgos en la voz generada (género, acento, edad) ni sobre la diversidad del corpus de entrenamiento.
- Como todo sistema TTS generativo, puede producir pronunciaciones incorrectas ante palabras fuera de vocabulario, siglas o nombres propios no cubiertos por el fonemizador Cotovia.
- La calidad de la síntesis depende del front-end de texto (scriptconv y Cotovia); errores en la normalización o fonemización afectan directamente al audio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream HiTZ/TTS-gl_brais y de las dependencias (scriptconv, phoonnx).
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción sin pruebas previas.
- El modelo tiene pocas descargas (115) y ningún "like" en el momento de la consulta, lo que sugiere una validación comunitaria limitada.

## Enlaces

- [Hugging Face: Phoonnx/vits-hitz-gl_brais](https://huggingface.co/Phoonnx/vits-hitz-gl_brais)
- [Modelo upstream: HiTZ/TTS-gl_brais](https://huggingface.co/HiTZ/TTS-gl_brais)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección de modelos VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
