# ResonatexIntegratedTechnologies/ResonateX-T1-125M-Talking-GGUF

## Resumen

ResonateX T1 es un modelo de lenguaje compacto tipo decoder-only desarrollado por ResonateX Integrated Technologies, entrenado desde inicialización aleatoria (no es un fine-tune de Llama ni de ningún otro modelo preentrenado). Con 125.857.536 parámetros y 18 bloques Transformer, está diseñado con un objetivo explícito: aprender a conversar en inglés antes que maximizar la memorización de hechos. Esta distribución GGUF es la versión de inferencia local del modelo base en SafeTensors.

El modelo emplea una arquitectura moderna pero minimalista: Grouped-Query Attention con 12 cabezas de consulta y 4 de clave/valor, RoPE, RMSNorm y SwiGLU, con un vocabulario de 16.384 tokens y una ventana de contexto de 2.048 tokens. Se entrenó sobre aproximadamente 1.000 millones de tokens en BF16 durante 10.173 pasos de optimizador.

Su relevancia actual reside en el nicho de modelos ultraligeros para inferencia local: los ficheros GGUF van desde 78 MiB (Q4_K_M) hasta 240 MiB (BF16), lo que permite ejecutarlo en portátiles, sistemas con poca memoria y dispositivos móviles compatibles mediante llama.cpp, LM Studio u Ollama. Es, sin embargo, un modelo de investigación experimental sin evaluación estandarizada de benchmarks ni validación de seguridad para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM) |
| Parametros totales | 125.857.536 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (SafeTensors en el modelo base) |
| Bloques Transformer | 18 |
| Hidden size | 768 |
| Tamano FFN | 2.048 |
| Cabezas de consulta / KV | 12 / 4 (GQA) |
| Dimension de cabeza | 64 |
| Normalizacion | RMSNorm (pre-norm) |
| Activacion FFN | SwiGLU |
| Codificacion posicional | RoPE (dimensiones pares/impares adyacentes) |
| Vocabulario | 16.384 |
| Embeddings | Atados (entrada/salida compartidos) |
| Tokens de entrenamiento | 1.000.046.592 |
| Pasos de optimizador | 10.173 |
| Precision de origen | BF16 |
| Objetivo de entrenamiento | Causal Language Modeling |

## Arquitectura y entrenamiento

ResonateX T1 es un Transformer decoder-only compacto con 18 bloques, hidden size de 768 y FFN de 2.048. Usa Grouped-Query Attention con 12 cabezas de consulta y 4 de clave/valor, lo que reduce el coste de memoria KV en inferencia manteniendo la expresividad de las consultas. La codificación posicional es RoPE con rotación de dimensiones pares/impares adyacentes, la normalización es RMSNorm en configuración pre-norm y la FFN emplea SwiGLU. Los embeddings de entrada y la cabeza LM están atados, de modo que no existe una matriz de salida separada; esto reduce el número de parámetros y explica que las cuantizaciones Q5_K_M y Q4_K_M mantengan el tensor de embeddings en Q8_0 para preservar la calidad de los logits.

El entrenamiento partió de inicialización aleatoria, sin pesos preentrenados de terceros, sobre 1.000.046.592 tokens en BF16 durante 10.173 pasos de optimizador. La model card no detalla la composición del dataset, la mezcla de datos, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones; tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal. El objetivo declarado es el modelado de lenguaje causal orientado a comportamiento conversacional en inglés.

## Capacidades

- Generación de texto en inglés con objetivo de modelado de lenguaje causal.
- Comportamiento conversacional: el modelo está orientado explícitamente a "aprender a hablar", es decir, a producir respuestas coherentes en diálogo antes que a memorizar conocimiento factual.
- Generación de texto multi-turno dentro de la ventana de 2.048 tokens.
- Inferencia local en runtimes GGUF: llama.cpp, LM Studio, Ollama y otros compatibles.
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no documentado en la información disponible.
- Razonamiento multi-paso y agentes: no documentado; el tamaño y el contexto hacen improbable un rendimiento fiable en estas tareas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Prototipado de chatbots locales en inglés: el modelo puede gestionar conversaciones multi-turno dentro de sus 2.048 tokens de contexto y ejecutarse en un portátil sin GPU dedicada, lo que lo hace útil para validar flujos conversacionales antes de escalar a modelos mayores.
- Aplicaciones de escritorio con LM Studio u Ollama: al distribuirse en GGUF con variantes desde 78 MiB, se puede integrar como asistente embebido en herramientas de escritorio con requisitos de memoria mínimos.
- Experimentación educativa y de investigación: al estar entrenado desde cero y documentar su arquitectura completa (18 bloques, GQA, RoPE, SwiGLU), sirve como banco de pruebas reproducible para estudiar el comportamiento de modelos pequeños.
- Generación de texto creativo breve: respuestas conversacionales, borradores y texto de relleno en inglés donde la fidelidad factual no es crítica y prima la latencia baja.
- Inferencia en dispositivos móviles o sistemas embebidos compatibles con llama.cpp: la variante Q4_K_M (78 MiB) permite desplegar el modelo en entornos con memoria muy limitada.
- Filtrado o clasificación ligera de texto en inglés: al ser un modelo causal pequeño, puede usarse para tareas de continuación y puntuación de texto en pipelines de bajo coste, siempre con validación previa.
- Base para fine-tuning experimental: la licencia Apache 2.0 y el tamaño reducido facilitan ajustes posteriores en dominios concretos con recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo no ha pasado por una evaluación estandarizada exhaustiva ni por validación de seguridad para producción.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las variantes GGUF; el fichero más grande (BF16, 240,65 MiB) requiere aproximadamente 0,3-0,5 GB de memoria incluyendo overhead del runtime.
- Tamanos de fichero: BF16 240,65 MiB; Q8_0 128,15 MiB; Q5_K_M 89,67 MiB; Q4_K_M 78,07 MiB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo está pensado para CPU y sistemas de baja memoria. Funciona en RTX 4090, RTX 3060 o incluso sin GPU dedicada.
- Cabe en cualquier GPU consumer y en la mayoría de sistemas integrados; también en dispositivos móviles compatibles con llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y otros runtimes compatibles con GGUF; el modelo base en SafeTensors puede ejecutarse con Transformers/PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (125M parámetros), se espera latencia muy baja en CPU y prácticamente instantánea en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ResonateX T1 | 125,86M | 2.048 | Inglés | Apache 2.0 | GGUF, SafeTensors |
| SmolLM-135M (HuggingFace) | 135M | 2.048 | Inglés | Apache 2.0 | SafeTensors, GGUF |
| Qwen2.5-0.5B | 494M | 32.768 | Multilingüe | Apache 2.0 | SafeTensors, GGUF |
| TinyLlama-1.1B | 1,1B | 2.048 | Inglés | Apache 2.0 | SafeTensors, GGUF |

La comparativa se ofrece a título orientativo de categoría (modelos ultraligeros); no se dispone de datos de rendimiento comparativo de ResonateX T1 frente a estas alternativas, por lo que no es posible establecer una comparación cuantitativa de calidad.

## Limitaciones y advertencias

- Modelo experimental de investigación: no ha superado evaluación estandarizada de benchmarks ni validación de seguridad para producción.
- Riesgo elevado de alucinación: el objetivo declarado prioriza el comportamiento conversacional sobre la memorización factual, por lo que la fidelidad de los datos generados es limitada.
- Contexto corto: 2.048 tokens restringen tareas que requieran documentos largos o conversaciones extensas.
- Solo inglés: no se documenta soporte de otros idiomas; el rendimiento en castellano u otras lenguas no está garantizado.
- Sesgos: no se documentan análisis de sesgo; al entrenarse desde cero sobre un corpus no descrito, los sesgos del dataset son desconocidos.
- Sin soporte documentado de tool calling ni razonamiento multi-paso fiable.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni validación de seguridad; cualquier despliegue en producción requiere evaluación propia.
- El tensor de embeddings se mantiene en Q8_0 en las variantes Q5_K_M y Q4_K_M, lo que aumenta ligeramente el tamaño del fichero respecto a una cuantización uniforme.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ResonatexIntegratedTechnologies/ResonateX-T1-125M-Talking-GGUF
- Modelo base (SafeTensors): https://huggingface.co/ResonatexIntegratedTechnologies/ResonateX-T1
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
