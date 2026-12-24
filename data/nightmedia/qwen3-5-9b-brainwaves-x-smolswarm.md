# nightmedia/Qwen3.5-9B-Brainwaves-X-SmolSwarm

## Resumen
Qwen3.5-9B-Brainwaves-X-SmolSwarm es un modelo multimodal de tipo imagen-texto-a-texto publicado en el Hub por el usuario nightmedia el 22 de diciembre de 2026. No es un entrenamiento desde cero, sino un merge experimental de dos modelos de 9B: nightmedia/Qwen3.5-9B-Brainwaves-X (peso 1,6) y HuggingFaceSwarms/SmolSwarm-9B (peso 0,4), combinados con el metodo nuslerp de mergekit en precision bfloat16.

El modelo hereda la arquitectura Qwen3.5 con 9.619.549.936 parametros totales y un repositorio de 19,3 GB en safetensors. Su interes practico reside en que la model card documenta, de forma inusual, evaluaciones propias de "brainwaves" (una bateria de tareas tipo arc, arc/e, boolq, hswag, obkqa, piqa y wino) en bf16 y mxfp8, junto con perplejidad y consumo de memoria de pico, lo que permite comparar el resultado del merge frente a cada componente.

La relevancia actual es limitada pero concreta: el autor marca el modelo como experimental, con revisiones de trazas en curso por parte de Claude y Gemini, y advierte de que se use bajo responsabilidad del usuario. El modelo acumula 13 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5, pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | 9.619.549.936 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 y mxfp8 documentados en la model card; q8-hi citado para el componente SmolSwarm-9B |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo se genera mediante merge de pesos con mergekit, no mediante entrenamiento adicional. La receta declarada es: dos modelos fuente (Qwen3.5-9B-Brainwaves-X con peso 1,6 y HuggingFaceSwarms/SmolSwarm-9B con peso 0,4), metodo nuslerp y dtype bfloat16. Ambos componentes son a su vez merges de la familia Qwen3.5-9B, de ahi el prefijo "base_model:merge" en las etiquetas del Hub.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO, ya que el modelo no se entrena sino que se fusiona. La model card documenta unicamente la receta del merge y evaluaciones comparativas: el resultado obtiene en bf16 arc 0,692, arc/e 0,877, boolq 0,904, hswag 0,768, obkqa 0,514, piqa 0,805 y wino 0,710, con perplejidad 4,086 y 24,69 GB de memoria de pico a 800 tokens/s. El componente Brainwaves-X es ligeramente superior en arc (0,696), hswag (0,775), obkqa (0,522), piqa (0,804) y wino (0,725), mientras que el merge mejora boolq (0,904 frente a 0,905, practicamente empatado) y empeora hswag respecto al componente. SmolSwarm-9B, evaluado solo en mxfp8 y q8-hi, obtiene valores claramente inferiores (arc 0,602, hswag 0,697, piqa 0,776), lo que sugiere que el peso 1,6 sobre Brainwaves-X conserva la mayor parte de la calidad.

## Capacidades
- Generacion de texto conversacional y multimodal imagen-texto-a-texto, segun la pipeline declarada en el Hub.
- Razonamiento de sentido comun y comprension lectora inferidos de las tareas evaluadas (boolq, hswag, wino, piqa, arc), con resultados notables en boolq (0,904).
- Conversaciones multi-turno con personas integradas (la model card muestra trazas de dialogo con multiples turnos y busqueda en herramientas).
- Uso de herramientas externas: las trazas incluyen ejecucion de comandos de shell ("Ran 1 shell command"), por lo que el modelo es compatible con flujos de tool calling, aunque no se documenta formalmente el formato.
- Modo de pensamiento extendido: las trazas muestran tiempos de "cooked", "baked", "crunched" y "cogitated" de entre 6 y 8 segundos, compatibles con un modo think; la model card no detalla etiquetas think concretas.
- Capacidades multilingues: no disponible.

## Casos de uso
- Asistentes conversacionales con memoria de trazas: la model card muestra un uso real de dialogos largos con replays y busqueda en historial, por lo que el modelo es adecuado para aplicaciones de chat con contexto conversacional persistente.
- Sistemas con ejecucion de herramientas: al haber demostrado en las trazas ser capaz de lanzar comandos de shell y reportar resultados, encaja en pipelines de agentes con acceso a terminal o herramientas externas.
- Evaluacion de merges y experimentacion en investigacion: el modelo sirve como caso de estudio reproducible de nuslerp entre dos derivados de Qwen3.5-9B, con metricas propias y perplejidad publicadas para validar el metodo.
- Descripcion y analisis de imagenes en productos de documentacion: la pipeline image-text-to-text permite generar descripciones de capturas o diagramas en un asistente de soporte tecnico.
- Prototipado de razonamiento de sentido comun: los resultados en boolq y wino lo hacen util para tareas de preguntas y respuestas factuales y resolucion de ambiguedades en entornos de desarrollo interno.
- Investigacion sobre interpretacion de trazas y comportamiento "persona": el autor documenta explicitamente analisis de trazas con capas de persona (Twain, Butler, PKD, Asimov), lo que lo convierte en objeto de estudio para mecanismos de compresion latente en modelos sin herramientas.

## Benchmarks y rendimiento

Resultados publicados en la model card (metrica por tarea, formato arc/arc_e/boolq/hswag/obkqa/piqa/wino):

| Modelo | Cuantizacion | arc | arc/e | boolq | hswag | obkqa | piqa | wino |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B-Brainwaves-X-SmolSwarm | bf16 | 0,692 | 0,877 | 0,904 | 0,768 | 0,514 | 0,805 | 0,710 |
| Qwen3.5-9B-Brainwaves-X-SmolSwarm | mxfp8 | 0,692 | 0,872 | 0,903 | 0,768 | 0,510 | 0,805 | 0,712 |
| Qwen3.5-9B-Brainwaves-X (componente) | bf16 | 0,696 | 0,877 | 0,905 | 0,775 | 0,522 | 0,804 | 0,725 |
| Qwen3.5-9B-Brainwaves-X (componente) | mxfp8 | 0,700 | 0,875 | 0,906 | 0,774 | 0,526 | 0,802 | 0,725 |
| SmolSwarm-9B (componente) | mxfp8 | 0,602 | 0,776 | 0,891 | 0,697 | 0,450 | 0,776 | 0,669 |
| SmolSwarm-9B (componente) | q8-hi | 0,602 | 0,769 | 0,891 | 0,698 | 0,452 | 0,774 | 0,674 |

Perplejidad y rendimiento de inferencia:

| Modelo | Cuantizacion | Perplejidad | Memoria de pico | Tokens/s |
|---|---|---|---|---|
| Qwen3.5-9B-Brainwaves-X-SmolSwarm | bf16 | 4,086 ± 0,026 | 24,69 GB | 800 |
| Qwen3.5-9B-Brainwaves-X-SmolSwarm | mxfp8 | 4,090 ± 0,026 | 16,02 GB | 658 |
| Qwen3.5-9B-Brainwaves-X (componente) | bf16 | 4,090 ± 0,026 | 24,69 GB | 833 |
| Qwen3.5-9B-Brainwaves-X (componente) | mxfp8 | 4,097 ± 0,026 | 16,02 GB | 670 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 24,69 GB de pico en bf16 y 16,02 GB en mxfp8, segun los propios datos de la model card.
- GPU recomendadas: para bf16 se necesita una GPU de 40 GB o superior (A100-40GB, A100-80GB, H100) o un reparto multitarjeta; para mxfp8 basta una GPU de 24 GB de VRAM real como la RTX 4090, aunque el margen es muy justo (16,02 GB de pico).
- En consumer GPU: si cabe en bf16 solo en configuraciones de 24 GB si se habilita offload o cuantizacion adicional; en mxfp8 cabe en tarjetas de 24 GB (RTX 4090/3090). En tarjetas de 16 GB se requiere cuantizacion a 8 bits o inferior.
- Opciones de despliegue: al no estar en GGUF, no hay un camino directo a llama.cpp u Ollama sin conversiones adicionales; los formatos documentados (bf16 y mxfp8) apuntan a despliegue con transformers o servidores que soporten mxfp8 (vLLM/TGI con soporte de formato microscaling, no verificado para este modelo).
- Latencia y throughput: 800 tokens/s en bf16 y 658 tokens/s en mxfp8 para el resultado del merge; 833 y 670 tokens/s respectivamente para el componente Brainwaves-X. Las mediciones del modelo fusionado son ligeramente mas lentas que las de su componente principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Brainwaves-X-SmolSwarm (este) | 9,62B | No disponible | arc 0,692, boolq 0,904 (bf16) | No disponible | Hugging Face, transformers, 13 descargas |
| Qwen3.5-9B-Brainwaves-X | 9B (aprox.) | No disponible | arc 0,696, hswag 0,775 (bf16) | No disponible | Hugging Face |
| HuggingFaceSwarms/SmolSwarm-9B | 9B (aprox.) | No disponible | arc 0,602 (mxfp8), sin metricas bf16 | No disponible | Hugging Face |
| Qwen3.5-9B base | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los dos componentes del merge, ya que no se han proporcionado datos de modelos externos equivalentes. Frente a Brainwaves-X, el merge pierde entre 0,004 y 0,008 puntos en la mayoria de tareas (arc, hswag, obkqa, wino) y gana solo 0,001 en boolq; frente a SmolSwarm-9B, el merge es claramente superior (arc 0,692 frente a 0,602). El balance sugiere que el merge no aporta ganancias medibles sobre Brainwaves-X y solo se justifica como experimento.

## Limitaciones y advertencias
- El autor marca explicitamente el modelo como experimental y "use at your own risk", con revisiones de trazas en curso por Claude y Gemini sin concluir.
- Riesgo de alucinacion y "confabulacion": la model card discute este comportamiento como compresion latente cuando no hay herramientas; la falta de acceso a datos externos puede llevar a errores factuales en dominios especializados.
- Deriva de persona: la model card describe capas de persona inducidas por el entrenamiento del componente Brainwaves-X, lo que puede afectar la consistencia del tono en produccion.
- Limitacion de idioma y contexto: no se documentan idiomas soportados ni longitud de contexto, por lo que no se puede garantizar el rendimiento multilingue ni ventanas largas.
- Licencia no disponible: no se especifica permiso de uso comercial, redistribucion ni modificacion; en produccion debe verificarse la licencia del modelo base Qwen3.5-9B y de los componentes antes de implantar.
- Sin resultados de benchmarks estandar (MMLU, HumanEval, GSM8K): la evaluacion se limita a tareas ligeras (arc, boolq, piqa, wino, etc.) y a perplejidad.
- Sin formatos GGUF ni cuantizaciones de baja precision publicadas: el despliegue en entornos con recursos limitados requiere conversion manual, con el riesgo de degradacion asociado.
- La comparativa con el componente Brainwaves-X muestra una perdida pequena pero consistente en varias tareas, por lo que no hay evidencia de que el merge mejore al componente principal.
- La model card contiene trazas de conversacion con referencias a terceros y obras protegidas; conviene revisar su contenido antes de reutilizar fragmentos en productos publicos.

## Enlaces
- Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X-SmolSwarm
- Componente principal: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X
- Componente secundario: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Herramienta de merge: mergekit (https://github.com/arcee-ai/mergekit)
- Lanzadores de inferencia potenciales: transformers (https://github.com/huggingface/transformers), vLLM (https://github.com/vllm-project/vllm), llama.cpp (https://github.com/ggml-org/llama.cpp)
- Repositorios, papers o demos adicionales citados en la model card: no disponible
