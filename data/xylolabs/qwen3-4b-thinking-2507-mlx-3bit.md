# Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-3bit es una version cuantizada a 3 bits en formato MLX del modelo Qwen/Qwen3-4B-Thinking-2507, publicada por Xylolabs. Se trata de un modelo de lenguaje causal de 4.0B parametros (3.6B no-embedding) especializado en modo "thinking", es decir, genera cadenas de razonamiento antes de la respuesta final, con una ventana de contexto nativa de 262.144 tokens.

El modelo original lo desarrolla el equipo Qwen (Alibaba) y esta orientado a tareas de razonamiento complejo: matematicas, ciencia, codigo y uso de herramientas, con mejoras sustanciales respecto a la version anterior Qwen3-4B-Thinking en benchmarks como AIME25 (81.3 frente a 65.6) o LiveCodeBench v6 (55.2 frente a 48.4). La relevancia de esta release concreta radica en la cuantizacion a 3 bits en MLX, que reduce el tamano del repo a 2.06 GB para permitir ejecucion en Apple Silicon con memoria limitada.

La ficha se centra en la version MLX 3-bit, pero incluye datos del modelo base cuando son relevantes para evaluar capacidades y rendimiento. Cabe destacar que el modelo solo soporta modo thinking: no existe un modo instruct sin razonamiento, y el chat template inyecta automaticamente etiquetas think, por lo que las respuestas consumen mas tokens de salida de lo habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA (32 cabezas Q, 8 KV) |
| Parametros totales | 4,0B (3,6B no-embedding) |
| Parametros activos | No aplica (modelo denso) |
| Capas | 36 |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 3 bits (MLX); el autor publica tambien versiones 4-bit y 8-bit |
| Idiomas soportados | No disponible en la ficha (el modelo base es multilingue con datos de MultiIF, MMLU-ProX, INCLUDE y PolyMATH) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 2,1 GB) |
| Libreria | mlx (ml-explore/mlx-lm) |
| Tamano de pesos | 2,06 GB en cuantizacion 3-bit |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal decoder-only de 36 capas con 4,0B parametros totales (3,6B sin contar embeddings), atencion con Grouped Query Attention (32 cabezas para Q y 8 para KV) y una ventana de contexto nativa de 262.144 tokens. El entrenamiento paso por fases de preentrenamiento y post-entrenamiento, incluyendo tecnicas de refuerzo de capacidades de razonamiento para producir cadenas de pensamiento extendidas. El checkpoint concreto referenciado es `768f209d9ea8` del modelo original.

La version de Xylolabs es una conversion y cuantizacion post-entrenamiento a 3 bits en MLX, generada a partir de los pesos originales. La cuantizacion utiliza un esquema de 3 bits con grupo de cuantizacion (los detalles exactos de group size y metodo no se detallan en la model card), y el autor indica que esta pensada para uso con memoria limitada ("below 4.5 bits per weight: for memory-limited use"). La evaluacion de la cuantizacion se mide contra la referencia BF16 usando KL divergence en WikiText-2 y chats, ademas de top-1 agreement.

## Capacidades

- Razonamiento extendido en modo thinking obligatorio: el modelo genera cadenas de razonamiento largas antes de la respuesta final (el autor recomienda su uso en tareas de alta complejidad).
- Razonamiento logico, matematicas avanzadas y ciencia: mejora sustancial respecto a Qwen3-4B-Thinking en AIME25, HMMT25, GPQA y SuperGPQA.
- Generacion de codigo: soporta tareas de coding competitivo (LiveCodeBench v6, OJBench) y evaluacion CFEval.
- Soporte de tool calling y uso de herramientas: evaluado en BFCL-v3 (71.2) y en el suite TAU (TAU1 y TAU2), con mejora notable en despliegue de agentes de varias interacciones.
- Capacidades de agente: seguir instrucciones complejas y mantener estado a lo largo de varias interacciones (IFEval 87.4, Arena-Hard v2 34.9).
- Capacidades multilingues: el modelo base fue evaluado en MultiIF (77.3), MMLU-ProX (64.2), INCLUDE (64.4) y PolyMATH (46.2).
- Generacion de texto creativo y escritura (Creative Writing v3 75.6, WritingBench 83.3).
- Contexto largo de 262.144 tokens nativos, evaluado en tareas de entendimiento long-context.
- Modo thinking: el chat template añade etiquetas think por defecto; la salida puede contener solo la etiqueta de cierre think sin etiqueta de apertura explicita.
- No soporta modo "non-thinking": el modelo fue afinado solo para thinking, por lo que `enable_thinking=True` no es necesario.

## Casos de uso

- Razonamiento matematico automatizado: el modelo puede resolver problemas de competicion (AIME, HMMT) generando cadenas de pensamiento largas; es adecuado para un asistente de resolucion paso a paso porque su rendimiento en AIME25 supera al de modelos mas grandes como Qwen3-30B-A3B Thinking (81.3 frente a 70.9), y el contexto de 262K permite trabajar con enunciados con mucho contexto adicional.
- Generacion de codigo en pipelines de evaluacion y tutoring: el modelo obtiene 55.2 en LiveCodeBench v6 y 1852 en CFEval, lo que lo hace util como generador de soluciones y revisores de codigo en entornos con restricciones de memoria (2,06 GB de pesos).
- Agentes conversacionales con uso de herramientas: BFCL-v3 de 71.2 y TAU2-Retail de 53.5 indican que el modelo puede orquestar llamadas a funciones y gestionar flujos de compra o atencion al cliente en varias interacciones, con la ventaja de que corre en un portatil Apple Silicon en formato 3-bit.
- Asistente de investigacion y Q&A cientifica: GPQA de 65.8 y MMLU-Redux de 86.1 lo hacen apto para responder preguntas de nivel posgrado con contexto largo donde se inyectan articulos completos (262K tokens).
- Procesamiento de documentos extensos en local: con 262.144 tokens de contexto, el modelo puede resumir o extraer informacion de contratos, informes o libros completos en un Mac con memoria limitada, sin necesidad de subir los datos a la nube.
- Atencion al cliente multilingue con contexto largo: las puntuaciones de MultiIF (77.3) y el contexto nativo permiten gestionar conversaciones de varias interacciones con historial de varias decenas de miles de tokens en el propio dispositivo.
- Generacion de contenido creativo y redaccion asistida: Creative Writing v3 de 75.6 y WritingBench de 83.3 lo hacen util para borradores, resumenes y copy, aunque con el caveat del coste en tokens de salida por el modo thinking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado a 3 bits en tareas de evaluacion estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 3-bit (esta ficha) | 2,06 GB | 0,101756 | 87,28% | 0,104437 | 87,78% | 0,087469 | 86,24% | 7/7 |
| 4-bit | 2,32 GB | 0,055407 | 88,86% | 0,061059 | 89,20% | 0,067007 | 87,63% | no disponible |
| 8-bit | 4,27 GB | 0,001442 | 98,27% | 0,002618 | 98,65% | 0,001809 | 97,86% | no disponible |

Benchmarks del modelo base Qwen3-4B-Thinking-2507 (en BF16, proporcionados por Qwen) comparados con Qwen3-4B Thinking y Qwen3-30B-A3B Thinking:

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |
| MMLU-ProX | 73,1 | 61,0 | 64,2 |
| INCLUDE | 71,9 | 61,8 | 64,4 |
| PolyMATH | 46,1 | 40,0 | 46,2 |

Notas de evaluacion del modelo base: en tareas muy exigentes (PolyMATH y todas las de razonamiento y codigo) se uso una longitud de salida de 81.920 tokens; en el resto, 32.768. Arena-Hard v2 se reporta como win rate evaluado por GPT-4.1.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: los pesos ocupan 2,06 GB en 3-bit; con overhead de KV cache y activaciones, la ejecucion tipica en MLX ronda los 3-4 GB para contextos moderados y crece con la longitud de contexto (la ventana nativa de 262K exige mucha mas memoria para KV cache).
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (chips M1/M2/M3/M4 con memoria unificada). Puede ejecutarse en modelos base de 8 GB y superiores con margen; para contextos largos conviene un chip con 16 GB o mas.
- No es compatible de forma directa con GPUs NVIDIA/AMD via MLX; para esas plataformas habria que usar el modelo base en formato compatible (GGUF/transformers) o las versiones equivalente.
- Cabe en GPU de consumo Apple Silicon de gama base; en GPU de consumo NVIDIA no aplica esta cuantizacion concreta (la 3-bit MLX es especifica de MLX).
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit --prompt "Hello"`), y la guia del Model Zoo de Xylolabs. Otras opciones como vLLM, llama.cpp o Ollama no se mencionan para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La cuantizacion a 3 bits reduce el ancho de banda de memoria respecto a 4/8 bits, pero no se han publicado cifras concretas de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-MLX-3bit (esta ficha) | 4,0B (3,6B no-emb) | 262.144 | Apache 2.0 | MLX safetensors, 2,06 GB | 3-bit, pensado para memoria limitada; fidelidad top-1 ~86-87% frente a BF16 |
| Qwen3-4B-Thinking-2507-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | MLX, 2,32 GB | Mejor fidelidad (top-1 88-89%) por solo 260 MB mas |
| Qwen3-4B-Thinking-2507-MLX-8bit | 4,0B | 262.144 | Apache 2.0 | MLX, 4,27 GB | Fidelidad casi BF16 (top-1 98%), requiere mas memoria |
| Qwen3-4B-Thinking-2507 (BF16) | 4,0B | 262.144 | Apache 2.0 | transformers/safetensors | Referencia sin cuantizar; tamanos de pesos no disponibles en la ficha |
| Qwen3-30B-A3B Thinking | 30B (MoE) | no disponible | Apache 2.0 (heredada de Qwen) | transformers | Mejor en varios benchmarks de conocimiento (MMLU-Pro 78,5), pero mayor coste de memoria |

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de fidelidad medible: top-1 agreement de 87,28% en WikiText-2 y 87,78% en chat frente a BF16. El autor la recomienda solo para entornos con memoria limitada; si hay margen, la version 4-bit ofrece mejor relacion tamano/calidad.
- El modelo solo funciona en modo thinking: no existe modo instruct, lo que incrementa significativamente el numero de tokens generados por respuesta y, con ello, la latencia y el coste.
- El chat template añade etiquetas think de forma automatica; las integraciones que no respeten dicho template pueden degradar la calidad.
- Riesgo de alucinacion inherente a modelos de 4B: en tareas de conocimiento abierto y hechos especificos conviene validar las respuestas, especialmente con cuantizacion 3-bit donde la fidelidad al modelo original es menor.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un modelo multilingue entrenado principalmente en ingles y chino, el rendimiento en otros idiomas (incluido castellano) puede ser inferior al de ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero conviene revisar los archivos LICENSE del repo y del modelo base por si hay condiciones adicionales.
- Limitaciones de formato: esta cuantizacion esta pensada exclusivamente para Apple Silicon via MLX; no se puede usar directamente en CUDA, ROCm o CPU sin herramientas compatibles con MLX.
- El contexto nativo de 262K requiere memoria considerable para KV cache; en dispositivos con 8 GB puede no ser practico usar la ventana completa.
- El permalink del checkpoint base es `768f209d9ea8`; conviene fijar la revision al desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante 4-bit de Xylolabs: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Variante 8-bit de Xylolabs: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3 en GitHub: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit/blob/main/BENCHMARKS.md
