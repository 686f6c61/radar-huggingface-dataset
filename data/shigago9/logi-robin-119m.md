# ShigaGo9/logi-robin-119M

## Resumen

Logi-Robin es un modelo de lenguaje decoder-only de aproximadamente 119 millones de parámetros, desarrollado por ShigaGo9 como proyecto de la asignatura MSML610 (Advanced Machine Learning, University of Maryland, otoño de 2026) bajo el título "Small Language Models for Math and Logic". El modelo está entrenado desde cero con una arquitectura de estilo Qwen2 y está especializado en problemas aritméticos de enunciado (math word problems) y razonamiento lógico proposicional, tareas en las que los modelos pequeños suelen fallar por falta de datos de calidad y de formato.

La relevancia del modelo es doble. Por un lado, demuestra que un modelo de 119M de parámetros puede alcanzar un 38,4 % de precisión greedy en GSM8K y un 68,3 % en ProofWriter depth-5, superando a modelos notablemente mayores como SmolLM2-1.7B o Qwen2.5-0.5B en la tarea lógica. Por otro, el autor documenta de forma detallada el efecto de cada etapa de entrenamiento (pretraining, SFT con correcciones, RFT y GRPO), lo que lo convierte en un caso de estudio útil sobre recetas de alineación para modelos pequeños.

El modelo tiene una ventana de contexto de 2.048 tokens, tokenizador BPE de 32k con dígitos individuales, y solo soporta inglés. Se distribuye con licencia CC-BY-4.0 y requiere `transformers >= 5.0`. No está pensado como modelo de propósito general, sino como un especialista en matemáticas y lógica con un formato de prompt y de respuesta muy concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2 (RMSNorm, RoPE, SwiGLU, GQA, sesgo QKV, embeddings atados) |
| Parametros totales | 143.768.064 (según safetensors); ~119M según la model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (no se documentan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

Detalles adicionales de arquitectura: 768 dimensiones ocultas, 18 capas, 12 cabezas de atención (4 KV, GQA), FFN de 2.176. Tokenizador BPE de 32k con números de un solo dígito.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con los componentes habituales de la familia Qwen2: normalización RMSNorm, embeddings rotatorios (RoPE), activación SwiGLU, atención con query grouping (12 cabezas de query y 4 de key/value), sesgos en las proyecciones QKV y embeddings de entrada y salida atados. Con 18 capas y 768 dimensiones ocultas, el recuento real de parámetros del checkpoint (143,8M) es superior al "~119M" que indica el nombre, probablemente por el tokenizador y las capas de embeddings atados contabilizadas de forma distinta.

El entrenamiento se realizó desde cero en cuatro etapas. Primero, un pretraining sobre 5.000 millones de tokens compuestos aproximadamente por un 90 % de datos matemáticos abiertos (finemath, OpenMathInstruct-2, MetaMathQA, orca-math-word-problems-200k, GSM8K, ProofWriter) y un 10 % de problemas aritméticos y lógicos sintéticos paso a paso. Después, un SFT con correcciones dirigidas a fallos observados: se añadieron pruebas resueltas de ProofWriter y soluciones aritméticas que reescriben la expresión restante tras cada paso, lo que elevó ProofWriter depth-5 de 8,1 a 60,4 y la aritmética de 5-8 pasos de 16,6 a 58,8. A continuación, un fine-tuning por rejection sampling (RFT) y, finalmente, RL con GRPO y recompensas de coincidencia exacta, que aportó +3,0 puntos en GSM8K y +6,6 en ProofWriter depth-5 respecto a RFT.

## Capacidades

- Generación de soluciones paso a paso para problemas aritméticos de enunciado, terminando siempre con el formato `#### <respuesta>`.
- Razonamiento lógico proposicional: dado un conjunto de premisas y reglas, responde `#### yes`, `#### no` o `#### unknown` a una consulta.
- Aritmética sintética de 1 a 8 pasos con alta precisión en los rangos cortos (90,4 % en 1-4 pasos greedy).
- Razonamiento multi-paso encadenado dentro de la ventana de 2.048 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de modos de razonamiento extendido (etiquetas think).
- Capacidad multilingüe limitada al inglés.
- No dispone de visión ni audio.

## Casos de uso

- Tutor automático de matemáticas de primaria y secundaria: el modelo genera soluciones paso a paso en formato `#### respuesta`, adecuado para integrarse en un corrector que parsee la respuesta final y compare con la solución de referencia.
- Verificación de razonamiento lógico en pipelines de evaluación: con el formato `Premises: ... Question: ...`, puede usarse para comprobar si una conclusión se sigue de un conjunto de reglas, útil en herramientas de validación de ontologías o sistemas expertos ligeros.
- Generación de datos sintéticos de razonamiento: dado su bajo coste de inferencia, puede producir borradores de soluciones aritméticas que luego se filtran por coincidencia exacta para ampliar datasets de entrenamiento de modelos mayores.
- Despliegue en dispositivos con recursos limitados: con 0,3 GB de pesos en precisión completa, cabe en CPU y en GPUs de gama baja, lo que permite ejecutarlo en entornos educativos sin infraestructura dedicada.
- Evaluación comparativa de recetas de alineación: sirve como referencia reproducible para estudiar el efecto de SFT, RFT y GRPO en modelos pequeños, ya que el autor publica métricas por etapa con intervalos bootstrap.
- Prototipado rápido de asistentes de resolución de problemas en inglés: al requerir solo `transformers >= 5.0` y no necesitar plantillas de chat complejas, se integra en scripts de pocas líneas para demos y pruebas de concepto.
- Investigación sobre tokenización numérica: el tokenizador con dígitos individuales facilita experimentos sobre cómo afecta la tokenización de números al razonamiento aritmético en modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados por el autor (precisión en %, decodificación greedy; Majority@8 y Pass@8 con 8 muestras a temperatura 0,7):

| Benchmark | Greedy | Majority@8 | Pass@8 |
|---|---|---|---|
| GSM8K (1.319) | 38,4 | 44,5 | 61,3 |
| SVAMP (300) | 48,3 | 52,3 | 69,0 |
| MATH-500 (500, 1.024 tokens) | 10,0 | 11,4 | 31,0 |
| ProofWriter depth-5 (2.100) | 68,3 | 65,0 | 90,0 |
| Aritmética sintética, 1-4 pasos | 90,4 | 88,0 | 93,0 |
| Aritmética sintética, 5-8 pasos | 49,6 | 51,0 | 63,5 |
| Lógica sintética en inglés | 96,2 | 95,5 | 97,5 |

En GSM8K, la variación entre semillas es baja: pass@1 36,5 ± 0,2, majority@8 42,9 ± 0,1, pass@8 61,3 ± 0,0.

Evolución por etapa de entrenamiento (greedy, %):

| Benchmark | Pretrained | SFT + correcciones | RFT | GRPO (publicado) |
|---|---|---|---|---|
| GSM8K | 36,5 | 36,2 | 35,4 | 38,4 |
| SVAMP | 45,3 | 48,0 | 45,3 | 48,3 |
| MATH-500 | 7,8 | 12,0 | 11,2 | 10,0 |
| ProofWriter depth-5 | 4,5 | 60,4 | 61,7 | 68,3 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB (143,8M parámetros × 4 bytes); en fp16/bf16, unos 0,3 GB. Con overhead de activaciones y caché KV para 2.048 tokens, el consumo real se mantiene por debajo de 1-2 GB.
- Cabe en cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.) e incluso en CPU con un rendimiento aceptable para el tamaño del modelo.
- GPU recomendadas para throughput alto: A100, H100 o L4 para servir múltiples peticiones en paralelo; para uso individual, RTX 4090 o RTX 3090 son más que suficientes.
- Opciones de despliegue: `transformers >= 5.0` (requisito indicado por el autor), text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`). No se documentan pesos GGUF ni integración con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño, se espera decodificación en el orden de decenas a cientos de tokens por segundo en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

Precisión greedy (%) medida con el scorer del proyecto; los modelos abiertos recibieron ejemplos resueltos en el formato de respuesta (8 para matemáticas, 6 para lógica):

| Modelo | Parámetros | GSM8K | SVAMP | ProofWriter depth-5 | Licencia |
|---|---|---|---|---|---|
| SmolLM2-135M | 135M | 1,1 | 2,7 | 17,2 | Apache-2.0 |
| SmolLM2-360M | 360M | 4,3 | 21,3 | 27,2 | Apache-2.0 |
| Qwen2.5-0.5B | 0,5B | 34,6 | 45,0 | 34,2 | Apache-2.0 |
| Qwen2.5-1.5B | 1,5B | 62,2 | 72,3 | 45,9 | Apache-2.0 |
| Logi-Robin (este modelo) | ~119M | 38,4 | 48,3 | 68,3 | CC-BY-4.0 |

Logi-Robin supera a SmolLM2-135M y SmolLM2-360M con claridad en las tres tareas, y a Qwen2.5-0.5B en GSM8K y ProofWriter, aunque queda por debajo de Qwen2.5-1.5B en matemáticas. En ProofWriter, el autor advierte que sus modelos se ajustaron sobre el split de entrenamiento de la tarea, mientras que los modelos abiertos solo vieron 6 ejemplos, por lo que la comparación en esa columna favorece a Logi-Robin. La familia Logi (Chopper ~1M, Nami ~10M, Sanji ~50M, Robin ~119M, Zoro ~358M, Luffy ~1,31B) comparte receta y muestra una curva de escalado clara: GSM8K pasa de 2,1 a 47,5 tras pretraining.

## Limitaciones y advertencias

- Modelo especializado: fuera de problemas matemáticos de enunciado y lógica proposicional en inglés, su calidad como modelo de propósito general no está evaluada y probablemente sea baja.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés; no hay soporte documentado de otros idiomas.
- Riesgo de alucinación en pasos intermedios: aunque el formato exige `#### respuesta`, el modelo puede producir cadenas de razonamiento plausibles con errores aritméticos, especialmente en problemas de MATH-500 (10,0 % greedy) y en aritmética de 5-8 pasos (49,6 %).
- Dependencia fuerte del formato de prompt: la model card especifica formatos exactos para matemáticas y lógica; usos fuera de ese formato pueden degradar el rendimiento.
- La comparación en ProofWriter está sesgada a favor del modelo por el ajuste sobre el split de entrenamiento de la tarea.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los datasets de entrenamiento (finemath, OpenMathInstruct-2, MetaMathQA, etc.) antes de un despliegue en producción.
- Requiere `transformers >= 5.0`, lo que puede limitar la compatibilidad con stacks antiguos.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que obliga a cuantizar manualmente si se quiere reducir el uso de memoria.
- Proyecto académico: no hay garantías de mantenimiento, soporte ni actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShigaGo9/logi-robin-119M
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset TinyGSM: https://huggingface.co/datasets/TinyGSM/TinyGSM
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset orca-math-word-problems-200k: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset ProofWriter: https://huggingface.co/datasets/tasksource/proofwriter

No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la búsqueda web proporcionada.
