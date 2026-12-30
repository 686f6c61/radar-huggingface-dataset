# prithivMLmods/Marlin-4B-GGUF

## Resumen

Marlin-4B es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4.200 millones) desarrollado por Konstantinos y Gregory Sarantinos en Simeron Technologies, construido como un ajuste fino del modelo base Qwen/Qwen3.5-4B. Su rasgo diferencial es el denominado "silent reasoning" (razonamiento silencioso): el modelo razona internamente dentro de un presupuesto acotado de hasta 512 posiciones de scratchpad, pero emite respuestas directas y muy concisas (5,0 tokens visibles de media en GPQA Diamond y 8,4 en MATH-500). Conserva la arquitectura híbrida de atención lineal con GQA de 32 capas de Qwen3.5-4B, con un vocabulario de 248.320 tokens y una ventana de contexto de 262.144 tokens, sin añadir parámetros extra.

Es relevante ahora porque propone una alternativa eficiente para despliegues locales: mantiene resultados competitivos en matemáticas, código e instrucciones con un coste de decodificación mucho menor que modelos de mayor tamaño. Según la model card, alcanza un 66,0 % de media en seis exámenes en modo zero-shot greedy y un 70,0 % en diez exámenes, superando a modelos como Qwen3-8B, Phi-4 14B, Ministral 3 o Devstral Small 2 24B en su rango de peso, con una decodificación aproximadamente 3,6 veces más rápida que Qwen3.5-9B. Esta ficha cubre la distribución cuantizada en GGUF publicada por prithivMLmods.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y GQA (32 capas), heredada de Qwen/Qwen3.5-4B |
| Parámetros totales | 4.205.751.296 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens; presupuesto interno de razonamiento de hasta 512 posiciones |
| Tipos de cuantización | BF16, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ4_NL, IQ4_XS, Q2_K, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0, Q4_1, Q4_K_M (y otras variantes GGUF del repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (inferencia con llama.cpp, Ollama, LM Studio, PocketPal AI); BF16 también consumible con Transformers >=5.2.0 y vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y mantiene su arquitectura exacta: 32 capas con atención lineal híbrida, atención de consultas agrupadas (GQA), vocabulario de 248.320 tokens y contexto de 262.144 tokens, sin parámetros adicionales. El post-entrenamiento se realizó en dos fases denominadas "Marlin post-training": primero destilación con scratchpad acotado y regularización de proyección suave (máximo 512 posiciones internas), y después aprendizaje por refuerzo con verificación de resultados sobre matemáticas, ejecución de código y restricciones de instrucciones.

La innovación principal es el razonamiento silencioso: el modelo realiza cadenas de razonamiento internas acotadas y verifica resultados antes de emitir una respuesta directa, lo que reduce drásticamente los tokens visibles. La model card cita el artículo arXiv:2612.39723 como referencia técnica del modelo base y de su método de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés con respuestas concisas.
- Razonamiento interno acotado (silent reasoning) con salida directa; no expone etiquetas think en la respuesta final.
- Resolución de problemas matemáticos y aritméticos (destaca en MATH-500 y GSM8K según benchmarks publicados).
- Generación y evaluación de código; ejecución verificada durante el RL de entrenamiento.
- Seguimiento de instrucciones con restricciones (IFEval).
- Razonamiento científico de nivel avanzado (GPQA Diamond).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: no confirmadas explícitamente en la información disponible.
- Capacidad multilingüe limitada al inglés según los metadatos.
- Formato compatible con Transformers, vLLM (parser de razonamiento deepseek_r1), llama.cpp (con `--reasoning-format deepseek --reasoning-budget 512`), Ollama, LM Studio y PocketPal AI.

## Casos de uso

- Despliegue local en portátiles y equipos de sobremesa: las cuantizaciones Q4_K_M (2,74 GB) e IQ3_M (2,2 GB) caben en equipos con 8 GB de RAM o VRAM, permitiendo inferencia en Apple M4 Max a 114,9 tok/s con Q4_K_M y 106,2 tok/s con IQ3_M.
- Asistentes de programación en el borde (edge): con 86,6 % en HumanEval y 77,8 % en MBPP, el modelo puede integrarse en extensiones de IDE y utilidades de línea de comandos con presupuesto de memoria de 2-3 GB.
- Tutoría y pruebas de matemáticas: el 89,4 % en GSM8K y el 71,8 % en MATH-500, junto con respuestas concisas, lo hacen adecuado para aplicaciones de corrección automática y explicación breve de resultados.
- Cálculo científico y preparación de exámenes: el 54,0 % en GPQA Diamond permite construir asistentes de preguntas de ciencias con bajos requisitos de VRAM.
- Evaluación de código y revisión de fragmentos: el 66,0 % en CRUXEval y el 27,4 % en LiveCodeBench v6 permiten usarlo como validador de ejecución y predicción de salida en pipelines de CI ligera.
- Servidores de inferencia con contexto largo: la ventana de 262.144 tokens permite procesar documentos largos y conversaciones multi-turno en despliegues con vLLM, aunque con latencia mayor en prompt largo.
- Aplicaciones móviles y embebidas: las variantes IQ2 e IQ3 (entre 1,62 GB y 2,2 GB) permiten ejecución en dispositivos con 4 GB de RAM mediante llama.cpp o PocketPal AI.

## Benchmarks y rendimiento

Datos publicados en la model card (modo zero-shot greedy):

| Benchmark | Marlin-4B | Qwen3.5-9B (referencia) | Otros modelos citados |
|---|---|---|---|
| GPQA Diamond | 54,0 % | No disponible | Devstral Small 2 24B, Qwen3-8B, Ministral 3, Phi-4 14B, Gemma 4 E2B citados como superados |
| MATH-500 | 71,8 % | No disponible | — |
| HumanEval | 86,6 % | No disponible | — |
| MBPP | 77,8 % | No disponible | — |
| IFEval | 78,4 % | No disponible | — |
| LiveCodeBench v6 | 27,4 % | No disponible | — |
| MMLU-Redux | 82,5 % | No disponible | — |
| MMLU-Pro | 65,7 % | No disponible | — |
| GSM8K | 89,4 % | No disponible | — |
| CRUXEval | 66,0 % | No disponible | — |

Media de seis exámenes: 66,0 %. Media de diez exámenes: 70,0 %. Tokens visibles: 5,0 en GPQA Diamond y 8,4 en MATH-500 frente a 1.656,5 y 979,9 en Qwen3.5-9B. La decodificación se estima 3,6 veces más rápida que Qwen3.5-9B (11,2 s frente a 40,8 s en una estimación a 100 GB/s).

## Requisitos de hardware

- VRAM estimada: 8,42 GB para BF16; aproximadamente 2,0-2,8 GB para cuantizaciones de 2 a 4 bits; 1,62-2,2 GB para cuantizaciones de 2-3 bits con imatrix.
- GPU recomendadas: cualquier GPU con 8 GB o más para BF16; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100 para cuantizaciones y despliegues de mayor concurrencia.
- GPU de consumo: cabe en tarjetas con 4 GB o más usando cuantizaciones de 2-3 bits, y de forma cómoda en tarjetas de 8 GB con Q4_K_M o IQ4_XS.
- Opciones de despliegue: llama.cpp (build 13368+ con `--reasoning-format deepseek --reasoning-budget 512`), Ollama, LM Studio, PocketPal AI, vLLM (parser de razonamiento deepseek_r1) y Transformers >=5.2.0.
- Throughput y latencia: 114,9 tok/s en Apple M4 Max con Q4_K_M y 106,2 tok/s con IQ3_M; estimación de 11,2 s para una generación de referencia a 100 GB/s (frente a 40,8 s de Qwen3.5-9B). El resto de datos de latencia y concurrencia no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (referencia) | Disponibilidad |
|---|---|---|---|---|---|
| Marlin-4B (este) | 4,2 B | 262.144 | Apache 2.0 | 66,0 % media 6 exámenes; 70,0 % media 10 | GGUF y BF16 en HF |
| Qwen3-8B | 8 B | No disponible | No disponible | Citado como superado por Marlin-4B | Disponible en HF |
| Qwen3.5-9B | 9 B | No disponible | No disponible | 1.656,5 tokens visibles en GPQA Diamond; ~3,6× más lento que Marlin | No disponible |
| Ministral 3 (3B/8B/14B) | 3-14 B | No disponible | No disponible | Citados como superados por Marlin-4B | No disponible |
| Phi-4 14B | 14 B | No disponible | No disponible | Citado como superado por Marlin-4B | No disponible |
| Devstral Small 2 24B | 24 B | No disponible | No disponible | Citado como superado por Marlin-4B | No disponible |

## Limitaciones y advertencias

- Idioma: los metadatos solo declaran inglés; el soporte multilingüe no está garantizado.
- Riesgo de alucinación propio de modelos de 4B, atenuado por el RL con verificación de resultados pero no eliminado; se recomienda validación externa en tareas críticas.
- Sesgos: no hay documentación sobre sesgos de entrenamiento en la información disponible.
- Licencia Apache 2.0: permite uso comercial, aunque conviene verificar los términos de Qwen/Qwen3.5-4B como modelo base.
- El presupuesto de razonamiento acotado (512 posiciones) puede limitar tareas que requieran cadenas deductivas muy largas; presetar el presupuesto según el caso de uso.
- La model card no documenta soporte explícito de tool calling ni de agentes multi-paso.
- El tamaño del repositorio (84,3 GB) corresponde a todas las variantes GGUF; descargar solo el archivo necesario.
- La cifra "66,0 %" se contabiliza con modo zero-shot greedy; resultados con muestreo o few-shot pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/Marlin-4B-GGUF
- Modelo base: https://huggingface.co/SimeronAI/Marlin-4B
- Artículo: https://arxiv.org/abs/2612.39723
- Archivo BF16 GGUF: https://huggingface.co/prithivMLmods/Marlin-4B-GGUF/blob/main/Marlin-4B.BF16.gguf
