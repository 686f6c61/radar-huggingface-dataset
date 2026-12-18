# OpenVINO/gemma-4-E2B-it-int8-ov

## Resumen

`OpenVINO/gemma-4-E2B-it-int8-ov` es la conversion al formato OpenVINO IR del modelo multimodal `google/gemma-4-E2B-it`, con los pesos comprimidos a INT8 mediante NNCF. Lo publica el equipo de OpenVINO y esta pensado para ejecutar inferencia de imagen-texto (y tambien audio-texto) sobre hardware Intel, tanto CPU como GPU integrada o discreta, con un consumo de memoria reducido respecto al modelo original en punto flotante.

El modelo base pertenece a la familia Gemma 4 de Google, en su variante E2B (aproximadamente 2.000 millones de parametros segun la nomenclatura de la familia) y ajustada para instrucciones ("it"). El repositorio ocupa 5,9 GB e incluye, ademas de los pesos del modelo de lenguaje y vision, un modulo de embeddings de audio (`openvino_audio_embeddings_model.xml` y `.bin`) que habilita entrada de audio mediante OpenVINO GenAI.

Su relevancia practica radica en que permite desplegar un modelo multimodal conversacional en entornos sin GPU NVIDIA, con soporte para el cliente OpenAI a traves de OpenVINO Model Server y para `optimum-intel` dentro del ecosistema Transformers. La licencia declarada en el repositorio es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + vision + audio); arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | No disponible (la nomenclatura "E2B" sugiere del orden de 2.000 millones, sin cifra oficial en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 asimetrico por pesos (`INT8_ASYM`, `group_size: -1`) mediante `nncf.compress_weights` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`); incluye `openvino_audio_embeddings_model.xml/.bin` |

## Arquitectura y entrenamiento

El artefacto es una conversion de formato y cuantizacion, no un entrenamiento nuevo. El modelo base `google/gemma-4-E2B-it` se convierte a OpenVINO Intermediate Representation y sus pesos se comprimen a INT8 con NNCF en modo `INT8_ASYM` y `group_size: -1` (cuantizacion por tensor completo, sin agrupacion). No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

La innovacion tecnica del paquete es la integracion con el runtime de OpenVINO: el modelo es compatible con OpenVINO 2026.4.0 o superior y con Optimum Intel 2.2.0 o superior, y con OpenVINO GenAI 2026.5.1.0 para el ejemplo de chat audio-texto basado en `VLMPipeline` con audio mono a 16 kHz. El paquete incluye un modulo de embeddings de audio separado que debe mantenerse en el mismo directorio del modelo para habilitar dicha entrada.

## Capacidades

- Generacion de texto conversacional a partir de instrucciones (variante "it").
- Comprension de imagen: pipeline `image-text-to-text`, con soporte de preguntas sobre imagenes en formato chat.
- Entrada de audio: transcripcion o dialogo audio-texto mediante el modulo de embeddings de audio y OpenVINO GenAI.
- Modo de razonamiento activable: el ejemplo con OpenVINO Model Server pasa `enable_thinking: "true"` en `chat_template_kwargs` y el cliente recibe un campo `reasoning_content` separado del contenido final.
- Compatibilidad con la API de chat de OpenAI a traves de OpenVINO Model Server, incluyendo streaming y el parametro `tools` (soporte de tool calling presente en la interfaz, sin detalle de su alcance).
- Procesamiento de conversaciones multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente visual en puesto de trabajo con CPU Intel: el modelo puede responder preguntas sobre capturas de pantalla o imagenes cargadas por el usuario usando el pipeline `image-text-to-text` de Optimum Intel, sin necesidad de GPU dedicada.
- Transcripcion y analisis de audio en local: gracias al modulo `openvino_audio_embeddings_model`, se puede construir un chat audio-texto con `VLMPipeline` que recibe audio mono a 16 kHz y devuelve texto, util para notas de voz o reuniones.
- Servicio de inferencia compatible con OpenAI: desplegando el modelo con OpenVINO Model Server (binario en Windows o contenedor Docker) se expone un endpoint `/v1` que cualquier cliente OpenAI puede consumir, lo que facilita integrarlo en aplicaciones existentes sin reescribir el codigo de cliente.
- Clasificacion y descripcion de imagenes en lotes: el modelo puede generar descripciones o responder preguntas concretas sobre imagenes en un pipeline de procesamiento documental o de inventario, aprovechando la cuantizacion INT8 para reducir el coste de memoria.
- Razonamiento guiado en tareas de analisis: activando `enable_thinking` se obtiene un canal de razonamiento (`reasoning_content`) separado de la respuesta, util para depurar el proceso de decision del modelo en aplicaciones de soporte tecnico.
- Prototipado en portatiles con GPU integrada Intel: el formato OpenVINO IR permite ejecutar el modelo en equipos con GPU integrada mediante los argumentos `--device /dev/dri` en el contenedor de Model Server, adecuado para demos y pruebas de concepto sin infraestructura cloud.
- Integracion en notebooks y flujos de investigacion: los ejemplos de OpenVINO Notebooks para Gemma 4 permiten cargar el modelo con `OVModelForVisualCausalLM` y experimentar con prompts multimodales en Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 5,9 GB en disco con pesos INT8; la memoria en tiempo de ejecucion sera del mismo orden, aunque no se proporciona una cifra oficial de pico de memoria.
- Hardware objetivo: runtime OpenVINO 2026.4.0 o superior, con soporte para CPU Intel y GPU (el ejemplo de Docker usa `/dev/dri` para GPU). No se especifican modelos de GPU concretos.
- GPU consumer: no hay datos oficiales sobre compatibilidad con RTX 4090 u otras GPU NVIDIA; el paquete esta orientado al ecosistema OpenVINO (CPU y GPU Intel).
- Opciones de despliegue: Optimum Intel (`OVModelForVisualCausalLM`), OpenVINO GenAI (`VLMPipeline`), OpenVINO Model Server (binario Windows o contenedor Docker `openvino/model_server:weekly`) con API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| `OpenVINO/gemma-4-E2B-it-int8-ov` | No disponible (familia E2B) | No disponible | Imagen, texto y audio | Apache 2.0 | OpenVINO IR INT8 |
| `google/gemma-4-E2B-it` (modelo base) | No disponible (familia E2B) | No disponible | Imagen y texto | No disponible en la ficha | Pesos originales de Google |
| Otros modelos multimodales de ~2B | No disponible | No disponible | Imagen y texto | Variable | Variable |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; la unica referencia directa es el modelo base `google/gemma-4-E2B-it`, del que este repositorio es una conversion cuantizada.

## Limitaciones y advertencias

- La model card remite explicitamente a la model card original de `google/gemma-4-E2B-it` para las limitaciones; no se detallan sesgos ni tasas de alucinacion en este repositorio.
- La cuantizacion INT8 asimetrica sin agrupacion (`group_size: -1`) puede introducir una perdida de calidad respecto al modelo en punto flotante; no se aportan metricas de degradacion.
- Compatibilidad estricta de versiones: requiere OpenVINO 2026.4.0 o superior y Optimum Intel 2.2.0 o superior; para audio, OpenVINO 2026.5.1 y OpenVINO GenAI 2026.5.1.0.
- El soporte de audio depende de conservar `openvino_audio_embeddings_model.xml` y `.bin` en el directorio del modelo; si se eliminan, la entrada de audio deja de funcionar.
- El despliegue con OpenVINO Model Server en los ejemplos usa la imagen `weekly`, lo que implica menor estabilidad que una version fijada.
- Idiomas soportados no declarados en la ficha; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Aunque la licencia del repositorio es Apache 2.0, conviene revisar los terminos del modelo base de Google antes de un uso comercial en produccion.
- El numero de descargas (49) y likes (1) indica un artefacto poco adoptado todavia, con menor probabilidad de haber sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/gemma-4-E2B-it-int8-ov
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de compresion de pesos de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- NNCF: https://github.com/openvinotoolkit/nncf
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Ejemplo de chat audio-texto: https://github.com/openvinotoolkit/openvino.genai/blob/2026.5.1.0/samples/python/visual_language_chat/audio_to_text_chat.py
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- OpenVINO Notebooks (Gemma 4): https://openvinotoolkit.github.io/openvino_notebooks/?search=Gemma+4
- OpenVINO Model Server: https://github.com/openvinotoolkit/model_server
- Documentacion de despliegue en Windows de OVMS: https://docs.openvino.ai/ovms_baremetal
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
