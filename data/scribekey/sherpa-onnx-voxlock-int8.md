# scribekey/sherpa-onnx-voxlock-int8

## Resumen

VoxLock int8 para sherpa-onnx es un paquete de modelos ONNX cuantizados a int8 destinado a aislamiento de voz (voice isolation) y mejora de audio, publicado por el usuario scribekey como copia sin modificar de los ficheros `enroll.onnx` y `chunk_int8.onnx` del archivo de modelos de mejora de voz del proyecto sherpa-onnx (k2-fsa). El modelo subyacente, VoxLock, es obra de Arbaz Siddiqui y se distribuye bajo licencia Apache 2.0.

El repositorio no contiene pesos en safetensors ni un transformer de lenguaje: se trata de un pipeline de audio-a-audio orientado a la extraccion de la voz de una persona concreta a partir de un audio de inscripcion (enrollment) y su aplicacion sobre fragmentos de audio (`chunk_int8.onnx`). Su relevancia es practica: permite integrar aislamiento de voz en tiempo real o por lotes dentro del ecosistema sherpa-onnx, con un tamano de repositorio de solo 0,1 GB, lo que facilita el despliegue en entornos con recursos limitados.

La informacion disponible es muy escasa: no se publican detalles de arquitectura interna, numero de parametros, datos de entrenamiento ni benchmarks. Esta ficha refleja unicamente lo verificable en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de aislamiento de voz; no es un LLM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; no disponible) |
| Tipos de cuantizacion | int8 (ficheros `enroll.onnx` y `chunk_int8.onnx`) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (compatible con sherpa-onnx) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | audio-to-audio |
| Modelo base | arbazsiddiqui/voxlock |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de VoxLock en la documentacion proporcionada. Por el nombre de los ficheros y la etiqueta `voice-isolation`, se trata de un sistema de dos componentes: un modelo de inscripcion (`enroll.onnx`) que extrae una representacion de la voz objetivo a partir de un audio de referencia, y un modelo de procesado por fragmentos (`chunk_int8.onnx`) cuantizado a int8 que aplica esa representacion para aislar la voz objetivo en el audio de entrada.

No se documentan el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens o horas de audio utilizadas, ni si hubo etapas de ajuste fino o destilacion. La cuantizacion a int8 es la unica innovacion tecnica explicita en la informacion disponible, orientada a reducir el tamano y el coste computacional para inferencia en sherpa-onnx.

## Capacidades

- Aislamiento de voz (voice isolation): separa o realza la voz de un hablante concreto a partir de un audio de inscripcion.
- Mejora de audio (speech enhancement): procesado audio-a-audio por fragmentos mediante `chunk_int8.onnx`.
- Inscripcion de hablante: generacion de una representacion de la voz objetivo con `enroll.onnx`.
- Compatibilidad con sherpa-onnx: los ficheros ONNX estan pensados para ejecutarse con el runtime de k2-fsa.
- Procesado por fragmentos: el nombre `chunk_int8.onnx` sugiere procesado en bloques, adecuado para audio de duracion arbitraria.
- Soporte de idiomas: etiquetado para ingles (`en`); no se documenta comportamiento en otros idiomas.
- No se documenta soporte de tool calling, agentes, vision, audio-a-texto ni modo de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Limpieza de grabaciones de voz para transcripcion: aplicar `chunk_int8.onnx` sobre el audio de una reunion para aislar la voz del ponente antes de pasarlo a un sistema ASR, reduciendo ruido y voces de fondo.
- Videollamadas y conferencias: integrar el aislamiento de voz en un pipeline de audio en tiempo real con sherpa-onnx para realzar al hablante activo y atenuar interlocutores o ruido ambiente.
- Preprocesado de datasets de habla: usar `enroll.onnx` con una muestra de referencia para filtrar o aislar la voz de un hablante concreto en corpus de audio antes de entrenar modelos de reconocimiento de voz.
- Produccion de podcast y audio: aislar la voz del locutor en grabaciones con ruido de fondo o musica, aprovechando el bajo tamano (0,1 GB) y la cuantizacion int8 para procesado en equipos sin GPU dedicada.
- Sistemas de atencion al cliente con grabaciones: separar la voz del agente o del cliente en llamadas grabadas para mejorar la calidad de la transcripcion y el analisis posterior.
- Despliegue en dispositivos con recursos limitados: ejecutar el modelo en CPU o en hardware embebido mediante sherpa-onnx, gracias a la cuantizacion int8 y al formato ONNX.
- Pruebas y validacion en pipelines de audio: el propio autor indica que lo usa en builds de prueba de ScribeKey, por lo que sirve como referencia para validar integraciones de aislamiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB en disco y los pesos estan cuantizados a int8, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponible; al ser un modelo ONNX para sherpa-onnx, esta disenado para ejecutarse en CPU, aunque puede acelerarse con GPU si el runtime lo soporta.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,1 GB, aunque no se documenta compatibilidad especifica con modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: sherpa-onnx (runtime principal); compatibilidad con otros runtimes ONNX (ONNX Runtime, etc.) no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| scribekey/sherpa-onnx-voxlock-int8 | Aislamiento de voz ONNX int8 | 0,1 GB (repo) | Apache 2.0 | Hugging Face y releases de sherpa-onnx |
| arbazsiddiqui/voxlock | Modelo base de aislamiento de voz | no disponible | Apache 2.0 | Hugging Face |
| Modelos de speech enhancement de sherpa-onnx | Mejora de voz ONNX | no disponible | no disponible | Releases de k2-fsa/sherpa-onnx |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas concretas.

## Limitaciones y advertencias

- La model card indica que es una copia sin modificar de ficheros del archivo de sherpa-onnx; no aporta mejoras ni ajustes propios.
- Solo se declara soporte para ingles (`en`); el comportamiento con otros idiomas no esta documentado.
- No hay informacion sobre sesgos, tasa de alucinacion (no aplica a un modelo de audio) ni condiciones de audio recomendadas (relacion senal-ruido, duracion de la inscripcion, etc.).
- El autor lo describe como uso en builds de prueba de ScribeKey; no se documenta su validacion en produccion.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` del proyecto original, segun indica la model card.
- No se documentan requisitos de formato de audio, frecuencia de muestreo ni tamano de fragmento para `chunk_int8.onnx`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja una adopcion muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/scribekey/sherpa-onnx-voxlock-int8
- Modelo base VoxLock: https://huggingface.co/arbazsiddiqui/voxlock
- Releases de modelos de mejora de voz de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/speech-enhancement-models
