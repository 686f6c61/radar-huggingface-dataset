# tahamajs/qwen-2.5-0.5b-salt-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-salt-attention-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B publicado por tahamajs (Hoosha AI) en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del transformer original por el módulo `SALTAttention` del registro `ATTENTION_REGISTRY` de NeuralOps, un operador de atención subcuadrática. El objetivo es doble: validar el proceso de "cirugía" de atención sobre un modelo causal real y medir la recuperación de calidad tras aplicar destilación de conocimiento en dos etapas sobre WikiText-2.

El modelo parte de `Qwen/Qwen2.5-0.5B` (0,5 mil millones de parámetros, arquitectura Qwen2 con GQA de 14 cabezas de consulta y 2 de clave/valor, `head_dim=64`, `hidden_size=896`) y conserva 6 capas de atención cuadrática completa como anclas en los índices 3, 7, 11, 15, 19 y 23, siguiendo un patrón híbrido 3:1. Tras la cirugía, la perplejidad en validación de WikiText-2 pasó de 270.320,78 (sin destilación) a 310,59 tras 417 pasos de destilación en dos fases.

Es relevante ahora porque demuestra empíricamente que es posible reemplazar bloques de atención en un LLM ya entrenado y recuperar parcialmente su comportamiento mediante destilación por capas (MSE + coseno sobre estados ocultos), una técnica de interés para investigación en eficiencia y arquitecturas híbridas. No obstante, la perplejidad final (310,59) sigue siendo muy superior a la del modelo base, por lo que se trata de un artefacto de investigación y no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer causal) con atencion hibrida 3:1: 18/24 capas con `SALTAttention` subcuadratica y 6/24 capas con atencion cuadratica completa |
| Parametros totales | ~0,5 mil millones (heredados de Qwen2.5-0.5B; el repo solo almacena pesos de atencion de 55,10 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso `seq_len=512`; el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 55,10 MB); requiere cargar el modelo base `Qwen/Qwen2.5-0.5B` y aplicar la cirugia |

## Arquitectura y entrenamiento

El checkpoint no contiene el modelo completo: almacena únicamente los pesos de atención resultantes de la cirugía (`attention_weights.safetensors`, 55,10 MB) y un `config.json` de 2,2 KB. El procedimiento, implementado en `QwenAttentionAdapter`, sustituye las proyecciones lineales estándar de `Qwen2Attention` por `SALTLinear` en 18 de las 24 capas, con expansión automática de 7x de las cabezas KV cuando es necesario y un contrato de bypass de `o_proj` única. Las capas 3, 7, 11, 15, 19 y 23 conservan atención cuadrática completa. El módulo `SALTAttention` declara soporte para causal, bidireccional, cross-attention, GQA y operadores de atención personalizados; Rotary Position Support figura como "N/A".

El entrenamiento consistió en una destilación de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`). La etapa 1 (alineación con backbone congelado) ejecutó 127 pasos en 54,4 s con el `lm_head` desactivado y una pérdida de MSE + coseno por capa con peso 0,25. La etapa 2 (destilación de representaciones multicapa) ejecutó 290 pasos en 125,5 s con peso 0,50. En total, 417 pasos en 180,1 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con autocast FP16 y parámetros maestros del estudiante en FP32, alcanzando un pico de 17.085 MB de VRAM. La perplejidad causal pasó de 270.320,78 antes de la destilación a 310,59 al final.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada de Qwen2.5-0.5B.
- Atención híbrida con 18 capas subcuadráticas y 6 capas cuadráticas de ancla.
- Soporte declarado del módulo `SALTAttention` para atención causal, bidireccional y cross-attention, además de GQA nativo.
- Conversacional (etiqueta `conversational` en el repo), aunque la calidad tras la cirugía no está evaluada más allá de la perplejidad.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repo.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como banco de pruebas para comparar `SALTAttention` frente a atención cuadrática completa en un modelo causal real, midiendo perplejidad en WikiText-2 con el mismo protocolo.
- Validación de pipelines de cirugía de atención: permite reproducir el flujo `apply_qwen_attention_surgery` + carga de pesos parciales (`strict=False`) para verificar que el adaptador `QwenAttentionAdapter` funciona sobre Qwen2.5-0.5B.
- Experimentos de destilación de conocimiento: los datos de telemetría (417 pasos, dos etapas, pérdidas MSE + coseno) sirven de referencia para calibrar recetas de KD por capas en modelos pequeños.
- Prototipado de despliegue ligero: al requerir solo ~0,5B parámetros y 55 MB de pesos de atención, puede ejecutarse en GPUs de consumo para pruebas de generación de texto en inglés, siempre que se acepte la baja calidad.
- Estudio de patrones híbridos 3:1: útil para analizar el compromiso entre número de capas subcuadráticas y perplejidad final (18/24 sustituidas frente a 6/24 ancla).
- Docencia y divulgación: ejemplo reproducible de cómo se modifica la topología de atención de un transformer preentrenado y cómo se mide la recuperación con destilación.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplejidad (Causal Language Modeling) | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | 310,59 |

Telemetría interna del entrenamiento (según la model card):

| Metrica / etapa | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0) | 270.320,78 |
| Perplejidad causal post-KD | 310,59 |
| Delta de perplejidad | -270.010,19 |
| Etapa 1 (alineación con backbone congelado) | 127 pasos, 54,4 s |
| Etapa 2 (KD de representaciones multicapa) | 290 pasos, 125,5 s |
| Pasos y tiempo totales | 417 pasos, 180,1 s |
| VRAM pico | 17.085 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento usó 17.085 MB en FP16 con maestro FP32, pero la inferencia del modelo de 0,5B en FP16 debería situarse en torno a 1-2 GB.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM es suficiente en FP16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no confirmado por el autor.
- Opciones de despliegue: el flujo documentado usa `transformers` + `safetensors` + `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos parcial (solo atención) complica el uso con servidores estándar.
- Latencia y throughput: no disponibles; el único dato de tiempo es el entrenamiento (180,1 s para 417 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-salt-attention-wikitext2` | ~0,5B | no disponible | 310,59 (validation) | MIT | Hugging Face (77 descargas) |
| `Qwen/Qwen2.5-0.5B` (base) | ~0,5B | 32.768 tokens | no disponible en la informacion | Apache 2.0 (modelo base) | Hugging Face |
| Otros checkpoints del Attention Zoo de NeuralOps | no disponible | no disponible | no disponible | MIT (repo NeuralOps) | Hugging Face (organizacion Hooshaai) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no puede cuantificarse.

## Limitaciones y advertencias

- La perplejidad final (310,59) es muy alta para un modelo de 0,5B; el checkpoint no es apto para producción sin evaluación adicional.
- El repo contiene solo pesos de atención (55,10 MB), no el modelo completo; es obligatorio cargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugía antes de usar los pesos.
- Entrenado y evaluado únicamente en inglés y sobre WikiText-2; no hay evidencia de generalización a otras tareas o dominios.
- El resultado de perplejidad está marcado como `verified: false` en el `model-index`; son datos declarados por el autor.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al derivar de Qwen2.5-0.5B hereda los sesgos del modelo base.
- Licencia MIT para el checkpoint, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0) que debe respetarse al redistribuir.
- El módulo `SALTAttention` declara Rotary Position Support como "N/A", lo que puede afectar al comportamiento posicional frente al modelo original.
- Dependencia de la librería `neuralops` y del script `scripts.benchmarks.qwen_zoo_train_mix` para aplicar la cirugía; no hay integración documentada con servidores de inferencia estándar.
- La model card menciona "Qwen3.5" en la descripción del módulo, lo que parece una errata; el modelo base real es Qwen2.5-0.5B.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-salt-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
