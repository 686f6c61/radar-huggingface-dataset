# taalyelxor/fr3-tabletop-multitask-oft-305k

## Resumen

VLAP4P es un checkpoint de robótica basado en OpenVLA-OFT, un modelo visión-lenguaje-acción (VLA) derivado de la familia OpenVLA y afinado para control de manipulación robótica. Lo publica el autor `taalyelxor` en el contexto de un proyecto de fin de grado (Part IV project #40) de la Universidad de Auckland. El modelo toma observaciones visuales y una instrucción en lenguaje natural y produce acciones de bajo nivel para un brazo Franka FR3 en tareas de mesa (tabletop multitarea, nueve tareas).

El checkpoint corresponde al paso 305000 de un entrenamiento multitarea con cámara de referencia. Según la propia model card, es un duplicado de los pesos de `taalyelxor/vlap4p-fr3-305000` (mismo SHA256 de la cabeza de acciones) y **no es la política principal del informe ni la que se ejecuta en el robot real**. Su interés es principalmente de trazabilidad y reproducibilidad dentro del proyecto, no como modelo de propósito general.

Con 7.541 millones de parámetros y un backbone Llama 2 (de ahí la licencia Llama 2 Community License), es un modelo de investigación con muy poca adopción (9 descargas, 0 likes). No se dispone de información sobre idiomas, benchmarks ni composición del dataset más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | OpenVLA-OFT (visión-lenguaje-acción sobre backbone Llama 2, con cabeza de acciones) |
| Parámetros totales | 7.541.237.184 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (con `custom_code`; requiere cargar el código del repo) |

## Arquitectura y entrenamiento

Se trata de un modelo VLA de la familia OpenVLA, en su variante OpenVLA-OFT (Optimized Fine-Tuning). La arquitectura combina un encoder visual, un backbone de lenguaje Llama 2 (7B) y una cabeza de acciones que mapea la representación multimodal a comandos motores para el robot. El checkpoint se ha afinado sobre un conjunto multitarea de nueve tareas de manipulación en mesa con un brazo Franka FR3, usando datos de una cámara de referencia.

El entrenamiento corresponde a la ejecución `fr3_tabletop_multitask/20260919T193159Z--305000`, es decir, el paso 305000 de ese run. No se especifican en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF/DPO. La model card indica que existe una política principal del informe (`vlap4p-fr3-310000` para simulación) y una política para el robot real (`vlap4p-fr3-azure-310000`), y que este checkpoint es un duplicado de un paso intermedio, no la política desplegada.

## Capacidades

- Control robótico de manipulación: genera acciones para un brazo Franka FR3 a partir de observaciones visuales e instrucciones en lenguaje natural.
- Multitarea en mesa: entrenado sobre nueve tareas tabletop en un mismo run.
- Condicionamiento por lenguaje: acepta instrucciones textuales para seleccionar la tarea.
- Percepción visual: procesa imágenes de cámara (configuración de cámara de referencia).
- Integración con el ecosistema OpenVLA/OpenVLA-OFT (requiere `custom_code` del repo).
- No se documentan capacidades de tool calling, agentes, matemáticas, código ni multilingüismo; es un modelo específico de robótica.

## Casos de uso

- Reproducción de experimentos: cargar este checkpoint para replicar el paso 305000 del run multitarea y comparar con los pasos 310000 del informe.
- Auditoría de entrenamiento: usar el SHA256 de la cabeza de acciones para verificar la identidad de pesos entre checkpoints duplicados.
- Investigación en VLA: servir como punto de partida para estudiar el efecto del número de pasos de entrenamiento en políticas OpenVLA-OFT.
- Evaluación en simulación: probar la política en entornos simulados de mesa antes de transferir a hardware real (aunque no es la política principal del informe).
- Docencia y proyectos académicos: ejemplo de pipeline completo de afinado de OpenVLA para un brazo FR3 en un proyecto de fin de grado.
- Desarrollo de baselines: comparar una política intermedia (305k) frente a la política final (310k) en métricas de éxito por tarea.
- No se recomienda su uso en producción ni en el robot real, ya que la model card indica explícitamente que no es la política desplegada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito por tarea, métricas de simulación ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7.541 millones de parámetros, en fp16 se requieren aproximadamente 15 GB solo para pesos, más memoria para el encoder visual y activaciones; en cuantización de 8 bits bajaría a unos 8 GB, y en 4 bits a unos 4-5 GB (estimaciones, no confirmadas en la información disponible).
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 sin cuantizar; RTX 4090 (24 GB) es viable en fp16 ajustado o en 8 bits.
- GPU de consumo: posible en RTX 3090/4090 con cuantización; en tarjetas de 8-16 GB requeriría cuantización agresiva y no está documentado.
- Opciones de despliegue: al ser un modelo con `custom_code` y pipeline `robotics`, requiere cargar el código del repo (transformers con `trust_remote_code`); no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `taalyelxor/fr3-tabletop-multitask-oft-305k` | 7.541 M | no disponible | VLA para FR3 tabletop | Llama 2 | Hugging Face (9 descargas) |
| `taalyelxor/vlap4p-fr3-310000` | no disponible | no disponible | VLA FR3 (política de simulación del informe) | Llama 2 | Hugging Face |
| `taalyelxor/vlap4p-fr3-azure-310000` | no disponible | no disponible | VLA FR3 (política del robot real, cámara Azure) | Llama 2 | Hugging Face |
| OpenVLA (base) | ~7B | no disponible | VLA generalista | Llama 2 / otras | Hugging Face |

Los dos checkpoints hermanos del mismo autor son las alternativas más directas; no se dispone de métricas comparativas entre ellos en la información proporcionada.

## Limitaciones y advertencias

- La model card afirma explícitamente que este checkpoint **no es la política del robot real ni la política principal del informe**; usarlo como política desplegada sería un error.
- Es un duplicado de `vlap4p-fr3-305000`; no aporta pesos nuevos.
- Entrenado para un brazo Franka FR3 y tareas tabletop concretas; no generaliza a otros robots ni dominios sin reentrenamiento.
- Licencia Llama 2 Community License: impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligaciones de atribución y cláusulas de uso aceptable); revisar antes de cualquier uso comercial.
- Riesgo de alucinación y de acciones erróneas en entornos no vistos: no hay datos publicados de robustez ni de tasas de fallo.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe.
- Adopción muy baja (9 descargas, 0 likes) y sin benchmarks públicos: no hay evidencia independiente de rendimiento.
- Requiere `custom_code` y confianza en el código del repo para cargarlo (`trust_remote_code`), lo que añade superficie de riesgo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/taalyelxor/fr3-tabletop-multitask-oft-305k
- Checkpoint relacionado (mismos pesos): https://huggingface.co/taalyelxor/vlap4p-fr3-305000
- Política de simulación del informe: https://huggingface.co/taalyelxor/vlap4p-fr3-310000
- Política del robot real: https://huggingface.co/taalyelxor/vlap4p-fr3-azure-310000
- OpenVLA (proyecto base): https://github.com/openvla/openvla
- OpenVLA-OFT (variante de afinado): https://github.com/moojink/openvla-oft
- Licencia Llama 2: https://ai.meta.com/llama/license/
