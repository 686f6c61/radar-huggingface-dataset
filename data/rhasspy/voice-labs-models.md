# rhasspy/voice-labs-models

## Resumen

`rhasspy/voice-labs-models` es un repositorio agregado de modelos de reconocimiento automático del habla (ASR) y extracción de entidades (NER) empaquetados para su uso directo por la aplicación Voice Incubator, una herramienta de asistente de voz orientada a Home Assistant. No se trata de un modelo entrenado por el autor del repositorio, sino de una colección curada de pesos de terceros (principalmente NVIDIA NeMo y fastino) convertidos a formatos ligeros (ONNX y TFLite) y cuantizados a int8 para su ejecución en el dispositivo.

El núcleo de la colección es NVIDIA Parakeet TDT-CTC 110M para inglés y la familia FastConformer Hybrid Transducer-CTC Large de NVIDIA para diez idiomas adicionales (alemán, español, francés, italiano, neerlandés, polaco, ruso, ucraniano y persa). Cada carpeta incluye el transductor completo (encoder, decoder, joiner, tokens) con los pesos MatMul del encoder cuantizados dinámicamente a int8 mediante onnxruntime, además de la cabeza CTC en formato NPZ, de modo que un único encoder produce tanto las probabilidades CTC para el emparejamiento de comandos como las transcripciones.

La relevancia de este repositorio es práctica: ofrece un conjunto de modelos ASR listos para desplegar en asistentes de voz locales, con licencias permisivas (CC-BY-4.0 para los modelos NVIDIA, Apache-2.0 para los componentes de fastino) y un tamaño de repositorio de 2,7 GB que incluye todos los idiomas y variantes. Está pensado para inferencia en el borde, no para servidores de altas prestaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor FastConformer híbrido Transducer-CTC (Parakeet TDT-CTC 110M para inglés; FastConformer Hybrid Large para el resto) |
| Parametros totales | 110M (Parakeet inglés); tamaño "Large" no especificado para el resto (no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantización dinámica de onnxruntime sobre los pesos MatMul del encoder) |
| Idiomas soportados | en, de, es, fr, it, nl, pl, ru, uk, fa |
| Licencia | CC-BY-4.0 y Apache-2.0 (licencia compuesta, ver LICENSE.md) |
| Formato de pesos | ONNX (transductores) y TFLite (micro-wake-word); cabezas CTC en NPZ |

## Arquitectura y entrenamiento

Los modelos ASR son transductores híbridos Transducer-CTC basados en FastConformer. La variante inglesa es Parakeet TDT-CTC 110M, un modelo compacto de 110M de parámetros; las variantes para los demás idiomas son FastConformer Hybrid Transducer-CTC Large, exportadas con NeMo 2.3.3. La arquitectura híbrida combina una salida de transductor (encoder, decoder y joiner) con una cabeza CTC adicional, lo que permite usar el mismo encoder tanto para transcripción libre como para el emparejamiento de comandos mediante probabilidades CTC. Los pesos del encoder se cuantizan a int8 con la cuantización dinámica de onnxruntime para reducir el coste computacional en inferencia local.

El repositorio no documenta los datos de entrenamiento, el número de tokens ni si hubo ajuste por RLHF o DPO; esa información corresponde a las model cards originales de NVIDIA, no incluidas aquí. La innovación técnica destacable es el empaquetado dual: un único encoder int8 sirve simultáneamente para decodificación CTC (comandos) y para transcripción completa, lo que simplifica el despliegue en asistentes de voz. La colección se completa con GLiNER 2.5 small de fastino en ONNX para extracción de entidades y con componentes de wake word en TFLite.

## Capacidades

- Reconocimiento automático del habla (ASR) en diez idiomas: inglés, alemán, español, francés, italiano, neerlandés, polaco, ruso, ucraniano y persa.
- Decodificación dual: salida de transductor para transcripción y salida CTC para emparejamiento de comandos de voz.
- Detección de palabras de activación (wake word) mediante modelos TFLite incluidos en la carpeta `micro-wake-word/`.
- Extracción de entidades nombradas (NER) mediante GLiNER 2.5 small en ONNX, para identificar entidades en el texto reconocido.
- Integración con asistentes de voz y Home Assistant a través de la aplicación Voice Incubator.
- Ejecución local en el dispositivo gracias a los formatos ONNX y TFLite y a la cuantización int8.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; este repositorio es exclusivamente de ASR y NER.

## Casos de uso

- Asistente de voz para el hogar: el modelo ASR del idioma correspondiente transcribe las órdenes del usuario y la cabeza CTC permite emparejar comandos predefinidos, integrándose con Home Assistant para controlar dispositivos.
- Dictado local multilingüe: con modelos para diez idiomas, se puede transcribir audio en el dispositivo sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Detección de palabra de activación: los modelos TFLite de `micro-wake-word/` permiten implementar la escucha pasiva de una palabra clave antes de activar el ASR completo, reduciendo el consumo energético.
- Extracción de entidades en transcripciones: GLiNER 2.5 small identifica nombres, lugares y otras entidades en el texto reconocido, habilitando comandos estructurados a partir de lenguaje natural.
- Subtitulado y transcripción de reuniones: el modelo inglés Parakeet 110M, por su tamaño reducido, es adecuado para transcripción en tiempo real en equipos modestos.
- Prototipado de interfaces de voz: al estar en ONNX y TFLite, los modelos se pueden integrar en aplicaciones de escritorio, móviles o embebidas sin depender de infraestructura de servidor.
- Investigación en ASR de bajo coste: la cuantización int8 y los formatos ligeros facilitan experimentos de despliegue en el borde con licencias permisivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo inglés de 110M en int8 ocupa del orden de cientos de MB, mientras que las variantes Large requieren más memoria (cifra exacta no disponible).
- GPU recomendadas: no disponible; al ser modelos orientados al borde, están pensados para CPU y aceleradores ligeros más que para GPU de servidor.
- Cabe en GPU de consumo: previsiblemente sí para la variante de 110M en int8; para las variantes Large no se dispone de datos.
- Opciones de despliegue: onnxruntime (formato nativo de los transductores), intérpretes TFLite para wake word, y la aplicación Voice Incubator que carga los modelos al arrancar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| rhasspy/voice-labs-models (Parakeet 110M + FastConformer Large) | 110M (inglés); Large no disponible | 10 | ONNX, TFLite | CC-BY-4.0 / Apache-2.0 | no disponible |
| nvidia/parakeet-tdt_ctc-110m | 110M | en | NeMo | CC-BY-4.0 | no disponible |
| nvidia/stt_es_fastconformer_hybrid_large_pc | Large (no disponible) | es | NeMo | CC-BY-4.0 | no disponible |
| Whisper (referencia de la categoría) | 39M–1.5B según variante | multilingüe | varios | MIT | 30 s de audio |

La comparativa se limita a los modelos de origen incluidos en el repositorio; no se dispone de datos de rendimiento comparado con Whisper u otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una agregación de modelos de terceros; los sesgos y limitaciones de cada modelo corresponden a sus model cards originales de NVIDIA y fastino, no documentadas aquí.
- Riesgo de alucinación y errores de transcripción inherentes a los sistemas ASR, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- La cobertura idiomática es de diez idiomas; no hay soporte documentado para otros.
- La licencia es compuesta (CC-BY-4.0 y Apache-2.0); es necesario revisar LICENSE.md para confirmar las condiciones de uso comercial de cada componente.
- Los modelos están optimizados para inferencia en el borde con cuantización int8, lo que puede implicar una ligera pérdida de precisión frente a los pesos originales en fp32.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que la planificación de producción requiere pruebas propias.
- El repositorio incluye componentes auxiliares (wake word, GLiNER) cuyas licencias y condiciones deben verificarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rhasspy/voice-labs-models
- Voice Incubator (GitHub): https://github.com/OHF-Voice/voice-incubator
- NVIDIA Parakeet TDT-CTC 110M: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Exportación sherpa-onnx del transductor: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet_tdt_transducer_110m-en-36000
- Exportación sherpa-onnx de la cabeza CTC: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet_tdt_ctc_110m-en-36000
- FastConformer alemán: https://huggingface.co/nvidia/stt_de_fastconformer_hybrid_large_pc
- FastConformer español: https://huggingface.co/nvidia/stt_es_fastconformer_hybrid_large_pc
- FastConformer francés: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- FastConformer italiano: https://huggingface.co/nvidia/stt_it_fastconformer_hybrid_large_pc
- FastConformer neerlandés: https://huggingface.co/nvidia/stt_nl_fastconformer_hybrid_large_pc
- FastConformer polaco: https://huggingface.co/nvidia/stt_pl_fastconformer_hybrid_large_pc
- FastConformer ruso: https://huggingface.co/nvidia/stt_ru_fastconformer_hybrid_large_pc
- FastConformer ucraniano: https://huggingface.co/nvidia/stt_ua_fastconformer_hybrid_large_pc
- FastConformer persa: https://huggingface.co/nvidia/stt_fa_fastconformer_hybrid_large
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
