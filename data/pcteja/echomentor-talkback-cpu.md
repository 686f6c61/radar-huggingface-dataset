# pcteja/EchoMentor-TalkBack-CPU

## Resumen
EchoMentor TalkBack CPU es un clasificador de texto experimental muy ligero, con tan solo 19.881 parametros entrenados, desarrollado por el usuario pcteja. Su proposito concreto es evaluar explicaciones en ingles sobre el comportamiento de la funcion `range()` de Python en una leccion de tipo "teach-back" (el estudiante explica un concepto para demostrar que lo ha entendido). El modelo clasifica cada transcripcion en una de tres categorias: `excludes_stop`, `includes_stop` o `unclear`.

El modelo no transcribe audio, no genera voz ni concede credito por la leccion; es un componente puramente de clasificacion de texto que se integra en un flujo mayor. Destaca por su caracter extremadamente ligero, su ejecucion exclusiva en CPU mediante la biblioteca estandar de Python y su entrenamiento con datos sinteticos derivados de plantillas. Es relevante en el contexto de la experimentacion educativa con modelos pequenos y en la construccion de sistemas de evaluacion automatizada de bajo coste.

El repositorio, creado en diciembre de 2026 y con 40 descargas, ocupa 0,1 GB e incluye un Spaces publico asociado ("public EchoMentor CPU Space") donde el clasificador puede inspeccionarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal con cabeza softmax de tres clases sobre caracteristicas de n-gramas de caracteres y palabras dispersas y normalizadas, mas caracteristicas de cues (endpoint y uncertainty) |
| Parametros totales | 19.881 (6.626 vectores de caracteristicas x 3 pesos, mas tres sesgos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; procesa caracteristicas n-grama) |
| Tipos de cuantizacion | No disponible (los pesos son enteros/decimales en JSON; no se emplea cuantizacion especifica) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | JSON (`params.json`, 248.704 bytes; existe tambien `weights.json` historico) |

## Arquitectura y entrenamiento
El clasificador combina caracteristicas dispersas y normalizadas de n-gramas de caracteres y palabras con caracteristicas de indentacion disenadas manualmente (cues de endpoint y de incertidumbre). Sobre ellas actua una cabeza lineal softmax de tres clases, entrenada desde inicializacion aleatoria sobre CPU. Los coeficientes son aprendidos, mientras que las caracteristicas de cues son de diseno previo. Una puerta de umbral y margen entre clases puede devolver la etiqueta `unclear` (abstencion).

El entrenamiento se realizo sobre 1.772 ejemplos sinteticos derivados de plantillas. Se reservaron 12 casos escritos a mano para fijar el umbral y 62 casos adicionales, tambien escritos manualmente, para comprobar el comportamiento. No se emplearon registros de estudiantes, grabaciones de usuarios ni ficheros privados. El proceso de evaluacion no fue independiente ni ciego, ya que los ejemplos de reto se usaron durante el desarrollo iterativo. No se detallan tokens totales ni datos de RLHF/DPO, al no tratarse de un modelo generativo.

## Capacidades
- Clasificacion de transcripciones de texto en tres categorias: `excludes_stop`, `includes_stop` o `unclear`.
- Deteccion de cues de incertidumbre (expresiones dubitativas como "Maybe") mediante caracteristicas disenadas y coeficientes aprendidos.
- Mecanismo de abstencion mediante umbral y margen entre clases para devolver `unclear`.
- Ejecucion en CPU con la biblioteca estandar de Python (fichero `inference.py` de solo dependencias estandar).
- Capacidad de entrenamiento reproducible en CPU con NumPy (`train.py`, que emite un informe `evaluation.json`).
- No ofrece generacion de texto, razonamiento, tool calling, vision, audio ni transcripcion (la transcripcion pertenece a componentes separados, como Moonshine Tiny o Whisper en el Space).
- Idioma unico: ingles.

## Casos de uso
- Evaluacion automatica de ejercicios de "teach-back": en un curso de Python, los estudiantes explican el funcionamiento de `range()` y el clasificador determina si su explicacion refleja correctamente que el extremo superior se excluye, con un aviso `unclear` cuando la respuesta es ambigua.
- Filtro previo en sistemas de evaluacion educativa: como capa barata que descarta respuestas claramente fuera de tema antes de pasar a una revision humana o a un componente de mayor coste.
- Prototipado de flujos de ensenanza asistida: integrado en un Space o en un backend educativo para demostrar pipelines sin GPU.
- Clasificacion de textos en experimentos de investigacion sobre datos sinteticos: el modelo sirve como referencia de linea base de bajo coste para comparar tecnicas de abstencion y umbrales.
- Clasificacion de transcripciones generadas por ASR en entornos de bajo recurso: combinado con un componente ASR en CPU (por ejemplo, Moonshine Tiny q8 en el Space), permite validar respuestas de voz de forma completamente local.
- Demostracion tecnica del uso de nuevas caracteristicas con conjuntos de datos sinteticos para entornos educativos.
- Ensayos de calibracion y abstencion: por su transparencia y publicacion del fichero `evaluation.json`, permite estudiar el comportamiento de una puerta de umbral en un clasificador lineal.
- Replicacion de experimentos en CPU: con `train.py` y NumPy como requisito, investigadores sin GPU pueden reproducir el entrenamiento.

## Benchmarks y rendimiento
Los datos publicados en la model card corresponden a una evaluacion con 62 casos escritos a mano:

| Metrica | Resultado |
|---|---|
| Clasificaciones correctas (argmax bruto) | 48/62 |
| Clasificaciones correctas con puerta de abstencion | 42/62 |
| Predicciones definidas correctas | 18/23 |
| Ejemplos ambiguos clasificados como definidos | 2 |
| Precisamos (brecha de comportamiento) | No se puede extrapolar a precision conversacional |

No se publicaron resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los resultados mostrados no son probabilidades calibradas de correccion y la evaluacion no fue independiente ni ciega.

## Requisitos de hardware
- VRAM estimada: no procede; el clasificador es de 19.881 parametros y se ejecuta en CPU con la biblioteca estandar de Python.
- GPU recomendadas: ninguna; el modelo no esta pensado para GPU. Para el componente de voz integrado en el Space se indican perfiles de CPU, no de GPU.
- Cabe en cualquier consumer GPU o incluso en dispositivos sin GPU; el requisito real es memoria del proceso Python.
- Opciones de despliegue: fichero `inference.py` (solo biblioteca estandar) y `train.py` (NumPy). En el Space publico se orquestan componentes de voz con `voice-worker.mjs`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no se han publicado mediciones especificas para el clasificador de texto. Para el componente de voz del Space se informa de un smoke test sintetico en CPU: 1,06 s medianos en caliente (Moonshine Tiny q8) frente a 4,21 s (Whisper Tiny previo), y payload de pesos de 28,2 MB frente a 40,8 MB (31% menor).

## Comparativa con modelos similares
No se dispone de alternativas directamente comparables en la informacion disponible. Los componentes de voz del Space (Moonshine Tiny q8, Whisper Tiny, Whisper Base y TinyASR INT4) resuelven una tarea distinta (ASR) y se comparten solo como referencia de infraestructura.

| Modelo | Tipo de tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoMentor TalkBack CPU | Clasificacion de texto (3 clases) | 19.881 | No aplica | No disponible | Hugging Face + Space publico |
| Moonshine Tiny q8 | ASR | No disponible | No disponible | MIT (upstream) | ONNX Community |
| Whisper Tiny / Base | ASR | No disponible | No disponible | No disponible | Componentes del Space |
| TinyASR INT4 | ASR multilingue en-ru-uk | No disponible | No disponible | No disponible | TelegramMessenger |

## Limitaciones y advertencias
- El propio autor advierte: "Not reliable enough to replace scoring or the lesson policy". No debe usarse como sustituto de la evaluacion humana o de políticas de leccion.
- Evaluacion no independiente ni ciega: los casos de reto se emplearon durante el desarrollo iterativo, por lo que los resultados estan sesgados al diseno.
- Solo se midio la precision en 62 casos escritos a mano; no se evaluo ni la precision con voz telefonica ni con hablantes reales.
- Los scores del modelo no son probabilidades calibradas de correccion.
- Sesgos: entrenado con plantillas sinteticas en ingles; se desconoce su comportamiento fuera de ese dominio.
- Riesgo de alucinacion: limitado por ser un clasificador, pero las etiquetas definitivas pueden ser erroneas en casos ambiguos (2 identificados en la evaluacion).
- Limitacion de idioma: unicamente ingles.
- Restricciones de licencia: la licencia del modelo no esta declarada en la informacion disponible, lo que impide garantizar su aptitud para uso comercial.
- En produccion conviene usar la puerta de abstencion para reducir falsos positivos, y no asumir generalizacion a otros temas que no sean `range()` de Python.
- El modelo no transcribe audio ni genera voz; esos flujos pertenecen a componentes separados del Space.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/pcteja/EchoMentor-TalkBack-CPU
- Space publico: https://huggingface.co/spaces/pcteja/EchoMentor-CPU
- Checkpoint (`params.json`): https://huggingface.co/pcteja/EchoMentor-TalkBack-CPU/resolve/main/params.json?download=true
- Runner de CPU (`inference.py`): https://huggingface.co/pcteja/EchoMentor-TalkBack-CPU/resolve/main/inference.py?download=true
- Documentacion de estadisticas de descargas de Hugging Face: https://huggingface.co/docs/hub/models-download-stats
- Moonshine Tiny ONNX: https://huggingface.co/onnx-community/moonshine-tiny-ONNX/tree/a6da1241cd305dcd64eab1edbd615f2bb9aabb95
- TinyASR (Telegram): https://huggingface.co/TelegramMessenger/TinyASR
- Runtime WASM de TinyASR: https://github.com/dkaraush/tinyasr/tree/c2e03f26442ab2e4b9e14c3919a85eede2f86d84
- Subconjunto LibriSpeech usado en la evaluacion de voz: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
- Resto de ficheros citados en la model card (`evaluation.json`, `voice-benchmark.json`, `voice-weights-manifest.json`, `moonshine-tiny-q8-weights.zip`, `voice-worker.mjs`, `train.py`, `weights.json`): disponibles en el repositorio del modelo en Hugging Face.
