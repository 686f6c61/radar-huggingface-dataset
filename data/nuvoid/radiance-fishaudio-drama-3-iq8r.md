# nuvoid/radiance-fishaudio-drama-3-iq8r

## Resumen

`nuvoid/radiance-fishaudio-drama-3-iq8r` es una conversión al contenedor Radiance (formato RAD2) del modelo de síntesis de voz `fishaudio/drama-3`, publicado por Fish Audio (39 AI, Inc.). El modelo original es un sistema text-to-speech de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, orientado a generación multi-hablante con clonación de voz y soporte para más de 80 idiomas.

La conversión, realizada por el usuario nuvoid el 16 de diciembre de 2026, no modifica la arquitectura sino el formato de pesos: los expertos enrutados del checkpoint original, almacenados en FP8 por bloques, se recuantizan a int8 con una transformación Hadamard de 128 elementos (`transform=fwht128`, `codes=i8 group=128`) y una escala bf16 por fila y bloque de 128 en la dimensión K. El resto de pesos permanece en BF16 y el códec de audio se castea según la receta (cuantizador residual en f32).

Es relevante porque permite servir el modelo en el motor Radiance mediante una única ruta de inferencia (`POST /v1/audio/speech`) con un artefacto de 37,13 GiB, sin necesidad de cargar el checkpoint original en FP8. La conversión es reciente, no tiene descargas ni validación en flota según la propia model card, y hereda la licencia Fish Audio Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (arch `fishomni` en Radiance); detalles internos no disponibles |
| Parametros totales | 35.000 millones (según model card del modelo fuente) |
| Parametros activos | 3.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ8R en expertos enrutados (int8 con Hadamard 128, grupo 128, escala bf16 por fila/bloque, búsqueda de escala); resto en BF16; cuantizador residual del códec en f32 |
| Idiomas soportados | Más de 80 (según model card del modelo fuente) |
| Licencia | Fish Audio Community License 1.0 |
| Formato de pesos | RAD2 (`fishaudio-drama-3-iq8r.rad`, 37,13 GiB) |

## Arquitectura y entrenamiento

El modelo fuente es un text-to-speech de Fish Audio con arquitectura Mixture-of-Experts: 35.000 millones de parámetros totales con 3.000 millones activos por token. La model card de la conversión no detalla el backbone (transformer denso, híbrido, etc.), la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO; únicamente indica que el modelo es multi-hablante, soporta clonación de voz y cubre más de 80 idiomas.

La innovación técnica de esta conversión concreta es la recuantización de los expertos enrutados: se parte de pesos FP8 por bloques del release original y se aplica una transformación Hadamard de 128 elementos antes de cuantizar a int8 con grupo 128 y búsqueda de escala (sin datos de calibración). El error de cuantización máximo reportado es 6,39e-03 (informe top-20). El contenedor se sirve con la arquitectura `fishomni` y el campo `bsgemm-moe` heredado de la configuración del release.

## Capacidades

- Generación de voz a partir de texto (text-to-speech) en más de 80 idiomas.
- Síntesis multi-hablante mediante etiquetas `<|speaker:N|>`.
- Clonación de voz a partir de audio de referencia.
- Control de expresividad mediante etiquetas puntuales como `[sighs]`.
- Edición de tomas previas mediante el parámetro `previous_takes`.
- Servido a través de la ruta TTS de Radiance (`POST /v1/audio/speech`), compartida con los contenedores Breeze TTS2.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni visión.

## Casos de uso

- Doblaje y localización de contenido audiovisual: el soporte de más de 80 idiomas y la clonación de voz permiten mantener la identidad de un actor de doblaje en distintas lenguas usando un audio de referencia por idioma.
- Audiolibros y narración multi-personaje: las etiquetas `<|speaker:N|>` permiten alternar voces dentro de una misma locución sin cargar varios modelos, útil en producción editorial.
- Asistentes de voz integrados en aplicaciones: la ruta `POST /v1/audio/speech` de Radiance expone una API HTTP estándar que simplifica la integración en backends existentes.
- Accesibilidad y lectura de contenidos: generación de voz para artículos, correos o interfaces con etiquetas de expresividad (`[sighs]`) que mejoran la naturalidad percibida.
- Prototipado de personajes para videojuegos y animación: la clonación de voz y la edición con `previous_takes` permiten iterar tomas sin regenerar la locución completa.
- Investigación en TTS y evaluación de cuantización: el artefacto IQ8R permite medir el impacto de la recuantización int8 con Hadamard frente al checkpoint FP8 original en tareas de síntesis.
- Generación de voces sintéticas para pruebas internas de IVR y atención telefónica, siempre que el uso cumpla con los límites de la licencia comunitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta el error de cuantización máximo (6,39e-03, top-20) y el tamaño del artefacto (37,13 GiB).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el artefacto RAD2 ocupa 37,13 GiB, por lo que se requiere al menos una GPU con esa capacidad de memoria para cargarlo íntegramente en BF16/int8 mixto.
- GPU recomendadas: no disponible en la documentación; por tamaño, encaja en A100 80 GB, H100 80 GB, H200 o GPUs con 48 GB o más si el motor permite descarga parcial de pesos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 sin mecanismos de offload o cuantización adicional no descritos.
- Opciones de despliegue: motor Radiance (arch `fishomni`, configuración `fleet.yaml` con `tp: 1`), ruta `POST /v1/audio/speech`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card indica explícitamente que no se ha probado bajo carga en flota.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| nuvoid/radiance-fishaudio-drama-3-iq8r | 35B totales / 3B activos | no disponible | 80+ | Fish Audio Community License 1.0 | RAD2 (IQ8R) | Hugging Face, 0 descargas |
| fishaudio/drama-3 (original) | 35B totales / 3B activos | no disponible | 80+ | Fish Audio Community License 1.0 | Checkpoint FP8 por bloques | Hugging Face |
| Breeze TTS2 (referenciado en la card) | no disponible | no disponible | no disponible | no disponible | Contenedor Radiance | no disponible |

## Limitaciones y advertencias

- La conversión no ha sido validada en producción: la model card indica "Not yet load-tested on a fleet; verify before production use".
- El artefacto no tiene descargas ni likes en Hugging Face, por lo que no existe evidencia pública de uso.
- La licencia Fish Audio Community License 1.0 permite uso comercial solo mientras los ingresos anuales sean inferiores a 500.000 USD; ofrecerlo como servicio alojado de generación de voz requiere una licencia escrita separada de Fish Audio.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo TTS, el riesgo se traslada a artefactos de audio, prosodia incorrecta o pronunciación errónea en idiomas de baja representación.
- La recuantización int8 con Hadamard introduce un error máximo de 6,39e-03; no se ha medido su impacto perceptual en la calidad de la voz.
- No se dispone de información sobre longitud de contexto, latencia ni throughput, lo que dificulta planificar despliegues con SLA.
- El contenedor depende del motor Radiance (versión 2.9.0 de `rad-convert` para la conversión); no hay pesos en formatos estándar como safetensors o GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/nuvoid/radiance-fishaudio-drama-3-iq8r
- Modelo fuente: https://huggingface.co/fishaudio/drama-3
- Licencia: https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE
- Repositorio del motor Radiance: https://huggingface.co/stilldeadcode/radiance
