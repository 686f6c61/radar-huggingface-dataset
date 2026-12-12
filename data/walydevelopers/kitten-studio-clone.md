# walydevelopers/kitten-studio-clone

## Resumen

Kitten Studio Clone es un complemento de clonación de voz distribuido como conjunto de pesos y runtimes para la aplicación de escritorio Kitten Studio, desarrollada por el usuario walydevelopers. No es un modelo entrenado desde cero: es una conversión y cuantización de KittenML/kitten-tts-2, un sistema de síntesis de voz (TTS) con capacidad de clonación, empaquetado para ejecutarse íntegramente en local sin Python ni conexión a internet una vez descargado. El repositorio incluye el decodificador, la preparación de voces, 115 voces integradas y una gramática de texto en inglés, junto con dos variantes cuantizadas del modelo de lenguaje en formato GGUF.

Técnicamente, el sistema combina un modelo de lenguaje (ejecutado mediante un fork de llama.cpp de KittenML) con componentes ONNX Runtime para el resto del pipeline de síntesis. El modelo cuenta con 1.733.487.616 parámetros en formato safetensors, y el repositorio ocupa 2,9 GB. Las dos variantes GGUF disponibles son `model-tq2_1.gguf` (982 MB, para CPU con AVX2) y `model-ternary-q4_0.gguf` (1,45 GB, para GPU mediante Vulkan en Windows y Metal en Mac).

Su relevancia radica en que ofrece clonación de voz totalmente local y sin dependencias de Python, orientada a hardware de consumo, con requisitos de CPU con AVX2 o GPU. La licencia Stellon Labs Community License restringe el uso comercial a un registro previo y prohíbe emplear los archivos o sus salidas para entrenar o destilar otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje (ejecutado con fork de llama.cpp) + componentes ONNX Runtime para el pipeline TTS; arquitectura interna no especificada |
| Parametros totales | 1.733.487.616 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | tq2_1 (ternaria, ~982 MB, para CPU con AVX2) y ternary-q4_0 (~1,45 GB, para GPU) |
| Idiomas soportados | no disponible (la model card menciona gramatica de texto en ingles) |
| Licencia | Stellon Labs Community License (uso no comercial libre; comercial con registro) |
| Formato de pesos | safetensors (modelo base), GGUF (variantes cuantizadas), ONNX (componentes del pipeline) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo de síntesis. Se sabe que el sistema se compone de un modelo de lenguaje ejecutado mediante llama.cpp (fork de KittenML) y de un conjunto de componentes auxiliares ejecutados con ONNX Runtime: decodificador, preparación de voces y gramática de texto. El modelo base es KittenML/kitten-tts-2, del que este repositorio es una conversión cuantizada orientada a despliegue local en escritorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas de entrenamiento. La model card tampoco detalla el mecanismo exacto de clonación de voz más allá de indicar que requiere consentimiento del hablante y derechos de uso sobre la voz clonada.

## Capacidades

- Síntesis de voz (text-to-speech) con generación de audio a partir de texto.
- Clonación de voz a partir de muestras de referencia, previa activación en la aplicación Kitten Studio.
- Preparación de voces y uso de 115 voces integradas listas para usar.
- Ejecución totalmente local: sin Python y sin conexión a internet tras la descarga.
- Aceleración por hardware: CPU con AVX2, GPU mediante Vulkan (Windows) o Metal (Mac).
- Gramática de texto en inglés incluida en los componentes comunes.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Clonación de voz para doblaje y locución personal: el usuario graba muestras de su propia voz y genera narraciones con ella en local, sin enviar audio a servidores externos, lo que resulta adecuado por el procesamiento íntegramente offline.
- Accesibilidad y lectura de textos: conversión de documentos a audio con una voz conocida para personas con dificultades de lectura, aprovechando las 115 voces integradas y la ejecución en CPU con AVX2.
- Prototipado de asistentes conversacionales: integración del pipeline TTS en aplicaciones de escritorio que necesitan respuestas habladas sin depender de APIs en la nube, gracias a los runtimes incluidos para Windows.
- Creación de contenido audiovisual: generación de voces en off para vídeos y pódcast en un equipo de consumo, con la variante ternary-q4_0 en GPU para acelerar la síntesis.
- Investigación en síntesis y clonación de voz: uso no comercial bajo la licencia comunitaria para experimentar con cuantizaciones ternarias y comparar rendimiento CPU frente a GPU.
- Pruebas de integración en pipelines de escritorio: el `manifest.json` con hashes SHA-256 de cada archivo facilita la verificación de integridad en despliegues automatizados de la aplicación.

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad de inferencia (una frase, 9 s de audio):

| Hardware | Tokens/s | Factor tiempo real |
|---|---|---|
| RTX 4060 Ti | 110 | 0,32x |
| i9-14900KS (8 hilos) | 50 | 0,65x |
| i9-14900KS (4 hilos) | 37 | 0,8x |

No se han publicado resultados de benchmarks de calidad (MOS, similitud de voz, WER) en la información disponible.

## Requisitos de hardware

- CPU con AVX2 (Intel 2013 en adelante, AMD 2015 en adelante) o GPU. Sin AVX2, el modelo de lenguaje se ejecuta aproximadamente 10 veces más lento.
- VRAM estimada: no disponible de forma explícita; la variante GPU ocupa 1,45 GB en disco, por lo que se espera un consumo de VRAM del mismo orden más el overhead del runtime.
- GPU recomendadas: RTX 4060 Ti medida a 110 tokens/s; compatible con Vulkan en Windows y Metal en Mac.
- Cabe en GPU de consumo: sí, con la variante ternary-q4_0; en CPU, con la variante tq2_1 y AVX2.
- Opciones de despliegue: llama.cpp (fork de KittenML) para el modelo de lenguaje y ONNX Runtime para el resto; la aplicación Kitten Studio gestiona la selección de componentes según el hardware.
- Latencia y throughput: 0,32x tiempo real en RTX 4060 Ti, 0,65x con 8 hilos y 0,8x con 4 hilos en i9-14900KS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kitten Studio Clone | 1.733.487.616 | no disponible | Stellon Labs Community License | Hugging Face (este repo) |
| KittenML/kitten-tts-2 (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas TTS locales | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otras alternativas de TTS o clonación de voz en la información proporcionada.

## Limitaciones y advertencias

- Requiere CPU con AVX2 o GPU; sin AVX2 el rendimiento cae unas 10 veces.
- Licencia Stellon Labs Community License: uso comercial solo con registro previo en Stellon Labs.
- Prohibido usar los archivos o sus salidas para entrenar o destilar otros modelos.
- La clonación de voz exige consentimiento del hablante y derechos de uso sobre la voz clonada.
- El autor declara no estar afiliado a KittenML ni a Stellon Labs.
- Solo se documenta gramática de texto en inglés; el soporte multilingüe no está confirmado.
- No hay información sobre sesgos, tasa de alucinación ni calidad de las voces clonadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- Es un add-on de una aplicación de escritorio concreta, no un modelo autónomo listo para servir vía API estándar.

## Enlaces

- Hugging Face: https://huggingface.co/walydevelopers/kitten-studio-clone
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2
- Perfil del autor: https://huggingface.co/walydevelopers
- Licencia: LICENSE.md (en el repositorio)
- Avisos y cambios: NOTICE.md (en el repositorio)
- Licencias de terceros: licenses/ (MIT, Apache-2.0)
