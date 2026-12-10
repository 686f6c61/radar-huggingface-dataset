# wozniakos10/Qwen3.5-4B-typed-decisions

## Resumen

Qwen3.5-4B-typed-decisions es un adaptador LoRA con cabeza de decisión entrenado por el usuario wozniakos10 sobre el modelo base unsloth/Qwen3.5-4B, empleando la librería Unsloth y el dataset LocalLLaMA/typed-decisions. No es un modelo generativo en el sentido habitual: en lugar de producir texto libre, responde a preguntas tipadas sobre una entrada y devuelve una distribución de probabilidad sobre las respuestas posibles en un único forward pass. Esto lo convierte en una pieza de infraestructura para sistemas que necesitan juicios estructurados y calibrados en lugar de generación abierta.

El modelo soporta tres tipos de pregunta: binaria (sí/no), de elección entre criterios nombrados y de puntuación sobre una escala ordenada. Las preguntas y los criterios se proporcionan en tiempo de inferencia, de modo que no hace falta reentrenar para añadir nuevas etiquetas. Está pensado para enrutamiento, triaje, etiquetado y filtrado, es decir, tareas donde el código consumidor necesita una probabilidad numérica y no una frase.

La relevancia actual reside en su enfoque: extraer decisiones estructuradas de un LLM de 4B parámetros mediante una cabeza de decisión dedicada, con licencia Apache 2.0 y un tamaño de repositorio de solo 0,3 GB al distribuirse como adaptadores. El modelo está entrenado únicamente en inglés y declara resultados de accuracy de 0,7725 sobre el split de test del benchmark typed-decisions.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Qwen3.5-4B) con adaptadores LoRA y cabeza de decisión; layout de decisión `clef` |
| Parametros totales | 4B en el modelo base; el repositorio contiene solo adaptadores LoRA y cabeza de decisión (0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | carga en 4 bits vía Unsloth (`load_in_4bit=True`); no se documentan otros formatos |
| Idiomas soportados | en (inglés); otros idiomas no probados |
| Licencia | apache-2.0 (heredada del modelo base; verificar términos del dataset) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA + cabeza de decisión) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-4B, un transformer decoder de 4B parámetros, y le añade adaptadores LoRA (r=16, alpha=16, dropout=0) junto con una cabeza de decisión específica. La cabeza tiene hidden_size 2560, anchura 512, 2 capas de routing, 4 capas, 8 cabezas de atención y feedforward de 2048. El layout de decisión es `clef`. El resultado es un modelo que, dada una entrada y un conjunto de preguntas tipadas, emite probabilidades por respuesta en un solo paso hacia delante, sin decodificación autoregresiva.

El entrenamiento se realizó con `DecisionTrainer` de Unsloth sobre el split `train`, configuración `all`, del dataset LocalLLaMA/typed-decisions, con 240 pasos, 1,71 épocas, learning rate de 2e-5 para los adaptadores LoRA y 1e-4 para la cabeza de decisión, scheduler coseno, 10 pasos de warmup, weight decay 0,01, batch size 2 por dispositivo, acumulación de gradiente 4, longitud máxima 2048 y semilla 3407. Parte de las filas de entrenamiento se reservó mediante `FastDecisionModel.split_holdout`. La pérdida final de entrenamiento fue 0,7875 y la pérdida en el conjunto reservado en la última evaluación fue 0,8747. No se menciona RLHF ni DPO, y las probabilidades de salida no han sido calibradas por temperatura.

## Capacidades

- Clasificación zero-shot con preguntas definidas en tiempo de inferencia: el usuario aporta instrucciones y criterios, sin reentrenamiento.
- Preguntas binarias (`noul`): probabilidad de que la respuesta sea sí.
- Preguntas de elección (`choice`): distribución de probabilidad entre opciones nombradas con criterios descriptivos.
- Preguntas de puntuación (`score`): distribución sobre niveles de una escala ordenada.
- Salida estructurada con probabilidades por respuesta, apta para consumo directo por código.
- Múltiples preguntas por entrada en una sola petición (el ejemplo de la model card evalúa tres preguntas simultáneamente).
- No genera texto libre: su función es emitir juicios probabilísticos, no respuestas redactadas.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar una consulta entrante entre equipos (facturación, técnico, ventas) con una probabilidad por equipo, usando preguntas de tipo `choice`; el sistema de ticketing puede asignar automáticamente cuando la probabilidad supera un umbral.
- Triaje de urgencia: aplicar una pregunta de tipo `score` sobre una escala ("no urgente", "pronto", "hoy") para priorizar la cola de atención; la distribución permite ordenar casos en lugar de usar una etiqueta rígida.
- Detección de intención de reembolso o cancelación: pregunta binaria `noul` sobre si el cliente solicita un reembolso, integrada en un flujo de atención al cliente para activar el protocolo correspondiente.
- Etiquetado y filtrado de contenido: clasificar documentos o mensajes según criterios definidos en inferencia (por ejemplo, categorías de moderación) sin reentrenar al cambiar las etiquetas.
- Enrutamiento en pipelines de agentes: usar las probabilidades como señal para decidir qué herramienta o subagente invoca un orquestador, aprovechando que la salida es numérica y consumible por código.
- Extracción de señales estructuradas en ETL: enriquecer registros con decisiones tipadas (categoría, urgencia, intención) en un paso de procesamiento por lotes, con la ventaja de que las preguntas se ajustan por configuración.
- Validación y control de calidad: comprobar si un texto cumple criterios definidos (por ejemplo, si una reseña contiene una queja) mediante preguntas binarias con umbral configurable.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` de la configuración `all` de LocalLLaMA/typed-decisions (400 casos, 2.000 decisiones). El modelo fue fine-tuneado sobre el split `train`, por lo que no son resultados zero-shot. Las métricas no están verificadas de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| Accuracy | 0,7725 |
| KL from gold | 0,0992 |
| Brier | 0,0543 |
| ECE (expected calibration error) | 0,1387 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 4B parámetros; en 4 bits (carga recomendada por la model card) se sitúa en torno a 2,5-3 GB de pesos, más overhead de activaciones y de la cabeza de decisión. En 16 bits (versión merged) se estima en torno a 8-9 GB solo para pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM para la versión 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); para la versión merged en 16 bits, 12-16 GB o más. En servidor, A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, en 4 bits cabe en GPUs de 8 GB o más; en 16 bits requiere 12 GB o más.
- Opciones de despliegue: la model card documenta el uso mediante Unsloth (`FastDecisionModel`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador con cabeza de decisión custom no es directamente compatible con servidores de inferencia estándar de texto.
- Latencia y throughput: no disponible en la información proporcionada. Al resolver todas las preguntas en un único forward pass, la latencia por petición debería ser menor que la de un modelo generativo equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base unsloth/Qwen3.5-4B es un transformer de 4B parámetros bajo licencia Apache 2.0, pero no es un modelo de decisión tipada y no se han aportado métricas comparables sobre typed-decisions. La comparativa con alternativas de la misma categoría (modelos de clasificación zero-shot o cabezas de decisión) queda como no disponible.

## Limitaciones y advertencias

- Las probabilidades no están calibradas por temperatura; el ECE de 0,1387 indica desviación entre confianza y acierto, por lo que hay que validar umbrales sobre datos propios antes de confiar en ellos.
- Entrenado solo con datos en inglés; el comportamiento en otros idiomas no está probado.
- Las entradas de más de 2048 tokens quedan fuera del rango de entrenamiento.
- Las salidas son juicios, no hechos; el autor recomienda mantener supervisión humana en decisiones de alto riesgo.
- Los resultados de benchmark son declarados por el autor y no verificados de forma independiente; además, el modelo se entrenó sobre el split `train` del mismo dataset, por lo que no son zero-shot.
- La licencia Apache 2.0 se hereda del modelo base, pero el autor advierte de verificar los términos de LocalLLaMA/typed-decisions antes de un uso comercial.
- El repositorio contiene solo adaptadores y cabeza de decisión; requiere cargar el modelo base y usar la API de Unsloth, lo que limita la portabilidad a otros stacks de inferencia.
- No es un modelo generativo: no sirve para producir texto libre, resúmenes ni diálogo abierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wozniakos10/Qwen3.5-4B-typed-decisions
- Versión merged en 16 bits: https://huggingface.co/wozniakos10/Qwen3.5-4B-typed-decisions-merged
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Predicciones de evaluación: https://huggingface.co/wozniakos10/Qwen3.5-4B-typed-decisions/blob/main/eval_predictions.jsonl
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Guía de Unsloth para entrenar modelos de decisión: https://unsloth.ai/docs/basics/train-your-own-decision-model-with-unsloth
