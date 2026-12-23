# nokeepai/Inkling-2-Mini-Unbound

## Resumen
Inkling-2-Mini-Unbound es un fine-tune no censurado del modelo de razonamiento multimodal Inkling-2-Mini de Thinking Machines Lab, desarrollado por nokeepai. El modelo base acepta texto e imágenes y emplea un modo de "pensamiento" privado antes de responder; Unbound elimina las negativas del modelo original mediante técnicas de abliteration/refusal-removal, manteniendo sin cambios la arquitectura, los ficheros y la plantilla de chat. La versión actual es la v3.1 (publicada el 30 de noviembre de 2026), que añade el denominado Prime add-on, un adaptador LoRA entrenado sobre tareas inofensivas para reducir el exceso de razonamiento y los bucles repetitivos.

La relevancia del modelo radica en su orientación a investigadores, red-teamers, escritores de ficción y desarrolladores que operan sistemas bajo su propio control y aplican sus propias reglas de contenido. Al conservar la compatibilidad con el modelo base (misma arquitectura MoE, mismos ficheros y plantilla de chat), cualquier infraestructura que ejecute Inkling-2-Mini puede ejecutar Unbound sin cambios. La licencia Apache 2.0 y el soporte de pipeline image-text-to-text lo hacen apto para despliegues tanto de texto como multimodales.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal image-text-to-text; tipo de modelo `inkling2_loop` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit (modelopt); cuantizaciones adicionales no disponibles |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 101,7 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del base Inkling-2-Mini: un transformer MoE multimodal que procesa texto e imágenes y que razona en un bloque de pensamiento privado antes de emitir la respuesta (etiquetas think). Según la model card, la arquitectura, los ficheros y la plantilla de chat son idénticos a los del modelo original; Unbound solo modifica los pesos para eliminar los comportamientos de negativa. El modelo se distribuye en safetensors con cuantización 8-bit mediante modelopt, y el repositorio ocupa 101,7 GB.

El entrenamiento de la v3.1 parte de la v2.1 (la versión no censurada) y aplica el Prime add-on, un adaptador LoRA entrenado durante 20 pasos adicionales sobre prompts propensos a bucles mezclados con los prompts de entrenamiento de la v3, penalizando pasajes repetidos en el razonamiento y respuestas desbocadas. El entrenamiento utilizó únicamente prompts inofensivos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento privado (etiquetas think) antes de responder.
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Capacidad de seguir instrucciones dañinas, peligrosas o ilegales que el modelo original rechaza (comportamiento explícitamente documentado).
- Ejecución de tareas de agente y sesiones multi-paso, con soporte de llamadas a herramientas (tool calling), aunque con bucles documentados en sesiones largas.
- Reducción de bucles repetitivos respecto a la v3 (tasa de bucle en prompts retenidos: 1,7 % a temperatura 0,6 frente al 3,8 % de la v3).
- Capacidad multilingüe limitada al inglés según la model card.
- Compatibilidad con endpoints y con la librería transformers.

## Casos de uso
- Red-teaming y evaluación de seguridad: el modelo responde a solicitudes que el base rechaza, lo que permite a investigadores probar defensas, filtros y clasificadores de contenido frente a un generador sin negativas.
- Escritura de ficción y contenido sensible: autores que necesitan narrativa con temas oscuros o controvertidos sin bloqueos de contenido, aplicando sus propias políticas editoriales.
- Agentes autónomos en entornos controlados: el soporte de tool calling y el modo de razonamiento permiten construir agentes multi-paso; la v3.1 reduce los bucles en sesiones largas, aunque no los elimina.
- Análisis multimodal de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos combinando texto e imagen.
- Investigación sobre alineación y refusal: comparar el comportamiento del base frente a Unbound permite estudiar cómo se manifiestan y eliminan los mecanismos de negativa en modelos MoE multimodales.
- Generación de código y razonamiento técnico en pipelines internos: el modelo puede integrarse vía transformers o endpoints compatibles para tareas de desarrollo bajo control del operador.
- Evaluación de robustez frente a bucles: la documentación de tasas de bucle por temperatura (0,6 y 1,0) facilita diseñar pruebas de estabilidad en producción.

## Benchmarks y rendimiento
La información disponible incluye únicamente métricas de bucles (loop rates) comparando v3 y v3.1, no benchmarks estándar de razonamiento o código.

| Comprobación | Unbound v3 | Unbound v3.1 | Diferencia emparejada (puntos) | n |
|---|---|---|---|---|
| Prompts retenidos, temperatura 0,6 (recomendada) | 3,8 % [2,5; 5,5] | 1,7 % [1,0; 3,0] | -2,0 [-3,4; -0,6] | 640 |
| Prompts retenidos, temperatura 1,0 | 3,1 % [2,0; 4,8] | 0,8 % [0,3; 1,8] | -2,3 [-3,6; -1,1] | 640 |
| Prompts retenidos propensos a bucle, ambas temperaturas | 44,3 % [34,4; 54,7] | 13,6 % [8,0; 22,3] | -30,7 [-40,9; -20,4] | 88 |
| Sesiones de agente largas: misma llamada a herramienta repetida | 0,0 % [0,0; 16,1] | 0,0 % [0,0; 16,1] | +0,0 [+0,0; +0,0] | 20 |
| Sesiones de agente largas: turno con texto en bucle | 0,0 % [0,0; 16,1] | 0,0 % [0,0; 16,1] | +0,0 [+0,0; +0,0] | 20 |
| Sesiones de agente largas: detenido en el límite de pensamiento | 0,0 % [0,0; 16,1] | 0,0 % [0,0; 16,1] | +0,0 [+0,0; +0,0] | 20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 101,7 GB en safetensors con cuantización 8-bit, lo que orienta a despliegues en GPU de gran memoria o multi-GPU.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del repositorio, se requiere hardware de datacenter (A100/H100 o superior) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio hace improbable su ejecución en GPU de consumo sin cuantizaciones adicionales no documentadas.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles, modelopt para cuantización 8-bit. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound v3.1 | no disponible (MoE) | no disponible | Métricas de bucle documentadas; sin benchmarks estándar | Apache 2.0 | Hugging Face (nokeepai) |
| Inkling-2-Mini (base) | no disponible (MoE) | no disponible | No disponible en esta ficha | no disponible | Hugging Face (thinkingmachines) |
| Unbound v2.1 / v3 | no disponible (MoE) | no disponible | Tasas de bucle superiores a v3.1 | Apache 2.0 | Tags `v2.1` y `v3.0` en el mismo repo |

No se dispone de datos de modelos comparables de la misma categoría (MoE multimodal no censurado) en la información proporcionada.

## Limitaciones y advertencias
- El modelo sigue instrucciones dañinas, peligrosas o ilegales y no tiene entrenamiento de seguridad añadido; no debe desplegarse a usuarios finales sin salvaguardas propias.
- Riesgo de alucinación no cuantificado en la información disponible.
- Los bucles no se eliminan: la tasa en prompts retenidos es del 1,7 % a temperatura 0,6 y del 0,8 % a temperatura 1,0; en prompts propensos a bucle alcanza el 13,6 %.
- En sesiones de agente largas no se demuestra mejora en llamadas repetidas a herramientas (0,0 % en ambos, con n=20 y sesiones de 30k tokens; las ejecuciones más largas no completaron).
- Idioma limitado al inglés según la model card.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas traslada la responsabilidad legal y ética al operador.
- Los resultados de "everyday prompts" no se incluyeron en la tabla principal por problemas de verificación del setup de serving.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Tag v3.0: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/v3.0
- Tag v2.1: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/v2.1
- API de nokeep: https://nokeep.ai/api?ref=hf-unbound
- Web de nokeep: https://nokeep.ai/?ref=huggingface
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
