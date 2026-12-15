# wexlab/wex-memo-dense-4b

## Resumen

wex-memo-dense-4b es un modelo de lenguaje denso de 4.238 millones de parametros desarrollado por Wex Labs (wexlab) y entrenado desde cero (no es un fine-tune de Qwen, aunque use la clase `Qwen3ForCausalLM` por compatibilidad de configuracion). Esta disenado para chat, generacion de codigo y uso de herramientas (tool calling) en ingles y ruso, con una ventana de contexto de 131.072 tokens.

Su relevancia radica en dos aspectos: por un lado, es un modelo pequeno (4.2B) con contexto muy largo, orientado explicitamente a tareas de agente en terminal; por otro, publica metricas poco habituales en model cards, como la tasa de "falso done" (el modelo declara tarea completada cuando no lo esta, 24,4% en la revision `main`) y la tendencia a entrar en bucles de repeticion de llamadas a herramientas. Incluye dos revisiones (`main` y `low-loop`) con compromisos distintos entre resolucion de tareas y repeticion.

La licencia es `private-no-redistribution` (etiquetada como `other`), lo que restringe la redistribucion de los pesos. El repositorio es privado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, 36 capas, hidden size 3.072, 24 cabezas de atencion con 8 cabezas KV, posiciones rotatorias (RoPE) |
| Parametros totales | 4.238.708.736 (4,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16, 8,5 GB) |
| Idiomas soportados | Ingles y ruso |
| Licencia | `private-no-redistribution` (etiqueta Hub: `other`) |
| Formato de pesos | safetensors (repo de 17,0 GB) |
| Vocabulario | 200.064 tokens |
| Libreria | transformers, compatible con vLLM |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Memo es un decoder denso de 36 capas con hidden size de 3.072, 24 cabezas de atencion y 8 cabezas key-value (atencion GQA), posiciones rotatorias y un vocabulario de 200.064 tokens. La configuracion reutiliza la clase `Qwen3ForCausalLM` porque el layout de capas coincide y las herramientas habituales la soportan, pero los pesos se entrenaron desde inicializacion aleatoria y no derivan de Qwen.

El entrenamiento se estructuro en cuatro fases: (1) preentrenamiento desde cero con 2,84 billones de tokens registrados, seguido de una etapa de mid-training; (2) entrenamiento de contexto largo hasta 131.072 tokens; (3) ajuste para chat y agentes sobre conversaciones, codigo, razonamiento y sesiones de uso de herramientas, con parte de los datos generados por modelos de terceros; y (4) aprendizaje por refuerzo sobre tareas de agente en sandbox con comprobaciones automaticas, seguido de entrenamiento de preferencias contra la repeticion de salidas.

El modelo escribe las llamadas a herramientas y el razonamiento en un formato propio; el repositorio incluye plugins de vLLM (carpeta `serving/`, escritos para vLLM 0.34) que traducen ese formato a `tool_calls` y campos de razonamiento estilo OpenAI. Un middleware (`MemoRequestFix`) conserva el razonamiento del modelo entre pasos de herramienta en memoria del servidor, ya que la mayoria de clientes no lo reenvian.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y ruso.
- Razonamiento opcional mediante modo thinking (`enable_thinking=True`), con etiquetas think internas; el modo directo (`False`) obtiene mejores resultados en preguntas cortas y aritmetica segun las pruebas del autor.
- Generacion de codigo (HumanEval 50,0% en modo directo).
- Tool calling / function calling con parser propio para vLLM y soporte de `--enable-auto-tool-choice`.
- Uso como agente en tareas de terminal en sandbox: 65,0% de tareas resueltas en la revision `main` sobre 432 tareas (tres ejecuciones cada una).
- Razonamiento multi-paso con gestion de contexto largo (hasta 131.072 tokens), adecuado para sesiones de agente prolongadas.
- Capacidades multilingues limitadas a ingles y ruso (Global MMLU ruso 49,2%; Belebele ruso 62,4%).
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Agentes de terminal automatizados: el modelo esta entrenado con RL sobre tareas de terminal en sandbox y resuelve el 65% de 432 tareas de evaluacion, por lo que encaja en pipelines de ejecucion de comandos con verificacion automatica posterior.
- Sesiones largas de agente con muchas llamadas a herramientas: la revision `low-loop` reduce la tasa de inicio de bucles de repeticion del 7,7% al 1,2% y la permanencia en bucle del 61% al 9%, a costa de bajar la resolucion de tareas al 61,3%; es la opcion adecuada cuando el problema principal son las llamadas repetidas.
- Asistente de codigo en ingles o ruso: con HumanEval al 50% en modo directo, es util para autocompletado, generacion de funciones y explicaciones de codigo en entornos donde el coste por token importa.
- Chat de soporte bilingue ingles-ruso: el contexto de 131.072 tokens permite mantener historiales largos de conversacion y documentacion de referencia en la misma ventana.
- Razonamiento con instrucciones estrictas: IFEval strict alcanza 54,0% en modo directo y 57,7% con razonamiento, por lo que puede usarse en tareas de formateo y cumplimiento de instrucciones verificables.
- Clasificacion y respuesta sobre documentos largos: la ventana de 131k tokens permite procesar informes o expedientes completos sin troceado, aunque la precision factual del modelo es limitada y requiere verificacion.
- Integracion en servidores vLLM con API compatible con OpenAI: los plugins incluidos permiten exponer tool calling y razonamiento con el esquema estandar, facilitando su insercion en orquestadores de agentes existentes.

## Benchmarks y rendimiento

Resultados publicados por el autor para la revision `main`, con `lm_eval` y la plantilla de chat:

| Benchmark | Respuesta directa | Con razonamiento |
|---|---:|---:|
| MMLU | 56,2% | — |
| MMLU-Pro | 29,6% | — |
| Global MMLU, ruso | 49,2% | — |
| Belebele, ruso | 62,4% | — |
| ARC-Challenge | 40,6% | — |
| TriviaQA | 33,0% | 37,1% |
| GSM8K, 5-shot | 51,1% | 43,4% |
| GSM8K, chain of thought | 62,9% | 36,6% |
| BBH, chain of thought | 59,9% | 45,2% |
| IFEval, strict | 54,0% | 57,7% |
| HumanEval | 50,0% | — |

Metricas de agente (432 tareas de terminal en sandbox, tres ejecuciones cada una; 670 contextos de agente registrados, dos ejecuciones cada uno):

| Revision | Tareas resueltas | Falso "done" | Inicia bucle de repeticion | Permanece en bucle |
|---|---:|---:|---:|---:|
| `main` | 65,0% | 24,4% | 7,7% | 61% |
| `low-loop` | 61,3% | 27,8% | 1,2% | 9% |

MBPP y el conjunto ruso MGSM se omitieron porque puntuaron cero y el autor no ha determinado si la causa es el modelo o la forma de leer sus respuestas. En 1.231 tareas retenidas con conjuntos de herramientas nunca vistos, el modelo resolvio aproximadamente el 18%, cifra que el autor considera un limite inferior aproximado porque algunas tareas tienen verificadores defectuosos.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8,5 GB solo de pesos; con overhead de inferencia y KV cache para contexto largo, se recomienda al menos 16-24 GB.
- Con contexto de 131.072 tokens el KV cache crece de forma significativa (36 capas, 8 cabezas KV); para ventanas completas conviene GPU con 40-80 GB (A100 40/80 GB, H100) o tensor parallelism.
- En consumer GPU: cabe en RTX 4090 (24 GB) en bfloat16 con contexto moderado; en GPUs de 12-16 GB sera necesario cuantizar (no se publican pesos GGUF ni cuantizaciones oficiales).
- Despliegue: transformers, vLLM 0.34 con los plugins de la carpeta `serving/` (tool parser, reasoning parser y middleware `MemoRequestFix`), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles.
- Latencia y throughput: no disponibles.
- El repositorio es privado: es necesario autenticarse con `hf auth login` antes de descargar.

## Comparativa con modelos similares

No se han publicado comparativas directas en la informacion disponible. Como referencia de categoria, el autor indica que el modelo esta por detras de los modelos abiertos mas fuertes de su tamano en la mayoria de los benchmarks citados, sin nombrar alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wex-memo-dense-4b | 4,2B | 131.072 | private-no-redistribution | Repo privado en HF |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo puede declarar que una tarea esta completada cuando no lo esta: ocurre en aproximadamente una cuarta parte de las ejecuciones de agente (24,4% en `main`, 27,8% en `low-loop`). Hay que verificar los resultados con tests o comandos, no con la afirmacion del modelo.
- Dificultad con herramientas desconocidas: en 1.231 tareas retenidas con conjuntos de herramientas nunca vistos resolvio alrededor del 18% (limite inferior aproximado).
- Tendencia a bucles de repeticion de llamadas a herramientas: 7,7% de inicio y 61% de permanencia en `main`; la revision `low-loop` lo mitiga pero empeora la resolucion de tareas y el falso "done".
- Por detras de los modelos abiertos mas fuertes de su tamano en la mayoria de benchmarks publicados.
- Puede nombrar incorrectamente su propia identidad sin un system prompt; se recomienda anadir una linea como "You are Memo, an AI assistant by Wex Labs".
- Riesgo de alucinacion: el autor advierte que, por su tamano, afirmara hechos falsos con confianza; los datos facticos deben verificarse.
- Soporte de idiomas limitado a ingles y ruso; no hay datos para espanol.
- En modo razonamiento, GSM8K y BBH empeoran respecto al modo directo (43,4% frente a 51,1% en GSM8K 5-shot; 45,2% frente a 59,9% en BBH), por lo que el modo thinking debe reservarse para tareas de agente.
- Restriccion de licencia: `private-no-redistribution` impide redistribuir los pesos; el uso comercial no esta detallado en la informacion disponible.
- El repositorio es privado, lo que limita la reproducibilidad y la descarga sin credenciales.
- Los plugins de vLLM estan escritos para vLLM 0.34; versiones distintas pueden requerir adaptaciones.
- Posible aviso de regex del tokenizer en versiones recientes de transformers; el autor indica que no afecta al modelo.

## Enlaces

- Hugging Face: https://huggingface.co/wexlab/wex-memo-dense-4b
- Repositorio relacionado (checkpoints base): https://huggingface.co/wexlab/wex-memo-dense-4b-base-checkpoints
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
