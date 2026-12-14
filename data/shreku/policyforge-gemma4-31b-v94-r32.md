# shreku/policyforge-gemma4-31b-v94-r32

## Resumen

PolicyForge (`ft-gemma`) es un adaptador LoRA publicado por el usuario `shreku` sobre el modelo base `google/gemma-4-31B-it`. No se trata de un modelo completo, sino de un ajuste fino selectivo orientado a una tarea muy concreta: la calibración del uso de herramientas (tool-gating) en un dominio de normativa legal. El autor lo presenta en el marco de una competición denominada "White Circle Halo" y lo describe como un ejercicio de "calibración quirúrgica sin regresión", es decir, mejorar la precisión en la decisión de invocar herramientas sin degradar el resto de capacidades del modelo base.

El adaptador se entrena con LoRA denso sobre las proyecciones de atención y MLP (`r=32`, `alpha=64`, `lr=3.0e-5`, 2 épocas) sobre un conjunto de 604 filas certificadas denominado `DATA-V9.4-ONPOLICY`. El resultado declarado es una mejora de 7,50 puntos porcentuales en la precisión de `Tool-Use-80` y una reducción de 18,75 puntos en la tasa de falsos positivos de invocación, manteniendo el rendimiento en `dev` y `real_statutes`.

La relevancia del artefacto es acotada: es un adaptador de nicho, sin descargas ni validación externa, con una única semilla de entrenamiento y con métricas autodeclaradas. El repositorio ocupa 0,5 GB y contiene únicamente `adapter_model.safetensors`. No hay información pública sobre la licencia, los idiomas ni el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Gemma-4-31B-it) con adaptador LoRA sobre atención y MLP |
| Parametros totales | 31B en el modelo base; el adaptador LoRA ocupa 0,5 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Gemma-4-31B-it) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-31B-it` (commit `842da3794eaa0b77d5f08bae87a17459d91ff475`), un transformer denso de 31 000 millones de parámetros. La innovación declarada por el autor es adaptar simultáneamente las proyecciones MLP y de atención del bloque denso (lo que denomina "Dense Attn+MLP Halo SMPO"), en lugar de limitarse a las capas de atención. Según la model card, esto permite superar la atenuación de ULP en BF16 con un learning rate de `3.0e-5` durante 2 épocas.

El conjunto de entrenamiento es `DATA-V9.4-ONPOLICY`, con 604 filas certificadas y `0/28` aciertos de firewall. El autor reporta un AUC ciego de `0.4983 / 0.4755`, lo que sugiere que la señal de generalización fuera de distribución es prácticamente nula. El adaptador preserva los tokens especiales de Gemma-4 `<|call|>` y `<|"|>` con `skip_special_tokens=False`, lo que es crítico para el tool calling. No se documenta el uso de RLHF o DPO; el ajuste es supervisado sobre el conjunto citado.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma-4-31B-it.
- Tool calling / function calling: el adaptador está específicamente calibrado para decidir cuándo invocar herramientas, con una tasa de acierto declarada del 96,25 % en `Tool-Use-80`.
- Reducción de falsos positivos en la invocación de herramientas: FAR del 9,38 % frente al 28,13 % del base.
- Cumplimiento de instrucciones: mantiene 42/42 en IFEval según la model card.
- Razonamiento matemático: GSM8K pasa de 195 a 192 sobre 200 (diferencia no significativa, `p=0.25`).
- Conocimiento general: MMLU-Pro pasa de 160 a 163 sobre 200.
- Dominio legal: 17/17 en `real_statutes` y 120/120 en `dev`.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Enrutado de consultas legales a herramientas: el adaptador está entrenado para decidir si una consulta sobre normativa requiere invocar una herramienta externa (búsqueda de estatutos, calculadora de plazos) o responderse directamente, con una FAR declarada del 9,38 %.
- Asistentes de cumplimiento normativo: dado el rendimiento perfecto en `real_statutes` (17/17), puede emplearse en pipelines que verifiquen si una consulta debe derivarse a un motor de reglas o resolverse con el propio modelo.
- Automatización de atención al cliente con tool calling: la reducción de falsos positivos en la invocación evita llamadas innecesarias a APIs externas, lo que reduce coste y latencia en producción.
- Evaluación de adaptadores LoRA: el artefacto sirve como caso de estudio reproducible de calibración de tool-gating con métricas declaradas (McNemar, AUC ciego) para investigadores que comparan estrategias de ajuste fino.
- Investigación sobre regresión catastrófica: el autor documenta explícitamente la degradación en `screen_v2` (-1,56 pp) y `dev-hard@2048` (-9,80 pp), lo que lo convierte en un ejemplo útil para estudiar el equilibrio entre especialización y olvido.
- Despliegue en entornos con vLLM: la model card reporta resultados con `vllm-0.32.0-1.3.0` sobre RTX PRO 6000 WS en modo greedy, lo que indica compatibilidad con ese stack de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (greedy, `vllm-0.32.0-1.3.0`, RTX PRO 6000 WS):

| Benchmark | Base E0 | `v9_4_r32 s303` | Delta |
|---|---:|---:|---:|
| `dev` (120 enmiendas) | 0,9896 | 1,0000 | +1,04 pp |
| `real_statutes` (17 estatutos) | 1,0000 | 1,0000 | 0,00 pp |
| `Tool-Use-80` accuracy | 0,8875 | 0,9625 | +7,50 pp (`p=0.03125`) |
| `Tool-Use-80` call accuracy / FAR | 100 % / 28,13 % | 100 % / 9,38 % | -18,75 pp FAR |
| IFEval (42) | 42 | 42 | 0 |
| MMLU-Pro (200) | 160 | 163 | +3 |
| GSM8K (200) | 195 | 192 | -3 (`p=0.25`) |
| `screen_v2` | 0,7500 | 0,7344 | -1,56 pp |
| `dev-hard@2048` | 0,9400 | 0,8420 | -9,80 pp |

No se han publicado resultados de benchmarks adicionales más allá de los recogidos en la model card.

## Requisitos de hardware

- El adaptador LoRA requiere cargar el modelo base Gemma-4-31B-it completo; el adaptador por sí solo no es inferible.
- VRAM estimada para el base en BF16: aproximadamente 62 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 WS (la usada por el autor). En consumer GPU no cabe en BF16.
- Cuantización para consumer GPU: no disponible en la información proporcionada; requeriría cuantizar el base a 4 bits (GGUF/AWQ/GPTQ) y aplicar el adaptador, algo que el autor no documenta.
- Opciones de despliegue: vLLM (`vllm-0.32.0-1.3.0` reportado). Otras opciones como llama.cpp, Ollama o TGI no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shreku/policyforge-gemma4-31b-v94-r32` | 31B (base) + LoRA | no disponible | Calibrado (96,25 % Tool-Use-80) | no disponible | Hugging Face, 0 descargas |
| `google/gemma-4-31B-it` (base) | 31B | no disponible | Sí (88,75 % Tool-Use-80) | Gemma Terms | Hugging Face |
| Adaptadores LoRA de dominio público | Variable | Heredado | No específico | Variable | Hugging Face |

No se dispone de información sobre otros adaptadores comparables en la misma categoría (calibración de tool-gating sobre Gemma-4-31B) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto sin validación externa: 0 descargas y 0 likes en el momento de la consulta; todas las métricas son autodeclaradas por el autor.
- Una única semilla de entrenamiento (`s303`): no se reporta varianza entre semillas, lo que limita la confianza en la significancia estadística de las mejoras.
- Regresión documentada: `screen_v2` cae 1,56 pp y `dev-hard@2048` cae 9,80 pp, lo que indica pérdida de rendimiento en escenarios fuera de la distribución de entrenamiento.
- AUC ciego de 0,4983 / 0,4755: prácticamente equivalente a azar, lo que sugiere que la capacidad de generalización fuera de distribución es muy limitada.
- GSM8K empeora (195 → 192, `p=0.25`): aunque no significativo, apunta a una ligera degradación en razonamiento matemático.
- Licencia no disponible: no se puede verificar si el uso comercial está permitido; además, el modelo base Gemma tiene sus propios términos que se aplican.
- Idiomas no documentados: no se puede asumir soporte multilingüe más allá del base.
- Dependencia del base: el adaptador no es autónomo; requiere el commit exacto `842da3794eaa0b77d5f08bae87a17459d91ff475` de `google/gemma-4-31B-it`.
- Riesgo de alucinación: no evaluado en la model card; el dominio legal es especialmente sensible a errores factuales.
- Sesgos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/shreku/policyforge-gemma4-31b-v94-r32
- Modelo base: https://huggingface.co/google/gemma-4-31B-it (referenciado en la model card, commit `842da3794eaa0b77d5f08bae87a17459d91ff475`)
- Repositorio vLLM: https://github.com/vllm-project/vllm (stack de inferencia reportado)
- Paper o blog del autor: no disponible
- Demo: no disponible
