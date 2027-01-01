# rvbabu/PhysicsReasoner-2B

## Resumen

PhysicsReasoner-2B es un modelo de razonamiento fisico de aproximadamente 2.274 millones de parametros, obtenido mediante ajuste fino de Qwen/Qwen3.5-2B. Lo desarrolla el usuario rvbabu y esta publicado en Hugging Face bajo licencia Apache 2.0. El modelo resuelve problemas de fisica de nivel escolar y de examenes competitivos de estilo indio (CBSE Class 10-12 y JEE Main) generando un razonamiento breve que termina con la respuesta final dentro de `\boxed{}`.

El entrenamiento combina aprendizaje por refuerzo con verificacion automatica de problemas de fisica (GRPO) y destilacion desde un modelo de mayor tamano, partiendo del dataset TIGER-Lab/WebInstruct-verified. Conserva la arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`) en bfloat16 (4,5 GB de pesos) y mantiene el codificador de imagen del modelo base, aunque este no fue entrenado ni probado. Solo se recomienda su uso para texto.

El modelo se ha entrenado y evaluado con el modo de razonamiento desactivado (`enable_thinking: false`) y una instruccion especifica que pide la respuesta final en `\boxed{}`. Frente al Qwen3.5-2B sin entrenar, mejora de forma notable la precision en fisica (por ejemplo, de 57,9% a 83,1% en JEE Main April 2026) y tambien en razonamiento matematico general (MATH-500 de 69,2 a 82,0), a costa de una perdida de 5 puntos en IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`Qwen3_5ForConditionalGeneration`), transformer con codificador de imagen del modelo base |
| Parametros totales | 2.274.069.824 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos usan `max_model_len=8192` |
| Tipos de cuantizacion | bfloat16 en este repo; GGUF con Q5_K_M (5 bits) en PhysicsReasoner-2B-GGUF; se mencionan otras cuantizaciones para el 4B (Q4_K_M) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 4,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B y conserva la arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`), incluido el codificador de imagen del modelo base, que no se entreno ni se probo en este ajuste. El entrenamiento combino aprendizaje por refuerzo con verificacion automatica de problemas de fisica (GRPO) y destilacion desde un modelo mas grande, usando TIGER-Lab/WebInstruct-verified como dataset. No consta que se haya usado RLHF o DPO.

El modelo esta disenado para razonar brevemente y cerrar la respuesta con `\boxed{}`, con el modo de razonamiento desactivado (`enable_thinking: false`). La model card no detalla numero de tokens de entrenamiento, composicion exacta del dataset ni parametros del proceso de RL.

## Capacidades

- Generacion de texto y razonamiento fisico con verificacion automatica de respuestas.
- Resolucion de problemas numericos con unidades, preguntas de opcion multiple y respuestas en forma de formula (segun la instruccion de formateo).
- Razonamiento matematico general (mejora en GSM8K y MATH-500 frente al base).
- Capacidad de vision teoricamente presente por el codificador del modelo base, pero no entrenada ni probada; no debe usarse para imagen.
- Idiomas: solo ingles.
- No se documentan tool calling, function calling ni agentes multi-paso.
- Modo de razonamiento configurable mediante `enable_thinking` en la plantilla de chat (entrenado y evaluado con `false`).

## Casos de uso

- Preparacion de examenes escolares (CBSE Class 10-12): el modelo resuelve ejercicios de fisica con razonamiento breve y respuesta final en `\boxed{}`, lo que facilita su correccion automatizada en banca de ejercicios.
- Practica de examenes competitivos (JEE Main): genera soluciones paso a paso con formatos de respuesta consistentes para preguntas numericas y de opcion multiple, con una precision del 83% en JEE Main April 2026.
- Generacion sintetica de problemas resueltos: a partir de enunciados de fisica, produce soluciones verificables que pueden filtrarse con comprobaciones simbolicas o numericas.
- Tutorias en linea: integrado en un chat educativo donde el estudiante formula una duda y obtiene un razonamiento corto y una respuesta final con unidad, facil de verificar.
- Despliegue en portatiles: la variante GGUF Q5_K_M (1,42 GB, ~1,6 GB de memoria con contexto de 8.192 tokens, 82 tokens/s en Apple M5) permite ejecutar el modelo con llama.cpp o LM Studio sin GPU.
- Servicio de inferencia en GPU: con vLLM 0.24 se puede servir una API compatible con OpenAI (`vllm serve rvbabu/PhysicsReasoner-2B --max-model-len 8192`) para evaluacion masiva de bancos de problemas.
- Generacion de bancos de datos para entrenamiento: como modelo maestro de respuestas verificadas en entornos de RL con verificacion automatica.

## Benchmarks y rendimiento

Resultados en porcentaje de respuestas correctas, con razonamiento desactivado, temperatura 0,7, top-p 0,8, hasta 2.048 tokens por respuesta y 4 respuestas por pregunta:

| Modelo | NCERT exercises (495) | CBSE Class 12 (222) | Synthetic NCERT-style (500) | JEE Main April 2026 (167) | JEE Main past papers (4.035) |
|---|---|---|---|---|---|
| Qwen3.5-2B, sin entrenar | 71,4 | 74,4 | 74,6 | 57,9 | 59,5 |
| PhysicsReasoner-2B | 89,2 | 92,7 | 95,2 | 83,1 | 83,9 |

Capacidad general (precision completa, prompts neutros, razonamiento desactivado, temperatura 0,7, top-p 0,8):

| Benchmark | Qwen3.5-2B, sin entrenar | PhysicsReasoner-2B |
|---|---|---|
| GSM8K (1.319) | 79,8 | 89,2 (+9,3, intervalo del 95% excluye cero) |
| MATH-500 | 69,2 | 82,0 (+12,7, intervalo del 95% excluye cero) |
| MMLU-Pro (muestra de 1.400 preguntas) | 50,0 | 60,9 (+10,8, intervalo del 95% excluye cero) |
| IFEval (prompt-level, strict) | 68,6 | 63,6 (-5,0, intervalo del 95% excluye cero) |

## Requisitos de hardware

- Precisión completa (bf16, 4,5 GB de pesos): pensada para GPU de servidor; los ejemplos de la model card usan vLLM con `max_model_len=8192` y `transformers` (en Apple Silicon con `device_map="mps"`).
- GGUF Q5_K_M (1,42 GB): ~1,6 GB de memoria con cache y buffers para contexto de 8.192 tokens en llama.cpp; 82 tokens/s en portatil Apple M5 (16 GB).
- Para comparación, la otra variante del autor (PhysicsReasoner-4B-GGUF Q4_K_M, 2,74 GB) usa ~3,2 GB y 42 tokens/s en el mismo equipo.
- Cabe en GPU de consumo para la cuantizacion GGUF/Q5_K_M; para bf16 se recomienda una GPU con al menos ~5-6 GB de VRAM libre (no especificado en la model card).
- Opciones de despliegue documentadas: vLLM (0.24 probado), transformers (5.5.3 probado), llama.cpp, LM Studio y servidor compatible con OpenAI mediante `vllm serve`.
- Latencia y throughput: solo se publica velocidad para GGUF en Apple M5 (2B: 82 tokens/s; 4B: 42 tokens/s); no hay datos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Fisica JEE Main April 2026 | Notas |
|---|---|---|---|---|---|---|
| PhysicsReasoner-2B | 2,274 B | no disponible (ejemplos a 8.192) | Apache 2.0 | HF (bf16 y GGUF) | 83,1 | Ajuste de Qwen3.5-2B con RL + destilacion |
| PhysicsReasoner-4B (mismo autor) | 4 B (aprox.) | no disponible | no disponible en la informacion | HF (bf16 y GGUF) | 96,9 (GGUF Q4_K_M) / 96,7 (bf16) | Mejor precision en JEE; 42 tokens/s en M5 |
| Qwen3.5-2B (base) | 2,274 B | no disponible | no disponible en la informacion | HF | 57,9 | Modelo base sin ajuste de fisica |

## Limitaciones y advertencias

- El codificador de imagen del modelo base no se entreno ni se probo: el modelo solo debe usarse con texto.
- Entrenado y evaluado con `enable_thinking: false`; no se documenta el comportamiento con el modo de razonamiento activado.
- Solo soporta ingles; no hay soporte multilingue documentado.
- IFEval cae 5 puntos respecto al base: el modelo no esta pensado como asistente general y puede incumplir instrucciones fuera de su dominio.
- Riesgo de alucinacion en problemas de fisica fuera de los niveles CBSE y JEE para los que se entreno; no hay datos de evaluacion fuera de ese dominio.
- Las cifras de benchmarks se obtuvieron con prompts neutros y ajustes de muestreo especificos (temperatura 0,7, top-p 0,8, 4 respuestas por pregunta, hasta 2.048 tokens), por lo que pueden diferir de otras configuraciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B.
- No se documentan capacidades de tool calling, agentes ni function calling.
- El modelo tiene pocas descargas y likes (0 en el momento de la ficha), por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rvbabu/PhysicsReasoner-2B
- GGUF: https://huggingface.co/rvbabu/PhysicsReasoner-2B-GGUF
- Modelo hermano PhysicsReasoner-4B: https://huggingface.co/rvbabu/PhysicsReasoner-4B
- GGUF 4B: https://huggingface.co/rvbabu/PhysicsReasoner-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset: TIGER-Lab/WebInstruct-verified (referenciado en la model card)
