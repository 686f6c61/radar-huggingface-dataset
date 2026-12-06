# TreeLoys/MicroLLM-128M-ru-en

## Resumen

MicroLLM-128M-ru-en es un modelo de lenguaje bilingüe (ruso e inglés) de 128.968.704 parámetros, desarrollado por TreeLoys y entrenado desde cero en una única GPU de consumo (NVIDIA GeForce RTX 5070, 12 GB). Es el sucesor del MicroLLM-64M-ru-en, con el doble de parámetros, un 29 % más de tokens de preentrenamiento y una fuente de datos adicional. El objetivo del proyecto es servir como artefacto de investigación y línea base para experimentos con modelos pequeños, no como asistente utilizable en producción.

La arquitectura es un transformer decoder-only de estilo Llama con 12 capas, hidden size 768, atención causal con RoPE y GQA (12 cabezas de consulta y 4 de clave/valor), FFN SwiGLU con dimensión intermedia 3072, RMSNorm y embeddings de entrada y salida atados. La longitud de contexto es de 1024 tokens y el vocabulario de 32.735 tokens BPE byte-level, reutilizado del modelo anterior de 64M.

El entrenamiento total fue de unos 2,78B tokens (2,58B de preentrenamiento y 0,20B de instruction tuning) en aproximadamente 18 horas de GPU. El presupuesto de preentrenamiento sigue la regla Chinchilla de 20 tokens por parámetro. El modelo es relevante como referencia metodológica: demuestra qué se puede conseguir con un presupuesto mínimo de cómputo y datos descargados del Hub, y publica métricas de bits por byte comparables entre versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 128.968.704 (103,8M sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Otra: mixed-data-research-only (licencia personalizada del autor) |
| Formato de pesos | safetensors (LlamaForCausalLM nativo, sin trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con hidden size 768. La atención es causal con RoPE (theta 10.000) y GQA: 12 cabezas de consulta de 64 dimensiones y 4 cabezas de clave/valor. La FFN usa SwiGLU con dimensión intermedia 3072, la normalización es RMSNorm (eps 1e-6) en configuración pre-norm, no hay sesgos y los embeddings de entrada y salida están atados. Respecto al modelo de 64M, el hidden size creció de 512 a 768, la FFN de 1536 a 3072 y las cabezas de 8 a 12, mientras que las capas bajaron de 16 a 12. El tokenizador y la longitud de contexto se mantienen, lo que permite comparar bits/byte y nats/token entre ambas versiones.

El preentrenamiento consumió 2,58B tokens con una mezcla dominada por Wikipedia rusa (19,0 %), web rusa de fineweb-2 (19,0 %), web educativa inglesa de fineweb-edu (15,2 %) y libros de texto sintéticos de cosmopedia (13,3 %). Se incluyeron fuentes de código (starcoderdata y github-code-clean), datos de instrucciones convertidos a texto plano (smoltalk, saiga_scored, ru_instruct_gpt4, ru_turbo_alpaca, oasst1_ru) y un diccionario enciclopédico ruso de 2013 (`km2013`, 85.185 artículos) que se repite 5,8 épocas. Algunas fuentes pequeñas se repiten hasta 25 épocas, lo que aumenta el riesgo de sobreajuste en esos dominios. El instruction tuning posterior añadió 0,20B tokens usando mezclas SFT como tulu-3-sft-mixture, ultrachat_200k, no_robots, MetaMathQA, MathInstruct, gsm8k, hendrycks_math, Magicoder-Evol-Instruct y Magicoder-OSS-Instruct. No se menciona RLHF ni DPO en la información disponible. El entrenamiento se realizó con un bucle de PyTorch plano, sin frameworks de entrenamiento distribuido, a 42.000 tokens/s durante 16,8 horas de preentrenamiento.

## Capacidades

- Generación de texto gramatical en ruso e inglés, manteniendo el formato de turnos de asistente con etiquetas `im_start` e `im_end`.
- Escritura de funciones cortas de Python correctas en algunos casos.
- Respuesta correcta a preguntas simples en una parte de los intentos.
- Razonamiento básico y matemáticas muy limitados: no realiza aritmética fiable.
- Soporte de plantilla de chat con rol de sistema opcional.
- Capacidad multilingüe limitada a ruso e inglés.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Línea base para experimentos de modelos pequeños: sirve para comparar arquitecturas, mezclas de datos y recetas de entrenamiento con un presupuesto de una sola GPU consumer, gracias a sus métricas reproducibles de bits/byte.
- Estudio de tokenizadores bilingües: al compartir tokenizador con el modelo de 64M, permite aislar el efecto del tamaño del modelo en la eficiencia de compresión (bits/byte) sobre ruso e inglés.
- Generación de texto corto en ruso para tareas de aumento de datos o prototipado, con la advertencia de que la calidad factual es muy baja y requiere revisión humana.
- Enseñanza y divulgación: ilustra el ciclo completo de preentrenamiento e instruction tuning desde cero con datos del Hub, útil en cursos y tutoriales.
- Pruebas de pipelines de inferencia (transformers, text-generation-inference) con un modelo de 0,5 GB que cabe en cualquier GPU y en CPU.
- Investigación sobre repetición de datos y sobreajuste: la mezcla incluye fuentes pequeñas repetidas hasta 25 épocas, lo que permite estudiar el efecto en la calidad final.
- Evaluación de estrategias de decodificación: el modelo muestra bucles con decodificación greedy y requiere sampling con temperatura 0,2–0,3, lo que lo convierte en un caso de estudio para calibrar parámetros de generación.

## Benchmarks y rendimiento

| Metrica | MicroLLM-128M | MicroLLM-64M | Qwen2.5-0.5B-Instruct |
|---|---|---|---|
| Bits/byte en texto held-out antes de instruction tuning | 0,875 | 0,916 | No disponible |
| Bits/byte en web inglesa tras instruction tuning | 1,124 | 1,210 | 0,847 |
| Bits/byte en ruso tras instruction tuning | 0,661 | 0,749 | 0,672 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas publicadas son de compresión (bits/byte), que miden la perplejidad del modelo y no su calidad en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precisión original (fp32/fp16 según pesos), alrededor de 0,3 GB en cuantización de 8 bits y 0,15 GB en 4 bits (estimaciones a partir del tamaño del repo de 0,5 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo se entrenó en una RTX 5070 de 12 GB, pero la inferencia cabe en GPUs mucho menores.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (referencia), text-generation-inference (el modelo declara endpoints compatibles), llama.cpp y Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput estimados: no disponibles. El autor reporta 42.000 tokens/s durante el entrenamiento en una RTX 5070, pero no publica cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MicroLLM-128M-ru-en | 128,9M | 1024 | mixed-data-research-only | Hugging Face, transformers | Bilingüe ru/en, entrenado desde cero en una GPU consumer |
| MicroLLM-64M-ru-en | 64M | 1024 | No disponible en la información | Hugging Face | Predecesor directo, misma receta y tokenizador |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache 2.0 (según el modelo original) | Hugging Face, múltiples runtimes | Mucho mayor, mejores métricas de bits/byte en inglés y licencia permisiva |

La comparación con Qwen2.5-0.5B-Instruct es la única referencia numérica publicada por el autor: el modelo de 128M obtiene 1,124 bits/byte en inglés frente a 0,847 del Qwen, pero en ruso se acerca (0,661 frente a 0,672). No se dispone de comparaciones con otros modelos pequeños bilingües en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento factual casi nulo: el autor lo describe explícitamente como un artefacto de investigación, no como un asistente utilizable.
- No realiza aritmética de forma fiable.
- Pierde restricciones en cuanto la respuesta crece.
- Entra en bucles con decodificación greedy; es necesario usar sampling con temperatura 0,2–0,3.
- Contexto muy corto (1024 tokens), insuficiente para conversaciones largas o documentos extensos.
- Riesgo de alucinación elevado por el tamaño y el presupuesto de entrenamiento.
- Sesgos potenciales derivados de fuentes como `kjj0/4chanpol` (posts de foro) y de la sobrerrepresentación de Wikipedia rusa y web rusa.
- La licencia `mixed-data-research-only` es personalizada y restringe el uso; no se detallan los términos exactos en la información disponible, por lo que conviene revisar el archivo de licencia antes de cualquier uso comercial.
- El modelo se entrenó con fuentes pequeñas repetidas hasta 25 épocas, lo que puede provocar sobreajuste y memorización en esos dominios.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TreeLoys/MicroLLM-128M-ru-en
- Predecesor MicroLLM-64M-ru-en: https://huggingface.co/TreeLoys/MicroLLM-64M-ru-en
- Paper sobre leyes de escala (Chinchilla): https://arxiv.org/abs/2203.15556
- Paper sobre FineWeb-2: https://arxiv.org/abs/2406.17557
- Paper sobre SmolLM: https://arxiv.org/abs/2402.03599
