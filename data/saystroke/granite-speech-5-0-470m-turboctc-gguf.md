# Saystroke/granite-speech-5.0-470m-turboctc-gguf

## Resumen

Granite Speech 5.0 470M TurboCTC es un modelo de reconocimiento automatico del habla (ASR) de IBM, del que esta ficha distribuye una cuantizacion GGUF en formato Q8_0 generada por Saystroke y publicada bajo la licencia Apache 2.0. El modelo base, `ibm-granite/granite-speech-5.0-470m-turboctc`, cuenta con aproximadamente 473 millones de parametros y esta especializado en transcripcion de audio en ingles con baja tasa de error de palabra (WER).

La version publicada en este repositorio permite ejecutar la transcripcion de forma local mediante el runtime `transcribe.cpp` sin necesidad de GPU dedicada ni de conexion a servicios en la nube, gracias a un peso de apenas 505,6 MB en disco. La cuantizacion Q8_0 mantiene la practica totalidad de la precision del modelo original y esta pensada para integrarse en aplicaciones de escritorio como Saystroke, donde el usuario dicta o graba audio y obtiene la transcripcion al detener la grabacion.

Su relevancia ahora reside en que llevaba el reconocimiento de voz a un rango de recursos muy reducido (menos de 1 GB de disco) y con resultados competitivos en LibriSpeech y FLEURS, lo que lo hace adecuado para aplicaciones locales, privacidad por diseno y despliegue en entornos sin acceso a GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 473.014.752 (~473M) |
| Parametros activos | no aplicable (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado para el runtime `transcribe.cpp`) |

## Arquitectura y entrenamiento

La informacion disponible en este repositorio no detalla la arquitectura interna del modelo (tipo de encoder, numero de capas, atencion o mecanismo CTC), solo indica que es una cuantizacion del modelo `ibm-granite/granite-speech-5.0-470m-turboctc` de IBM, con relacion `base_model_relation: quantized`. El sufijo "TurboCTC" del nombre sugiere el uso de una cabeza CTC (Connectionist Temporal Classification) para la transcripcion, pero no se han publicado en esta ficha detalles del entrenamiento, dataset, numero de tokens ni si se aplico RLHF o DPO.

La cuantizacion GGUF distribuida es la conversion a Q8_0 realizada por Handy y redistribuida sin cambios por Saystroke; el modelo base conserva su propia licencia (Apache 2.0), que es independiente de la licencia MIT de la aplicacion Saystroke.

## Capacidades

- Reconocimiento automatico del habla en ingles a partir de audio grabado.
- Transcripcion tras grabacion (flujo "graba, detiene y obtiene transcripcion") dentro de Saystroke.
- Inferencia completamente local en el ordenador del usuario.
- Ejecutable con el runtime `transcribe.cpp` sobre GGUF Q8_0.
- No soporta tool calling, agentes, multilingue ni vision (no disponible / no aplicable segun la informacion presente).
- No se indica soporte de modo de razonamiento ni etiquetas think.

## Casos de uso

- Dictado de notas en aplicaciones de escritorio: el modelo transcribe grabaciones de voz en ingles con un WER bajo (1,33% en LibriSpeech test-clean) y solo 505,6 MB en disco, lo que permite integrarlo en una app local sin dependencias de red.
- Transcripcion de reuniones y entrevistas en ingles: ejecutandose via `transcribe.cpp`, procesa audio grabado y devuelve texto sin enviar datos a servidores externos, lo que resulta util para entornos con requisitos de privacidad.
- Accesibilidad y subtitulado offline: personas con dificultades motrices o auditivas pueden transcribir voz a texto localmente en equipos modestos, ya que el modelo cabe en memoria RAM sin GPU dedicada.
- Integracion en pipelines de proceso de audio en servidores modestos: al no requerir GPU, puede desplegarse en contenedores o equipos de baja capacidad para transcripcion batch de audios en ingles.
- Aplicaciones de notas de voz en movilidad: su tamano reducido (505,6 MB) lo hace viable en dispositivos con almacenamiento y memoria limitados para grabar y transcribir al momento.
- Prototipos de investigacion en ASR: permite reproducir experimentos de transcripcion local en ingles con cuantizacion de 8 bits como linea base frente a modelos de mayor tamano, sirviendo de comparacion de latencia y calidad.

## Benchmarks y rendimiento

Resultados de tasa de error de palabra (WER) reportados por la medicion upstream citada en la model card para esta cuantizacion (no reproducidos de forma independiente por Saystroke):

| Evaluacion | WER |
|---|---|
| LibriSpeech test-clean | 1,33% |
| FLEURS · en | 4,61% |

No se han publicado en la informacion disponible otros benchmarks (por ejemplo, comparativas frente a modelos como Whisper u otros ASR del mismo rango).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; el modelo pesa 505,6 MB en disco en Q8_0 y requiere memoria adicional para el motor `transcribe.cpp` y los buffers de audio.
- GPU recomendadas: no disponibles; el modelo no depende de GPU, segun la model card la inferencia local corre en el ordenador del usuario via `transcribe.cpp`.
- Cabe en GPU consumer: no disponible, pero su tamano (473M parametros en 8 bits, ~0,5 GB) sugiere que puede ejecutarse en CPU y en GPUs consumer modestas si el runtime lo soporta.
- Opciones de despliegue: aplicacion Saystroke (flujo Models > Download > Use) y runtime `transcribe.cpp` sobre el GGUF Q8_0; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia concreto es la medicion upstream frente a SiLibriSpeech y FLEURS, cuyos resultados se listan arriba; para comparar con alternativas como Whisper u otros ASR del mismo rango seria necesario consultar sus respectivas fichas y reproducir las evaluaciones en el mismo conjunto.

| Modelo | Parametros | Contexto | WER LibriSpeech (clean) | Licencia | Formato |
|---|---|---|---|---|---|
| Granite Speech 5.0 470M TurboCTC (esta cuantizacion) | 473M | no disponible | 1,33% | Apache 2.0 | GGUF Q8_0 |
| Alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no se documentan capacidades multilingues.
- Al ser una cuantizacion Q8_0, puede existir una ligera degradacion respecto al modelo original, aunque el WER reportado se mantiene bajo.
- Las metricas de calidad citadas provienen de mediciones upstream y no han sido reproducidas de forma independiente por el publicador Saystroke.
- Riesgo de alucinacion en audio con ruido, solapamientos o acentos no representados en los datasets de evaluacion; no hay datos sobre sesgos en la informacion disponible.
- La licencia del modelo es Apache 2.0, pero la aplicacion Saystroke tiene licencia MIT; ambas son independientes y conviene revisar el archivo NOTICE del repositorio.
- Se requiere el runtime `transcribe.cpp` para ejecutar el GGUF; no se garantiza compatibilidad con otros motores.
- No hay informacion sobre longitud maxima de audio por transcripcion ni limites de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Saystroke/granite-speech-5.0-470m-turboctc-gguf
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Conversion GGUF de Handy: https://huggingface.co/handy-computer/granite-speech-5.0-470m-turboctc-gguf
- Catalogo de modelos de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil de Saystroke: https://huggingface.co/Saystroke
- Descarga directa del GGUF: https://huggingface.co/Saystroke/granite-speech-5.0-470m-turboctc-gguf/resolve/main/granite-speech-5.0-470m-turboctc-Q8_0.gguf
- Licencia: https://huggingface.co/Saystroke/granite-speech-5.0-470m-turboctc-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/granite-speech-5.0-470m-turboctc-gguf/blob/main/NOTICE
- Mediciones upstream: https://huggingface.co/handy-computer/granite-speech-5.0-470m-turboctc-gguf/blob/2b0b44d0d6c8b94a2e4f04a2cf3ec6a5c054463b/README.md
