# tonydamage/parakeet-tdt-0.6b-v3-sk-gguf

## Resumen

parakeet-tdt-0.6b-v3-sk-gguf es la conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) kinit/parakeet-tdt-0.6b-v3-sk, un ajuste fino al eslovaco realizado por el equipo KInIT sobre el modelo base nvidia/parakeet-tdt-0.6b-v3 de NVIDIA. La conversión, publicada por el usuario tonydamage, está pensada para el motor de inferencia local transcribe.cpp, basado en ggml, que alimenta la aplicación Hex y otras herramientas de voz.

El modelo resuelve la transcripción de voz a texto sin conexión, con 627 millones de parámetros, arquitectura Conformer con decodificación RNNT/TDT y soporte para 25 idiomas europeos, con el eslovaco como idioma optimizado. Es relevante ahora porque permite ejecutar ASR de calidad en hardware local mediante cuantización GGUF (variantes F16 y Q8_0), sin depender de servicios en la nube, e incluye marcas de tiempo opcionales por token.

Se trata de un artefacto derivado y cuantizado de un modelo ya existente: no aporta arquitectura nueva, sino una redistribución en formato GGUF verificada frente a la referencia fp32 de NeMo, con licencia CC-BY-4.0 y centrado en el idioma eslovaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con decodificacion RNNT/TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.052.166 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 y Q8_0 (formatos GGUF publicados) |
| Idiomas soportados | Eslovaco (optimizado); el modelo base soporta 25 idiomas europeos |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (transcribe.cpp / ggml) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Parakeet TDT 0.6B v3 de NVIDIA: un encoder Conformer combinado con un decodificador RNNT/TDT, que predice tanto tokens como duraciones directamente, lo que permite transcripciones alineadas en el tiempo sin un modelo de alineamiento externo. El ajuste al eslovaco lo realizó el equipo KInIT partiendo del checkpoint base de NVIDIA y publicó el resultado en formato NeMo (`.nemo`).

La conversión a GGUF se realizó con el script público `scripts/convert-parakeet.py` de transcribe.cpp, leyendo directamente el archivo `.nemo` y usando F32 como tipo de referencia. Posteriormente se cuantizó con `tools/transcribe-quantize` a través de `scripts/quantize-all.py`, añadiendo al conversor un perfil específico para la variante `parakeet-tdt-0.6b-v3-sk`, siguiendo el mismo enfoque que la entrada alemana `parakeet-primeline` del propio transcribe.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el ajuste fino.

## Capacidades

- Transcripción de voz a texto (ASR) en eslovaco, sin conexión.
- Reconocimiento multilingüe europeo heredado del modelo base (25 idiomas), con el eslovaco como idioma priorizado.
- Marcas de tiempo opcionales por token (token timestamps).
- Compatible con el ecosistema transcribe.cpp y la aplicación Hex.
- No ofrece streaming ni traducción entre idiomas (limitaciones explícitas de la model card).
- No dispone de capacidades de visión, audio-vision ni tool calling.

## Casos de uso

- Transcripción de reuniones y entrevistas en eslovaco: el modelo puede generar actas o subtítulos con marcas de tiempo por token, ejecutándose localmente sin enviar audio a servicios externos.
- Subtitulado de vídeo y podcasts: las marcas de tiempo permiten alinear el texto transcrito con la pista de audio para generar ficheros SRT o VTT.
- Aplicaciones de accesibilidad: integración en herramientas de dictado por voz para personas con movilidad reducida, usable en equipos de sobremesa con GPU de consumo gracias a las variantes Q8_0 y F16.
- Sistemas de atención al cliente con grabaciones: transcripción masiva de llamadas en eslovaco para análisis de calidad o búsqueda de texto en archivos de audio.
- Cumplimiento normativo y privacidad de datos: al ejecutarse íntegramente en local mediante transcribe.cpp, es adecuado para entornos con requisitos estrictos de residencia de datos, como administraciones públicas o sanidad.
- Prototipado de pipelines ASR con GGUF: los desarrolladores pueden usar las variantes cuantizadas para validar flujos de trabajo antes de desplegar versiones de mayor precisión, aprovechando la API de línea de comandos (`transcribe-cli -m ... -l sk`).
- Integración en aplicaciones de escritorio tipo Hex: la model card documenta la importación directa del `.gguf` mediante la opción "Use your own speech model" o copiando el archivo al directorio de modelos de la aplicación.

## Benchmarks y rendimiento

La model card incluye una evaluación propia sobre 30 enunciados eslovacos sintetizados con ElevenLabs (3 voces), comparando tres implementaciones frente a la referencia fp32 de NeMo:

| Implementación | WER | CER | Coincidencia byte a byte con fp32 |
|---|---|---|---|
| NeMo fp32 (referencia) | 5,68 % | 5,06 % | — |
| ONNX INT8 | 5,33 % | 4,40 % | 26/30 (4 diferencias benignas) |
| GGUF Q8_0 | 5,68 % | 5,06 % | 30/30 |

Las cuatro diferencias del ONNX INT8 se atribuyen a formato de números (ITN), guiones y una mayúscula. No se publican resultados en benchmarks estándar como MMLU, HumanEval o GSM8K al tratarse de un modelo ASR, ni comparativas frente a otros sistemas ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para la variante F16 y 0,7 GB para la variante Q8_0, calculados a partir del tamaño de los archivos GGUF publicados.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM puede ejecutar estas variantes; para producción con mayor paralelismo se recomiendan GPU de tipo A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: sí, cabe con holgura en tarjetas de gama media y baja (RTX 3060 en adelante, incluso modelos sin GPU dedicada en CPU si el motor ggml lo soporta).
- Opciones de despliegue: transcribe.cpp (CLI y librería ggml) y la aplicación Hex, que admite la importación directa de archivos GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Estado |
|---|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v3-sk-gguf | 627 M | No disponible | 25 idiomas europeos (eslovaco optimizado) | CC-BY-4.0 | GGUF (F16/Q8_0) | Cuantización de kinit/parakeet-tdt-0.6b-v3-sk |
| kinit/parakeet-tdt-0.6b-v3-sk | 627 M | No disponible | 25 idiomas europeos (eslovaco optimizado) | CC-BY-4.0 | NeMo (.nemo) | Modelo original del ajuste fino |
| nvidia/parakeet-tdt-0.6b-v3 | 627 M | No disponible | 25 idiomas europeos | CC-BY-4.0 | NeMo (.nemo) | Modelo base de NVIDIA |

No se dispone de datos sobre otros modelos ASR comparables (como Whisper large-v3) en la información proporcionada.

## Limitaciones y advertencias

- El modelo no ofrece streaming, por lo que no es adecuado para transcripción en tiempo real.
- No realiza traducción entre idiomas; únicamente transcribe en el idioma de entrada.
- La evaluación publicada se basa en 30 enunciados sintéticos con una sola herramienta (ElevenLabs) y 3 voces; el rendimiento en habla real, acentos o ruido ambiental no está verificado.
- La cuantización Q8_0 muestra una coincidencia byte a byte del 100 % frente a fp32 en el conjunto de prueba, pero no hay garantías de que se mantenga en dominios fuera de esa distribución.
- Sesgos de idioma y acento: la optimización es para eslovaco; el rendimiento en otros de los 25 idiomas europeos heredados no está documentado en la información disponible.
- Riesgo de alucinación en audios largos o con silencios muy extensos no cuantificado en la model card.
- Licencia CC-BY-4.0: exige atribución al equipo KInIT, a NVIDIA y a tonydamage como autor de la conversión, también en usos comerciales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del artefacto.
- El artefacto se distribuye solo para transcribe.cpp y Hex; no se ofrecen versiones ONNX ni safetensors en este repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tonydamage/parakeet-tdt-0.6b-v3-sk-gguf
- Modelo base del ajuste fino (KInIT): https://huggingface.co/kinit/parakeet-tdt-0.6b-v3-sk
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación Hex: https://github.com/anomalyco/hex
