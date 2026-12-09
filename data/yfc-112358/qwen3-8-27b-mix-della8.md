# YFC-112358/Qwen3.8-27B-Mix-DELLA8

## Resumen
Qwen3.8-27B-Mix-DELLA8 es un modelo de lenguaje de 27.781 millones de parámetros publicado por el usuario YFC-112358 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un merge de pesos construido mediante task arithmetic sobre el checkpoint YFC-112358/Qwen3.8-27B-Mix, que a su vez deriva de Qwen/Qwen3.8-27B. El resultado es un único archivo `model.safetensors` en BF16 que combina ocho deltas (LoRA, full fine-tunes y una transferencia cross-architecture) fusionados mediante la técnica DELLA con poda MAGPRUNE.

La relevancia del modelo es experimental: documenta con detalle inusual el proceso de merge (normas de Frobenius, presupuestos por fila y globales, validación tras redondeo BF16, hashes en `merge_report.json`). No obstante, el propio autor advierte que no se ejecutaron benchmarks de generación ni de downstream, y que el tamaño del delta de pesos no mide calidad ni ausencia de regresiones. Es, por tanto, un artefacto de investigación sobre técnicas de model merging más que un modelo listo para producción.

La arquitectura subyacente es la de Qwen3.8-27B (transformer decoder-only, tag `qwen3_5`), con 27.781.427.952 parámetros totales y un repositorio de 55,6 GB. La licencia no está declarada en la model card y los idiomas soportados no se especifican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag `qwen3_5`, base Qwen3.8-27B) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; sin GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se conservan los avisos upstream en `source_notices/`) |
| Formato de pesos | safetensors (un único `model.safetensors`, BF16) |

## Arquitectura y entrenamiento
El modelo no se entrena: se construye por composición de pesos. La receta principal es `W_new = round_to_Mix_dtype(W_Mix + 0.03 * Delta_DELLA)`, donde `Delta_DELLA` es un merge DELLA (MAGPRUNE con densidad 0,4, epsilon 0,15, lambda 1,0; elección por signo; media disjunta) de ocho deltas calculados contra Qwen/Qwen3.8-27B. Antes del merge, cada delta se reescala para que su cambio relativo de Frobenius coincida con la mediana de los ocho. Las fuentes incluyen dos LoRA de terceros (`harness-hub/Qwen3.8-27B-super-adapter`, `vince62s/Qwen3.81-27B`), varios LoRA y full fine-tunes del propio autor y una transferencia cross-architecture desde `thinkingmachines/Inkling-2-Mini`, implementada como regresión sobre el residual stream alineada por tokens y escrita en `down_proj` y `o_proj`.

Sobre ese resultado se aplica además una receta de task arithmetic con un delta FP32 de coeficiente global 0,100400355579, transformado mediante una base aproximada low-rank/sparse/residual ajustada con derivadas por pregunta, métrica de confianza PSD, regularización de Gram no ortogonal, suavizado por profundidad y bootstrap de estabilidad con dos folds. El delta final tiene norma de Frobenius 0,916359144918 (66,4243% de la referencia Coder390, presupuesto del 75%). Solo se modifican las matrices de atención y MLP del decoder; embedding, cabeza de salida, visión, MTP y normas conservan los bytes de AuxMix. Existe un modo de prompt opcional `{REASON:xlogic}` implementado en `chat_template.jinja`, que requiere que el motor de inferencia respete la plantilla de chat.

## Capacidades
- Generación de texto autoregresiva heredada de la familia Qwen3.8-27B.
- Razonamiento multi-paso y modo de prompt `{REASON:xlogic}` (compatibilidad vía chat template, no pesos transferidos).
- Tool calling y function calling: presumiblemente heredados del modelo base, aunque no se documentan explícitamente en la model card.
- Capacidades multimodales: la model card menciona tensores de visión que se conservan intactos, pero no se detalla su funcionamiento.
- Capacidades multilingües: no documentadas.
- Capacidades de agente: no documentadas; no hay benchmarks ni evaluaciones que las respalden.

## Casos de uso
- Investigación en model merging: el modelo sirve como caso de estudio reproducible de DELLA, MAGPRUNE y task arithmetic, con informes de normas, hashes y presupuestos en `merge_report.json`, `della_injection_report.json`, `component_selection.json` y `denoising_report.json`.
- Experimentos de transferencia cross-architecture: permite analizar cómo se comporta un delta de Inkling-2-Mini inyectado en `down_proj` y `o_proj` de un transformer Qwen, útil para estudiar alineación de espacios latentes entre arquitecturas.
- Evaluación de presupuestos de norma: sirve para validar metodologías que limitan el cambio de pesos por fila y globalmente, comparando el delta BF16 real frente a la referencia Coder390.
- Pruebas de plantillas de chat y modos de prompt: el modo `{REASON:xlogic}` permite experimentar con modos de razonamiento implementados a nivel de plantilla sin reentrenar.
- Base para ablaciones controladas: al conservar embedding, cabeza y normas intactos, es adecuado para aislar el efecto de cambios en atención y MLP.
- Reproducción de pipelines de merge: los scripts e informes permiten replicar la receta sobre otros checkpoints de la misma familia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ejecutaron benchmarks de generación ni downstream, y que el tamaño del delta de pesos no mide habilidad relativa, calidad ni ausencia de regresiones.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB.
- En FP8 o cuantización de 8 bits: en torno a 28-30 GB de pesos, viable en una A100 40 GB o H100.
- En cuantización de 4 bits (si se generan GGUF/AWQ): aproximadamente 15-17 GB, potencialmente viable en RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16 sin cuantizar; A100 40 GB con FP8; RTX 4090/3090 solo con cuantización agresiva.
- Opciones de despliegue: vLLM o TGI para BF16/FP8; llama.cpp u Ollama si se generan GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Mix-DELLA8 | 27,78 B | no disponible | no disponible | Hugging Face (27 descargas) | Merge experimental, sin benchmarks |
| Qwen/Qwen3.8-27B (base upstream) | ~27 B | no disponible | según upstream | Hugging Face | Modelo original con entrenamiento documentado |
| YFC-112358/Qwen3.8-27B-Mix (AuxMix) | ~27 B | no disponible | no disponible | Hugging Face | Base inmutable del merge, sin DELLA |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- No se han publicado benchmarks ni evaluaciones de calidad; el autor advierte que el tamaño del delta no implica mejora.
- El resultado del holdout es un proxy interno de contraste, no una estimación independiente ni insesgada del rendimiento.
- La transferencia desde Inkling-2-Mini transporta direcciones halladas por regresión, no las habilidades del modelo original.
- El modo `{REASON:xlogic}` es una convención de plantilla, no un comportamiento aprendido; depende de que el motor de inferencia respete `chat_template.jinja`.
- Licencia no declarada: para uso comercial es imprescindible revisar `source_notices/` y los términos de Qwen3.8-27B y de cada delta upstream.
- Riesgo de alucinación y sesgos: no evaluados; al ser un merge sin validación downstream, no hay garantías sobre comportamiento.
- Idiomas y longitud de contexto no documentados; no se debe asumir el contexto nativo de Qwen3.8-27B sin verificarlo.
- El repositorio pesa 55,6 GB y solo contiene safetensors BF16; no hay GGUF ni cuantizaciones listas para usar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/YFC-112358/Qwen3.8-27B-Mix-DELLA8
- Modelo base del merge: https://huggingface.co/YFC-112358/Qwen3.8-27B-Mix
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente LoRA: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Fuente LoRA: https://huggingface.co/YFC-112358/qwen38-magnus-v2-lora
- Fuente LoRA: https://huggingface.co/YFC-112358/startlux-trace-lora
- Fuente full fine-tune: https://huggingface.co/YFC-112358/Qwen3.8-27B-TM-Multi-S7-b4fb771daefe
- Fuente LoRA: https://huggingface.co/YFC-112358/Qwen3.8-27B-Taste-Glimmer-Gemma-LoRA-v5c
- Fuente full fine-tune: https://huggingface.co/YFC-112358/Qwen3.8-27B-TM-Gemma4-Glimmer-v3
- Fuente full fine-tune: https://huggingface.co/vince62s/Qwen3.81-27B
- Fuente cross-architecture: https://huggingface.co/thinkingmachines/Inkling-2-Mini
