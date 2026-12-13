# tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-Q2K

## Resumen

Mellum2.1-12B-A2.5B-Thinking-trnr-Q2K es una cuantización experimental de 2 bits del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, publicada por el usuario tarekfurthy. Se trata de un archivo GGUF de 5,20 GB que emplea una arquitectura de mezcla de expertos (MoE) con 12.155 millones de parámetros totales y aproximadamente 2.500 millones activos por token. El archivo no se ha generado con la herramienta estándar `llama-quantize`, sino con un codificador propio basado en GPTQ y mínimos cuadrados, e incorpora una rotación de la base de los pesos de los expertos que obliga a usar una bifurcación parcheada de llama.cpp.

El interés técnico del modelo reside en su enfoque metodológico: los pesos de atención, normalizaciones, embeddings y cabeza de salida se copian byte a byte del GGUF oficial Q4_K_M, mientras que la cuantización propia se aplica exclusivamente a los expertos enrutados. El autor documenta con detalle un resultado adverso: pese a obtener una perplejidad mejor que el Q2_K estándar (11,4998 frente a 12,84 sobre la cabeza de wiki.test.raw), el archivo pierde el hilo de razonamiento con mucha más frecuencia, completando solo 4 de 14 preguntas frente a 12 de 16 del IQ2_M estándar.

El propio autor desaconseja su uso en producción y recomienda alternativas estándar del mismo tamaño, como IQ2_M (5,40 GB) de bartowski o los archivos oficiales de JetBrains. El repositorio se mantiene como registro de un experimento sobre codificación de pesos, no como artefacto listo para despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; pesos de expertos en base rotada (requiere fork de llama.cpp) |
| Parámetros totales | 12.155.231.488 |
| Parámetros activos | Aproximadamente 2.500 millones (según nomenclatura A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K propia en `ffn_gate_exps`/`ffn_up_exps` (256-wide, 84 B/bloque); Q4_0 en `ffn_down_exps`; Q4_K_M copiado en tensores no experto; 3,43 bits/peso de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (340 tensores, 5.202.391.392 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 12.155 millones de parámetros totales y unos 2.500 millones activos. La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información correspondería a la model card del modelo base de JetBrains, no incluida en la información disponible. La variante "Thinking" indica que el modelo está entrenado para emitir un bloque de razonamiento antes de la respuesta final.

La innovación técnica de esta cuantización es el uso de una rotación ortogonal de la base de los pesos de los expertos: los tensores `ffn_gate_exps` y `ffn_up_exps` se almacenan en una base rotada y el grafo necesita una operación adicional (`cur = W_rot @ cur`) antes del bloque MoE. El router se pliega como `W_r @ A` para que el enrutamiento permanezca idéntico bit a bit bajo la rotación, y se añade un tensor `trnr.rot.weight` en F32 de 2304×2304. El parche consiste en siete ediciones sobre llama.cpp, sin nuevos tipos GGML ni kernels. Los 255 tensores no experto se copian íntegramente del Q4_K_M oficial (141 F32, 99 Q4_K, 15 Q6_K).

## Capacidades

- Generación de texto conversacional con plantilla de chat propia incluida en el GGUF.
- Razonamiento en modo thinking: el modelo emite etiquetas think antes de la respuesta final.
- Razonamiento multi-paso, aunque el autor documenta que en esta cuantización el bloque de razonamiento se interrumpe con frecuencia antes de cerrarse.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de métodos de cuantización: el archivo sirve como referencia reproducible para estudiar cómo la codificación de pesos (rejilla Q2_K frente a código de retículo IQ) afecta al comportamiento de razonamiento más allá de la perplejidad. Es adecuado porque el autor publica el parche, el codificador y los resultados de terminación.
- Investigación sobre rotaciones de base en MoE: permite reproducir el experimento de rotación ortogonal de expertos con enrutamiento invariante, útil para quienes investigan técnicas de compresión que preservan la estructura del router.
- Pruebas de compatibilidad de forks de llama.cpp: sirve para validar la integración de parches que añaden operaciones al grafo sin nuevos tipos GGML, en entornos de desarrollo controlados.
- Docencia sobre métricas de cuantización: el contraste entre perplejidad (mejor que Q2_K) y tasa de terminación (peor que IQ2_M) es un caso práctico para explicar por qué la perplejidad no basta como criterio de calidad.
- Reproducción de experimentos de terminación en modelos thinking: el conjunto de 16 preguntas y los resultados guardados en `termination_eval.json` permiten replicar la evaluación de si el modelo cierra su bloque de razonamiento.
- Análisis de fallos en modelos pequeños: el archivo documenta bucles de repetición y cortes durante el razonamiento, útil para estudiar modos de fallo en cuantizaciones agresivas.

## Benchmarks y rendimiento

| Métrica | Este archivo (Q2K) | IQ2_M estándar | IQ3_XXS estándar | Q2_K estándar | Q4_K_M oficial |
|---|---|---|---|---|---|
| Tamaño | 5,20 GB | 5,40 GB | 6,28 GB | 5,53 GB | 8,07 GB |
| Perplejidad (cabeza de wiki.test.raw) | 11,4998 | no disponible | no disponible | 12,84 | no disponible |
| Respuestas terminadas por sí solas | 4 de 14 | 12 de 16 | 14 de 16 | 8 de 16 | 16 de 16 |
| Cortes durante el razonamiento | 10 | 2 | no disponible | 5 | 0 |
| Ratio de tokens frente al oficial (en preguntas completadas) | 1,53× (4 preguntas) | 0,92× (12) | 1,27× (14) | 1,62× (8) | 1,00× |

La comparación directa entre este archivo e IQ2_M sobre las 14 preguntas comunes arroja 10 cortes frente a 3, con un test exacto de McNemar pareado de p = 0,016. Las mediciones se realizaron en llama-server sobre CPU, temperatura 0, presupuesto de 768 tokens nuevos, con la plantilla de chat de cada GGUF. La perplejidad se midió con el mismo binario y flags por ejecución.

## Requisitos de hardware

- VRAM estimada: unos 5,2 GB para los pesos en Q2_K más overhead de contexto y caché KV; en la práctica, entre 6 y 7 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para el archivo completo; tarjetas de 6 GB pueden requerir offload parcial a CPU.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 y superiores; en tarjetas de 8 GB con margen ajustado.
- Despliegue: exclusivamente llama.cpp con la bifurcación parcheada (`trnr_rot.patch`, `run_patch_fork.py`); llama.cpp upstream rechaza el archivo con el error "expected 340 tensors, got 339". No compatible con vLLM, TGI ni Ollama sin adaptación del parche.
- Latencia y throughput: no disponibles en la información proporcionada; las pruebas del autor se ejecutaron en CPU, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (trnr Q2K) | 12,155B totales / ~2,5B activos | no disponible | PPL 11,4998; 4/14 respuestas terminadas | Apache 2.0 | HF, requiere fork |
| bartowski IQ2_M | 12,155B totales / ~2,5B activos | no disponible | 12/16 terminadas | Apache 2.0 | HF, llama.cpp estándar |
| JetBrains Q4_K_M oficial | 12,155B totales / ~2,5B activos | no disponible | 16/16 terminadas | Apache 2.0 | HF, llama.cpp estándar |
| JetBrains IQ3_XXS estándar | 12,155B totales / ~2,5B activos | no disponible | 14/16 terminadas | Apache 2.0 | HF, llama.cpp estándar |

## Limitaciones y advertencias

- El propio autor desaconseja su uso: "no es el archivo que hay que usar a este tamaño"; recomienda IQ2_M o los archivos oficiales de JetBrains.
- Requiere una bifurcación parcheada de llama.cpp; no carga en versiones upstream ni en la mayoría de herramientas estándar.
- Pérdida grave de coherencia en razonamiento: 10 de 14 respuestas cortadas mientras el modelo seguía pensando, frente a 3 de 14 en IQ2_M.
- Se observó un bucle de repetición en una de las respuestas, ausente en los otros archivos sobre las mismas preguntas.
- La perplejidad medida usa texto que solapa con el corpus de calibración, por lo que puede estar optimista.
- La evaluación de terminación se hizo sobre un subconjunto de 16 preguntas seleccionadas para separar archivos, no representa uso cotidiano; temperatura 0 no es la recomendada por JetBrains (0,6).
- Las filas de Q2_K y de este archivo provienen de una sola sesión cada una, a diferencia de IQ2_M e IQ3_XXS, medidas dos veces.
- Idiomas soportados no documentados en esta ficha; sesgos y riesgo de alucinación no evaluados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la inestabilidad del razonamiento hace inviable su uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-Q2K
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- GGUF oficial de JetBrains: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF
- GGUF de bartowski (IQ2_M recomendado): https://huggingface.co/bartowski/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Parche y resultados de evaluación: https://huggingface.co/datasets/tarekfurthy/trnr-v15-state
