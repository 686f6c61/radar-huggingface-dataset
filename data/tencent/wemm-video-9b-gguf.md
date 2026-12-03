# tencent/WeMM-Video-9B-GGUF

## Resumen

WeMM-Video-9B-GGUF es la versión cuantizada en formato GGUF (receta Q4_K_M) del modelo multimodal WeMM-Video-9B, desarrollado por Tencent. Se trata de una familia bilingüe chino-inglés orientada a la comprensión y el razonamiento conjunto de audio y vídeo: acepta texto, imágenes, audio y vídeo como entrada y genera respuestas de texto. El pipeline declarado es `video-text-to-text` y el modelo está pensado para ejecutarse con el runtime nativo propio de WeMM, no con llama.cpp estándar.

La relevancia de este bundle radica en que empaqueta el modelo de lenguaje, el codificador visual y el codificador de audio en tres ficheros GGUF separados (`language.gguf`, `mmproj.gguf` y `audio.gguf`), lo que permite desplegar comprensión audiovisual omni-modal con un peso total de repositorio de 14,3 GB y en CPU, según la validación reportada por el autor. La cuantización protege en BF16 determinados tensores de atención y de entrada/salida, un detalle habitual para preservar calidad en modelos multimodales.

El modelo base pertenece a la familia WeMM-Video de Tencent, que incluye también una variante mayor (WeMM-Video-35B-A3B) cuyos resultados de evaluación se referencian en el informe técnico. La licencia es Apache 2.0 y los idiomas soportados declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal (modelo de lenguaje tipo Qwen3.5 con codificador visual y codificador de audio; tag `qwen3_5`, `custom_code`) |
| Parametros totales | 1.078.789.128 (dato de safetensors del modelo base); el nombre comercial indica 9B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (tensores selectos de atención y entrada/salida en BF16) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`language.gguf` 10,41 GiB; `mmproj.gguf` 0,86 GiB; `audio.gguf` 2,01 GiB) |

## Arquitectura y entrenamiento

La información disponible describe un modelo omni-modal que combina un modelo de lenguaje con un codificador visual y un codificador de audio, cada uno con su proyector correspondiente. Los tags del repositorio apuntan a una base `qwen3_5` con código personalizado (`custom_code`), lo que implica que la inferencia requiere el runtime nativo de WeMM en lugar de un motor GGUF genérico. El bundle separa explícitamente el modelo de lenguaje (que incluye tokenizer y plantilla de chat), el stack visión-proyector y el stack audio-proyector.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El modelo soporta dos modos de operación, *Thinking* e *Instruct*, con parámetros de muestreo recomendados distintos según la modalidad de entrada (vídeo mudo y audiovisual, imagen y texto, solo audio, o tareas generales), lo que sugiere un modo de razonamiento explícito integrado. La cuantización Q4_K_M mantiene en BF16 tensores seleccionados de atención y de entrada/salida, con un ámbito de precisión documentado en `scope.json` y un manifiesto del bundle en `manifest.json`.

## Capacidades

- Generación de texto y razonamiento en modo *Thinking* (razonamiento explícito) y modo *Instruct* (respuesta directa).
- Comprensión de vídeo: descripción de escenas a partir de fotogramas, con control del número máximo de fotogramas (`--max-frames`).
- Comprensión audiovisual conjunta: procesa fotogramas y la pista de audio original del vídeo (`--video-audio`), permitiendo describir la escena y resumir el habla simultáneamente.
- Comprensión de imágenes: descripción y análisis de contenido visual.
- Comprensión de audio: transcripción de habla y análisis de contenido sonoro.
- Procesamiento de texto puro cuando se envía únicamente un prompt.
- Capacidades multilingües limitadas a inglés y chino.
- Razonamiento aritmético básico sobre texto (el ejemplo de la model card resuelve un cálculo de horario de reunión).

No se documenta en la información disponible soporte de tool calling, function calling ni comportamiento orientado a agentes multi-paso.

## Casos de uso

- Análisis de reuniones y videoconferencias: el modelo puede recibir el vídeo con su audio (`--video-audio`) y generar un resumen de la escena junto con la síntesis del habla, aprovechando el procesamiento conjunto de fotogramas y soundtrack en una sola pasada.
- Transcripción y subtitulado de material audiovisual: con la entrada de audio o de vídeo con audio, permite obtener la transcripción del habla en inglés o chino, útil para generar subtítulos o actas.
- Moderación y catalogación de vídeo: la descripción automática de escenas a partir de un número acotado de fotogramas (`--max-frames`) sirve para etiquetar y clasificar grandes volúmenes de vídeo sin necesidad de GPU, dado que el runtime nativo se ha validado en CPU.
- Accesibilidad: generación de descripciones de escenas y resúmenes de diálogo para contenido audiovisual, orientado a personas con discapacidad visual o auditiva.
- Asistencia sobre documentación visual: análisis de imágenes (por ejemplo, capturas, diagramas o fotografías) con preguntas en lenguaje natural, gracias al codificador visual y al proyector incluidos en `mmproj.gguf`.
- Despliegue en entornos con recursos limitados: al ocupar el bundle 14,3 GB en total y validarse en CPU, encaja en estaciones de trabajo sin GPU dedicada o en servidores de inferencia por lotes donde la latencia no es crítica.
- Investigación en comprensión omni-modal: como modelo abierto con licencia Apache 2.0 y pesos GGUF, sirve de base para experimentación y evaluación comparativa de pipelines audio-visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a los resultados de evaluación de la variante WeMM-Video-35B-A3B recogidos en el informe técnico, pero no incluye cifras propias de este bundle de 9B.

## Requisitos de hardware

- Tamaño del bundle: 14,3 GB de repositorio; los tres ficheros GGUF suman aproximadamente 13,3 GiB (`language.gguf` 10,41 GiB, `audio.gguf` 2,01 GiB, `mmproj.gguf` 0,86 GiB).
- VRAM estimada para inferencia: no disponible de forma explícita; el runtime nativo admite descarga a CPU y *offload* a CUDA configurable.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no confirmada; el autor valida la ejecución en CPU con el runtime nativo, lo que sugiere que el bundle puede operar sin GPU, aunque el rendimiento no se documenta.
- Opciones de despliegue: runtime nativo de WeMM (`native/run_hf.py`, con instalación CPU en `native/install-cpu/bin`), con soporte de *offload* CUDA; no se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Video-9B-GGUF (este) | 9B (según nombre); 1.078.789.128 según safetensors del base | no disponible | texto, imagen, audio, vídeo | Apache 2.0 | GGUF Q4_K_M |
| WeMM-Video-35B-A3B | 35B totales, 3B activos (MoE, según nombre) | no disponible | texto, imagen, audio, vídeo | Apache 2.0 (según colección) | no disponible |
| WeMM-Video-9B (base) | 9B (según nombre) | no disponible | texto, imagen, audio, vídeo | Apache 2.0 | safetensors (presumiblemente) |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada; la model card remite a la evaluación del modelo 35B-A3B en el informe técnico.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está garantizado ni documentado.
- Contexto: la longitud de contexto no se especifica, lo que impide planificar cargas de vídeo largo con garantías.
- Runtime propietario: requiere el runtime nativo de WeMM (`custom_code`); no se confirma compatibilidad con motores GGUF estándar como llama.cpp u Ollama, lo que limita las opciones de despliegue.
- Coherencia del bundle: los tres ficheros GGUF deben mantenerse en la misma revisión del Hub; mezclar revisiones puede romper la inferencia.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo multimodal, es esperable en descripciones de escenas y transcripciones, pero no hay datos publicados.
- Sesgos: no documentados en la información disponible.
- Uso comercial: permitido bajo Apache 2.0, pero los componentes de terceros incluidos siguen sujetos a sus términos originales, según se indica en la licencia de la colección.
- Cuantización: Q4_K_M introduce pérdida de precisión respecto al modelo base; solo se protegen en BF16 tensores seleccionados de atención y entrada/salida.
- Evaluación: no hay benchmarks publicados para este bundle concreto, por lo que la calidad real en tareas audiovisuales no está cuantificada.

## Enlaces

- Hugging Face (este bundle): https://huggingface.co/tencent/WeMM-Video-9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Video-9B
- Variante 35B-A3B (evaluación): https://huggingface.co/tencent/WeMM-Video-35BA3B#evaluation
- Colección WeMM-Video en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Informe técnico (arXiv): https://arxiv.org/abs/2611.26409
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Guía del runtime nativo: https://github.com/Tencent/WeMM-Video/blob/main/native/README.md
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
- Licencia de la colección y atribuciones: https://github.com/Tencent/WeMM-Video/blob/main/LICENSE
