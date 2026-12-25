# newbeeforever/cohere-transcribe-2.0-nano-int8-sherpa-onnx

## Resumen

Cohere Transcribe 2.0 Nano INT8 para sherpa-onnx es un espejo de los ficheros de inferencia (encoder ONNX en INT8, decoder ONNX en INT8 y vocabulario `tokens.txt`) del export oficial que el proyecto k2-fsa/sherpa-onnx ha publicado del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollado por Cohere y Cohere Labs. Este repositorio, mantenido por el usuario `newbeeforever`, no aplica ninguna nueva cuantización ni ajuste fino: se limita a desempaquetar el archivo oficial `sherpa-onnx-cohere-transcribe-2.0-nano-int8.tar.bz2` para permitir descargas individuales verificables con `SHA256SUMS`.

El modelo base tiene 450 millones de parámetros y reconoce voz en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi y zh). Su relevancia reside en que ofrece un pipeline ASR completo, cuantizado a INT8 y con runtime ONNX, que puede ejecutarse localmente con sherpa-onnx sin requerir GPU dedicada, lo que reduce el coste de despliegue frente a APIs en la nube y simplifica la integración en aplicaciones de escritorio, móviles o servidores de bajo perfil.

Este es el primer commit del repositorio (creado el 25 de diciembre de 2026) y aún no registra descargas ni likes, por lo que conviene tratarlo como un recurso recién publicado y sin validación comunitaria acumulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de reconocimiento automático del habla (Cohere Transcribe 2.0 Nano), exportado a ONNX con cuantización INT8 |
| Parametros totales | 450 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (pesos y activaciones del export oficial de sherpa-onnx) |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi y zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`cohere-encoder.int8.onnx`, `cohere-decoder.int8.onnx`) y vocabulario de texto (`tokens.txt`) |

## Arquitectura y entrenamiento

El modelo subyacente es Cohere Transcribe 2.0 Nano, un sistema ASR encoder-decoder de 450 millones de parámetros de Cohere y Cohere Labs. Este repositorio no contiene los pesos originales, sino su exportación a ONNX en precisión INT8 realizada por el proyecto sherpa-onnx a partir de la release archive oficial. La cuantización INT8 reduce el tamaño de los ficheros y el consumo de memoria respecto al modelo en precisión completa, y el archivo resultante ocupa aproximadamente 1.0 GB (tamaño del repositorio en Hugging Face).

Los detalles exactos de entrenamiento (volumen de datos, composición del corpus, uso de RLHF o ajuste supervisado) no están documentados en la información disponible. La única innovación técnica atribuible a este repositorio es la conversión a un formato ONNX compatible con el runtime sherpa-onnx; el autor indica explícitamente que no ha modificado pesos ni tokenizador y que requiere un runtime de sherpa-onnx con soporte nativo para Cohere Transcribe v2, incluida la corrección de extracción de características introducida en la PR #4535.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Inferencia local mediante ONNX Runtime y sherpa-onnx, sin dependencias de GPU de gama alta.
- Modelo cuantizado en INT8, orientado a reducir huella de memoria y latencia en entornos con recursos limitados.
- No se ha documentado soporte para tool calling, agentes, visión, audio de salida ni modo de razonamiento.
- La salida es texto transcrito; el pipeline declarado es `automatic-speech-recognition`.
- No se ha documentado detección de idioma automática ni timestamps a nivel de palabra en la información disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones de escritorio: el modelo puede ejecutarse localmente con sherpa-onnx para convertir grabaciones en texto sin enviar audio a servicios externos.
- Subtitulado offline en un reproductor o editor de vídeo: el pipeline ONNX INT8 permite generar subtítulos en tiempo casi real en máquinas sin GPU dedicada.
- Asistentes de voz en dispositivos de borde o Raspberry Pi: el formato ONNX y la cuantización INT8 lo hacen apto para entornos con poca RAM y sin acelerador gráfico.
- Transcripción multilingüe de atención al cliente: los 14 idiomas cubiertos permiten procesar grabaciones de soporte en diferentes mercados europeos y asiáticos con un único modelo.
- Accesibilidad en aplicaciones móviles: la integración vía sherpa-onnx permite añadir dictado por voz a apps nativas sin depender de APIs en la nube.
- Enrutamiento y clasificación de llamadas: se puede usar la transcripción como paso previo para alimentar un sistema de análisis de intenciones en un flujo de centro de contacto.
- Archivo y digitalización de audio histórico: transcripción por lotes de grandes volúmenes de grabaciones en servidores CPU mediante sherpa-onnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 450 millones de parámetros cuantizado en INT8, la memoria necesaria para los pesos ronda unos 450 MB (más overhead del runtime y buffers de atención); el repositorio ocupa 1.0 GB por el conjunto de ficheros, no por la carga en memoria.
- GPU recomendadas: no hay datos publicados. El export ONNX está pensado para ejecución en CPU mediante sherpa-onnx, por lo que probablemente puede ejecutarse en cualquier CPU x86-64 o ARM moderna; en GPU se podría usar a través de ONNX Runtime con aceleración, pero no hay datos oficiales al respecto.
- ¿Cabe en GPU de consumo? Sí, en principio, cualquier GPU con al menos 2-4 GB de VRAM sería suficiente, aunque no hay cifras oficiales publicadas.
- Opciones de despliegue: sherpa-onnx (runtime principal, con soporte nativo para Cohere Transcribe v2 en su versión más reciente), y potencialmente ONNX Runtime general. No se menciona soporte en vLLM, llama.cpp, Ollama o TGI, ya que estas herramientas no ejecutan pipelines ASR de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano INT8 (sherpa-onnx) | 450M (INT8) | No disponible | 14 | Apache 2.0 | ONNX INT8 | Este repositorio |
| CohereLabs/cohere-transcribe-2.0-nano | 450M | No disponible | 14 | Apache 2.0 | Pesos originales | Modelo base oficial; requiere conversión a runtime ASR |
| Alternativas ASR cuantizadas (p. ej. Whisper tiny/base, moonshine) | No disponible | No disponible | No disponible | Variable | Variable | No se dispone de datos comparativos en la información proporcionada |

No se han encontrado en la información disponible datos de rendimiento comparativo con modelos similares como Whisper de OpenAI u otros ASR open source.

## Limitaciones y advertencias

- Es un espejo de un export oficial; el autor advierte de que no ha modificado los pesos ni el tokenizador, y de que no se incluyen audios de prueba.
- Requiere un runtime sherpa-onnx que contenga soporte nativo para Cohere Transcribe v2, incluyendo la corrección de extracción de características introducida en la PR #4535; versiones anteriores pueden fallar o producir transcripciones incorrectas.
- El autor declara explícitamente que este repositorio no proporciona un runtime Android ni garantiza compatibilidad con AAR antiguos.
- Repositorio recién creado, sin descargas ni likes, por lo que no cuenta con validación de la comunidad.
- No se han documentado sesgos lingüísticos ni de otro tipo, pero al ser un modelo cuantizado en INT8 podría sufrir ligeras degradaciones de precisión respecto al modelo en precisión completa; no hay datos publicados que lo confirmen.
- Riesgo de alucinación en pasajes de audio ambiguos o con ruido, inherente a los sistemas ASR generativos; no hay estudios publicados sobre este modelo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base original en CohereLabs/cohere-transcribe-2.0-nano antes de adoptarlo en producción.
- El uso de un espejo no oficial implica que la procedencia conviene verificarla frente al release oficial de sherpa-onnx mediante `sha256sum -c SHA256SUMS`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/newbeeforever/cohere-transcribe-2.0-nano-int8-sherpa-onnx
- Modelo base oficial: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Release archive del export oficial: https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-cohere-transcribe-2.0-nano-int8.tar.bz2
- Documentación de uso de Cohere Transcribe v2 en sherpa-onnx: https://k2-fsa.github.io/sherpa/onnx/cohere_transcribe/v2.html
- PR con la corrección de extracción de características: https://github.com/k2-fsa/sherpa-onnx/pull/4535
