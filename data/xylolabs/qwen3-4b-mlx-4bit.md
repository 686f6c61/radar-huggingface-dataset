# Xylolabs/Qwen3-4B-MLX-4bit

## Resumen

Qwen3-4B-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen/Qwen3-4B, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple, lo que permite ejecutar el modelo sobre silicio de Apple (M1/M2/M3/M4) con memoria unificada. El modelo base, Qwen3-4B, es un transformer denso de aproximadamente 4.022 millones de parametros desarrollado por el equipo Qwen de Alibaba, orientado a generacion de texto, razonamiento, codigo y conversacion multilingue.

La relevancia de esta variante concreta es practica: reduce el peso de los pesos a 2,32 GB en formato safetensors, lo que hace viable la inferencia local en equipos de sobremesa y portatiles con Apple Silicon sin necesidad de GPU dedicada. La model card reporta metricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite evaluar la perdida de calidad introducida por la cuantizacion.

El modelo conserva la licencia Apache 2.0 del modelo base y mantiene el modo de razonamiento (thinking) activado por defecto, con la posibilidad de desactivarlo mediante configuracion de la plantilla de chat. La ventana de contexto indicada en la model card es de 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado a 4 bits para MLX |
| Parametros totales | 4.022.468.096 (aprox. 4,02 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun model card) |
| Tipos de cuantizacion | 4 bits (esta variante); el autor publica tambien 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer denso de la familia Qwen3. Esta variante concreta no reentrena el modelo: aplica cuantizacion de 4 bits sobre los pesos originales y los empaqueta en el formato que consume la libreria mlx-lm. La model card no detalla el algoritmo exacto de cuantizacion mas alla de la referencia al repositorio tensix-bfp-gptq del autor, y no proporciona informacion sobre el dataset de calibracion ni sobre el numero de tokens de entrenamiento del modelo base.

La model card si documenta el impacto de la cuantizacion mediante tres conjuntos de evaluacion (WikiText-2, chat y held-out), comparando la divergencia KL y el acuerdo top-1 frente a la referencia BF16. Segun esos datos, la version 4-bit obtiene una KL de 0,060429 en WikiText-2 y un acuerdo top-1 del 89,18%, con valores similares en chat (KL 0,047676, top-1 92,04%) y held-out (KL 0,067858, top-1 88,93%). El autor indica que el 2026-12-01 sustituyo los pesos de 4 bits, mejorando la KL de WikiText-2 de 0,113809 a 0,060429.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat compatible con mlx-lm.
- Modo de razonamiento (thinking) activado por defecto; puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` para respuestas directas.
- Generacion de codigo y matematicas, heredadas de las capacidades del modelo base Qwen3-4B.
- Soporte multilingue heredado del modelo base (la model card no detalla la lista de idiomas).
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de CUDA.
- Compatibilidad con las herramientas de mlx-lm (`mlx_lm.generate`, `mlx_lm.chat`).

## Casos de uso

- Prototipado local en equipos Apple: desarrolladores que quieran probar un modelo de 4B con razonamiento sin GPU dedicada pueden ejecutarlo con `mlx_lm.chat` sobre un Mac con memoria unificada, gracias a los 2,32 GB de pesos.
- Asistentes de codigo en el portatil: el modelo puede integrarse en editores o scripts locales para autocompletado y explicacion de fragmentos, con la ventaja de no enviar codigo a servicios externos.
- Procesamiento de documentos de longitud media: la ventana de 32K tokens permite resumir o extraer informacion de contratos, articulos o informes sin trocear en exceso.
- Chat de soporte interno: conversaciones multi-turno con contexto largo para bases de conocimiento internas, ejecutadas en hardware de sobremesa.
- Educacion y experimentacion: analisis del efecto de la cuantizacion comparando las variantes 3/4/6/8 bits del mismo autor con las metricas KL y top-1 publicadas.
- Pipelines de evaluacion reproducibles: servir como referencia cuantizada para comparar fidelidad frente a BF16 en tareas de generacion y chat.
- Inferencia offline en entornos sin conectividad: al ejecutarse localmente con MLX, el modelo es adecuado para escenarios con requisitos de privacidad o sin acceso a red.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval) frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 2,32 GB | 0,060429 | 89,18% | 0,047676 | 92,04% | 0,067858 | 88,93% |
| MLX 8-bit | 4,274 GB | 0,001937 | 97,88% | 0,001214 | 98,56% | 0,001736 | 97,89% |
| MLX 6-bit | 3,366 GB | 0,004043 | 97,16% | no disponible | no disponible | 0,003486 | 97,42% |
| MLX 3-bit | 2,039 GB | 0,157093 | 84,89% | no disponible | no disponible | 0,138248 | 85,34% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 2,32 GB; con overhead de inferencia y cache KV para 32K tokens conviene disponer de al menos 8-16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada (la model card menciona configuraciones de 128, 256 y 512 GB, aunque el modelo cabe en equipos mucho mas modestos).
- Cabe en GPU consumer: si, en equipos Apple Silicon de gama consumer (M1/M2/M3/M4 con 16 GB o mas). No esta pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.chat`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-4bit | 4,02B | 32K | 4 bits MLX | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3-4B-MLX-8bit | 4,02B | 32K | 8 bits MLX | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3-4B-MLX-3bit | 4,02B | 32K | 3 bits MLX | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-4B (base) | 4,02B | 32K | BF16 | Apache 2.0 | Hugging Face |

Las variantes 3, 6 y 8 bits del mismo autor permiten ajustar el compromiso entre tamano y fidelidad: la 4-bit ofrece un equilibrio razonable (top-1 en torno al 89-92%), mientras que la 8-bit casi iguala la referencia BF16 (top-1 superior al 97%) a costa de duplicar el tamano. No se dispone de datos de benchmarks de tareas para comparar con otros modelos de tamano similar.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad medible: acuerdo top-1 de aproximadamente 89-92% frente a BF16, con divergencia KL no nula.
- El modelo esta empaquetado exclusivamente para MLX; no es directamente utilizable en entornos CUDA, vLLM o llama.cpp sin conversion adicional.
- La model card no detalla sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos de 4B, especialmente en tareas de conocimiento factual y razonamiento de varios pasos.
- La lista de idiomas soportados no se especifica en la informacion disponible; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- El modo de razonamiento activado por defecto incrementa la latencia y el consumo de tokens; para respuestas rapidas debe desactivarse explicitamente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio y la licencia del modelo base.
- El repositorio tiene muy pocas descargas (121) y cero likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
