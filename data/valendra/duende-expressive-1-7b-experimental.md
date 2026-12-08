# valendra/duende-expressive-1.7b-experimental

## Resumen

Duende Expressive 1.7B Experimental es un ajuste fino (fine-tune) del modelo de sintesis de voz Qwen3-TTS 1.7B CustomVoice de Alibaba Qwen, publicado por el usuario valendra bajo licencia Apache 2.0. Su proposito es anadir control de estilo expresivo mediante etiquetas en linea incrustadas en el propio texto (por ejemplo, marcar un pasaje con etiquetas de estilo como happy, sad, angry, calm, excited o whisper), de forma que una sola llamada al modelo genere un enunciado completo con cambios de emocion localizados y retorno a un tono neutro.

El modelo conserva los nueve presets de voz originales de Qwen3-TTS y anade un preset nuevo llamado Dave, orientado especificamente al castellano de Espana. Esta construido sobre una arquitectura de TTS neuronal de Qwen (identificador qwen3_tts, variante de 12 Hz) con aproximadamente 1.916 millones de parametros, y soporta diez idiomas: chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano.

Es relevante porque aborda un problema practico del TTS comercial: conseguir expresividad controlable sin necesidad de prompts de instruccion separados ni multiples pasadas de generacion. Al integrar las marcas de estilo directamente en el texto, simplifica la integracion en pipelines de doblaje, audiolibros y asistentes conversacionales. Se trata, no obstante, de una version experimental y provisional, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal Qwen3-TTS (variante 12 Hz), libreria qwen-tts |
| Parametros totales | 1.916.676.352 (~1,9 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,5 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint oficial Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (referencia de commit 0c0e3051f131929182e2c023b9537f8b1c68adfe). La arquitectura subyacente corresponde a la familia Qwen3-TTS en su variante de 12 Hz, un modelo de sintesis de voz condicionado por voz (CustomVoice) que permite seleccionar un preset de hablante y generar audio a partir de texto. El fine-tune se entreno sobre el dataset valendra/duende-expressive-audio, aunque la model card no detalla el numero de horas de audio, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal es el control de estilo mediante etiquetas en linea: el texto se marca con pares de etiquetas de estilo (happy, sad, angry, calm, excited, whisper) y el modelo aplica ese estilo solo al pasaje delimitado, manteniendo el resto en tono neutro. La model card incluye comparaciones A/B contra el modelo base con el mismo guion, voz, idioma y ajustes de decodificacion, renderizadas en una misma GPU H100 y con semillas compartidas (salvo una repeticion etiquetada como retake). Tambien se publican un manifiesto de ejemplos con prompts, ajustes, IDs de origen y hashes WAV, y comprobaciones automaticas de transcripcion lexica.

## Capacidades

- Sintesis de voz multilingue en diez idiomas (zh, en, ja, ko, de, fr, ru, pt, es, it).
- Control de estilo expresivo por pasaje mediante etiquetas en linea: happy, sad, angry, calm, excited y whisper.
- Retorno automatico a tono neutro tras el pasaje marcado.
- Presets de voz: los nueve originales de Qwen3-TTS mas el preset Dave para castellano de Espana.
- Generacion de un enunciado completo en una sola llamada CustomVoice.
- Condicionamiento por voz (seleccion de hablante) ademas del condicionamiento por texto.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje, sino de TTS).
- No se documentan capacidades de vision ni audio de entrada.

## Casos de uso

- Doblaje y localizacion al castellano: el preset Dave permite generar voces en espanol de Espana con cambios de emocion marcados por etiquetas, util para doblar escenas con enfasis o ironia sin regenerar el audio completo.
- Audiolibros y narracion: marcar dialogos con etiquetas de estilo (por ejemplo, whisper para pasajes intimos o excited para momentos de accion) y dejar la narracion en neutro, todo en una sola pasada por parrafo.
- Asistentes de voz conversacionales: insertar etiquetas de estilo en las respuestas generadas por un LLM para modular el tono segun el contexto emocional de la conversacion.
- Publicidad y locucion: generar variantes de un mismo guion con distintos estilos (calm, excited) para pruebas A/B de creatividades sin reentrenar el modelo.
- Contenido educativo y podcasts: alternar tonos neutros y expresivos en lecciones o episodios para mantener la atencion del oyente.
- Prototipado de videojuegos: generar lineas de dialogo de personajes con cambios de emocion por frase usando el preset de voz adecuado, agilizando el bloqueo de guion antes de la grabacion final.
- Accesibilidad: lectura en voz alta de documentos con enfasis emocional controlado para usuarios con discapacidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (MOS, WER, similitud de hablante) en la informacion disponible. La model card aporta comparaciones cualitativas A/B mediante clips de audio (neutro, happy, sad, angry, calm) con duraciones entre 9,3 y 12,2 segundos, generados en una GPU H100, pero sin metricas numericas agregadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~1,9 mil millones de parametros, los pesos en safetensors ocupan varios GB (repo de 4,5 GB), por lo que se requiere una GPU con al menos 8-12 GB de VRAM en funcion de la precision y del buffer de audio.
- GPU recomendadas: la model card menciona renderizado en NVIDIA H100; para uso practico, GPU de clase A100, L40S o RTX 4090 son adecuadas.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 y modelos con 16 GB o mas, aunque no se documenta oficialmente.
- Opciones de despliegue: la libreria indicada es qwen-tts; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son motores orientados a LLM, no a TTS).
- Latencia y throughput: no disponibles; los clips de ejemplo sugieren generacion de audio de ~10 segundos por utterance, pero sin datos de tiempo de computo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Control de estilo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duende Expressive 1.7B Experimental | ~1,9 B | 10 | Etiquetas en linea por pasaje | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3-TTS 1.7B CustomVoice (base) | ~1,9 B | 10 | Prompt de instruccion externo | Apache 2.0 (segun repo base) | Hugging Face oficial |
| Alternativas TTS open source de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con su modelo base: Duende anade el control por etiquetas y el preset Dave en castellano, a costa de ser una version experimental sin validacion comunitaria.

## Limitaciones y advertencias

- Version experimental y provisional: el autor la describe como un fine-tune provisional, sin descargas ni validacion de la comunidad en el momento de la consulta.
- Sin benchmarks publicados: no hay metricas objetivas de calidad (MOS, WER, similitud de hablante) que permitan comparar con el modelo base.
- Riesgo de derivas en la pronunciacion: las comprobaciones lexicas automaticas incluidas muestran discrepancias entre reconocedores y el guion, lo que sugiere posibles errores de diccion en casos limite.
- Estilo dependiente de las etiquetas: fuera de las seis etiquetas documentadas (happy, sad, angry, calm, excited, whisper) no se garantiza control expresivo.
- Cobertura limitada del castellano: solo hay un preset especifico (Dave); el resto de voces no estan optimizadas para espanol de Espana.
- Sesgos: no documentados por el autor; al derivar de Qwen3-TTS, puede heredar sesgos de los datos originales de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero al ser un fine-tune experimental conviene validar la calidad en el dominio concreto antes de produccion.
- Sin soporte documentado de cuantizacion ni de motores de despliegue estandar, lo que limita opciones de optimizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/valendra/duende-expressive-1.7b-experimental
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice/tree/0c0e3051f131929182e2c023b9537f8b1c68adfe
- Dataset de entrenamiento: https://huggingface.co/datasets/valendra/duende-expressive-audio
- Manifiesto de ejemplos: https://huggingface.co/valendra/duende-expressive-1.7b-experimental/blob/main/examples/manifest.json
- Comprobaciones lexicas: https://huggingface.co/valendra/duende-expressive-1.7b-experimental/blob/main/examples/lexical-checks.json
- Imagen del modelo: https://huggingface.co/valendra/duende-expressive-1.7b-experimental/resolve/main/assets/caballo.png
