# vbtronic/coldcap-qwen3-0.6b-lora

## Resumen

ColdCap es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario vbtronic como propuesta para el benchmark ThinkingCap Test de BottleCapAI. Su objetivo es reducir el número de tokens generados por el modelo —incluido el razonamiento interno o thinking— manteniendo la precisión en la respuesta final, a cambio de una penalización acotada de exactitud.

El adaptador se entrenó con GRPO únicamente sobre preguntas "frías", es decir, aquellas que el modelo base ya resuelve de forma fiable pero en ocasiones con un razonamiento desproporcionadamente largo. La recompensa compara cada respuesta correcta con la respuesta correcta más corta observada para esa misma pregunta. El modelo sigue pensando antes de cada respuesta; no se elimina el modo de razonamiento, solo se acorta.

Es relevante porque aborda un problema práctico en despliegues de modelos con modo thinking: el coste en tokens y latencia derivado de cadenas de razonamiento innecesariamente extensas en tareas que el modelo ya domina. El checkpoint enviado (run 1 ckpt-20) reduce los tokens en un 42,7 % con una caída de precisión de 2,70 puntos porcentuales según la evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 16 sobre Qwen/Qwen3-0.6B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible (evaluado en fp16; el adaptador es compatible con el modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

ColdCap es un adaptador LoRA de rango 16 que se acopla al modelo base Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros con modo de razonamiento (etiquetas think). El adaptador no modifica la arquitectura del modelo base; se carga mediante PEFT sobre los pesos originales.

El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) exclusivamente sobre preguntas "frías": aquellas que el modelo base ya resuelve de manera fiable pero que a veces requieren un número de tokens de razonamiento muy superior al necesario. La función de recompensa compara cada respuesta correcta con la respuesta correcta más corta observada para esa pregunta, incentivando así la concisión sin sacrificar la corrección. El proceso no elimina el razonamiento previo a la respuesta: el modelo sigue generando su cadena de pensamiento, pero más corta. La evaluación completa se hizo con 2759 preguntas × 8 muestras sobre SVAMP, BFCL, MBPP+ e IFEval, con el modelo base y el LoRA puntuados en una Tesla T4 en fp16, con intervalos de confianza del 95 %.

## Capacidades

- Generación de texto con razonamiento interno (modo thinking) más conciso que el modelo base.
- Reducción del número de tokens generados en tareas de razonamiento, matemáticas, código y seguimiento de instrucciones (evaluado en SVAMP, BFCL, MBPP+ e IFEval).
- Razonamiento matemático de tipo word problems (SVAMP).
- Generación de código (MBPP+).
- Seguimiento de instrucciones (IFEval).
- Llamada a funciones y uso de herramientas (BFCL, Berkeley Function Calling Leaderboard).
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas del modelo base Qwen3-0.6B, no documentadas en esta ficha).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Despliegue con presupuesto de tokens ajustado: en aplicaciones donde el coste por token o la latencia importan, el adaptador reduce un 42,7 % los tokens generados con una pérdida de 2,70 pp de precisión, lo que permite servir más peticiones por GPU en tareas que el modelo base ya domina.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con respuestas más directas, reduciendo la longitud de las cadenas de razonamiento en consultas rutinarias sin eliminar el modo thinking.
- Generación de código en producción: al soportar BFCL y MBPP+, el adaptador puede integrarse en pipelines donde la llamada a funciones y la generación de código requieren respuestas concisas para reducir el tiempo de respuesta.
- Evaluación de razonamiento eficiente: como referencia reproducible para investigadores que estudian métodos de compresión de cadenas de pensamiento (GRPO con recompensa por brevedad) sobre modelos pequeños.
- Sistemas de agentes con múltiples pasos: al acortar el razonamiento por paso, se reduce el coste acumulado de tokens en cadenas de varios pasos, manteniendo el formato de razonamiento del modelo base.
- Clasificación y extracción de respuestas en entornos con límite de contexto: en tareas donde el modelo ya acierta de forma fiable, el adaptador evita desperdiciar ventana de contexto en razonamientos largos.
- Prototipado en hardware limitado: el adaptador pesa 0,1 GB y se carga sobre un modelo de 0,6B, lo que permite experimentar con técnicas de razonamiento eficiente en una única GPU consumer.

## Benchmarks y rendimiento

Evaluación completa ThinkingCap (SVAMP, BFCL, MBPP+, IFEval; 2759 preguntas × 8 muestras), modelo base y LoRA puntuados en Tesla T4 en fp16, con intervalos de confianza del 95 %:

| Checkpoint | Carpeta | Tokens ahorrados | Cambio de precisión |
|---|---|---|---|
| run 1 ckpt-20 (enviado) | raíz | 42,7 % [41,5; 43,9] | −2,70 pp [−3,34; −2,01] |
| run 1 ckpt-10 | `other-checkpoints/run1-ckpt-00010` | 22,9 % [21,6; 24,1] | −1,21 pp [−1,75; −0,59] |
| run 3 ckpt-20 | `other-checkpoints/run3-ckpt-00020` | 13,8 % [12,5; 15,0] | −0,38 pp [−0,93; +0,22] |

No se han publicado resultados desglosados por benchmark individual (SVAMP, BFCL, MBPP+, IFEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; el modelo base Qwen3-0.6B en fp16 requiere aproximadamente 1,2 GB de pesos, más overhead de activaciones y KV cache. En cuantización de 4 bits el modelo base se sitúa en torno a 0,5 GB, aunque no se documentan cuantizaciones específicas para este adaptador.
- GPU recomendadas: la evaluación se realizó en una Tesla T4 en fp16, lo que indica que el modelo cabe holgadamente en GPUs de gama media y consumer.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4-6 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) para el modelo base en fp16 o cuantizado.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), vLLM con `enable_lora=True` y `max_lora_rank=16` mediante `LoRARequest` apuntando a una copia local del repo o a una subcarpeta para los otros checkpoints. No se documentan llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la reducción de tokens del 42,7 % implica una mejora proporcional en latencia y throughput en el checkpoint enviado, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColdCap (Qwen3-0.6B LoRA) | 0,6B (base) + LoRA r16 | No disponible | LoRA GRPO para reducir tokens de razonamiento | Apache-2.0 | Hugging Face (vbtronic/coldcap-qwen3-0.6b-lora) |
| Qwen/Qwen3-0.6B | 0,6B | No disponible en esta ficha | Modelo base con modo thinking | Apache-2.0 | Hugging Face |
| Otros adaptadores del ThinkingCap Test | No disponible | No disponible | LoRA sobre modelos pequeños para razonamiento eficiente | No disponible | Repositorio BottleCapAI/ThinkingCap-Test |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Pérdida de precisión: el checkpoint enviado reduce la exactitud en 2,70 pp (IC 95 %: −3,34 a −2,01), lo que puede ser inaceptable en tareas donde la corrección es crítica.
- Entrenado solo sobre preguntas "frías": el adaptador no está optimizado para preguntas difíciles donde el modelo base falla o necesita razonamiento largo; en esos casos el efecto puede ser neutro o negativo.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los sesgos del modelo base Qwen3-0.6B.
- Riesgo de alucinación: no documentado específicamente; el acortamiento del razonamiento podría aumentar el riesgo en tareas que requieren cadenas de pensamiento largas.
- Limitaciones de contexto e idioma: no documentadas en esta ficha; dependen del modelo base.
- Restricciones de licencia: Apache-2.0, igual que el modelo base, lo que permite uso comercial con las obligaciones de atribución de la licencia.
- Caveat para producción: el adaptador es un experimento de investigación (submission a un benchmark), con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Los otros checkpoints incluidos en el repo (`other-checkpoints/`) ofrecen distintos compromisos entre ahorro de tokens y precisión; el checkpoint de la raíz es el enviado al benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/vbtronic/coldcap-qwen3-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de código y método: https://github.com/vbtronic/ThinkingCap-Test (archivo `IDEA.md`)
- Benchmark ThinkingCap Test: https://github.com/BottleCapAI/ThinkingCap-Test
