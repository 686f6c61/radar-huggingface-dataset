# ShigaGo9/logi-zoro-358M

## Resumen

Logi-Zoro-358M es un modelo de lenguaje decoder-only de aproximadamente 358 millones de parametros, entrenado desde cero por ShigaGo9 para el proyecto de clase "Small Language Models for Math and Logic" (MSML610, University of Maryland, otono de 2026). Su proposito es resolver problemas aritmeticos planteados en lenguaje natural (math word problems) y tareas de razonamiento logico deductivo, un nicho donde los modelos pequenos suelen fallar por falta de datos de calidad y de un formato de salida controlado.

La arquitectura sigue el diseno de Qwen2 (RMSNorm, RoPE, SwiGLU, grouped-query attention, sesgo en QKV y embeddings atados), con 896 dimensiones ocultas, 24 capas, 14 cabezas de atencion (2 KV) y FFN de 4.864, replicando la forma de Qwen2.5-0.5B. El contexto es de 2.048 tokens y el tokenizador es un BPE de 32k con digitos individuales, una decision que facilita el razonamiento paso a paso sobre numeros.

El modelo es relevante porque demuestra que con 358M de parametros y una receta de entrenamiento bien disenada (pretraining sobre datos matematicos abiertos, SFT con correcciones dirigidas, rejection-sampling fine-tuning y GRPO con recompensas de coincidencia exacta) se puede superar a Qwen2.5-0.5B en GSM8K y SVAMP, y a modelos mucho mayores en ProofWriter. Se distribuye bajo licencia CC-BY-4.0 y esta pensado para experimentacion e investigacion en modelos pequenos especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2 (RMSNorm, RoPE, SwiGLU, GQA, QKV bias, tied embeddings) |
| Parametros totales | 387.253.760 (nominal ~358M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precision original) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con la forma de Qwen2.5-0.5B: 896 de dimension oculta, 24 capas, 14 cabezas de atencion con 2 cabezas KV (grouped-query attention), FFN de 4.864 y embeddings atados. Usa RMSNorm, RoPE, SwiGLU y sesgo en las proyecciones QKV. El tokenizador es un BPE de 32k con digitos individuales, lo que ayuda a que el modelo manipule cifras paso a paso en lugar de tratar numeros como tokens opacos.

El entrenamiento consta de cuatro etapas. Primero, un pretraining desde cero con 8.000 millones de tokens, aproximadamente un 90% de datos matematicos abiertos (finemath, OpenMathInstruct-2, MetaMathQA, orca-math-word-problems-200k, GSM8K, proofwriter, TinyGSM) y un 10% de problemas aritmeticos y logicos sinteticos paso a paso. Despues, un SFT con correcciones dirigidas a fallos observados: pruebas resueltas de ProofWriter y soluciones aritmeticas que reescriben la expresion restante tras cada paso. A continuacion, rejection-sampling fine-tuning (RFT) y, por ultimo, RL con GRPO usando recompensas de coincidencia exacta. El analisis del autor muestra que el SFT con correcciones es lo que dispara ProofWriter depth-5 de 1,9 a 64,2, mientras que el resto de etapas aportan mejoras dentro del ruido estadistico.

## Capacidades

- Generacion de soluciones paso a paso para problemas aritmeticos planteados en lenguaje natural, terminando siempre en el formato `#### <respuesta>`.
- Razonamiento logico deductivo sobre premisas y reglas, con salida `#### yes`, `#### no` o `#### unknown`.
- Aritmetica sintetica de 1 a 8 pasos con alta precision (94,8% en 1-4 pasos y 65,2% en 5-8 pasos en modo greedy).
- Logica en ingles sintetica con 97,0% de acierto greedy.
- Capacidad de autocorreccion mediante muestreo multiple: pass@8 llega a 66,9 en GSM8K y 87,7 en ProofWriter depth-5 con 8 muestras a temperatura 0,7.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso fuera del bucle interno de solucion.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo thinking explicito, vision ni audio.

## Casos de uso

- Evaluacion academica de recetas de entrenamiento: sirve como referencia reproducible para comparar el efecto de pretraining, SFT, RFT y GRPO en un modelo de menos de 400M, gracias a la tabla de ablacion publicada por el autor.
- Tutoria automatica de aritmetica basica: el modelo genera soluciones paso a paso con formato fijo, adecuado para integrarse en un corrector que extraiga la respuesta tras `####`.
- Verificacion de razonamiento logico en textos estructurados: con el formato `Premises:` / `Question:` puede responder yes/no/unknown sobre reglas y hechos, util en validacion de ontologias pequenas.
- Generacion de datos sinteticos de razonamiento: sus soluciones paso a paso pueden usarse como semilla para destilar ejemplos en modelos aun mas pequenos (la familia Logi incluye variantes de 1M a 1,31B).
- Prototipado en entornos con recursos limitados: al ocupar menos de 1 GB en safetensors, cabe en CPU y en GPUs de gama baja para experimentos de investigacion.
- Benchmark interno de modelos pequenos: sirve como baseline especializado en matematicas y logica frente a SmolLM2 y Qwen2.5 en tareas de razonamiento.
- Filtrado de problemas mal formados: la tasa de respuestas `unknown` en logica puede usarse como senal para detectar premisas incompletas o ambiguas.

## Benchmarks y rendimiento

Resultados publicados por el autor (precision en %, decodificacion greedy salvo indicacion):

| Benchmark | Greedy | Majority@8 | Pass@8 |
|---|---|---|---|
| GSM8K (1.319) | 42,3 | 48,7 | 66,9 |
| SVAMP (300) | 57,0 | 58,7 | 79,7 |
| MATH-500 (500, 1.024 tokens) | 17,8 | 18,8 | 40,8 |
| ProofWriter depth-5 (2.100) | 67,5 | 65,7 | 87,7 |
| Aritmetica sintetica 1-4 pasos | 94,8 | 94,0 | 96,5 |
| Aritmetica sintetica 5-8 pasos | 65,2 | 69,5 | 81,5 |
| Logica sintetica en ingles | 97,0 | 98,0 | 99,0 |

En GSM8K, con 3 semillas, pass@1 es 40,7 ± 0,1, majority@8 48,5 ± 0,7 y pass@8 66,8 ± 0,1 (media ± desviacion tipica).

Comparativa con modelos abiertos (greedy, mismo scorer del proyecto; los modelos abiertos recibieron 8 ejemplos resueltos para matematicas y 6 para logica):

| Modelo | Parametros | GSM8K | SVAMP | ProofWriter depth-5 |
|---|---|---|---|---|
| SmolLM2-135M | 135M | 1,1 | 2,7 | 17,2 |
| SmolLM2-360M | 360M | 4,3 | 21,3 | 27,2 |
| Qwen2.5-0.5B | 0,5B | 34,6 | 45,0 | 34,2 |
| SmolLM2-1.7B | 1,7B | 27,1 | 48,3 | 22,4 |
| Qwen2.5-1.5B | 1,5B | 62,2 | 72,3 | 45,9 |
| Logi-Chopper | ~1M | 2,9 | 7,7 | 57,5 |
| Logi-Nami | ~10M | 17,3 | 30,3 | 58,0 |
| Logi-Sanji | ~50M | 27,4 | 35,3 | 62,0 |
| Logi-Robin | ~119M | 38,4 | 48,3 | 68,3 |
| Logi-Zoro (este modelo) | ~358M | 42,3 | 57,0 | 67,5 |
| Logi-Luffy | ~1,31B | 46,3 | 57,3 | 66,0 |

El autor advierte que ProofWriter favorece a los modelos Logi porque fueron ajustados sobre el split de entrenamiento, mientras que los modelos abiertos solo vieron 6 ejemplos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,8 GB de pesos mas overhead de activaciones y cache KV; en la practica cabe en GPUs con 2 GB o mas.
- En cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF o GPTQ propios) cabria en menos de 0,5 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Despliegue: transformers >= 5.0 es requisito explicito; compatible con text-generation-inference y endpoints_compatible segun los tags. No se documenta soporte oficial de vLLM, llama.cpp u Ollama, aunque al ser safetensors estandar de transformers es convertible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (greedy) | ProofWriter depth-5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Logi-Zoro-358M | ~358M | 2.048 | 42,3 | 67,5 | CC-BY-4.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5B | 32.768 | 34,6 | 34,2 | Apache-2.0 | Hugging Face |
| SmolLM2-360M | 360M | 8.192 | 4,3 | 27,2 | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B | 1,5B | 32.768 | 62,2 | 45,9 | Apache-2.0 | Hugging Face |

Logi-Zoro supera a Qwen2.5-0.5B y SmolLM2-360M en GSM8K y SVAMP con un contexto mucho menor, pero queda por debajo de Qwen2.5-1.5B en matematicas. La ventaja en ProofWriter debe interpretarse con cautela por el ajuste sobre el split de entrenamiento.

## Limitaciones y advertencias

- El contexto de 2.048 tokens es muy corto comparado con modelos contemporaneos; problemas largos o conversaciones multi-turno se truncaran.
- Solo soporta ingles, lo que limita su uso en castellano sin reentrenamiento o ajuste adicional.
- Riesgo de alucinacion en problemas fuera de distribucion: MATH-500 greedy se queda en 17,8%, muy por debajo de modelos mayores.
- La comparativa de ProofWriter esta sesgada a favor del modelo por el ajuste sobre el split de entrenamiento; no debe tomarse como evidencia de superioridad general en logica.
- El SFT no mejora GSM8K de forma significativa segun el propio analisis del autor; las mejoras en matematicas provienen principalmente del pretraining.
- No dispone de tool calling, agentes ni modo thinking, por lo que no es adecuado como motor de agentes.
- Licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo procede de un proyecto academico sin garantias de mantenimiento ni soporte.
- Requiere transformers >= 5.0, lo que puede complicar su integracion en stacks con versiones anteriores.
- No se publican pesos cuantizados oficiales ni datos de latencia/throughput para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShigaGo9/logi-zoro-358M
- Proyecto de clase MSML610 (University of Maryland, otono de 2026): no disponible como enlace directo en la informacion proporcionada
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset TinyGSM: https://huggingface.co/datasets/TinyGSM/TinyGSM
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset orca-math-word-problems-200k: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset ProofWriter: https://huggingface.co/datasets/tasksource/proofwriter
