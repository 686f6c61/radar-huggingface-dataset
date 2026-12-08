# OpenVINO/Qwen3-Omni-30B-A3B-Instruct-int4-ov

## Resumen

Qwen3-Omni-30B-A3B-Instruct-int4-ov es la conversion a formato OpenVINO IR del modelo multimodal Qwen3-Omni-30B-A3B-Instruct de Alibaba Qwen, comprimido en pesos mediante Optimum Intel y NNCF. Se trata de un modelo "any-to-any" que acepta texto, imagenes, audio y video como entrada, y puede generar tanto texto como voz. El export incluye todos los componentes del pipeline original: el Thinker (modelo de lenguaje con arquitectura mixture-of-experts), los encoders de vision y audio, el Talker (generador de habla), el code predictor y el decoder de codigos a forma de onda, ademas del processor y tokenizer.

La relevancia de esta version radica en que permite ejecutar un modelo multimodal de 30.000 millones de parametros totales (3.000 millones activos por token, al ser MoE) en hardware Intel sin necesidad de GPUs de datacenter, gracias a la compresion INT4 del modelo de lenguaje y INT8 del resto de componentes. El repositorio ocupa aproximadamente 20,9 GB, con los ficheros `.bin` combinados en torno a 19,48 GiB.

Es importante subrayar que se trata de un artefacto de inferencia, no de un modelo entrenado desde cero: la calidad final depende del modelo base Qwen3-Omni y de la fidelidad de la cuantizacion. La licencia Apache 2.0 del modelo base se mantiene en este export.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts Thinker-Talker (transformer multimodal con encoders de vision y audio) |
| Parametros totales | 30B (aproximado, segun denominacion del modelo base) |
| Parametros activos | 3B (aproximado, segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrico (grupo 128) en el LLM Thinker; INT8 simetrico per-channel en embeddings, vision encoder, audio encoder, Talker, code predictor y decoder |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), con tokenizer/detokenizer IR |
| Tamano almacenado | ~19,48 GiB en ficheros `.bin` combinados (repo ~20,9 GB) |
| Entorno de export | OpenVINO 2026.5.0, Optimum Intel 2.3.0.dev0, NNCF 3.5.0.dev0, Transformers 5.15.1, PyTorch 2.14.0+cpu |
| Pipeline | any-to-any |
| Frecuencia de audio entrada | 16 kHz mono |
| Frecuencia de audio salida | 24 kHz mono |

## Arquitectura y entrenamiento

El modelo base Qwen3-Omni emplea una arquitectura Thinker-Talker con mezcla de expertos. El componente Thinker es el modelo de lenguaje que procesa las representaciones multimodales (texto, imagen, audio, video) y produce la respuesta textual; el Talker se encarga de generar el habla a partir de esa respuesta, apoyandose en un code predictor y un decoder de codigos a forma de onda. Los encoders de vision y audio transforman las entradas no textuales en embeddings que el Thinker consume junto con los tokens de texto.

En esta version OpenVINO no se ha reentrenado nada: se ha aplicado compresion de pesos. El LLM Thinker usa INT4 asimetrico con tamano de grupo 128 y ratio 1.0 sobre los pesos elegibles; el resto de componentes (embeddings de texto, encoder de vision y sus position embeddings, encoder de audio, Talker y sus proyecciones, code predictor y decoder) usan INT8 simetrico per-channel. Las activaciones no se cuantizan a INT4. Todos los componentes comprimidos registran `all_layers=False` y precision de respaldo INT8 asimetrica. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto a partir de entradas multimodales: texto, imagen, audio y video.
- Generacion de habla (text-to-speech) con seleccion de hablante (el ejemplo de la model card usa el hablante "Ethan").
- Reconocimiento automatico de habla (ASR) como parte del pipeline any-to-any.
- Comprension de imagenes y descripcion de contenido visual.
- Procesamiento conjunto de imagen y audio en una misma peticion.
- Salida de texto sincronizada con salida de audio opcional (`return_audio` configurable).
- Capacidad de razonamiento y generacion de codigo heredada del modelo base Qwen3 (no verificada especificamente en este export).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada para este export.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes por voz en local: el pipeline permite entrada de audio a 16 kHz y salida de voz a 24 kHz, lo que habilita asistentes conversacionales que funcionan sin conexion en equipos con CPU Intel, utiles en entornos con requisitos de privacidad.
- Descripcion de imagenes para accesibilidad: dado que el modelo acepta imagenes y genera texto, puede integrarse en herramientas que describan el contenido visual de documentos o fotografias para usuarios con discapacidad visual.
- Transcripcion y resumen de reuniones: combinando ASR y generacion de texto, el modelo puede transcribir audio y producir resumenes o actas en una sola pasada, con la ventaja de ejecutarse en hardware de escritorio.
- Analisis de video con narracion: al aceptar video como entrada y generar texto y voz, es adecuado para generar narraciones descriptivas de contenido audiovisual, por ejemplo en catalogacion de archivos.
- Prototipado de interfaces multimodales: investigadores pueden construir demos de interaccion voz-imagen-texto sin depender de APIs en la nube, gracias a la licencia Apache 2.0 y al formato OpenVINO.
- Educacion y tutoria interactiva: un tutor que recibe una foto de un ejercicio, la explicacion hablada del alumno y responde por texto o voz, todo en local.
- Evaluacion de calidad de cuantizacion: el propio export sirve como caso de uso para medir el impacto de INT4/INT8 en tareas multimodales frente al modelo original en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad de generacion, el rendimiento por dispositivo y las versiones minimas de runtime no han sido verificados para estos artefactos.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos ocupan ~19,48 GiB; la inferencia requiere memoria adicional para compilacion, activaciones, KV cache y procesamiento de medios. No se especifica una cifra total verificada.
- GPU recomendadas: no disponible. La model card menciona ejecucion en CPU (usada en los ejemplos) y en GPU Intel, que requiere memoria de dispositivo suficiente.
- Compatibilidad con GPU de consumo: no verificada. El modelo base de 30B en INT4 podria caber en GPUs con 24 GB o mas, pero no hay confirmacion para este export.
- NPU: la model card indica que la compatibilidad con NPU no esta establecida.
- Despliegue: OpenVINO GenAI (`OmniPipeline`), con APIs en preview que pueden cambiar. Se requiere build reciente (nightly) de `openvino-genai` y Optimum Intel desde `main`.
- En GPU Intel, la generacion de habla usa inferencia FP32 seleccionada automaticamente por el pipeline GenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-Omni-30B-A3B-Instruct-int4-ov (este) | 30B totales / 3B activos | no disponible | texto, imagen, audio, video -> texto, audio | Apache 2.0 | OpenVINO IR |
| Qwen/Qwen3-Omni-30B-A3B-Instruct (base) | 30B totales / 3B activos | no disponible | texto, imagen, audio, video -> texto, audio | Apache 2.0 | safetensors |
| Otros modelos any-to-any de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; se recomienda consultar la model card del modelo base para referencias de rendimiento.

## Limitaciones y advertencias

- La compresion de pesos puede degradar la calidad de salida respecto al modelo original; la model card lo advierte explicitamente.
- INT4 solo aplica al LLM Thinker; el resto de componentes usa INT8, por lo que el ahorro de memoria no es uniforme.
- Las APIs `OmniPipeline` y tipos asociados son preview y pueden cambiar sin aviso.
- Se requiere una build nightly de OpenVINO GenAI y Optimum Intel desde `main`; instalaciones estables antiguas pueden no funcionar.
- La compatibilidad con NPU no esta establecida.
- No se han verificado las versiones minimas de runtime, la calidad de generacion ni el rendimiento por dispositivo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos generativos.
- Idiomas soportados: no disponibles; conviene consultar la model card de Qwen3-Omni.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y de las dependencias (OpenVINO, Optimum Intel, NNCF).
- El tamano de pesos (~19,48 GiB) no equivale al requisito de RAM de inferencia; hay que prever memoria adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/Qwen3-Omni-30B-A3B-Instruct-int4-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Documentacion Qwen3-Omni: https://github.com/QwenLM/Qwen3-Omni
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Optimum Intel: https://github.com/huggingface/optimum-intel
- NNCF: https://github.com/openvinotoolkit/nncf
- Reglas de compatibilidad de dependencias OpenVINO GenAI: https://openvinotoolkit.github.io/openvino.genai/docs/getting-started/installation/#openvino-genai-dependencies
