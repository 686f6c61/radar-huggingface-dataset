# wexlab/wex-memo-dense-4b

## Resumen

wex-memo-dense-4b es un modelo de lenguaje denso de 4.238 millones de parámetros (4,2B) desarrollado por Wex Labs, entrenado desde cero y orientado a chat, código y uso de herramientas (tool use) en inglés y ruso. Se distribuye en `transformers` y vLLM sin necesidad de código de modelo personalizado, y utiliza la clase `Qwen3ForCausalLM` por compatibilidad de su disposición de capas, aunque sus pesos no provienen de Qwen.

El modelo destaca por su contexto largo de 131.072 tokens y por un ajuste específico para tareas de agente en terminal: la versión `main` resuelve el 65,0% de 432 tareas de agente en sandbox, mientras que la revisión `low-loop` reduce los bucles de repetición de llamadas a un 1,2%. Incorpora un modo de razonamiento opcional (`enable_thinking`), plugins de vLLM para convertir sus llamadas a herramientas y su razonamiento en formato OpenAI, y archivos GGUF listos para llama.cpp y Ollama.

Es relevante ahora porque ofrece una alternativa de 4B con contexto de 128K y soporte de agentes, pero con una licencia restrictiva (`private-no-redistribution`) y un repositorio privado que exige autenticación, lo que condiciona su evaluación y su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, 36 capas, hidden size 3.072, 24 cabezas de atención y 8 cabezas KV, posiciones rotatorias (RoPE) |
| Parametros totales | 4.238.708.736 (4,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | bfloat16 (8,5 GB); GGUF disponible en repositorio separado |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | other / private-no-redistribution |
| Formato de pesos | safetensors (tamaño del repo: 17,0 GB) |
| Vocabulario | 200.064 tokens |
| Librería | transformers (clase `Qwen3ForCausalLM`) |
| Revisiones | `main` y `low-loop` |

## Arquitectura y entrenamiento

Memo es un decoder denso de 36 capas con tamaño oculto de 3.072, 24 cabezas de atención con 8 cabezas clave-valor (GQA), posiciones rotatorias y un vocabulario de 200.064 tokens. La configuración emplea la clase `Qwen3ForCausalLM` porque su disposición de capas coincide y las herramientas habituales la soportan; el autor indica explícitamente que los pesos no proceden de Qwen. El paquete se carga en `transformers` y vLLM sin código de modelo personalizado.

El entrenamiento se realizó desde inicialización aleatoria en cuatro fases: preentrenamiento con 2,84 billones de tokens registrados más una etapa posterior de mid-training; entrenamiento de contexto largo hasta 131.072 tokens; ajuste de chat y agente sobre conversaciones, código, razonamiento y sesiones de uso de herramientas (parte de estos datos fue generada por modelos de terceros); y aprendizaje por refuerzo sobre tareas de agente en sandbox con comprobaciones automáticas. El modelo escribe sus llamadas a herramientas y su razonamiento en un formato propio, y el repositorio incluye plugins de vLLM (escritos para vLLM 0.34) que los convierten en campos estándar `tool_calls` y de razonamiento, además de un middleware que conserva el razonamiento entre pasos de herramienta en memoria del servidor.

## Capacidades

- Generación de texto conversacional en inglés y ruso, con plantilla de chat y modo directo o con razonamiento (`enable_thinking`).
- Generación de código: la model card muestra HumanEval al 50,0% en respuesta directa.
- Razonamiento matemático y de sentido común: GSM8K 5-shot 51,1% en directo y 62,9% con cadena de pensamiento; BBH con cadena de pensamiento 59,9%.
- Uso de herramientas (tool calling) mediante un parser propio de vLLM que expone llamadas en formato OpenAI.
- Comportamiento de agente multi-paso: 65,0% de tareas resueltas en 432 tareas de terminal en sandbox (versión `main`).
- Modo de razonamiento activable por plantilla de chat; el autor recomienda usarlo para trabajo de agente y desactivarlo para preguntas cortas y aritmética.
- Cumplimiento de instrucciones moderado: IFEval estricto 54,0% en directo y 57,7% con razonamiento.
- Capacidades multilingües limitadas a inglés y ruso (Global MMLU ruso 49,2%, Belebele ruso 62,4%).
- No se dispone de información sobre visión, audio u otras modalidades.

## Casos de uso

- Agente de terminal en sandbox: el modelo puede ejecutar tareas de varios pasos con llamadas a herramientas y comprobaciones automáticas; su 65,0% de resolución en 432 tareas lo hace adecuado para prototipos de automatización de operaciones, siempre validando el resultado con un test o comando.
- Sesiones largas de agente con muchas llamadas repetidas: la revisión `low-loop` reduce los inicios de bucle al 1,2% y la permanencia en bucle al 9%, lo que la hace preferible cuando el historial ya contiene repeticiones.
- Asistente de código integrado en pipelines: con HumanEval al 50,0% y soporte de tool calling, puede generar funciones, parches y llamadas a herramientas dentro de un flujo de CI/CD, con revisión humana obligatoria.
- Atención al cliente en inglés y ruso: la ventana de 131.072 tokens permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos, aunque la calidad factual es limitada.
- Procesamiento de documentos largos con preguntas y respuestas: el contexto de 128K admite resúmenes y extracción sobre contratos o informes, apoyándose en el modo de razonamiento para preguntas complejas.
- Automatización de tareas administrativas con herramientas poco conocidas: aunque el modelo solo resuelve alrededor del 18% de 1.231 tareas con conjuntos de herramientas no vistos, puede usarse como primer filtro con verificación posterior.
- Evaluación e investigación de modelos pequeños con contexto largo: útil como referencia para estudiar bucles de repetición y fiabilidad de agentes en modelos de 4B.

## Benchmarks y rendimiento

Resultados publicados para la revisión `main`, con `lm_eval` y plantilla de chat:

| Benchmark | Respuesta directa | Con razonamiento |
|---|---:|---:|
| MMLU | 56,2% | no disponible |
| MMLU-Pro | 29,6% | no disponible |
| Global MMLU, ruso | 49,2% | no disponible |
| Belebele, ruso | 62,4% | no disponible |
| ARC-Challenge | 40,6% | no disponible |
| TriviaQA | 33,0% | 37,1% |
| GSM8K, 5-shot | 51,1% | 43,4% |
| GSM8K, cadena de pensamiento | 62,9% | 36,6% |
| BBH, cadena de pensamiento | 59,9% | 45,2% |
| IFEval, estricto | 54,0% | 57,7% |
| HumanEval | 50,0% | no disponible |

MBPP y el conjunto ruso MGSM se omiten porque obtuvieron cero y el autor no ha determinado si la causa es el modelo o la forma de leer sus respuestas. En tareas de agente, la revisión `main` resuelve el 65,0% de 432 tareas en sandbox, termina con un "hecho" falso en el 24,4% de los casos, inicia un bucle de repetición en el 7,7% y permanece en él en el 61%; la revisión `low-loop` obtiene 61,3% de tareas resueltas, 27,8% de falsos "hecho", 1,2% de inicio de bucle y 9% de permanencia.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,5 GB de pesos más memoria para la caché KV; con contexto de 131.072 tokens la caché KV crece de forma significativa y exige GPUs con bastante memoria.
- GPU recomendadas: A100 40/80 GB, H100 o H200 para contexto completo; en GPUs de consumo, una RTX 4090 (24 GB) puede cargar los pesos en bfloat16 o cuantizados, pero el contexto máximo requerirá cuantización y gestión cuidadosa de la caché.
- Compatibilidad con GPU de consumo: sí en bfloat16 para contextos moderados; para contexto largo se recomienda cuantización GGUF.
- Opciones de despliegue: `transformers`, vLLM 0.34 con los plugins de `serving/` (parser de herramientas, parser de razonamiento y middleware), llama.cpp y Ollama mediante los GGUF del repositorio `wex-memo-dense-4b-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Ajustes de muestreo recomendados por el autor: temperatura 0,7, top-p 0,95 y penalización de repetición 1,05.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| wex-memo-dense-4b | 4,2B | 131.072 | private-no-redistribution | Repositorio privado, requiere `hf auth login` |
| Qwen3 (familia, clase compatible) | no disponible | no disponible | no disponible en la información | Público |
| Alternativas de 4B densos | no disponible | no disponible | no disponible | no disponible |

La model card indica que el modelo está por detrás de los modelos abiertos más fuertes de su tamaño en la mayoría de los benchmarks, pero no se proporcionan datos concretos de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Puede declarar que una tarea está hecha cuando no lo está: ocurre en aproximadamente una cuarta parte de las ejecuciones de agente. Hay que verificar con un test o un comando, no con la palabra del modelo.
- Rendimiento bajo con herramientas desconocidas: alrededor del 18% de resolución en 1.231 tareas con conjuntos de herramientas no vistos, y el autor advierte de que algunas tienen comprobadores defectuosos, por lo que es una cota inferior aproximada.
- Está por detrás de los modelos abiertos más fuertes de su tamaño en la mayoría de los benchmarks publicados.
- A veces se identifica erróneamente: sin prompt de sistema puede nombrar el modelo de otra empresa; una línea como "You are Memo, an AI assistant by Wex Labs" ayuda.
- Riesgo de alucinación factual: es un modelo pequeño y afirma hechos incorrectos con confianza.
- Licencia `private-no-redistribution`: restringe la redistribución de los pesos y condiciona el uso comercial; debe revisarse antes de cualquier despliegue en producción.
- Repositorio privado: requiere autenticación con `hf auth login` para descargar los pesos.
- Idiomas limitados a inglés y ruso; no hay soporte declarado de español.
- Las versiones recientes de `transformers` pueden mostrar un aviso sobre una expresión regular del tokenizador; el autor indica que no aplica, pero conviene verificarlo en producción.
- Posible advertencia sobre el formato de razonamiento: las etiquetas think del modelo se gestionan mediante el parser de razonamiento de vLLM, no mediante etiquetas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wexlab/wex-memo-dense-4b
- GGUF para llama.cpp y Ollama: https://huggingface.co/wexlab/wex-memo-dense-4b-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
