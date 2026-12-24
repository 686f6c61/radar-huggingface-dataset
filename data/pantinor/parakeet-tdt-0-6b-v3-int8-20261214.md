# pantinor/parakeet-tdt-0.6b-v3-int8-20261214

## Resumen

`pantinor/parakeet-tdt-0.6b-v3-int8-20261214` es un espejo estable del export en int8 de `nvidia/parakeet-tdt-0.6b-v3`, un modelo de reconocimiento automático del habla (ASR) de NVIDIA publicado originalmente bajo la arquitectura Parakeet TDT (Transducer con Token-and-Duration Transducer). El modelo tiene aproximadamente 0,6 mil millones de parámetros en precisión original y se redistribuye aquí cuantizado a int8 en formato ONNX, lo que reduce el peso del repositorio a 0,7 GB.

La relevancia de este repositorio concreto no reside en una innovación algorítmica nueva, sino en la reproducibilidad: el autor (`pantinor`, proyecto Anti-Vocale) rehospeda los ficheros sin modificarlos y publica sus hashes SHA-256 para que las versiones de la aplicación que fijan esos bytes no sufran deriva. Respecto a su espejo anterior, solo cambia el encoder; decoder, joiner y tokens son idénticos byte a byte.

El modelo cubre diez idiomas (inglés, italiano, alemán, francés, español, portugués, ruso, ucraniano, polaco y neerlandés) y está pensado para transcripción de voz en dispositivos y aplicaciones de escritorio o móvil mediante ONNX Runtime y sherpa-onnx.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Parakeet TDT (transducer con token-and-duration transducer, encoder-decoder-joiner) exportado a ONNX |
| Parámetros totales | ~0,6 B (según el nombre del modelo; no se detalla el desglose por componente) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio no especificada en la información proporcionada) |
| Tipos de cuantización | int8 (encoder, decoder y joiner en `*.int8.onnx`) |
| Idiomas soportados | en, it, de, fr, es, pt, ru, uk, pl, nl |
| Licencia | other (heredada de NVIDIA Parakeet; no se detallan términos en la model card) |
| Formato de pesos | ONNX (int8) más `tokens.txt` |

Ficheros y hashes SHA-256 publicados:

| Fichero | SHA-256 |
|---|---|
| `encoder.int8.onnx` | `269c3819b33395c9a85b68afa6378d76cb52ccb2f38cb9e657285c23e0a1ebe8` |
| `decoder.int8.onnx` | `0222a86147299d4dee90edf95b6d13827edb42ad8b7c9cf0b2582f030937c0b5` |
| `joiner.int8.onnx` | `cbd02f3696e9944970111fb439d9c3fd365a80374565f13f2b9c7007d253fc98` |
| `tokens.txt` | `d58544679ea4bc6ac563d1f545eb7d474bd6cfa467f0a6e2c1dc1c7d37e3c35d` |

## Arquitectura y entrenamiento

Parakeet TDT es un modelo de reconocimiento de voz de tipo transducer (RNN-T) en el que el módulo *token-and-duration transducer* predice de forma conjunta el token de salida y su duración, lo que permite emitir varios tokens por paso de decodificación y reduce el coste computacional frente a un RNN-T clásico. La arquitectura se descompone en tres componentes exportados por separado a ONNX: encoder, decoder y joiner, todos ellos cuantizados a int8 en este repositorio.

La model card de este espejo no describe datos de entrenamiento, composición del corpus, uso de RLHF/DPO ni detalles de preprocesado acústico; esa información correspondería a la ficha original de `nvidia/parakeet-tdt-0.6b-v3`, no incluida en la búsqueda. Lo que sí se documenta es la procedencia exacta de los ficheros: export int8 de `csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8`, revisión `47ae16ff`, rehospedado sin cambios.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en diez idiomas: inglés, italiano, alemán, francés, español, portugués, ruso, ucraniano, polaco y neerlandés.
- Inferencia en local mediante ONNX Runtime, con pesos int8 para reducir huella de memoria y latencia.
- Salida de marcas de tiempo y duración gracias a la naturaleza TDT del decoder (capacidad inherente al modelo upstream; no se detalla el formato exacto de salida en esta model card).
- Integración con `sherpa-onnx` para aplicaciones de escritorio y móviles.
- No se documentan capacidades de visión, audio comprensión semántica, tool calling, agentes ni generación de texto libre: es un modelo exclusivamente ASR.
- No se documenta soporte explícito de detección de idioma automática ni de puntuación/diarización.

## Casos de uso

- Transcripción local en aplicación de escritorio: la app Anti-Vocale fija los SHA-256 de este repositorio para garantizar que los bytes descargados no cambian entre versiones; el modelo int8 de 0,7 GB permite ejecutar dictado sin conexión en equipos de consumo.
- Subtitulado de vídeo y audio en diez idiomas: el modelos admite en, it, de, fr, es, pt, ru, uk, pl y nl, por lo que un mismo pipeline de sherpa-onnx puede generar transcripciones multilingües sin cambiar de modelo.
- Notas de reunión y actas en entornos empresariales con requisitos de privacidad: al ejecutarse en ONNX Runtime local, el audio no sale del dispositivo, lo que encaja en sectores regulados (sanidad, legal, administración).
- Dictado por voz para desarrolladores: integrado como servicio local de ASR en editores o terminales, con latencia reducida gracias a la cuantización int8 y a la arquitectura TDT.
- Transcripción de llamadas en centros de atención: el modelo reconoce habla en varios idiomas europeos, lo que permite procesar grabaciones en español, portugués, francés, italiano, alemán y neerlandés con un único despliegue.
- Archivado y búsqueda de audio histórico: transcripción por lotes de horas de audio en un equipo con ONNX Runtime y sherpa-onnx, con coste marginal nulo en cloud.
- Aplicaciones móviles y embebidas: el formato ONNX int8 y el tamaño de 0,7 GB facilitan despliegues en dispositivos con recursos limitados donde un modelo ASR en punto flotante no cabría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,7 GB por los pesos int8 del repositorio; el pico en ejecución depende del búfer de audio y del runtime ONNX (no disponible).
- GPU recomendadas: no disponible. El modelo está exportado a ONNX, por lo que se puede ejecutar en CPU, GPU CUDA o aceleradores compatibles con ONNX Runtime; no se especifica hardware de referencia.
- ¿Cabe en GPU de consumo? Sí, por tamaño de pesos (0,7 GB) entra ampliamente en cualquier GPU de consumo con al menos 2 GB de VRAM, aunque la model card no lo confirma explícitamente.
- Opciones de despliegue: ONNX Runtime, sherpa-onnx (recomendado por la model card, con referencia a `csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8`); no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo ASR no generativo.
- Latencia y throughput estimados: no disponible. No se publican métricas de RTF, ni de WER por idioma, en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `pantinor/parakeet-tdt-0.6b-v3-int8-20261214` (este) | ~0,6 B | no disponible | ONNX int8 | 10 (en, it, de, fr, es, pt, ru, uk, pl, nl) | other | Hugging Face, espejo estable |
| `nvidia/parakeet-tdt-0.6b-v3` (upstream) | ~0,6 B | no disponible | NeMo original | 10 | other | Hugging Face (NVIDIA) |
| `csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8` | ~0,6 B | no disponible | ONNX int8 | 10 | other | Hugging Face (sherpa-onnx) |
| `pantinor/parakeet-tdt-0.6b-v3-int8` (espejo anterior) | ~0,6 B | no disponible | ONNX int8 | 10 | other | Hugging Face |

Las tres primeras filas son distintas presentaciones de la misma familia Parakeet TDT 0,6B v3; no se dispone de comparativas frente a alternativas de otros proveedores (por ejemplo Whisper) en la información proporcionada.

## Limitaciones y advertencias

- La licencia es `other`: no se detallan en la model card las condiciones de uso comercial ni las restricciones de redistribución; es obligatorio consultar la licencia del modelo original de NVIDIA antes de usar en producción.
- Es un modelo exclusivamente ASR: no genera texto libre ni razona, por lo que no debe evaluarse frente a LLMs.
- No se documentan datos de sesgo, ni evaluación de sesgos, ni métricas de error por idioma.
- No se documentan limitaciones concretas de contexto de audio ni duración máxima de clip aceptada.
- Riesgo de alucinación en la transcripción (típico en modelos ASR) no está cuantificado en la información disponible.
- Este repositorio es un espejo de terceros: no hay garantía de mantenimiento, soporte ni actualización más allá de la inmutabilidad que el propio autor declara (ficheros rehospedados sin cambios con hashes publicados).
- El autor no es el fabricante del modelo (NVIDIA); para incidencias de precisión o calidad habría que acudir al modelo original.
- El repositorio indica 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria visible de este artefacto concreto.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/pantinor/parakeet-tdt-0.6b-v3-int8-20261214
- Modelo original (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Export int8 de sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
- Espejo anterior del autor: https://huggingface.co/pantinor/parakeet-tdt-0.6b-v3-int8
- Aplicación Anti-Vocale: https://github.com/RisorseArtificiali/anti-vocale
