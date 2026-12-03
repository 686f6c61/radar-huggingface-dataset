# struan-assembly/hark-asr

## Resumen

hark-asr es un paquete de reconocimiento automatico del habla (ASR) distribuido en formato sherpa-onnx, pensado para la transcripcion de trafico de radio bidireccional en dispositivos fisicos. Lo publica el autor struan-assembly como componente del producto Hark, que transcribe conversaciones de radio en el propio dispositivo (on-device) sin depender de la nube. El repositorio contiene un unico artefacto, `hark-asr.tar.bz2`, con un modelo transducer offline en ONNX cuantizado a int8 (encoder, decoder y joiner) junto con el fichero `tokens.txt`.

El modelo subyacente no es original del autor: se trata de una exportacion a ONNX de NVIDIA parakeet-tdt-0.6b-v2, un modelo ASR de NVIDIA con licencia CC BY 4.0. La exportacion la realiza el proyecto sherpa-onnx (Apache-2.0), que ofrece el runtime de inferencia. El autor declara explicitamente que NVIDIA no respalda este paquete, por lo que se trata de una redistribucion derivada, no de un modelo entrenado por struan-assembly.

La relevancia practica es acotada pero clara: ofrece un ASR en ingles de unos 0,6 mil millones de parametros, empaquetado para despliegue offline con sherpa-onnx en hardware modesto, con un tamano de repositorio de 0,5 GB. Es util para quien necesite transcripcion de audio en tiempo real o por lotes en el borde, pero no aporta arquitectura ni pesos nuevos respecto al modelo de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (transducer) exportada a ONNX para sherpa-onnx |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo base parakeet-tdt-0.6b-v2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | int8 en encoder, decoder y joiner |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX empaquetado en `hark-asr.tar.bz2`, mas `tokens.txt` |

## Arquitectura y entrenamiento

El modelo base es parakeet-tdt-0.6b-v2 de NVIDIA, un sistema ASR de tipo transducer con decodificacion TDT (token-and-duration transducer, una variante de RNN-T que predice de forma conjunta tokens y duraciones). Sobre esa base, el paquete distribuido aplica una exportacion a ONNX y una cuantizacion a int8 de los tres componentes (encoder, decoder y joiner), lo que reduce el peso y permite ejecucion en CPU o aceleradores ligeros a traves de sherpa-onnx, que realiza inferencia offline por lotes.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de tecnicas de alineamiento o ajuste fino, ni sobre innovaciones adicionales mas alla de la propia formulacion TDT. Todos esos datos corresponden al modelo original de NVIDIA y no se detallan en la informacion proporcionada. El autor solo documenta el proceso de empaquetado y la procedencia del modelo.

## Capacidades

- Transcripcion de voz a texto en ingles (ASR offline).
- Decodificacion por lotes de ficheros de audio mediante el runtime sherpa-onnx.
- Ejecucion en el dispositivo (on-device) sin conexion a servicios externos.
- Modelo transducer con prediccion de duraciones, lo que suele favorecer el alineamiento temporal en transcripcion.
- Orientado especificamente a audio de radio bidireccional segun el caso de uso declarado por el autor.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades de vision, audio generativo o modo de razonamiento: no disponibles.

## Casos de uso

- Transcripcion de trafico de radio en flotas: el modelo esta disenado para convertir en texto comunicaciones de radio bidireccional en el propio dispositivo, lo que encaja en entornos con conectividad limitada como transporte, logistica o seguridad.
- Despliegue en hardware de borde sin GPU dedicada: al estar cuantizado a int8 y exportado a ONNX, puede ejecutarse en CPU con sherpa-onnx, lo que permite integrarlo en dispositivos empotrados o cajas dedicadas.
- Archivado y busqueda de comunicaciones: transcribir grabaciones de radio para indexarlas y permitir busqueda textual posterior, aprovechando el procesamiento por lotes del runtime.
- Cumplimiento y auditoria: generar transcripciones de comunicaciones operativas para revisiones internas o requisitos regulatorios, manteniendo el audio dentro de la infraestructura propia al no requerir servicios en la nube.
- Prototipado rapido de pipelines ASR en ingles: usar el paquete como punto de partida en pruebas de concepto con sherpa-onnx antes de decidir un despliegue mayor.
- Sistemas de subtitulado o monitorizacion en tiempo casi real: integrar el modelo en un flujo que capture audio de radio y produzca texto para operadores, siempre que la latencia del hardware lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,6 mil millones de parametros en int8, el peso de los pesos ronda los 0,6 GB, por lo que la memoria necesaria es del orden de 1 GB o menos en CPU.
- GPU recomendadas: no disponible; el formato sherpa-onnx esta pensado para ejecucion en CPU y no requiere GPU.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido, aunque no se documenta en la informacion.
- Opciones de despliegue: sherpa-onnx (runtime declarado por el autor); otras opciones como vLLM, llama.cpp, Ollama o TGI no son aplicables a un modelo ASR de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hark-asr (este paquete) | 0,6 mil millones | no disponible | en | cc-by-4.0 | ONNX int8 (sherpa-onnx) |
| NVIDIA parakeet-tdt-0.6b-v2 | 0,6 mil millones | no disponible | en | cc-by-4.0 | pesos originales de NVIDIA |
| Whisper (variantes pequenas) | no disponible en la informacion | no disponible | multilingue | licencia propia de OpenAI | multiples |

La comparacion se limita a lo documentado: hark-asr es esencialmente el mismo modelo que parakeet-tdt-0.6b-v2 con empaquetado ONNX int8 para sherpa-onnx, por lo que su rendimiento deberia ser equivalente al del modelo de NVIDIA, si bien no se aportan cifras.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para otros idiomas sin un modelo distinto.
- Es una redistribucion de un modelo de NVIDIA; el autor no lo ha entrenado y NVIDIA no respalda el paquete.
- La cuantizacion a int8 puede introducir una perdida de precision frente a los pesos originales, aunque no se cuantifica en la informacion.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento en audio ruidoso o con acentos no representados.
- No se especifican restricciones adicionales de la licencia CC BY 4.0 mas alla de la atribucion; conviene revisar los terminos de atribucion a NVIDIA y a sherpa-onnx al redistribuir.
- El paquete se actualiza siguiendo la rama `main` del repositorio, lo que implica que la version del modelo puede cambiar sin aviso; para produccion conviene fijar una version concreta.
- Al ser un modelo ASR, no ofrece generacion de texto, razonamiento ni tool calling; no debe evaluarse con los criterios de un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/struan-assembly/hark-asr
- Modelo base NVIDIA parakeet-tdt-0.6b-v2 (referenciado en la model card): no disponible como enlace directo en la informacion
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Licencia de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/blob/master/LICENSE
