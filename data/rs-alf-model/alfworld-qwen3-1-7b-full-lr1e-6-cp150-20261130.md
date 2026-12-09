# RS-ALF-Model/alfworld-qwen3-1.7b-full-lr1e-6-cp150-20261130

## Resumen

alfworld-qwen3-1.7b-full-lr1e-6-cp150-20261130 es un ajuste fino de parámetros completos del modelo base Qwen/Qwen3-1.7B, publicado por el usuario RS-ALF-Model. El modelo está especializado en ALFWorld, un entorno de referencia (benchmark) de tareas de agente basadas en texto que requieren navegar por escenarios domésticos, manipular objetos y completar instrucciones de varios pasos. El nombre codifica la configuración del entrenamiento: ajuste completo de todos los parámetros, tasa de aprendizaje 1e-6 y checkpoint en el paso 150.

La relevancia de esta publicación es acotada y experimental: se trata de un checkpoint de investigación orientado a medir el rendimiento de un modelo pequeño (1.700 millones de parámetros) en tareas de razonamiento agéntico dentro de ALFWorld, no de un modelo de propósito general listo para producción. El autor reporta una tasa de éxito del 20,00 % en el conjunto valid_seen y del 21,39 % en valid_unseen, promediando tres semillas de generación.

El repositorio ocupa 8,6 GB e incluye el archivo de estado original en FP32, verificable mediante un script de reconstrucción con comprobación de hashes. No se proporcionan datos sobre composición del dataset de entrenamiento, número de tokens ni detalles del pipeline de RLHF o DPO, más allá de la configuración de evaluación declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 1.700 millones (1.7B, según el modelo base) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; el prompt de entrenamiento/evaluación usa 2048 tokens |
| Tipos de cuantización | no disponible (el repositorio publica pesos en FP32) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Estado FP32 original cargable con `torch.load` (map_location="cpu", mmap=True, weights_only=True); no se indica conversión a safetensors o GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B en una revisión fija (`70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`) y se entrena con ajuste fino de todos los parámetros (full-parameter training) desde el paso 0, sin dependencia de checkpoints previos como cp10. La tasa de aprendizaje empleada es 1e-6. Solo se publica el checkpoint final del paso 150; los checkpoints intermedios no se incluyen en el repositorio.

La configuración de entrenamiento y evaluación declarada incluye: conjuntos ALFWorld seen140 y unseen134, semillas de generación 42, 43 y 44, temperatura 0.4, modo de razonamiento con etiquetas think, longitudes de prompt y respuesta de 2048 y 512 tokens respectivamente, horizonte de 50 pasos, historial de 2 turnos y tensor parallelism 2 (TP2). El archivo de estado original en FP32 se conserva íntegro y puede verificarse ejecutando `python rebuild.py --repo . --step 150`, que comprueba hashes de archivos y tensores; los estados del optimizador y aleatorios no se incluyen. No se detalla la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Razonamiento agéntico en entornos de texto: el modelo está entrenado para ALFWorld, un benchmark de tareas domésticas multi-paso con acciones discretas.
- Modo de razonamiento con etiquetas think, activado durante el entrenamiento y la evaluación según la model card.
- Gestión de historial de conversación de 2 turnos (history2) dentro del bucle agéntico.
- Generación de texto condicionada a instrucciones y observaciones del entorno.
- No se documentan capacidades de tool calling genérico, visión, audio ni multilingüismo más allá de lo heredado del modelo base.
- No se declaran capacidades de function calling ni de agentes fuera del entorno ALFWorld.

## Casos de uso

- Investigación en agentes de texto: evaluación controlada de políticas de decisión en ALFWorld con un modelo pequeño, útil para comparar configuraciones de ajuste fino (LR, pasos, historial) con bajo coste computacional.
- Reproducción de experimentos: el repositorio incluye el estado FP32 original y un script de reconstrucción con verificación de hashes, lo que permite auditar y reproducir los resultados reportados en valid_seen y valid_unseen.
- Línea base para ajustes posteriores: al partir del paso 0 sin dependencias de checkpoints previos, sirve como referencia limpia para estudiar el efecto del ajuste completo frente a LoRA u otras variantes.
- Estudio de razonamiento con etiquetas think: permite analizar cómo el modo de razonamiento explícito afecta a la tasa de éxito en tareas de planificación de horizonte 50.
- Evaluación de robustez entre semillas: los resultados con tres semillas (42, 43, 44) y sus desviaciones típicas permiten medir la varianza del modelo en tareas agénticas.
- Docencia y prototipado: un modelo de 1.7B en FP32 (8,6 GB de repositorio) puede ejecutarse en hardware modesto para demostraciones de agentes basados en texto sin infraestructura de gran escala.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| ALFWorld valid_seen (140 tareas) | Tasa de éxito, media de 3 semillas | 0,2000 ± 0,0000 |
| ALFWorld valid_unseen (134 tareas) | Tasa de éxito, media de 3 semillas | 0,2139 ± 0,0283 |

Condiciones de evaluación: semillas de generación 42/43/44, temperatura 0.4, modo de razonamiento con etiquetas think, prompt/respuesta 2048/512, horizonte 50, history2, TP2. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 6,8 GB solo para pesos (1.7B × 4 bytes), más overhead de activaciones y contexto; en la práctica, alrededor de 8-10 GB con prompt de 2048 tokens.
- GPU recomendadas: cualquier GPU con al menos 12-16 GB de VRAM para FP32; una RTX 4090 (24 GB) permite FP32 con margen o FP16/BF16 con menor huella.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más en FP16/BF16 (unos 3,4 GB de pesos) o 16 GB o más en FP32.
- Opciones de despliegue: el autor solo documenta carga mediante `torch.load` con mmap; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, y no se publican pesos en GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld-qwen3-1.7b-full-lr1e-6-cp150-20261130 | 1.7B | no disponible (prompt de 2048) | ALFWorld (agente de texto) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible en la información proporcionada | Propósito general | Apache-2.0 | Hugging Face |
| Alternativas específicas para ALFWorld de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables de otros modelos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Rendimiento bajo en términos absolutos: tasas de éxito en torno al 20 % en ALFWorld, lejos de una política utilizable en producción sin mejoras adicionales.
- Especialización estrecha: el ajuste está orientado a ALFWorld; no se garantiza un comportamiento correcto en otras tareas de agente o de propósito general.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución: la model card no documenta evaluaciones de seguridad ni de sesgo.
- Idiomas no declarados: no se especifica qué idiomas soporta el ajuste, más allá de lo heredado de Qwen3-1.7B.
- Solo se publica el checkpoint final (paso 150); no hay checkpoints intermedios para estudiar la curva de entrenamiento.
- El repositorio contiene pesos en FP32 sin conversiones a safetensors o GGUF, lo que complica el despliegue con herramientas estándar de inferencia.
- Estados del optimizador y aleatorios no incluidos: no es posible reanudar el entrenamiento desde este repositorio.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-1.7B impone sus propios términos; conviene revisarlos antes de un uso en producción.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RS-ALF-Model/alfworld-qwen3-1.7b-full-lr1e-6-cp150-20261130
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del autor (RS-ALF-Model): https://huggingface.co/RS-ALF-Model
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
