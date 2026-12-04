# paboagye/mini-deepseek-v4-control-qwen2.5-math-1.5b

## Resumen

Mini DeepSeek V4 control run es un conjunto de checkpoints de investigación publicados por Prince Osei Aboagye (paboagye) como parte de la serie divulgativa "Mini DeepSeek V4: Building an LLM From Scratch". No se trata de un modelo nuevo entrenado desde cero, sino del resultado de aplicar el pipeline de aprendizaje por refuerzo (RL) diseñado para un modelo mixto de expertos propio sobre el modelo denso Qwen2.5-Math-1.5B, con el objetivo de validar dicho pipeline contra un resultado publicado (PocketRL).

El modelo parte de Qwen2.5-Math-1.5B, un transformer denso de 1.500 millones de parámetros especializado en matemáticas, y lo somete a 100 actualizaciones de GSPO (una variante de la familia GRPO con ratio de importancia a nivel de secuencia) usando 8.552 problemas de MATH de niveles 3 a 5. El resultado son checkpoints en formato Megatron-LM que elevan la precisión en MATH-500 avg@8 del 21,77 % al 53,95 %, un incremento de 32,17 puntos.

Su relevancia es metodológica y de reproducibilidad: demuestra que el pipeline RL del autor reproduce la curva de entrenamiento de PocketRL en su variante densa (aproximadamente 53,5 % en MATH-500 y 23 % en la media de seis conjuntos de test). Es un artefacto de investigación, no un modelo listo para producción ni para conversación general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-Math-1.5B); checkpoints en formato Megatron-LM |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en bf16 (`.pt` de Megatron-LM) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch pickles de Megatron-LM (`model_optim_rng.pt`), bf16; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Math-1.5B, un transformer denso decoder-only de 1.5B parámetros especializado en razonamiento matemático. Sobre esa base, el autor aplica GSPO (Group Sequence Policy Optimization), un método de la familia GRPO que emplea un ratio de importancia a nivel de secuencia en lugar de a nivel de token, dentro del bucle de RL síncrono de Megatron-LM (commit `d6316eb45` con un parche propio). El entrenamiento consistió en 100 actualizaciones con lotes de 16 prompts × 8 respuestas, sobre una única GPU H100, con learning rate de 1e-6 y peso KL de 0.01.

Los datos de entrenamiento son 8.552 problemas de MATH de niveles de dificultad 3 a 5, seleccionados por PocketRL y preparados con el script `prepare_control_data.py`; MATH tiene licencia MIT. El prompt, el grader y la forma de los lotes también provienen de PocketRL. No hay datos publicados sobre número total de tokens procesados, composición completa del dataset ni fases de SFT o DPO previas. La innovación destacable es la validación cruzada del pipeline RL del autor contra una referencia externa publicada.

## Capacidades

- Razonamiento matemático: resolución de problemas de competición (MATH niveles 3-5, AIME, AMC, OlympiadBench) mediante generación de cadenas de razonamiento y respuesta final.
- Generación de texto en inglés orientada a matemáticas; no es un modelo de chat general.
- Muestreo múltiple (avg@k): el modelo está pensado para evaluarse con promedios de k muestras a temperatura 1, no con decodificación greedy.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la cadena de razonamiento matemática.
- Capacidades multilingües: solo inglés según la model card.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Reproducción de experimentos de RL: cargar los checkpoints con los scripts de `mini-deepseek-v4-public` para verificar la curva de MATH-500 avg@8 y comparar con PocketRL; es el uso principal declarado por el autor.
- Investigación en GSPO/GRPO: estudiar el efecto de 50 frente a 100 actualizaciones sobre la precisión matemática, usando los dos checkpoints publicados como puntos de control.
- Desarrollo de pipelines de RL en Megatron-LM: servir como caso de referencia para validar la integración de un bucle RL síncrono con un modelo denso de 1.5B antes de escalar a un MoE.
- Evaluación de métodos de decodificación: analizar la variabilidad de la decodificación greedy con dynamic batching frente a promedios muestreados (avg@k).
- Benchmarking de infraestructura: medir throughput y latencia de un modelo de 1.5B en bf16 sobre una H100 en el contexto del bucle RL del autor.
- Docencia y divulgación: ilustrar paso a paso cómo se aplica RL a un modelo matemático preentrenado, con datos y configuración completos en el repositorio.

## Benchmarks y rendimiento

| Checkpoint | MATH-500 avg@8 | Media de seis conjuntos de test |
|---|---|---|
| base (Qwen2.5-Math-1.5B) | 21,77 % | 9,67 % |
| update 50 (`iter_0000050`) | 41,4 % (+19,65 puntos) | no medido |
| update 100 (`iter_0000100`) | 53,95 % (+32,17 puntos; SE 1,41; t pareada 22,9) | 23,21 % (+13,54 puntos; t 15,2) |

Los seis conjuntos de test son MATH-500, AIME 2024, AIME 2025, AMC 2023, Minerva Math y OlympiadBench. Referencia externa: PocketRL, variante densa, aproximadamente 53,5 % en MATH-500 y 23 % en la media de seis conjuntos. Ruido de evaluación: repetir la evaluación de los mismos pesos movió MATH-500 avg@8 en 0,33 puntos (SE 0,86; p 0,72). Advertencia del autor: un solo seed.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 3 GB solo para pesos (1.5B × 2 bytes), más overhead de activaciones y contexto; en la práctica, entre 4 y 6 GB según longitud de secuencia.
- GPU recomendadas: el entrenamiento se ejecutó en una única H100. Para inferencia basta una GPU con 8 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, siempre que se conviertan los checkpoints a un formato estándar.
- Opciones de despliegue: los checkpoints son de Megatron-LM (`model_optim_rng.pt`) y requieren los scripts de conversión del repositorio del autor; no se distribuyen en GGUF, por lo que llama.cpp u Ollama no los cargan directamente. vLLM o TGI serían viables tras convertir a safetensors, pero no se documenta el procedimiento en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Formato |
|---|---|---|---|---|---|
| mini-deepseek-v4-control (este) | 1.5B | no disponible | 53,95 % avg@8 | Apache-2.0 | Megatron-LM `.pt` |
| Qwen2.5-Math-1.5B (base) | 1.5B | no disponible | 21,77 % avg@8 | Apache-2.0 | safetensors |
| PocketRL (variante densa) | no disponible | no disponible | ~53,5 % | no disponible | no disponible |

La comparación con otros modelos matemáticos de 1.5B (por ejemplo, variantes de Qwen2.5-Math tras RL) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Un solo seed: los resultados no incluyen intervalos de confianza entre semillas, solo error estándar de evaluación.
- Alcance limitado a matemáticas: no se evaluó en otras tareas ni en conversación general; no es un modelo de chat.
- No evaluado para seguridad: no hay análisis de sesgos ni de contenido dañino.
- Solo inglés, según la model card.
- La decodificación greedy varía con el dynamic batching; el autor recomienda reportar promedios muestreados (avg@k), no ejecuciones greedy individuales.
- Los archivos `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza.
- El uso requiere scripts externos de conversión y carga; no es un checkpoint plug-and-play en Hugging Face Transformers.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales documentadas para uso comercial, aunque el modelo no está pensado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/paboagye/mini-deepseek-v4-control-qwen2.5-math-1.5b
- Blog, punto de entrada de la serie: https://poaboagye.github.io/blog/00-start-here/
- Blog, parte 14 (control run): https://poaboagye.github.io/blog/14-control-run/
- Guía del control run: https://poaboagye.github.io/guide/control-run/
- Guía de conversión de checkpoints: https://poaboagye.github.io/guide/converting-checkpoints/
- Repositorio de código: https://github.com/poaboagye/mini-deepseek-v4-public
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
