# ZhenghanYU/Qwen3-1.7B-SFT-Round2-Eval

## Resumen
Qwen3-1.7B-SFT-Round2-Eval es un ajuste fino completo (full SFT) del modelo Qwen/Qwen3-1.7B, publicado por ZhenghanYU, orientado a la generación de llamadas a funciones (tool calling) en entornos conversacionales. El modelo resuelve el problema de alinear el formato de serialización de herramientas y la selección de llamadas en modelos de pequeño tamaño, incorporando datos de xLAM, Hermes, ToolACE, trayectorias filtradas de APIGen-MT y trayectorias de memoria sintetizadas de forma independiente mediante Qwen3-32B con ejecución real de herramientas.

En términos de tamaño, el repositorio contiene 2.031.739.904 parámetros en pesos completos (en BF16 ocupa aproximadamente 4,1 GB). Se distribuye como checkpoint de inferencia con pesos safetensors, tokenizer y ficheros de configuración, sin estados de optimizador, scheduler, RNG ni DeepSpeed. Su relevancia radica en que publica una evaluación local reproducible sobre dominios del benchmark BFCL, con resultados detallados por dominio que permiten comparar el comportamiento del ajuste en escenarios de llamadas a herramientas reales.

No se dispone de información pública sobre longitud de contexto nativa del ajuste, cuantizaciones oficiales del checkpoint ni idiomas soportados declarados en la ficha. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, base Qwen/Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No se han publicado cuantizaciones específicas; el checkpoint se distribuye en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Arquitectura transformer Qwen3 de 1.700 millones de parámetros (2.031.739.904 pesos totales en el checkpoint), heredada del modelo base Qwen/Qwen3-1.7B. El ajuste se realizó como full SFT (no LoRA) con LLaMA-Factory v0.9.5, en precisión BF16, sobre dos GPUs A800, con 2 épocas, learning rate 1e-5, tamaño de batch efectivo 24 y DeepSpeed ZeRO-2.

El entrenamiento de la etapa 1 combina tareas de formato externas (xLAM, Hermes, ToolACE), trayectorias filtradas de APIGen-MT y trayectorias de memoria sintetizadas de forma independiente con Qwen3-32B y ejecución real de herramientas. El objetivo declarado de esta etapa es alinear la serialización de Qwen, ampliar los targets del asistente, añadir ejemplos nativos de múltiples llamadas y equilibrar los tokens supervisados. La etapa 2 añade 998 pares verificados de llamada y no llamada, manteniendo al mismo tiempo todos los objetivos de entrenamiento de la etapa 1.

No se indica en la información disponible si hubo RLHF, DPO u otras técnicas de preferencia, ni datos concretos sobre volumen total de tokens de entrenamiento.

## Capacidades
- Generación de texto y conversaciones multi-turno con seguimiento de instrucciones.
- Tool calling: formación específica en llamadas a funciones, serialización de herramientas y selección de llamadas, con ejemplos nativos de múltiples llamadas.
- Manejo de llamadas/no llamadas: la etapa 2 incorpora 998 pares verificados para distinguir cuándo debe llamarse a una herramienta y cuándo no.
- Trayectorias con memoria: entrenamiento con trayectorias de memoria sintetizadas que implican uso real de herramientas y gestión de estado entre pasos.
- Comportamiento evaluado en modo no-thinking (`enable_thinking=False`) con la plantilla de chat original de Qwen3.
- No se han publicado capacidades de visión, audio ni razonamiento matemático específicas.

## Casos de uso
- Asistentes con uso de herramientas en aplicaciones de empresa: el modelo puede integrarse como motor de llamada a funciones en backends de agentes internos, dado que su entrenamiento está centrado en el formato de llamadas y la selección de herramienta.
- Pipelines de automatización de tareas con múltiples llamadas: los ejemplos nativos de multi-call permiten encadenar varias acciones en una misma interacción, útil para workflows de operaciones (consultar inventario, reservar, notificar).
- Agentes conversacionales con gestión de memoria: las trayectorias de memoria del entrenamiento lo hacen adecuado para prototipos de agentes que deben retener y actualizar estado entre turnos.
- Evaluación comparativa de tool calling: por aportar checkpoint y resultados locales de BFCL, sirve como referencia experimental para comparar variantes de datos SFT en modelos de 1,7B.
- Despliegue de bajo coste en servidores con una única GPU: al ocupar aproximadamente 4,1 GB en BF16 y no ser MoE, puede ejecutarse en entornos con recursos moderados para tareas de clasificación y selección de llamadas.
- Sistemas de guardarraíles de llamadas: los pares de llamada y no llamada permiten usarlo como filtro previo que decida si una consulta requiere ejecutar una acción externa o responder en texto.
- Prototipado de integraciones API: dado su ajuste en formatos estilo Hermes y Qwen, adecuado para tareas de generación de payloads JSON de llamada a servicios.

## Benchmarks y rendimiento
Los resultados aportados en la model card son de reproducción local sobre BFCL (commit local 6ea57973c7a6097fd7c5915698c54c17c5b1b6c8), en precisión BF16 y modo no-thinking, con dominio Format Sensitivity en modo Prompt y el resto en modo FC:

| Dominio | Precisión (%) |
|---|---:|
| Non-Live | 82.65 |
| Live | 66.10 |
| Relevance | 87.50 |
| Irrelevance | 25.21 |
| Multi-turn | 8.62 |
| Memory | 22.37 |
| Format sensitivity | 67.46 |

No se evaluó Web Search y el autor declara que no se reclama un Overall oficial completo de BFCL. Los agregados por dominio usan las reglas oficiales correspondientes. Para Format Sensitivity se empleó el checker oficial con un timeout local de 5 segundos por elemento y este checkpoint no tuvo timeouts de puntuación en Format. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 4,1 GB para pesos en BF16; la memoria adicional para activaciones depende de la longitud de secuencia y del batch, no disponible en la ficha.
- GPU recomendadas: el entrenamiento se realizó con dos A800; para inferencia, el tamaño del modelo permite ejecutarse en GPUs con 8 GB o más de VRAM en BF16.
- Compatibilidad con GPU de consumo: sí, es plausible en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares, siempre que se disponga del margen adicional para contexto y batch.
- Opciones de despliegue: compatible con transformers (etiqueta `transformers`), text-generation-inference, endpoints compatibles y despliegue en infraestructura estándar de modelos Hugging Face. No hay información oficial publicada sobre integración con vLLM, llama.cpp u Ollama en este checkpoint.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares
No se dispone en la información proporcionada de resultados de otros modelos en las mismas condiciones locales del experimento. A modo de referencia estructural, se compara con el modelo base y con alternativas de tamaño y tarea similares; los datos de rendimiento de los terceros no forman parte de la ficha:

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZhenghanYU/Qwen3-1.7B-SFT-Round2-Eval | 2.031.739.904 (BF16) | No disponible | Sí, con evaluación BFCL local | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 2.031.739.904 (base) | No disponible en esta ficha | No documentado en la información disponible | Apache 2.0 | Hugging Face |
| Alternativas 1-3B con tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Precisión baja en dominios de multi-turno (8,62%) y memoria (22,37%), lo que limita su uso en agentes que requieran conversaciones largas con estado.
- Precisión muy baja en detección de irrelevancia (25,21%), con riesgo de llamadas a funciones innecesarias en consultas que no lo requieren.
- Dominio Live al 66,10% y Format sensitivity al 67,46%: el manejo de herramientas reales y de formatos variados no es uniforme.
- No se ha evaluado Web Search, por lo que no hay evidencia publicada sobre comportamiento con búsqueda web.
- Riesgo de alucinación de argumentos o nombres de herramienta no medido en la ficha; siendo un modelo de 1,7B, la fiabilidad de la serialización debe validarse con guardarraíles.
- Distribución de idiomas no declarada: el entrenamiento usa principalmente datos en inglés y chino según los conjuntos citados, pero no se garantiza un rendimiento multilingüe.
- El checkpoint subido no incluye estados de entrenamiento (optimizador, scheduler, RNG, DeepSpeed), por lo que no es reanudable para entrenamiento.
- El modo de inferencia recomendado es no-thinking con `enable_thinking=False`; el uso de etiquetas think no está evaluado en esta ficha.
- Licencia Apache 2.0 sin restricciones de uso comercial conocidas, pero por provenir de un fine-tune conviene revisar también los términos del modelo base y de los conjuntos de datos usados (xLAM, Hermes, ToolACE, APIGen-MT).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ZhenghanYU/Qwen3-1.7B-SFT-Round2-Eval
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Commit local de BFCL citado en la model card: 6ea57973c7a6097fd7c5915698c54c17c5b1b6c8
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
