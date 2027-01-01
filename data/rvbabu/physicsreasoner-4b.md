# rvbabu/PhysicsReasoner-4B

## Resumen

PhysicsReasoner-4B es un modelo de razonamiento fisico de 4.000 millones de parametros, desarrollado por el usuario rvbabu y obtenido mediante ajuste fino con aprendizaje por refuerzo (GRPO) sobre Qwen3.5-4B. Su proposito es resolver problemas de fisica de nivel preuniversitario: examenes de bachillerato tipo CBSE y pruebas competitivas estilo JEE Main. El modelo razona brevemente y devuelve la respuesta final dentro de `\boxed{}`.

La relevancia practica del modelo reside en su especializacion: en lugar de competir en capacidades generales, optimiza el formato de respuesta y la exactitud en calculos fisicos, con un consumo de tokens contenido (mediana de 390-530 tokens frente a los 2.048 permitidos). Los pesos publicados suman 4,66B de parametros porque el checkpoint conserva el codificador de imagen de Qwen3.5 (0,33B) y la capa de prediccion multi-token (0,12B), aunque el modelo de lenguaje en si tiene 4,2B y el codificador de imagen no fue entrenado ni probado.

El repo incluye pesos en bfloat16 (9,3 GB) con tokenizador y plantilla de chat, complementados por versiones GGUF cuantizadas (Q4_K_M de 2,74 GB) para portatiles, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con capa de prediccion multi-token y codificador de imagen heredado del base |
| Parametros totales | 4.659.865.088 (4,66B), de los cuales 4,2B son el modelo de lenguaje, 0,33B el codificador de imagen y 0,12B la capa MTP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor usado en los ejemplos de despliegue con `max_model_len`) |
| Tipos de cuantizacion | bfloat16 (repo principal); GGUF Q4_K_M y Q5_K_M en el repo GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16); GGUF en el repositorio PhysicsReasoner-4B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de la familia Qwen3.5 con capacidad multimodelo (image-text-to-text) heredada del base. El ajuste fino conserva toda la arquitectura original, incluyendo el codificador de imagen y la capa de prediccion multi-token, pero esos componentes no participaron en el entrenamiento ni se evaluaron: el modelo debe usarse solo con texto. El entrenamiento se realizo con aprendizaje por refuerzo mediante GRPO sobre problemas de fisica verificados automaticamente, usando como dataset TIGER-Lab/WebInstruct-verified. No se emplearon datos de entrenamiento de capacidad general.

La evaluacion se realizo con el modo de razonamiento limitado desactivado (`enable_thinking: false`), temperature 0.7, top-p 0.8 y un maximo de 2.048 tokens de respuesta, anadiendo a cada pregunta una instruccion que pide razonamiento breve y respuesta final en `\boxed{}`. La model card reporta que, sin entrenar, Qwen3.5-4B agota el presupuesto de 2.048 tokens en el 10-12 % de las respuestas a problemas JEE, mientras que el modelo ajustado casi nunca lo hace.

## Capacidades

- Generacion de texto y razonamiento fisico: resuelve problemas de mecanica, electricidad, optica, termodinamica, etc., con razonamiento breve y respuesta final en `\boxed{}`.
- Formato de respuesta controlado: distingue entre respuestas numericas con unidad, opciones de test (solo la letra) y expresiones de formulas.
- Razonamiento matematico y aritmetico: mejora sobre el base en GSM8K y MATH-500.
- Multilingual: solo ingles (`language: en`).
- Soporte multimodal: el codificador de imagen existe en el checkpoint pero no fue entrenado ni probado; la model card indica explicitamente "use it for text only".
- Modo de razonamiento: la plantilla de chat de Qwen3.5 admite etiquetas think, pero el modelo se entreno y evaluo con el modo de razonamiento desactivado (`enable_thinking: false`).
- Integracion con vLLM: compatible con servidor OpenAI y con `transformers`.
- No se documenta soporte de tool calling ni de uso como agente.

## Casos de uso

- Preparacion de examenes de fisica tipo CBSE Class 12 y JEE Main: el modelo esta afinado especificamente para este dominio y obtiene 94,5 % y 96,7 % de exactitud respectivamente, con respuestas breves (medias de 390-530 tokens).
- Generacion de soluciones de ejercicios del libro de NCERT: util para construir bancos de soluciones o para que un estudiante verifique su respuesta, gracias a la exactitud del formato `\boxed{}`.
- Tutorizacion automatizada con correccion de formato: el modelo expone la respuesta final de forma consistente dentro de `\boxed{}`, lo que facilita su extraccion y comparacion programatica en plataformas educativas.
- Generacion de problemas sinteticos y soluciones: el modelo rinde 98,7 % en un conjunto sintetico de estilo NCERT, por lo que puede usarse para evaluar la calidad de contenidos generados o como referencia en pipelines de creacion de problemas.
- Despliegue en portatiles para estudio personal: la variante GGUF Q4_K_M (2,74 GB) cabe en un portatil con 8 GB de memoria y corre a unos 42 tokens/s en un Apple M5, suficiente para sesiones interactivas.
- Evaluacion de modelos de fisica en investigacion: el repo documenta intervalos bootstrap al 95 % y un protocolo reproducible (temperature 0.7, top-p 0.8, 4 respuestas por pregunta), util como linea base en estudios de razonamiento fisico.
- Despliegue con servidor OpenAI-compatible: la model card incluye codigo de vLLM con `vllm serve rvbabu/PhysicsReasoner-4B`, lo que permite integrarlo en aplicaciones existentes con API estandar.

## Benchmarks y rendimiento

Resultados de fisica (porcentaje de respuestas correctas, con thinking off, temperature 0.7, top-p 0.8, hasta 2.048 tokens de respuesta, 4 respuestas por pregunta):

| Modelo | NCERT exercises (495) | CBSE Class 12 (222) | Synthetic NCERT-style (500) | JEE Main April 2026 (167) | JEE Main past papers (4.035) |
|---|---|---|---|---|---|
| Qwen3.5-4B sin entrenar | 88,6 | 89,9 | 93,1 | 87,9 | 84,5 |
| PhysicsReasoner-4B | 96,7 | 94,5 | 98,7 | 96,7 | 92,3 |

Capacidad general (full precision, prompts neutros, thinking off, temperature 0.7, top-p 0.8; entre parentesis, delta respecto al modelo base del mismo tamano; * = intervalo bootstrap al 95 % excluye cero):

| Benchmark | Qwen3.5-4B sin entrenar | PhysicsReasoner-4B | Qwen3.5-2B sin entrenar | PhysicsReasoner-2B |
|---|---|---|---|---|
| GSM8K (1.319) | 93,1 | 95,2 (+2,1*) | 79,8 | 89,2 (+9,3*) |
| MATH-500 | 88,7 | 94,2 (+5,5*) | 69,2 | 82,0 (+12,7*) |
| MMLU-Pro (1.400 preguntas) | 72,1 | 76,9 (+4,8*) | 50,0 | 60,9 (+10,8*) |
| IFEval (prompt-level, strict) | 82,6 | 82,0 (−0,6) | 68,6 | 63,6 (−5,0*) |

## Requisitos de hardware

- VRAM estimada en bfloat16: los pesos pesan 9,3 GB; junto con la cache KV y buffers de trabajo para una ventana de 8.192 tokens se necesita una GPU con al menos 16-24 GB de memoria.
- Version cuantizada GGUF Q4_K_M: 2,74 GB de archivo, aproximadamente 3,2 GB de memoria total con llama.cpp, cache y buffers para 8.192 tokens; Q5_K_M de la variante 2B ocupa 1,42 GB y unos 1,6 GB en memoria.
- GPU recomendadas: para la version bf16, GPUs de centro de datos como A100 o H100 (48-80 GB) dejan margen amplio; una RTX 4090 de 24 GB puede ejecutarla con contexto limitado. No se documentan requisitos oficiales por GPU.
- Cabe en GPU de consumo: la version bf16 en RTX 4090 (24 GB) o superiores; la version GGUF Q4_K_M cabe en portatiles con 8 GB o mas de memoria (la model card cita un Apple M5 con 16 GB).
- Opciones de despliegue: vLLM (probado con vLLM 0.24, compatiible con servidor OpenAI), transformers, llama.cpp y LM Studio para GGUF.
- Latencia y rendimiento: 42 tokens/s en un Apple M5 de 16 GB con Q4_K_M; 82 tokens/s para la variante 2B Q5_K_M. No se ofrecen cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fisica / razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhysicsReasoner-4B | 4,66B (4,2B LM) | 8.192 | 96,7 % NCERT; 96,7 % JEE Main 2026 | Apache 2.0 | HF (bf16 y GGUF) |
| Qwen3.5-4B (base) | 4B | 8.192 | 88,6 % NCERT; 87,9 % JEE Main 2026 | Apache 2.0 | HF |
| PhysicsReasoner-2B | 2B | 8.192 | 92,7 % NCERT; 83,1 % JEE Main 2026 | Apache 2.0 | HF (bf16 y GGUF) |

No se han identificado en la informacion disponible otros modelos comparables de fisica de nivel preuniversitario; las comparativas se limitan a la familia Qwen3.5 y a las variantes del propio autor.

## Limitaciones y advertencias

- Solo ingles: el soporte multilingue no existe y no se ha entrenado con otros idiomas.
- Codificador de imagen sin entrenar ni probar: la model card indica que debe usarse unicamente con texto.
- Modo de razonamiento desactivado: se entreno y evaluo con `enable_thinking: false`; el comportamiento con etiquetas think activadas no esta documentado.
- Datos de entrenamiento limitados a dominios de fisica: la mejora en capacidad general (GSM8K, MATH-500, MMLU-Pro) es una consecuencia de usar RL sobre problemas verificados de fisica, no de datos generales; IFEval incluso empeora ligeramente (−0,6).
- Riesgo de alucinacion en problemas fuera del dominio o de nivel superior al JEE: no hay datos sobre robustez fuera de los conjuntos de evaluacion.
- Presupuesto de tokens de respuesta: el modelo se evaluo con un maximo de 2.048 tokens; respuestas mas largas o contextos mayores pueden alterar el comportamiento.
- Benchmark de MMLU-Pro evaluado sobre una muestra de 1.400 preguntas, no el conjunto completo: los resultados son comparables al modelo base bajo el mismo protocolo, no necesariamente a cifras publicadas con otras configuraciones.
- Licencia Apache 2.0: permite uso comercial con las condiciones estandar del modelo base Qwen3.5-4B, del que hereda obligaciones segun la licencia original.
- Repositorio con 0 descargas y 0 likes a la fecha de la ficha: no hay evidencia de uso en produccion ni de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rvbabu/PhysicsReasoner-4B
- Variante GGUF: https://huggingface.co/rvbabu/PhysicsReasoner-4B-GGUF
- Variante 2B: https://huggingface.co/rvbabu/PhysicsReasoner-2B
- Variante 2B GGUF: https://huggingface.co/rvbabu/PhysicsReasoner-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/TIGER-Lab/WebInstruct-verified
- Paper, blog y demo: no disponible
