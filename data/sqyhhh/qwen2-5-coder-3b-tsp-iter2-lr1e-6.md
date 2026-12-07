# sqyhhh/Qwen2.5-Coder-3B-TSP-ITER2-lr1e-6

## Resumen

Qwen2.5-Coder-3B-TSP-ITER2-lr1e-6 es un checkpoint de investigación publicado por el usuario sqyhhh en Hugging Face, obtenido mediante ajuste fino de parámetros completos (full-parameter fine-tuning) sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct. Según la model card, se trata de la segunda iteración de un proceso de entrenamiento con TSP y DPO a una tasa de aprendizaje de 1e-6, exportado en BF16. El modelo conserva la arquitectura y el tokenizador del base, y solo se han modificado los pesos y la configuración durante el entrenamiento y la exportación.

El modelo hereda las capacidades del Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.085.938.688 parámetros orientado a generación de código, razonamiento y conversación. Al ser un fine-tune de parámetros completos sobre un modelo de 3B, el checkpoint ocupa 6,2 GB en el repositorio y mantiene el formato safetensors compatible con transformers y text-generation-inference.

La relevancia de esta ficha es limitada desde el punto de vista de producción: se trata de un experimento de investigación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación sobre el dataset de entrenamiento. Su interés principal es como referencia para quienes investigan técnicas de alineación (DPO) aplicadas a modelos de código pequeños, no como modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-Coder-3B-Instruct soporta 32.768 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (exportado en BF16; no se documentan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-Coder-3B-Instruct: un transformer decoder-only con atención por causalidad, normalización RMSNorm y embeddings rotatorios, tal como corresponde a la familia Qwen2. La model card no detalla capas, dimensiones ocultas ni número de cabezas de atención para este checkpoint concreto, por lo que esos datos deben consultarse en el modelo base.

El entrenamiento consistió en un ajuste fino de parámetros completos en dos rondas (ITER2) combinando TSP y DPO con una tasa de aprendizaje de 1e-6. La model card no especifica el volumen de tokens, la composición del dataset de preferencias, ni los hiperparámetros de DPO (beta, número de épocas). Tampoco se documenta si hubo RLHF adicional, decodificación especulativa u otras innovaciones técnicas. El tokenizador se mantiene del modelo base y los pesos se exportaron en BF16.

## Capacidades

- Generación de texto y código: hereda del Qwen2.5-Coder-3B-Instruct la capacidad de completar código, explicar fragmentos y generar funciones en múltiples lenguajes.
- Razonamiento y matemáticas: el base está entrenado para tareas de razonamiento paso a paso; este checkpoint no documenta mejoras específicas.
- Conversación multi-turno: pipeline declarado como conversational y text-generation.
- Tool calling / function calling: no confirmado para este checkpoint; el base Qwen2.5-Coder-Instruct lo soporta, pero la model card no lo menciona.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles; no se especifican idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en alineación con DPO: el checkpoint sirve como punto de partida para reproducir o comparar experimentos de DPO sobre modelos de código de 3B, dado que se documenta la tasa de aprendizaje y la iteración.
- Evaluación de fine-tuning de parámetros completos: útil para medir el impacto de modificar todos los pesos de un modelo de 3B frente a enfoques con LoRA, en entornos académicos con GPUs de gama alta.
- Generación de código en entornos controlados: puede emplearse para autocompletar funciones en un IDE o pipeline interno, siempre que se valide la calidad frente al base, ya que no hay benchmarks publicados.
- Base para destilación o merging: al estar en BF16 y safetensors, puede combinarse con otras variantes del mismo base mediante técnicas de model merging en investigación.
- Experimentos de conversación técnica: el pipeline conversational permite probar diálogos multi-turno sobre temas de programación, aunque sin garantías de idioma ni de contexto largo.
- Reproducibilidad de experimentos: sirve como referencia para comparar la iteración 2 frente a la iteración 1 del mismo autor, si estuviera publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 10-12 GB para contexto moderado.
- Cuantización: no se ofrecen ficheros GGUF ni AWQ; para reducir VRAM habría que cuantizar manualmente (por ejemplo, con llama.cpp o GPTQ) a partir de los safetensors.
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con throughput alto; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB) en BF16; en GPUs de 8-12 GB requeriría cuantización.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM y endpoints compatibles; no se documenta soporte nativo en Ollama ni llama.cpp sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-TSP-ITER2-lr1e-6 | 3,09B | no disponible | qwen-research | Hugging Face, 0 descargas | Checkpoint de investigación sin benchmarks |
| Qwen2.5-Coder-3B-Instruct | 3,09B | 32.768 tokens (según documentación del base) | qwen-research | Hugging Face, ampliamente usado | Modelo base oficial con benchmarks publicados |
| Qwen2.5-Coder-1.5B-Instruct | ~1,5B | 32.768 tokens (según documentación del base) | qwen-research | Hugging Face | Alternativa más ligera para GPUs pequeñas |
| DeepSeek-Coder-1.3B-Instruct | ~1,3B | 16.384 tokens (según documentación del base) | deepseek (uso comercial permitido con condiciones) | Hugging Face | Alternativa de otro proveedor para código |

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos que permitan afirmar que este checkpoint mejora al base; el DPO puede haber degradado capacidades si el dataset de preferencias era ruidoso.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar el fichero LICENSE y el Notice del repositorio antes de cualquier despliegue productivo.
- Idiomas no documentados: no se especifica qué lenguas soporta, por lo que no se puede garantizar un comportamiento correcto en castellano.
- Contexto no confirmado: aunque el base soporta 32.768 tokens, la model card no lo garantiza para este checkpoint tras el fine-tuning.
- Riesgo de alucinación: inherente a los modelos de 3B, especialmente en razonamiento matemático y código complejo; sin evaluación no puede cuantificarse.
- Sesgos: no documentados; el dataset de DPO no se describe, lo que impide evaluar sesgos introducidos.
- Reproducibilidad: al no publicarse hiperparámetros completos ni datos de entrenamiento, los resultados no son reproducibles.
- Madurez: cero descargas y cero likes indican que no ha sido validado por la comunidad; no se recomienda su uso en producción sin una evaluación propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sqyhhh/Qwen2.5-Coder-3B-TSP-ITER2-lr1e-6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Repositorio oficial de Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Paper de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
