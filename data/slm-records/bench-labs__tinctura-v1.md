# SLM-Records/bench-labs__tinctura-v1

## Resumen

tinctura-v1 es un modelo de lenguaje causal decoder-only de 96,2 millones de parámetros, desarrollado por bench-labs y publicado en el Hub bajo la cuenta SLM-Records. Se trata de un modelo base preentrenado desde cero sobre 75.000 millones de tokens, concebido como una versión reducida de la receta de cagliostro-v3: misma arquitectura, mismos datos, mismo schedule y mismo número de tokens, pero con 18 capas en lugar de 30.

El modelo resuelve el caso de uso de los modelos de lenguaje pequeños (SLM) de menos de 100M de parámetros, un segmento donde la eficiencia por parámetro y la calidad en tareas de razonamiento básico son críticas. En el Open SLM Leaderboard obtuvo una puntuación de índice de 20,81 en el momento de su publicación, lo que lo situaba segundo entre los modelos de menos de 100M, a 0,26 puntos de Rose-1.5-Medium; en el índice de inteligencia actual de la tabla, con ArithMark-4, alcanza 18,76, por delante de Rose-1.5-Medium (17,76).

Su relevancia actual radica en que demuestra que un entrenamiento completo de 75B de tokens con parámetros de 96M puede ser competitivo en la categoría sub-100M, y aporta documentación detallada del proceso de entrenamiento, incluido un cooldown ejecutado dos veces por un fallo en el data loader. El contexto máximo y otros detalles de arquitectura no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal LM (transformer); 18 capas frente a las 30 de cagliostro-v3 |
| Parametros totales | 96.200.064 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

tinctura-v1 es un transformer causal decoder-only de 96,2M de parámetros, derivado de la receta de cagliostro-v3 (bench-labs/cagliostro-v3). La única diferencia estructural documentada es el número de capas: 18 frente a las 30 del modelo de referencia. El preentrenamiento se realizó desde cero durante 75,00B de tokens en 762.939 pasos, con el learning rate decaído hasta cero al final del entrenamiento.

Los conjuntos de datos indicados en la model card son HuggingFaceTB/smollm-corpus, mlfoundations/dclm-baseline-1.0, HuggingFaceTB/finemath, nvidia/OpenMathInstruct-2 y HuggingFaceTB/smoltalk. La model card indica que el modelo sigue el mismo schedule y la misma mezcla de datos que cagliostro-v3 y documenta una fase de cooldown sobre el último 15% del entrenamiento. Durante esa fase, tinctura-v1 ganó 1,4 puntos de índice, frente a los 4,6 de cagliostro-v3; la brecha se concentró entre los pasos 646.000 y 706.000, donde cagliostro-v3 añadió 1,95 puntos y tinctura-v1 solo 0,21. No se menciona el uso de RLHF ni DPO en la información disponible.

La model card documenta que el cooldown se ejecutó dos veces: la primera intentona falló por un bug en el data loader que mezclaba lotes de la mezcla anterior con los de la mezcla de cooldown, con un 9 de 10 ensayos de fuga de entre el 20% y el 44% de lotes. Tras corregir el loader para que cada reinicio tenga su propia cola, el entrenamiento se repitió. No se documentan innovaciones técnicas adicionales como decodificación especulativa o attention lineal.

## Capacidades

- Generación de texto en inglés con un modelo base (no ajustado a instrucciones).
- Razonamiento aritmético básico: entrenado con finemath y OpenMathInstruct-2, evaluado con ArithMark-3 y ArithMark-4.
- Evaluación en comprensión lectora y conocimiento: HellaSwag, ARC-Easy, ARC-Challenge y PIQA.
- Capacidad multilingüe limitada: el modelo declara únicamente inglés (en).
- Soporte de tool calling, function calling y uso como agente: no disponible en la información proporcionada.
- Modo de razonamiento (thinking mode), visión o audio: no disponible.

## Casos de uso

- Clasificación y etiquetado de texto en producción: con 96,2M de parámetros, el modelo cabe en una GPU de consumo y puede ejecutarse en línea para clasificar miles de documentos por segundo en tareas de baja latencia.
- Prototipado de pipelines de generación de texto: al cargarse directamente con transformers y pesos en safetensors, permite iterar sobre prompts y evaluaciones sin infraestructura pesada.
- Investigación sobre escalado y recetas de entrenamiento: al compartir receta con cagliostro-v3 y publicar checkpoints y métricas intermedias, sirve para estudiar el efecto del tamaño en la curva de entrenamiento.
- Benchmarking de modelos sub-100M: el modelo está evaluado con lm-evaluation-harness y las métricas de ArithMark, lo que permite compararlo contra Rose-1.5-Medium, Surjo-100m y cRia-LM-75M en las mismas condiciones.
- Aplicaciones educativas de aritmética y matemáticas básica: el entrenamiento con finemath y OpenMathInstruct-2 y la evaluación con ArithMark lo orientan a tareas de cálculo elemental.
- Investigación sobre la fase de cooldown: la documentación compara las curvas de aprendizaje y la ganancia del cooldown con cagliostro-v3, lo que lo hace útil para estudiar el impacto de esa fase en modelos pequeños.

## Benchmarks y rendimiento

Evaluación zero-shot sobre los pesos públicos, con el backend `hf` de lm-evaluation-harness y el script oficial de ArithMark-3, ambos en float32:

| Benchmark | Metrica | Score |
|---|---|---:|
| HellaSwag | acc_norm | 37.96 |
| ARC-Easy | acc_norm | 47.98 |
| ARC-Challenge | acc_norm | 25.77 |
| PIQA | acc_norm | 65.61 |
| ArithMark-3 | acc_norm | 38.40 |
| Open SLM Index al publicarse | | 20.81 |
| ArithMark-4 (ejecutado por el equipo de la tabla) | acc_norm | 31.00 |
| Intelligence Index actual | | 18.76 |

Comparativa de la camada sub-100M con las cifras publicadas por el leaderboard:

| Modelo | Parametros | Index al publicarse | Intelligence Index actual |
|---|---:|---:|---:|
| Rose-1.5-Medium | 98.2M | 21.07 | 17.76 |
| tinctura-v1 | 96.2M | 20.81 | 18.76 |
| Surjo-100m | 97.7M | 18.86 | 16.43 |
| cRia-LM-75M | 75.7M | 18.06 | 16.35 |
| Rose-Medium | 97.8M | 17.73 | 15.20 |
| Surjo-50M | 53.8M | 16.40 | 13.86 |

Frente a Rose-1.5-Medium, tinctura-v1 va por delante en ARC-Easy y PIQA, empata en HellaSwag y queda por detrás en ARC-Challenge y ArithMark-3; la mayor brecha está en ArithMark-3 (2,3 puntos, unos 0,55 de índice con el peso de 0,65). Rose-1.5-Medium se entrenó con aproximadamente 100B de tokens, frente a 75B de tinctura-v1.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (96,2M x 4 bytes), unos 0,2 GB en fp16 o bf16 y en torno a 0,1 GB con cuantización de 8 bits; no hay datos oficiales de cuantización publicados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se han publicado pruebas con A100, H100 ni RTX 4090.
- GPU de consumo: cabe ampliamente en cualquier GPU consumer actual y también en CPU.
- Opciones de despliegue: el modelo usa la librería transformers con custom_code y pesos safetensors; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Index al publicarse | Intelligence Index actual | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| tinctura-v1 | 96.2M | 20.81 | 18.76 | 75B | Apache 2.0 | Hugging Face (SLM-Records) |
| Rose-1.5-Medium | 98.2M | 21.07 | 17.76 | ~100B | No disponible | Leaderboard Open SLM |
| Surjo-100m | 97.7M | 18.86 | 16.43 | No disponible | No disponible | Leaderboard Open SLM |
| cRia-LM-75M | 75.7M | 18.06 | 16.35 | No disponible | No disponible | Leaderboard Open SLM |
| cagliostro-v3 | No disponible | No disponible | No disponible | Mismo schedule, 30 capas | No disponible | Hugging Face (bench-labs) |

La longitud de contexto de los modelos comparados no está disponible. Los datos de licencia y disponibilidad de los modelos competidores no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado a instrucciones ni alineado con RLHF o DPO, por lo que su comportamiento como asistente conversacional será limitado sin un ajuste posterior.
- Sesgos conocidos: no se documentan en la model card, pero al entrenarse con corpus web (smollm-corpus, dclm-baseline-1.0) es previsible la presencia de sesgos derivados de esas fuentes.
- Riesgo de alucinación: inherente a un modelo base de 96,2M parámetros entrenado sin alineación; no hay evaluaciones de factualidad publicadas.
- Idioma: soporta únicamente inglés; no hay capacidades multilingües documentadas.
- Contexto: la longitud máxima de contexto no está disponible.
- Licencia: Apache 2.0, que permite uso comercial con atribución y sin restricciones de copyleft, aunque no se incluye aviso de patentes explícito en la información disponible.
- Caveat de producción: el cooldown se ejecutó dos veces por un bug en el data loader; las métricas publicadas corresponden a la ejecución corregida. En ARC-Challenge y ArithMark-3 el modelo terminó el cooldown ligeramente por debajo de donde empezó, lo que indica un posible sobreajuste o regresión en esas tareas.
- No se han documentado cuantizaciones, por lo que la ejecución en producción requiere validar el formato de pesos safetensors con transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/bench-labs__tinctura-v1
- Receta de referencia cagliostro-v3: https://huggingface.co/bench-labs/cagliostro-v3
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Vídeo de presentación: https://huggingface.co/bench-labs/tinctura-v1/resolve/main/tinctura-v1.mp4
