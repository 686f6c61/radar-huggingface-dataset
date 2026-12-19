# ninachaubal/solmo

## Resumen

`solmo` (synthetic OLMo) es una familia experimental de cuatro checkpoints de tipo `Olmo2ForCausalLM` desarrollada por el usuario `ninachaubal` a partir del tronco base sin alinear `allenai/OLMo-2-0425-1B`. El modelo se genera mediante la herramienta Model Vending Machine (`mvm v0.8.0`) a partir de una especificación en Markdown, sin dataset de entrenamiento externo ni modelo profesor externo, combinando crecimiento isométrico que preserva la función con semillas tangentes del especialista `Theta-3B` y pasos cortos de destilación por contexto con `AdamW`.

El checkpoint por defecto (`main` / revisión `32L`) tiene 2.558.789.632 parámetros y una topología de 32 capas con dimensión oculta 2048, lo que supone duplicar la profundidad del modelo base de 16 capas. La familia cubre cuatro escalados: 1,48B (`16L · d=2048`), 2,19B (`16L · d=2560`), 2,56B (`32L · d=2048`) y 4,01B (`16L · d=3584`).

Es relevante por su enfoque metodológico: demuestra que es posible expandir en profundidad y anchura un modelo base mediante síntesis en el espacio de pesos y destilación local de contexto, en lugar de un preentrenamiento convencional con optimizador. Se distribuye bajo licencia Apache-2.0 en formato safetensors y es compatible con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Olmo2ForCausalLM`), con variantes de profundidad y anchura |
| Parametros totales | 2.558.789.632 (checkpoint `main` / `32L`); familia: 1,48B, 2,19B, 2,56B y 4,01B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `bfloat16` en la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia OLMo 2 (`Olmo2ForCausalLM`). El checkpoint principal `32L` emplea 32 capas con dimensión oculta 2048 y 16 cabezas de consulta y 16 de clave-valor, duplicando la profundidad del tronco base de 16 capas. Las variantes `2B` y `4B` mantienen 16 capas pero amplían la anchura a 2560 (20Q/20KV) y 3584 (28Q/28KV) respectivamente.

El entrenamiento no sigue un esquema clásico de preentrenamiento con optimizador sobre un corpus. Cada checkpoint expandido combina (1) crecimiento isométrico que preserva la función junto con semillas tangentes del especialista `Theta-3B`, y (2) entre 28 y 72 pasos locales de destilación por contexto con `AdamW` sobre `K=5` rollouts autoverificados por consenso (`maj@5` en matemáticas, `ast.parse` en Python, RFC-8259 en JSON) con anclaje KL. El proceso se ejecuta con `mvm v0.8.0` sobre el tronco congelado de `allenai/OLMo-2-0425-1B` y utiliza `weightspacelabs/theta-3B` y `google/embeddinggemma-2` como referencias. No se emplea dataset de entrenamiento externo ni profesor externo.

## Capacidades

- Generación de texto autoregresiva en inglés (idiomas no declarados en la model card).
- Razonamiento de nivel base, con resultados en BBH y MC Avg cercanos a los del tronco OLMo-2-0425-1B.
- Generación de código Python (evaluada con HumanEval y MBPP) y matemáticas (GSM8K).
- Soporte de function calling estructurado en las variantes expandidas en profundidad o anchura (`32L`, `2B`, `4B`), con verificación de consenso JSON RFC-8259.
- Abstención ante llamadas irrelevantes (evaluada en BFCL v3).
- Seguimiento de instrucciones (IFEval).
- No dispone de `chat_template` nativo: el tronco base es un modelo de completado de documentos.

## Casos de uso

- Investigación sobre síntesis de pesos y escalado sin optimizador: sirve como referencia reproducible para estudiar crecimiento isométrico y destilación local de contexto a partir de un tronco base congelado.
- Experimentos de expansión en profundidad: permite comparar `16L` frente a `32L` manteniendo la anchura para medir el efecto del aumento de capas en tareas de razonamiento y código.
- Evaluación de function calling en modelos pequeños: las variantes `32L`, `2B` y `4B` incluyen un especialista `tool_json` que permite probar pipelines de llamadas a herramientas en modelos de menos de 4B parámetros.
- Generación de código en entornos de prototipado: utilizable para autocompletado o generación de scripts Python donde no se requiere calidad de producción, dado su rendimiento en HumanEval y MBPP.
- Base para fine-tuning posterior: al ser un modelo Apache-2.0 con arquitectura OLMo 2 estándar y pesos safetensors, puede servir como punto de partida para ajuste supervisado en tareas concretas.
- Estudio de alineación y post-entrenamiento: al partir de un tronco sin alinear, es útil para analizar qué capacidades emergen solo con expansión de pesos y destilación de contexto frente a las que requieren RLHF/DPO.

## Benchmarks y rendimiento

| Checkpoint | Topología | Params | Theta-3B R² | MC Avg | BBH | GSM8K | MBPP | HumanEval | BFCL v3 | IFEval |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `OLMo-2-0425-1B` (base) | 16L · d=2048 | 1,48B | — | 62,62% | 43,00% | 31,00% | 15,33% | 7,93% | 2,50% | 38,94% |
| `OLMo-2-0425-1B-Instruct` | 16L · d=2048 | 1,48B | — | 62,29% | 48,50% | 58,50% | 25,33% | 15,24% | 11,00% | 64,31% |
| `solmo-1B` | 16L · d=2048 | 1,48B | 0,900 | 63,24% | 44,50% | 30,00% | 12,00% | 8,54% | 0,00% | 27,14% |
| `solmo-32L` (`main`) | 32L · d=2048 | 2,56B | 0,900 | 63,08% | 44,00% | 30,50% | 12,67% | 3,66% | 12,50% | 33,63% |
| `solmo-2B` | 16L · d=2560 | 2,19B | 0,922 | 63,81% | 39,50% | 29,00% | 8,67% | 4,27% | 7,00% | 26,55% |
| `solmo-4B` | 16L · d=3584 | 4,01B | 0,937 | 63,46% | 41,00% | 28,50% | 11,33% | 5,49% | 11,50% | 30,68% |

Los datos proceden de la model card en `bfloat16`, con `trust_remote_code=False` y sin destilación de profesor. BFCL v3 se evalúa sobre `n=200` con AST bloqueado; IFEval sobre `n=225`; HumanEval sobre `n=164`.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 5,1 GB para el checkpoint `main` de 2,56B, más overhead de activaciones y KV cache; alrededor de 3 GB para el checkpoint `1B` y 8 GB para el `4B`.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) suficiente para todos los checkpoints en `bfloat16`.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con `bfloat16`; en GPUs de 8-12 GB requeriría cuantización, no documentada en la model card.
- Opciones de despliegue: `transformers` con `device_map="auto"`; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI, aunque la arquitectura OLMo 2 es compatible con esos motores en principio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | MC Avg | BBH | GSM8K | HumanEval | Licencia |
|---|---:|---|---:|---:|---:|---:|---|
| `solmo` (`32L`) | 2,56B | no disponible | 63,08% | 44,00% | 30,50% | 3,66% | Apache-2.0 |
| `OLMo-2-0425-1B` | 1,48B | no disponible | 62,62% | 43,00% | 31,00% | 7,93% | Apache-2.0 |
| `OLMo-2-0425-1B-Instruct` | 1,48B | no disponible | 62,29% | 48,50% | 58,50% | 15,24% | Apache-2.0 |
| `solmo-4B` | 4,01B | no disponible | 63,46% | 41,00% | 28,50% | 5,49% | Apache-2.0 |

Frente al tronco base, `solmo` mejora ligeramente MC Avg y BBH pero queda por debajo en GSM8K, MBPP y HumanEval. Frente a la versión Instruct de AI2, la brecha es amplia en todas las tareas post-entrenadas, lo que refleja que `solmo` no ha recibido alineación ni SFT. La ventaja de `solmo` reside en BFCL v3 (12,50% en `32L` frente a 2,50% del base y 11,00% del Instruct) gracias al especialista `tool_json`.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigación, no un modelo listo para producción.
- No ha recibido alineación ni RLHF/DPO: no tiene `chat_template` y su comportamiento en conversación es limitado.
- Riesgo alto de alucinación y de salidas no estructuradas fuera de los formatos verificados (JSON, Python, matemáticas).
- Rendimiento inferior al Instruct de AI2 en GSM8K (30,50% frente a 58,50%), MBPP y HumanEval, por lo que no es adecuado para tareas que requieran razonamiento matemático o de código fiable.
- IFEval bajo (27-34%) indica seguimiento de instrucciones débil.
- Idiomas soportados no declarados; probablemente limitado a inglés por herencia del tronco base.
- Longitud de contexto no documentada; no se debe asumir un contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental y la ausencia de garantías desaconsejan su uso en producción sin validación exhaustiva.
- El proceso de síntesis depende de `mvm v0.8.0` y de modelos externos (`theta-3B`, `embeddinggemma-2`); la reproducibilidad depende de esas dependencias.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/solmo
- Repositorio `mvm`: https://github.com/ninachaubal/mvm
- Modelo `mvm-theta3b`: https://huggingface.co/ninachaubal/mvm-theta3b
- Modelo `theta-3B`: https://huggingface.co/weightspacelabs/theta-3B
- Modelo base `OLMo-2-0425-1B`: https://huggingface.co/allenai/OLMo-2-0425-1B
- Modelo `embeddinggemma-2`: https://huggingface.co/google/embeddinggemma-2
- Repositorio hermano `Llama-3.2-Slama`: https://huggingface.co/ninachaubal/Llama-3.2-Slama
- Repositorio hermano `embiggened-gemma`: https://huggingface.co/ninachaubal/embiggened-gemma
