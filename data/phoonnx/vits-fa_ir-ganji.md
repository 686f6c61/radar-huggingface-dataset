# Phoonnx/vits-fa_ir-ganji

## Resumen

vits-fa_ir-ganji es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por SadeghK y empaquetado por Phoonnx para su librería de inferencia ONNX. El modelo convierte texto en persa (fa-IR) a audio inteligible, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. Su relevancia radica en que ofrece una voz persa lista para desplegar en pipelines ONNX ligeros, sin necesidad de frameworks de deep learning pesados.

El modelo se distribuye con un tamaño de repositorio de aproximadamente 0,1 GB, lo que lo sitúa en la categoría de modelos compactos aptos para entornos con recursos limitados, incluyendo dispositivos de borde y navegadores web mediante phoonnx.js. Está publicado bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales.

La ficha se basa exclusivamente en la información disponible en Hugging Face y en la model card del autor; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | persa (fa-IR) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que combina un codificador de texto, un predictor de duración, un flujo normalizador y un decodificador generativo basado en HiFi-GAN, entrenados de forma conjunta con pérdidas adversarias y de reconstrucción. El modelo original fue entrenado por SadeghK dentro del proyecto persian-text-to-speech, en la variante farsi/ganji. Phoonnx se limita a empaquetar los pesos en formato ONNX para su ejecución con su librería.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de las propias de VITS. La entrada de texto se procesa mediante espeak-ng para obtener fonemas en alfabeto IPA, que constituyen la entrada real del modelo.

## Capacidades

- Síntesis de voz a partir de texto en persa (fa-IR), con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante espeak-ng (o el port espyak incluido en phoonnx).
- Ejecución en Python mediante phoonnx y en OVOS a través del plugin ovos-tts-plugin-phoonnx.
- Ejecución en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada al persa; no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz en persa: integración en OVOS o en aplicaciones Python para leer respuestas de un asistente conversacional en fa-IR, aprovechando el plugin oficial y la configuración mediante mycroft.conf.
- Lectura de contenidos web en persa: conversión de artículos o noticias a audio para accesibilidad, dado el reducido tamaño del modelo (0,1 GB) y su ejecución ONNX sin GPU.
- Sistemas de anuncios y avisos automatizados: generación de locuciones para transporte público, aeropuertos o comercios en Irán, con despliegue en dispositivos de bajo consumo.
- Audiolibros y podcast automáticos: síntesis por frases de textos largos en persa, con procesado secuencial y concatenación de WAV.
- Aplicaciones de aprendizaje de idiomas: reproducción de pronunciación de frases en persa para estudiantes, usando la fonemización IPA como capa intermedia verificable.
- Integración en navegador: demos y aplicaciones web que sinteticen voz persa en cliente mediante phoonnx.js, sin backend de inferencia.
- Prototipado de interfaces de voz: pruebas rápidas de UX conversacional en persa con coste de infraestructura mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) y el formato ONNX, se espera ejecución en CPU sin GPU dedicada.
- GPU recomendadas: no aplica; el modelo no requiere GPU.
- Cabe en GPU consumer: sí, cualquier GPU consumer es suficiente e incluso innecesaria.
- Opciones de despliegue: phoonnx (Python y OVOS), phoonnx.js (navegador); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano repo | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/vits-fa_ir-ganji | VITS | fa-IR | 0,1 GB | Apache 2.0 | ONNX |
| Otros modelos de la colección VITS de Phoonnx | VITS | varios | no disponible | según modelo | ONNX |
| SadeghK/persian-text-to-speech (upstream) | VITS | fa-IR | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con una voz concreta (ganji), la prosodia y el timbre quedan fijados a ese hablante.
- Riesgo de alucinación: en TTS se traduce en pronunciación incorrecta o inteligibilidad degradada en palabras fuera del vocabulario de entrenamiento.
- Limitación de idioma: únicamente persa (fa-IR); no se garantiza un comportamiento correcto con texto en otros idiomas o mezclas.
- Dependencia de espeak-ng: si se usa el port espyak, algunos fonemas difieren y pueden producir palabras mal pronunciadas; se recomienda instalar espeak-ng nativo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo upstream en SadeghK/persian-text-to-speech.
- Caveat de producción: no se publican métricas de calidad (MOS, WER) ni latencias, por lo que la evaluación debe hacerse empíricamente antes de desplegar.
- Fecha de creación registrada (2026-11-14) y actualización (2026-11-25) poco habituales; conviene confirmar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-fa_ir-ganji
- Upstream: https://huggingface.co/SadeghK/persian-text-to-speech/tree/main/farsi/ganji
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
