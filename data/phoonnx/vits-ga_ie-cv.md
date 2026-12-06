# Phoonnx/vits-ga_ie-cv

## Resumen

vits-ga_ie-cv es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo esta entrenado especificamente para irlandes (ga-IE) y su origen es el conjunto de datos Common Voice, segun se desprende de la nomenclatura "cv" del identificador. Resuelve el problema de generar audio inteligible en una lengua minoritaria con pocos recursos, un caso donde la mayoria de sistemas TTS comerciales no ofrecen cobertura.

La relevancia actual del modelo es doble. Por un lado, democratiza la sintesis de voz en irlandes dentro de ecosistemas open source como OVOS, el asistente de voz abierto. Por otro, su empaquetado en ONNX elimina la dependencia del framework original de Coqui TTS, lo que simplifica el despliegue en entornos ligeros y en produccion.

Se trata de un modelo de sintesis end-to-end de tamano reducido (el repositorio completo ocupa 0,1 GB), con entrada basada en grafemas y licencia BSD-3-Clause, lo que permite uso comercial sin restricciones significativas. No es un modelo de lenguaje: no genera texto, razona ni responde a instrucciones; su unica funcion es convertir texto en audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | irlandes (ga-IE) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (libreria phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un vocoder neuronal en un unico modelo entrenado de forma adversarial condicionada. Esta disenada para generar audio de forma directa a partir de texto sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el pipeline.

El modelo se entreno sobre el corpus Common Voice en irlandes, segun indica la nomenclatura "cv" y la referencia explicita en la model card. No se dispone de informacion sobre el numero de horas de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. El front-end de texto utiliza `GraphemePhonemizer` de la libreria scriptconv, lo que significa que la entrada se procesa a nivel de grafema, sin conversion fonetica explicita; esto es habitual en lenguas con ortografia relativamente transparente como el irlandes, aunque puede afectar a la precision en palabras irregulares.

## Capacidades

- Sintesis de voz a partir de texto en irlandes (ga-IE) con salida en formato WAV.
- Procesamiento de entrada a nivel de grafemas mediante `GraphemePhonemizer` de scriptconv.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Inferencia en ONNX, lo que permite ejecucion en CPU sin GPU dedicada.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al irlandes.

## Casos de uso

- Asistentes de voz en irlandes: integracion en OVOS mediante el plugin oficial para dotar de respuesta hablada a un asistente domestico en esta lengua, aprovechando que el modelo esta disenado para ese ecosistema concreto.
- Accesibilidad para hablantes de irlandes: lectura en voz alta de documentos, articulos o correos para personas con discapacidad visual, dado que el modelo funciona en CPU y puede desplegarse localmente sin conexion.
- Aplicaciones educativas de aprendizaje de idiomas: generacion de audio de pronunciacion para materiales didacticos de irlandes, con la ventaja de que la licencia BSD-3-Clause permite su inclusion en productos comerciales educativos.
- Locucion automatizada de contenido web: sintesis de noticias o boletines en irlandes para sitios institucionales o medios de comunicacion que necesiten versiones en audio sin contratar locutores.
- Prototipado de interfaces conversacionales: desarrollo de demos y pruebas de concepto de IVR o chatbots de voz en irlandes, gracias al reducido tamano del modelo (0,1 GB) y a su empaquetado ONNX.
- Investigacion en TTS de bajos recursos: uso como linea base para experimentos de sintesis en lenguas minoritarias, comparando el enfoque basado en grafemas con alternativas foneticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que funcione en CPU sin GPU, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada, pero el tamano del repositorio sugiere que cabria en cualquier GPU moderna; se desconoce si el modelo esta optimizado para aceleracion por GPU.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto/entrada |
|---|---|---|---|---|---|
| vits-ga_ie-cv (Phoonnx) | VITS | ga-IE | BSD-3-Clause | ONNX | Grafemas |
| tts_models--ga--cv--vits (Coqui original) | VITS | ga-IE | BSD-3-Clause | Checkpoint Coqui | Grafemas |
| Otros modelos VITS de la coleccion Phoonnx | VITS | Multiples | BSD-3-Clause | ONNX | Grafemas |

La comparativa mas directa es con el modelo original de Coqui del que deriva: comparten arquitectura, datos y licencia, pero el empaquetado de Phoonnx anade compatibilidad ONNX y un front-end de texto especifico. No se dispone de datos de rendimiento comparativo entre ambos ni con alternativas de otros proveedores para irlandes.

## Limitaciones y advertencias

- Cobertura limitada a un unico idioma (irlandes); no es util para otras lenguas.
- Entrada basada en grafemas: palabras con ortografia irregular pueden pronunciarse de forma incorrecta al no existir conversion fonetica.
- No se han publicado metricas de calidad (MOS, WER) ni benchmarks, por lo que la calidad real del audio no esta cuantificada.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar artefactos o entonaciones anomalas en textos fuera de dominio.
- Sesgos potenciales derivados del corpus Common Voice: la representacion de acentos y registros depende de la composicion de los hablantes del dataset, no documentada.
- Licencia BSD-3-Clause: permite uso comercial, pero requiere mantener el aviso de copyright y la clausula de exencion de responsabilidad.
- No apto para tareas de generacion de texto, razonamiento o comprension del lenguaje; su unico proposito es la sintesis de voz.
- Dependencia de la libreria phoonnx (en version pre-release) y de scriptconv para el front-end de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ga_ie-cv
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Modelo original de Coqui (descarga): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--ga--cv--vits.zip
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
