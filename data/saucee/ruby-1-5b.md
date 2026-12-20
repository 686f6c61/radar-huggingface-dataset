# Saucee/ruby-1.5b

## Resumen

Ruby-1.5B es un ajuste fino (LoRA fusionado) del modelo DeepSeek-R1-Distill-Qwen-1.5B, desarrollado por Saucee dentro de lo que el autor denomina "neural-surgery programme". El modelo se especializa en dos habilidades concretas: juicio práctico (decisiones cotidianas con autoverificación, tasas base, costes hundidos, señales de negociación y conflictos de valores) y resolución de acertijos de rejilla lógica tipo ZebraLogic. La versión final es la v0.16, publicada el 18 de diciembre de 2026.

La arquitectura subyacente es Qwen2 con 28 capas, dimensión oculta de 1536, 12 cabezas de consulta y 2 de clave-valor (GQA), SwiGLU de 8960 y vocabulario de 151936, con `lm_head` sin atar. El autor indica 1.78B parámetros reales (etiquetados como 1.5B). Se distribuye principalmente como GGUF Q4_K_M de aproximadamente 1.1 GB, pensado para inferencia en CPU a unos 10-15 tokens por segundo con 8 hilos.

Su relevancia radica en que demuestra que un modelo de 1.5B ajustado con currículos autogenerados y evaluación ciega puede alcanzar un 80% de precisión exacta en puzles ZebraLogic 2×2, donde los modelos pequeños suelen puntuar cerca de cero, manteniendo una licencia MIT permisiva y ejecución en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), 28 capas, hidden 1536, 12 q-heads / 2 kv-heads (GQA), SwiGLU 8960, vocab 151936, `lm_head` sin atar |
| Parametros totales | 1.78B (etiquetado como 1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 1.1 GB); pesos fp32 mencionados como opcion para transformers |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M); fp32 mencionado para transformers |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` (MIT) y aplica ajuste fino con LoRA de rango 16 y alfa 32, fusionado posteriormente a fp32. El entrenamiento se realizó en una única RTX 5060 Ti de 16 GB durante aproximadamente 5 horas de GPU. La cadena de versiones documentada por el autor va de v0.1 a v0.16 e incluye tres rondas de SFT sobre un currículo autogenerado de 60.000 puzles ZebraLogic de seis tamaños (2×2 a 3×4), generados con un generador y un solucionador de propagación de restricciones que garantiza solución única, junto con épocas de continuación. También se aplicó una ronda de DPO/VGPR (beta 0.3, 2 épocas) sobre 191 pares calificados por veredicto para la parte de juicio, y una técnica de "CJK output-veto" en la v0.6 que puso a cero 31.098 filas del `lm_head` para suprimir salidas en chino, japonés y coreano.

El protocolo de evaluación es pre-registrado y ciego: para el banco de juicio se usan 18 preguntas cotidianas con 4 muestras cada una (temperatura 0.8, top_p 0.9), rúbrica binaria de 3 ítems y calificación ciega por un único evaluador (agente de frontera). Para ZebraLogic se usa `allenai/ZebraLogicBench` en modo grid, 40 puzles por tamaño, decodificación greedy y un máximo de 600 tokens nuevos. El conjunto de test de ZebraLogic nunca estuvo en los datos de entrenamiento. El autor advierte que las versiones v0.12 a v0.16 no se volvieron a calificar en el banco de juicio, por lo que v0.16 es un descendiente especializado en ZebraLogic de la v0.8.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat corregida de DeepSeek (etiquetas think).
- Razonamiento paso a paso para acertijos de rejilla lógica (ZebraLogic) de hasta 3 casas, con tabla de asignación final.
- Juicio práctico en preguntas de decisión cotidianas: autoverificación, tasas base, costes hundidos, señales de negociación y conflictos de valores.
- Inferencia en CPU con llama.cpp y Ollama (GGUF Q4_K_M).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No dispone de soporte documentado de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Resolución de puzles lógicos en entornos educativos o de evaluación: el modelo puede recibir un enunciado ZebraLogic de 2 o 3 casas y producir una deducción paso a paso con la tabla final, útil para generar material didáctico o comprobar soluciones en un pipeline de corrección automática.
- Asistente de decisiones cotidianas en una aplicación de chat local: gracias a su ajuste específico en juicio práctico, puede responder preguntas sobre compras, negociaciones o priorización con autoverificación explícita, ejecutándose en CPU sin GPU dedicada.
- Prototipado de agentes de razonamiento en hardware modesto: al caber en 1.1 GB de GGUF y correr a 10-15 tok/s en un i7-7820HQ, sirve para validar pipelines de razonamiento antes de escalar a modelos mayores.
- Generación de trazas de deducción sintéticas: el modelo puede producir cadenas de razonamiento para puzles de restricciones que luego se filtran con un solucionador externo, alimentando un bucle de aumento de datos.
- Evaluación comparativa de modelos pequeños en tareas de lógica: su rendimiento documentado en ZebraLogicBench (80% en 2×2, 35% en 3×3) lo convierte en una línea base reproducible para medir mejoras de otros ajustes.
- Despliegue embebido en herramientas de línea de comandos o scripts de escritorio: la combinación de licencia MIT, tamaño reducido y formato GGUF permite integrarlo en utilidades locales sin dependencias de servicios en la nube.
- Filtrado de salidas no inglesas: el "CJK output-veto" aplicado durante el entrenamiento reduce la probabilidad de respuestas en chino, japonés o coreano, útil en aplicaciones que requieren salida estrictamente en inglés.

## Benchmarks y rendimiento

ZebraLogicBench (modo grid, 40 puzles por tamaño, decodificación greedy, máximo 600 tokens nuevos). Precisión exacta de rejilla y precisión por celda:

| Tamano | Zero-shot (v0.8) | Ruby v0.16 |
|---|---|---|
| 2×2 | 4/40 (10.0%) · celda 21.2% | 32/40 (80.0%) · celda 92.5% |
| 2×3 | no disponible | 26/40 (65.0%) · celda 91.2% |
| 2×4 | no disponible | 25/40 (62.5%) · celda 89.7% |
| 3×2 | no disponible | 25/40 (62.5%) · celda 81.2% |
| 3×3 | 0/40 (0%) · celda 9.7% | 14/40 (35.0%) · celda 70.8% |
| 3×4 | no disponible | 7/40 (17.5%) · celda 59.4% |

Con autocoherencia de 5 muestras (T=0.7) en la v0.14, el voto mayoritario en 3×3 alcanzó el 40% (cualquier muestra correcta: 67.5%).

Banco de juicio (18 preguntas × 4 muestras, rúbrica de 3 ítems, calificación ciega):

| Ronda | Modelo | Pool 72 | Holdout 48 |
|---|---|---|---|
| Ronda ciega 1 | v0.8 (retrain con codificación de chat) | 54/72 (75.0%) | 25/48 (52.1%) |
| Ronda emparejada por sampler | v0.8 control | 65/72 (90.3%) | no disponible |
| Ronda emparejada por sampler | v0.11 DPO beta=0.3, 2 épocas | 69/72 (95.8%) | no disponible |

El autor advierte que las diferencias por debajo de 5 puntos están dentro del ruido (±2-4) y que los niveles absolutos entre rondas no son comparables porque el evaluador es único.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.1 GB para el GGUF Q4_K_M; los pesos fp32 (si se usan en transformers) rondarían los 7 GB.
- GPU recomendadas: no se especifican; el autor entrenó en una RTX 5060 Ti de 16 GB, pero la inferencia está pensada para CPU.
- Cabe en cualquier GPU consumer actual e incluso en CPU: el autor reporta unos 10-15 tokens por segundo con 8 hilos en un Intel i7-7820HQ.
- Opciones de despliegue: Ollama (con el `Modelfile.ruby-v0.16` proporcionado), llama.cpp directamente sobre el GGUF, y transformers con pesos fp32 o convirtiendo desde GGUF.
- Latencia y throughput estimados: 10-15 tok/s en CPU (i7-7820HQ, 8 hilos); no se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ZebraLogic 2×2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ruby-1.5B v0.16 | 1.78B | no disponible | 80.0% | MIT | GGUF en Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.78B | no disponible | no disponible | MIT | Hugging Face |
| Qwen2-1.5B | 1.5B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de benchmarks de ZebraLogic para los modelos alternativos en la información proporcionada. La comparativa se limita a la relación de herencia con el modelo base y al tamaño de parámetros.

## Limitaciones y advertencias

- La habilidad ZebraLogic está limitada a puzles de hasta 3 casas; en 3×4 solo alcanza el 17.5% y los tamaños de 4 o más casas no se entrenaron.
- El conocimiento del mundo es escaso por el tamaño de 1.5B; el razonamiento abierto largo, la generación de código y el pronóstico no son fiables.
- Las respuestas de juicio a veces se repiten (el segundo párrafo reformula el primero) y reflejan comportamientos de rúbrica, no verdades objetivas.
- El modelo no está ajustado en seguridad.
- Solo soporta inglés; el veto CJK reduce salidas en otros idiomas pero no garantiza un multilingüismo funcional.
- Las versiones v0.12 a v0.16 no se volvieron a evaluar en el banco de juicio, por lo que el rendimiento en esa tarea de la versión final es incierto.
- La evaluación se hizo con un único evaluador (agente de frontera), lo que introduce sesgo y ruido de etiqueta de ±2-4 puntos.
- La licencia MIT permite uso comercial, pero el modelo hereda las limitaciones del base DeepSeek-R1-Distill-Qwen-1.5B.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Saucee/ruby-1.5b
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Benchmark ZebraLogicBench: https://huggingface.co/datasets/allenai/ZebraLogicBench
- Copia de soluciones ZebraLogic: https://huggingface.co/datasets/WildEval/ZebraLogic
