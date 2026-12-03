# SV212/Qwen3.6-35B-A3B-Looped

## Resumen

Qwen3.6-35B-A3B-Looped (también denominado Loop-V3) es un adaptador LoRA desarrollado por SV212 sobre el modelo base Qwen/Qwen3.6-35B-A3B, un transformer de tipo mixture-of-experts (MoE). El adaptador no modifica los pesos del modelo base, sino que se aplica sobre una transformación de "layer looping": las capas internas 12 a 27 del modelo se ejecutan tres veces con compuertas aprendidas por bloque, convirtiendo un modelo de 40 capas en uno de 72 capas efectivas con un coste de decodificación aproximado de 1,4x.

El objetivo del proyecto es incrementar la profundidad efectiva de razonamiento del modelo sin aumentar el número de parámetros, aplicando profundidad recurrente. El adaptador se entrenó durante 600 pasos sobre el grafo con bucles, con una ventana de secuencia de 8192 tokens y precisión BF16. Los resultados publicados muestran mejoras notables en benchmarks de razonamiento y código con "thinking mode" activado, como LiveCodeBench (de 67,5% a 87,5%) y AIME 2026 (de 90,0% a 93,3%), manteniendo un rendimiento prácticamente idéntico en HumanEval.

El adaptador es relevante por su enfoque poco habitual: demuestra que es posible obtener ganancias de razonamiento mediante profundidad recurrente entrenada con LoRA sobre un MoE, con un coste computacional moderado. La licencia es Apache-2.0, heredada del modelo base, y el adaptador requiere un build parcheado de llama.cpp con soporte para bucles nativos, lo que limita su adopción directa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con layer looping (capas 12-27 ejecutadas 3 veces) sobre Qwen3.6-35B-A3B |
| Parámetros totales | 35B (modelo base); adaptador LoRA de 757 MB (673 MB adaptador + 84 MB routers) |
| Parámetros activos | A3B (aproximadamente 3B activos, según el nombre del modelo base) |
| Longitud de contexto | 65.536 tokens por slot en la configuración de evaluación; hasta 524.288 tokens configurados en llama-server |
| Tipos de cuantización | El adaptador se publica en safetensors (BF16); el modelo base se evaluó en UD-Q4_K_XL y el LoRA se exporta a GGUF para llama.cpp |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); exportable a GGUF mediante convert_lora_to_gguf.py |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos (MoE) de 40 capas. La innovación del adaptador consiste en una transformación de profundidad recurrente: las capas internas 12 a 27 se ejecutan tres veces, con compuertas aprendidas por bloque cuyos valores finales son 0,39023 y 0,2784. Esto eleva el modelo a 72 capas efectivas con un coste de decodificación de aproximadamente 1,4x.

El adaptador LoRA tiene un rango de banda de 256, rango externo de 64 y rango de router de 64, y se aplica sobre atención y MLP de expertos compartidos en la banda de bucle. Se entrenó durante 600 pasos sobre el grafo con bucles con secuencia de 8192 tokens, learning rate de 8e-6 (learning rate de compuertas de 1e-3), precisión BF16 y gradient checkpointing. El repositorio incluye además deltas del router MoE sin congelar (router_weights.safetensors, 84 MB), el log completo de entrenamiento (train_log.jsonl) y la configuración de la etapa 3 (train_meta.json). Solo se publica el checkpoint final del paso 600; el checkpoint del paso 200 no se distribuye.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo "thinking" activable.
- Generación de código: evaluado en HumanEval y LiveCodeBench.
- Razonamiento matemático: evaluado en AIME 2026 y HMMT Feb 2026.
- Uso de agentes y razonamiento multi-paso: pensado para tareas de tipo Terminal-Bench y SWE-bench (evaluaciones canceladas en la información disponible).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidad especial: profundidad recurrente mediante layer looping con compuertas aprendidas, que incrementa la profundidad efectiva de razonamiento.

## Casos de uso

- Razonamiento matemático competitivo: el modelo mejora en AIME 2026 (93,3% frente a 90,0% del base) y HMMT Feb 2026 (84,8% frente a 78,8%), por lo que es adecuado para resolución de problemas matemáticos de alta dificultad con thinking mode activado y ventanas de hasta 65.536 tokens.
- Generación de código en producción: el adaptador eleva LiveCodeBench test6 del 67,5% al 87,5% con menor consumo de tokens (1,10M frente a 1,53M), lo que lo hace útil en pipelines de generación y revisión de código donde la precisión importa más que el coste por token.
- Tareas de código con contexto largo: con 65.536 tokens por slot y hasta 524.288 configurados, puede procesar repositorios o archivos extensos en una sola pasada.
- Investigación en arquitecturas recurrentes: sirve como banco de pruebas para estudiar profundidad recurrente y compuertas aprendidas sobre modelos MoE, con logs de entrenamiento completos disponibles.
- Evaluación comparativa de técnicas de adaptación: útil para investigadores que comparan LoRA estándar frente a transformaciones estructurales como layer looping.
- Despliegue en hardware modesto para experimentación: el adaptador de 757 MB se sirve sobre el modelo base cuantizado a Q4_K_XL, y el autor lo entrenó y sirvió en 3x Tesla V100-PCIE-16GB.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando el modelo base stock (Q4_K_XL, sin bucle) frente a Loop-V3 (paso 600, bucle nativo), con la misma configuración de motor, slots y KV:

| Benchmark | Configuración y muestreo | Base (stock Q4, sin bucle) | Loop-V3 (paso 600, bucle nativo) |
|---|---|---|---|
| HumanEval (164) | 65.536 ctx/slot · máx 8.192 out · greedy (T=0) | 155/164 (94,5%) · 426k tok | 154/164 (93,9%) · 281k tok · media 1,5k |
| LCB test6 (40) | 65.536 · máx 60.000 · T=0,6, top_p 0,95, top_k 20, thinking ON | 27/40 (67,5%) · 1,53M tok · media 37,7k | 35/40 (87,5%) · 1,10M tok · media 27,0k |
| AIME 2026 (30) | 65.536 · máx 60.000 · T=1,0, pres=1,5, top_p 0,95, top_k 20 | 27/30 (90,0%) · 1,04M tok · media 34,6k | 28/30 (93,3%) · 879k tok · media 29,2k |
| HMMT Feb 2026 (33) | 65.536 · máx 60.000 · T=1,0, pres=1,5, top_p 0,95, top_k 20 | 26/33 (78,8%) · 1,33M tok · media 40,1k | 28/33 (84,8%) · 1,19M tok · media 36,0k |
| Terminal-Bench 2.1 (89) | Docker · mini-swe-agent | cancelado | cancelado |
| SWE-bench Lite (300) | Docker · 8 workers | cancelado | cancelado |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor entrenó y sirvió el modelo en 3x Tesla V100-PCIE-16GB (sm_70) con llama.cpp parcheado, y lo verificó en una A100 80 GB.
- GPU recomendadas: Tesla V100-PCIE-16GB (3 unidades), A100 80 GB; no se especifican otras.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada.
- Opciones de despliegue: llama.cpp parcheado con soporte QWEN_LOOP_NATIVE (llama-server) y PEFT (PeftModel.from_pretrained) con la transformación de bucle aplicada manualmente.
- Latencia y throughput: el coste de decodificación es aproximadamente 1,4x respecto al modelo base según el autor; no se publican cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Looped (Loop-V3) | 35B (MoE, ~3B activos), 72 capas efectivas | 65.536 por slot | LCB 87,5%, AIME 93,3%, HMMT 84,8% | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.6-35B-A3B (base stock) | 35B (MoE, ~3B activos), 40 capas | 65.536 por slot | LCB 67,5%, AIME 90,0%, HMMT 78,8% | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.6-35B-A3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo es funcional sobre el grafo con bucles: requiere un build de llama.cpp con soporte QWEN_LOOP_NATIVE o el parche de bucle equivalente en Hugging Face; no funciona con llama.cpp estándar.
- El coste de decodificación es aproximadamente 1,4x superior al del modelo base, lo que reduce el throughput efectivo.
- Solo se publica el checkpoint del paso 600; no hay checkpoint intermedio (paso 200) disponible para reproducir la curva de entrenamiento.
- Las evaluaciones de Terminal-Bench 2.1 y SWE-bench Lite fueron canceladas, por lo que no hay datos de rendimiento en tareas de agente y resolución de issues reales.
- El rendimiento en HumanEval es ligeramente inferior al base (93,9% frente a 94,5%), lo que sugiere que la ganancia no es uniforme en todas las tareas de código.
- No se dispone de información sobre sesgos, riesgo de alucinación o cobertura idiomática del modelo base ni del adaptador.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el adaptador; se recomienda citar tanto el adaptador como el modelo base.
- El tamaño del repositorio (0,8 GB) incluye solo el adaptador y artefactos de entrenamiento, no los pesos del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/SV212/Qwen3.6-35B-A3B-Looped
- Repositorio GitHub del proyecto (código, scripts y resultados por problema): https://github.com/saatvik-viniak/qwen36-loop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
