# tablinum/Moon-Beam-8B-A1B-FP8

## Resumen

Moon-Beam 1 · 8B-A1B · FP8 es una version cuantizada en FP8 del modelo Moon-Beam-8B-A1B, publicado por tablinum. Se trata de un modelo de mezcla de expertos (MoE) con 8.000 millones de parametros totales y aproximadamente 1.000 millones activos por token, con una ventana de contexto de 131.072 tokens. Su rasgo diferencial es que ha sido entrenado explicitamente para responder a partir de pasajes recuperados que le entrega una biblioteca buscable externa, en lugar de depender unicamente del conocimiento parametrico.

El modelo parte de Ling-3.0-tiny como base y su proposito es servir en despliegues con vLLM o SGLang, ocupando 8,41 GB de pesos (aproximadamente la mitad de los 16 GB de la version BF16 completa). La relevancia practica del enfoque es medible: con la biblioteca abierta respondio 601 de 1.000 preguntas de SimpleQA frente a 30 con la biblioteca cerrada, y subio del 10,5 % al 28,0 % en AA-Omniscience.

La cuantizacion FP8 reduce los requisitos de memoria sin tocar el diseno MoE ni la ventana de contexto, lo que permite servir un modelo de 8B con contexto muy largo en una unica GPU de 24 GB o incluso en hardware con menos memoria segun la configuracion. La licencia MIT facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre base Ling-3.0-tiny, tipo bailing_hybrid |
| Parametros totales | 7.893.392.800 (metadatos del Hub) |
| Parametros activos | Aproximadamente 1.000 millones por token (8B-A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 (este repositorio); tambien existe build en BF16 y build en GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, requiere `trust_remote_code` (custom_code) |
| Tamano de los pesos | 8,41 GB (repo de 8,4 GB); BF16 completo: ~16 GB |
| Biblioteca asociada | La biblioteca por defecto ocupa 6,6 GB; el pack de Wikipedia son 33,6 GB adicionales |

## Arquitectura y entrenamiento

Moon-Beam 1 es un transformer de mezcla de expertos con 8.000 millones de parametros totales y unos 1.000 millones activos por token, heredado de la arquitectura de la familia Ling (etiquetada como `bailing_hybrid` en el repositorio). La ventana de contexto alcanza los 131.072 tokens, lo que permite insertar bastantes pasajes recuperados en una sola peticion sin truncar el historial.

El entrenamiento se ha orientado a una tarea concreta: responder preguntas a partir de tabla y pasajes servidos por una biblioteca buscable que proporciona la herramienta terrabeam. Esa biblioteca puede recibir un conjunto de datos publicado (`tablinum/tablinum-3`) y opcionalmente un pack de Wikipedia. No se han publicado en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla el esquema de cuantizacion FP8 empleado mas alla de que las herramientas oficiales de despliegue son vLLM y SGLang.

En la model card se menciona que el modelo dispone de modo de razonamiento ("thinking") activado por defecto, que puede desactivarse mediante `enable_thinking: false` en los kwargs del chat template, y que soporta tool calling (`tool-calling`, `library-tool`). Los metadatos y las etiquetas mencionan tambien `engram`, `moon-beam` y `moore`, terminos asociados al ecosistema propio de tablinum.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo de razonamiento activado por defecto.
- Respuesta fundamentada en pasajes recuperados de una biblioteca buscable: es el uso principal para el que ha sido entrenado.
- Uso de herramientas (function calling / tool calling), en particular la herramienta de consulta a biblioteca.
- Razonamiento matematico y de conocimiento: en las pruebas sin biblioteca supera a Ling-3.0-tiny en 11 pruebas, incluidas GSM8K, MATH-500, AIME 2024-2026, GPQA Diamond y Humanity's Last Exam.
- Capacidad conversacional de soporte / agente; la model card cita un modulo de agente de soporte sobre tau2-bench.
- No se menciona vision, audio ni multimodalidad en la informacion disponible.
- Idiomas: exclusivamente ingles segun los metadatos.

## Casos de uso

- **Buscador y asistente de conocimiento interno**: conectado a la biblioteca mediante terrabeam, el modelo responde preguntas sobre documentacion corporativa recuperando primero los pasajes relevantes y despues generandose con la evidencia disponible. Es adecuado porque ha sido entrenado para esa tarea y porque la ventana de 131.072 tokens permite incluir varios pasajes largos sin comprimir.
- **Soporte al cliente con base de conocimiento**: el modelo funciona como agente de soporte (la model card menciona tau2-bench con una recompensa media de 0,71). Permite mantener conversaciones multi-turno buscando en fichas de producto o documentacion antes de responder.
- **Pipelines RAG propios**: dado que el servidor expone una API compatible con OpenAI a traves de vLLM o SGLang, se puede insertar en un stack RAG ya existente y usar la herramienta de biblioteca para pre-recuperar contextos.
- **Analisis y respuesta sobre tablas**: EngramBench evalua 503 preguntas sobre las tablas de la propia biblioteca, y con la biblioteca abierta el modelo pasa del 12,1 % al 86,5 %. Es util para consultar hojas de calculo o tablas estructuradas embebidas en la biblioteca.
- **Razonamiento matematico y de dominio cientifico**: su rendimiento en MATH-500 (86,00 %), AIME 2024 (72,08 %) y GPQA Diamond (54,17 %) lo hace viable para resolucion de problemas en ayudas al estudio o validacion de derivados.
- **Automatizacion con function calling**: las etiquetas `tool-calling` y la integracion con terrabeam permiten construir agentes que, ante una pregunta, llamen a la herramienta de biblioteca, obtengan pasajes y solo entonces respondan. Es util en entornos donde las respuestas deben estar justificadas con fuente.
- **Evaluacion de alucinacion en productos**: al disponer de resultados comparados con la biblioteca abierta y cerrada en SimpleQA (601 frente a 30 aciertos de 1.000), es una referencia para medir cuanto mejora un sistema con recuperacion frente a uno sin ella.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan Moon-Beam 1 con su modelo base, Ling-3.0-tiny, en BF16 y con el modo de razonamiento (thinking) activado:

| Prueba | Moon-Beam 1 | Ling-3.0-tiny |
|---|---|---|
| GSM8K-Platinum | 98,10 % | 97,77 % |
| GSM8K | 95,53 % | 94,92 % |
| MATH-500 | 86,00 % | 84,40 % |
| AIME 2024 | 72,08 % | 65,00 % |
| AIME 2026 | 60,83 % | 51,67 % |
| AIME 2025 | 55,00 % | 53,33 % |
| GPQA Diamond | 54,17 % | 50,51 % |
| HMMT Feb 2025 | 52,92 % | 42,92 % |
| HMMT Feb 2026 | 31,82 % | 28,03 % |
| IMO-AnswerBench | 18,75 % | 15,25 % |
| Humanity's Last Exam | 5,89 % | 4,08 % |

Resultados con la biblioteca abierta frente a cerrada:

| Prueba | Biblioteca cerrada | Biblioteca abierta |
|---|---|---|
| SimpleQA (1.000 preguntas) | 30 aciertos | 601 aciertos |
| EngramBench (503 preguntas) | 12,1 % | 86,5 % |
| AA-Omniscience (200 preguntas) | 10,5 % | 28,0 % |
| tau2-bench (agente de soporte) | — | recompensa media 0,71 |

La model card advierte expresamente que la mayoria de las diferencias individuales del primer bloque caen dentro del ruido de muestreo, por lo que la lectura segura es que el entrenamiento con biblioteca no ha degradado el razonamiento. No se han publicado resultados de benchmarks en la informacion disponible para la variante FP8 especifica; los datos proceden de la version BF16.

## Requisitos de hardware

- VRAM para inferencia: los pesos FP8 ocupan 8,41 GB; con KV cache y overhead de servidor, se recomienda un minimo de 16 GB para contextos cortos y 24 GB o mas para contextos cercanos a 131.072 tokens.
- GPU recomendadas: A100 40/80 GB o H100 80 GB para la ventana completa; L40S y RTX 4090 (24 GB) para despliegues con ventana moderada; cualquier GPU con soporte FP8 nativo (H100, Ada Lovelace en adelante) es preferible para aprovechar la cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 / 3090 (24 GB) y en RTX 4080 (16 GB) con contextos reducidos. Para GPUs con menos de 16 GB la ruta recomendada por el autor es la build GGUF.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 131072`) y SGLang (`python -m sglang.launch_server ... --trust-remote-code`). La build GGUF cubre llama.cpp y Ollama. terrabeam se instala delante del servidor como proxy (puerto 8090) con `telebeam proxy --upstream http://127.0.0.1:8000`.
- Ecosistema y sistema operativo: Linux; en Windows se indica usar WSL 2.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Memoria adicional de la biblioteca: la biblioteca por defecto supone unos 6,6 GB descargados en el primer arranque; el pack de Wikipedia son 33,6 GB adicionales y antes hay que ocupar espacio en disco, no necesariamente en VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Moon-Beam-8B-A1B-FP8 | 7,89 B totales / ~1 B activos | 131.072 | MIT | vLLM, SGLang (FP8); GGUF disponble | Enfocado a respuesta con biblioteca recuperable |
| tablinum/Moon-Beam-8B-A1B (BF16) | 7,89 B totales / ~1 B activos | 131.072 | MIT | vLLM, SGLang | Mismo modelo sin cuantizar; ~16 GB de pesos |
| tablinum/Moon-Beam-8B-A1B-GGUF | 7,89 B totales / ~1 B activos | 131.072 | MIT | llama.cpp, Ollama | Ruta recomendada para uso en local |
| Ling-3.0-tiny (modelo base) | no disponible | no disponible | no disponible | no disponible | Referencia de comparacion en los benchmarks publicados |

No hay en la informacion proporcionada datos suficientes para comparar de forma numerica con MoE abiertos de otros autores (por ejemplo, familia Qwen-MoE o Mixtral); figuran como "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible. Al estar entrenado mayoritariamente en ingles, los sesgos culturales y linguisticos del corpus anglosajon son un riesgo razonable.
- Riesgo de alucinacion: sin la biblioteca abierta el rendimiento en SimpleQA cae a 30 aciertos de 1.000, por lo que el uso sin recuperacion se asemeja a un modelo de conocimiento muy limitado. Se debe integrar terrabeam o la herramienta de biblioteca si se esperan respuestas factuales.
- El modo de razonamiento esta activado por defecto y puede incrementar la longitud de las respuestas y la latencia; hay que desactivarlo explicitamente con `enable_thinking: false` cuando no se necesite.
- La decodificacion greedy puede provocar bucles de repeticion en razonamientos largos; la model card recomienda temperatura 1.0, top-p 0.95 y top-k 20.
- Contexto de 131.072 tokens: hacer uso real de esa ventana exige memoria adicional para el KV cache; en GPUs de 16 GB habra que limitar `--max-model-len`.
- Idioma: solo ingles declarado; el rendimiento en castellano no se ha evaluado.
- Licencia MIT: permite uso comercial y modificaciones, pero incluye `custom_code` (archivos remotos con `trust_remote_code`) que deben revisarse antes de desplegar en produccion.
- La variante FP8 no cuenta con benchmarks propios publicados en la informacion disponible; los resultados mostrados corresponden a BF16.
- La instalacion de terrabeam tal como se documenta se realiza mediante `curl ... | sh`; en entornos de produccion debe verificarse el script antes de ejecutarlo.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-FP8
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Pesos completos (BF16): https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Biblioteca de datos: https://huggingface.co/datasets/tablinum/tablinum-3
- Resultados detallados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Script de evaluacion: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/0.7.5
