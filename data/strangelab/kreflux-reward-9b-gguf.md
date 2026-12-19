# strangelab/Kreflux-Reward-9B-GGUF

## Resumen

Kreflux-Reward-9B-GGUF es la version cuantizada en formato GGUF del modelo de recompensa Kreflux-Reward-9B, publicado por el usuario strangelab a partir del modelo base de Kreflux-AI. Se trata de un reward model de 9B parametros (7.936.688.640 pesos en los metadatos del Hub) disenado para puntuar pares de respuestas a una misma pregunta y determinar cual es preferible, lo que lo hace util para reranking de respuestas generadas y para filtrar pares de entrenamiento DPO/RLHF.

El modelo se distribuye como un unico fichero Q8_0 de 8,45 GB para su uso en llama.cpp mediante la API de embeddings, y esta pensado para ejecutarse en local. Su relevancia practica radica en que permite reproducir en hardware de consumo decisiones de filtrado de un reward model BF16 de 15,87 GB con una tasa de coincidencia del 96,9% a un cutoff de 0,5 (62 de 64) y del 98,4% a 1,0 (63 de 64), segun los datos declarados por el autor.

La arquitectura subyacente es de tipo transformer con etiquetas think (el tokenizador upstream renderiza con `enable_thinking=False`), etiquetada con el tag `qwen3_5`, aunque la model card no detalla la arquitectura del modelo base. El pipeline declarado es `text-classification` y el idioma soportado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `qwen3_5`; detalles no disponibles) |
| Parametros totales | 7.936.688.640 (7,94 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 1024`) |
| Tipos de cuantizacion | Q8_0 (GGUF); el modelo base admite BF16; existe variante MLX 4-bit de terceros |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo es un reward model derivado de Kreflux-AI/Kreflux-Reward-9B, cuantizado a Q8_0 por strangelab. La model card no documenta la arquitectura interna del modelo base, su numero de capas, dimensiones de atencion ni la composicion del dataset de entrenamiento. Los tags indican relacion con DPO y RLHF (`dpo`, `rlhf`, `reward-model`, `preference-ranking`), lo que sugiere que el modelo base fue entrenado con objetivos de preferencia, pero no se aportan detalles sobre el numero de tokens de entrenamiento ni sobre si se uso RLHF adicional, DPO o ambos.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en la cuantizacion y su validacion empírica. El autor evalua el impacto de la cuantizacion Q8_0 frente al BF16 original sobre RewardBench 2 (64 prompts en ingles, 48 preferencias humanas y 16 pares con dos respuestas aceptadas), midiendo coincidencia de decisiones a dos cutoffs (0,5 y 1,0) y la magnitud de la brecha entre respuestas aceptadas. Un hallazgo relevante es que la normalizacion por defecto de llama.cpp degrada gravemente el modelo (25 aciertos sobre 48 frente a 40 con puntuacion raw), por lo que el autor recomienda explicitamente `--embd-normalize -1`. El ejemplo de uso emplea el formato de chat con delimitadores `<|im_start|>`/`<|im_end|>`, bloque de razonamiento vacio y salto de linea final.

## Capacidades

- Puntuacion escalar de pares de respuestas: dado un prompt de usuario y una respuesta de asistente, devuelve un unico numero (score) mediante el endpoint `/embedding` de llama.cpp.
- Reranking de respuestas generadas: comparar dos candidatas a la misma pregunta y seleccionar la de mayor puntuacion.
- Filtrado de pares DPO/RLHF: descartar pares ambiguos o con brecha insuficiente antes de entrenar.
- Clasificacion de preferencias: pipeline declarado `text-classification`, con evaluacion sobre RewardBench 2.
- Procesamiento en local: disenado para ejecutarse con llama.cpp b13521 o superior, sin dependencias de API externa.
- Soporte de formato conversacional de chat: requiere los delimitadores `<|im_start|>`/`<|im_end|>`, bloque de razonamiento vacio y salto de linea final.
- Capacidades multilingues: limitadas a ingles segun los metadatos.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un scorer escalar, y la model card indica que la generacion de chat y otras APIs de embeddings no estan verificadas.

## Casos de uso

- Reranking de respuestas en pipelines RAG: tras generar varias respuestas candidatas con un LLM, puntuar cada par (pregunta, respuesta) con el endpoint `/embedding` y ordenar por score descendente; el modelo es adecuado porque devuelve un escalar comparable dentro de la misma pregunta.
- Filtrado de datasets DPO antes de entrenar: para cada par (chosen, rejected), calcular la diferencia de scores y descartar pares con brecha inferior a un cutoff (por ejemplo, 1,0); el autor advierte que conviene revisar manualmente los pares ambiguos.
- Evaluacion offline de calidad de respuestas: integrar el scorer en un harness de evaluacion que compare checkpoints de un LLM generador sobre un conjunto fijo de prompts, usando la puntuacion como proxy de preferencia humana.
- Control de calidad en generacion de codigo: el ejemplo de la model card muestra como distinguir una respuesta que muta la lista original (`values.sort()`) de una que devuelve una copia ordenada (`sorted(values)`), util para filtrar respuestas de asistentes de programacion.
- Seleccion de mejor de N (best-of-N) en produccion: generar N respuestas con un modelo pequeno y usar el reward model para elegir la mejor, reduciendo coste frente a usar un modelo generador mas grande.
- Investigacion en alineacion: reproducir decisiones de un reward model BF16 en una maquina sin GPU de gran memoria, gracias a la coincidencia del 96,9-98,4% declarada.
- Validacion de cuantizaciones: usar el modelo como referencia para medir el impacto de distintas cuantizaciones (Q8, MLX 4-bit) sobre la calidad de ranking de preferencias.

## Benchmarks y rendimiento

Datos declarados por el autor sobre RewardBench 2 (muestra corta en ingles, 64 prompts; 48 preferencias humanas y 16 pares con dos respuestas aceptadas). No verificados de forma independiente.

| Scorer | Peso (GB) | Coincidencias a 0,5 / 64 | Coincidencias a 1,0 / 64 | Respuesta preferida / 48 | Brecha >= 1 en pares aceptados / 16 |
|---|---:|---:|---:|---:|---:|
| BF16 original | 15,87 | 64 | 64 | 41 | 9 |
| Q8 raw | 8,45 | 62 | 63 | 40 | 9 |
| Q8 normalizacion por defecto | 8,45 | 30 | 36 | 25 | 0 |
| MLX 4-bit | 4,47 | 55 | 56 | 40 | 9 |

Observaciones del autor: la cuantizacion Q8 reduce el tamano un 46,8% frente al BF16 y reproduce 62 de 64 decisiones a cutoff 0,5 y 63 de 64 a cutoff 1,0. La normalizacion por defecto de llama.cpp produce 33 empates exactos en esta muestra y reduce las respuestas preferidas acertadas de 40 a 25, por lo que debe usarse `--embd-normalize -1`. La variante MLX 4-bit de DeepFind-AI es la opcion mas pequena para Apple Silicon, con 55/64 y 56/64 coincidencias.

## Requisitos de hardware

- VRAM estimada: 8,45 GB para el fichero Q8_0 en pesos; con overhead de contexto (el ejemplo usa `-c 1024`) se recomienda disponer de 9-10 GB de VRAM o memoria unificada.
- GPU recomendadas: cualquier GPU con 10 GB o mas de VRAM (RTX 3080 10 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100). En Apple Silicon, la variante MLX 4-bit de 4,47 GB permite ejecucion en equipos con 8 GB de memoria unificada.
- Cabe en GPU de consumo: si, en RTX 3080/4070 o superiores con 10 GB o mas; en GPUs de 8 GB solo con cuantizaciones menores no publicadas en este repositorio.
- Opciones de despliegue: llama.cpp b13521 o superior mediante `llama-server` con `--embedding` y `--embd-normalize -1`; MLX para Apple Silicon con la variante de DeepFind-AI. No se documenta soporte para vLLM, TGI, Ollama ni transformers.
- Latencia y throughput: no disponibles. El modelo es un scorer escalar de una sola pasada por par (pregunta, respuesta), por lo que la latencia por par es baja en relacion con un modelo generador del mismo tamano, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RewardBench 2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kreflux-Reward-9B-GGUF Q8 (este) | 7,94 B | no disponible | 62/64 a 0,5; 63/64 a 1,0 (declarado) | Apache 2.0 | GGUF en Hugging Face |
| Kreflux-Reward-9B BF16 (base) | 7,94 B | no disponible | 64/64 (referencia) | Apache 2.0 | safetensors en Hugging Face |
| Kreflux-Reward-9B-MLX-4bit (DeepFind-AI) | 7,94 B | no disponible | 55/64 a 0,5; 56/64 a 1,0 (declarado) | Apache 2.0 | MLX en Hugging Face |

No se dispone de datos en la informacion proporcionada sobre otros reward models comparables (por ejemplo, de la familia RewardBench o Skywork-Reward) para ampliar la comparativa.

## Limitaciones y advertencias

- Solo ingles: los metadatos declaran `language: en`; el rendimiento en otros idiomas no esta evaluado.
- Scorer escalar, no generador: no produce texto, no soporta tool calling ni agentes; la generacion de chat y otras APIs de embeddings no estan verificadas.
- Los scores solo son comparables dentro de la misma pregunta: el autor advierte explicitamente que no deben compararse puntuaciones entre preguntas distintas.
- Sensibilidad a la normalizacion: con la normalizacion por defecto de llama.cpp el modelo produce empates y pierde precision (25/48 frente a 40/48); es obligatorio usar `--embd-normalize -1`.
- Brecha entre respuestas aceptadas: en 9 de 16 pares con dos respuestas aceptadas la diferencia de score es de al menos 1,0, lo que puede llevar a descartar pares validos si se usa un cutoff alto sin revision manual.
- Evaluacion limitada: los benchmarks declarados se basan en 64 prompts cortos en ingles y no han sido verificados de forma independiente.
- Formato de entrada estricto: requiere los delimitadores de chat, el bloque de razonamiento vacio y el salto de linea final; un formato incorrecto puede degradar la puntuacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base.
- Riesgo de sesgo y alucinacion: no se documentan analisis de sesgo; al ser un modelo de preferencias entrenado sobre datos no descritos, puede heredar sesgos de esos datos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/strangelab/Kreflux-Reward-9B-GGUF
- Modelo base: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B
- Revision del modelo base citada: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B/tree/3db13fcfcfdffdd976aaa961b08ff4dae4b16372
- Variante MLX 4-bit de DeepFind-AI: https://huggingface.co/DeepFind-AI/Kreflux-Reward-9B-MLX-4bit/tree/92b68d14b94f4863a7f2b3ca907b0e27fde42254
- Release de llama.cpp b13521: https://github.com/ggml-org/llama.cpp/releases/tag/b13521
- Dataset RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2
