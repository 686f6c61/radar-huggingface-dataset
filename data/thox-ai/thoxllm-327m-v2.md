# Thox-ai/ThoxLLM-327M-v2

## Resumen

ThoxLLM-327M-v2 es un modelo de lenguaje decoder-only de 327 millones de parámetros entrenado desde cero por THOX.ai LLC, publicado como checkpoint de investigación bajo licencia Apache-2.0. Se presenta como un modelo "local-first" orientado a inferencia en dispositivo (on-device) y entornos edge dentro del ecosistema propietario de la compañía, con exportación limpia a GGUF para su uso en llama.cpp y Ollama.

Arquitectura transformer estándar con normalización RMSNorm, atención con query grouping (GQA, 16 cabezas de atención y 8 cabezas KV), embeddings rotatorios (RoPE) y feed-forward SwiGLU. Consta de 20 capas, dimensión oculta de 1024, FFN intermedio de 3413, vocabulario de 50.304 tokens y una longitud máxima de contexto de 2048 tokens. Los pesos están en bfloat16 con embeddings atados (tied embeddings).

Su relevancia es limitada y debe interpretarse como la de un experimento de entrenamiento from-scratch más que como un modelo de producción: los resultados publicados en la evaluación estándar de THOX son 0,0% en GSM8K, 1,3% en MATH niveles 1-4 y 1,3% en ARC-Challenge, con una mediana de 4096 tokens de respuesta (el máximo configurado) en las tres pruebas. No soporta tool calling nativo. Es útil, por tanto, como referencia técnica de arquitectura compacta y como base para experimentación, no como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (custom `thoxllm`), RMSNorm, GQA, RoPE, SwiGLU |
| Parametros totales | 324.162.560 (~327M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos originales en bfloat16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) y GGUF (Q4_K_M) |

Datos adicionales de arquitectura: 20 capas, hidden size 1024, 16 cabezas de atención, 8 cabezas KV (GQA), FFN intermedio 3413, vocabulario 50.304, embeddings atados, dtype bfloat16.

## Arquitectura y entrenamiento

El modelo sigue un diseño transformer decoder-only convencional con las modificaciones habituales de los modelos modernos: RMSNorm para normalización, atención con GQA (8 cabezas KV frente a 16 de query, ratio 2:1), RoPE para codificación posicional y feed-forward SwiGLU con dimensión intermedia de 3413. Los embeddings de entrada y salida están atados, lo que reduce el recuento de parámetros. El `config.json` no incluye la clave `architectures`, por lo que la carga con `AutoModel` de transformers puede fallar y se requiere el paquete propietario `thoxllm` o bien la build GGUF.

No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La model card indica explícitamente que las afirmaciones de la sección descriptiva provienen de una versión anterior de la ficha y no fueron re-medidas. No se documenta ninguna innovación técnica destacable (decodificación especulativa, atención lineal, modos de razonamiento) más allá de la arquitectura base.

## Capacidades

- Generación de texto autoregresiva en inglés, con contexto máximo de 2048 tokens.
- Razonamiento aritmético y matemático: los resultados publicados son 0,0% en GSM8K y 1,3% en MATH niveles 1-4, es decir, capacidad prácticamente nula en estas tareas.
- Razonamiento de sentido común y preguntas de opción múltiple: 1,3% en ARC-Challenge.
- Tool calling / function calling: no soportado (la build de Ollama no declara la capacidad de herramientas y las 146 pruebas de function calling no se ejecutaron).
- Agentes y razonamiento multi-paso: no soportado de forma fiable; la mediana de 4096 tokens de respuesta sugiere que el modelo tiende a agotar el presupuesto de generación sin converger a una respuesta.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se documentan visión, audio ni modo de pensamiento (thinking mode). La evaluación se realizó sin modo de razonamiento.

## Casos de uso

- Experimentación académica con arquitecturas compactas: sirve como referencia reproducible de un decoder de 327M con GQA y SwiGLU para estudiar curvas de pérdida y comportamiento de entrenamiento from-scratch.
- Base para fine-tuning específico de dominio: al estar bajo Apache-2.0 y pesar 648 MB en bfloat16, es viable ajustarlo en una única GPU consumer para tareas acotadas de clasificación o generación de plantillas.
- Pruebas de integración del stack THOX: útil para validar pipelines de exportación a GGUF, carga en llama.cpp y despliegue en Ollama antes de migrar a modelos mayores.
- Inferencia en dispositivo con recursos muy limitados: la build Q4_K_M ocupa 299 MB y puede ejecutarse en CPU o GPU de gama baja, adecuada para demos de latencia y consumo en edge.
- Evaluación de harness de benchmarks: permite validar el arnés de evaluación estándar de THOX (GSM8K, MATH L1-4, ARC-C, 150 ítems por conjunto) con un modelo de referencia conocido.
- Generación de texto de relleno o completado corto en entornos sin conectividad, siempre que no se requiera precisión factual ni razonamiento.
- Docencia sobre cuantización: ejemplo práctico de comparación entre pesos bfloat16 (648 MB) y Q4_K_M (299 MB) en términos de tamaño y comportamiento.

## Benchmarks y rendimiento

Resultados de la evaluación estándar de THOX, ejecutada el 2026-12-13 sobre la build publicada en Ollama, 150 ítems por conjunto, seed por ítem, sin modo de pensamiento y con system prompt neutro:

| Test | Base | ThoxLLM-327M-v2 |
|---|---|---|
| GSM8K accuracy | no medido | 0,0% |
| MATH L1-4 accuracy | no medido | 1,3% |
| ARC-Challenge accuracy | no medido | 1,3% |
| GSM8K mediana de tokens de respuesta | no medido | 4.096 |
| MATH mediana de tokens de respuesta | no medido | 4.096 |
| ARC mediana de tokens de respuesta | no medido | 4.096 |
| Tool calls (nativo / exacto) | no medido | no soportado |

El autor advierte que los conjuntos pequeños implican un margen de ±4 puntos a 150 ítems y ±7 a 50 ítems, medidos en un único PC, por lo que diferencias cercanas deben considerarse empates. No hay columna base porque el modelo es un original de THOX sin modelo de referencia previo. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,65 GB con pesos bfloat16 en FP16/BF16; en torno a 0,3-0,4 GB con la cuantización Q4_K_M (archivo de 299 MB) más overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; una RTX 3060, RTX 4060 o superior es más que suficiente. Para bfloat16 nativo, una GPU con soporte BF16 (Ampere en adelante) evita conversiones.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada de los últimos años, e incluso en iGPU y CPU.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxllm:327m-v2-q4_k_m` o `ollama run hf.co/Thox-ai/ThoxLLM-327M-v2-GGUF:Q4_K_M`), llama.cpp con la build GGUF, y el paquete propietario `thoxllm` para los pesos safetensors. La carga con `AutoModel` de transformers no está garantizada por la ausencia de la clave `architectures`.
- Latencia y throughput: no disponibles. El autor no publica métricas de velocidad; la mediana de 4096 tokens de respuesta en las tres pruebas sugiere generación hasta el límite de tokens sin corte temprano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxLLM-327M-v2 | ~327M | 2048 | GSM8K 0,0%, MATH L1-4 1,3%, ARC-C 1,3% | Apache-2.0 | HF (safetensors + GGUF), Ollama |
| SmolLM2-360M | 360M | 8192 | No disponible en esta ficha | Apache-2.0 | HF, llama.cpp, Ollama |
| Qwen2.5-0.5B | 494M | 32.768 | No disponible en esta ficha | Apache-2.0 | HF, llama.cpp, Ollama |
| TinyLlama-1.1B | 1.1B | 2048 | No disponible en esta ficha | Apache-2.0 | HF, llama.cpp, Ollama |

La comparación cuantitativa con alternativas no puede establecerse con rigor porque la información disponible solo incluye los benchmarks del modelo de THOX; los datos de los modelos comparables no se han verificado en esta ficha y se indican como no disponibles. En términos de contexto y ecosistema, ThoxLLM-327M-v2 queda por detrás de alternativas como SmolLM2-360M o Qwen2.5-0.5B, que ofrecen ventanas de contexto considerablemente mayores y están integradas en los mismos runners (llama.cpp, Ollama).

## Limitaciones y advertencias

- Rendimiento muy bajo en razonamiento: 0,0% en GSM8K, 1,3% en MATH L1-4 y 1,3% en ARC-Challenge. No es adecuado para tareas que requieran cálculo, lógica o conocimiento factual.
- Tendencia a agotar el presupuesto de generación: mediana de 4096 tokens de respuesta en las tres pruebas, lo que indica respuestas largas sin convergencia y riesgo de bucles.
- Tool calling no soportado: la build de Ollama no declara la capacidad de herramientas y las pruebas de function calling no se ejecutaron. No es apto para pipelines de agentes.
- Contexto corto: 2048 tokens, insuficiente para conversaciones multi-turno largas, análisis de documentos o RAG con contexto extenso.
- Solo inglés: la model card declara únicamente `en`; no hay evidencia de capacidades multilingües.
- Riesgo elevado de alucinación: un modelo de 327M sin alineación documentada ni datos de entrenamiento publicados tiende a generar texto plausible pero incorrecto. No debe usarse en producción sin verificación humana.
- Carga no estándar: el `config.json` carece de la clave `architectures`, por lo que `AutoModel` de transformers puede fallar; requiere el paquete `thoxllm` o la build GGUF.
- Estado de checkpoint de investigación: la propia model card lo etiqueta como "RESEARCH CHECKPOINT" y advierte que no es un asistente público alineado en seguridad salvo que se despliegue tras salvaguardas.
- Sin datos de entrenamiento publicados: no se conocen tokens, composición del dataset ni proceso de alineación, lo que impide evaluar sesgos de forma sistemática.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de garantías y el bajo rendimiento desaconsejan su uso en productos orientados al usuario final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxLLM-327M-v2
- Build GGUF: https://huggingface.co/Thox-ai/ThoxLLM-327M-v2-GGUF
- Repositorio del modelo en Ollama: https://ollama.com/Thox-ai/thoxllm
- Página del fabricante: https://thox.ai
