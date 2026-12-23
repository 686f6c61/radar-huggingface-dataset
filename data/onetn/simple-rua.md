# OneTN/Simple-RUA

## Resumen

Simple-RUA es un modelo de tipo vision-language orientado a robótica y "embodied AI", desarrollado por Yuhuai Li, Mingxiao Li, Haoyuan Li, Wei Huang, Jiehong Lin, Yuxi Wei y Xiaojuan Qi (The University of Hong Kong, Horizon Robotics y Zhejiang University). Se trata de un fine-tuning del modelo base Qwen/Qwen4-35B-A3B que convierte a un modelo generalista en un agente capaz de operar un robot ("robot-use agent") mediante el uso de herramientas que reportan hechos y un bucle de razonamiento multi-paso.

La propuesta central es que un modelo generalista no necesita demostraciones ni habilidades programadas para ser un buen agente robótico: basta con que las herramientas midan y ejecuten, y que el entrenamiento indique qué acción importó. Para ello introducen RUPO (Robot-Use Policy Optimization), un método de reinforcement learning que enfoca el crédito en los problemas, turnos y tokens relevantes. Con 82 horas-GPU equivalentes a H100 sobre 40 tareas simuladas de LIBERO y sin demostraciones, el modelo alcanza un 68,1% de éxito en LIBERO, frente al 45,6% del modelo base con las mismas herramientas.

Es relevante ahora porque demuestra transferencia zero-shot desde un único simulador de brazo robótico a un simulador no visto, al gemelo digital de un humanoide G1-D y al robot real G1-D, manteniendo además sus capacidades generales, espaciales y agénticas. El modelo se distribuye con licencia Apache 2.0 y pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el modelo base Qwen4-35B-A3B; la model card no detalla la arquitectura interna) |
| Parametros totales | 35B (según el identificador del modelo base Qwen4-35B-A3B; no verificado en la model card) |
| Parametros activos | A3B, aproximadamente 3B activos (según el identificador del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Simple-RUA parte del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con aproximadamente 35B parámetros totales y unos 3B activos según su denominación. Sobre ese base se aplica un fine-tuning con reinforcement learning denominado RUPO (Robot-Use Policy Optimization), que centra la señal de crédito en los problemas, turnos y tokens que realmente importan durante la interacción con el entorno.

El entrenamiento se realizó exclusivamente sobre 40 tareas simuladas de LIBERO, sin demostraciones ni habilidades programadas, y consumió 32 GPU H20 durante 17,2 horas (82 horas-GPU equivalentes a H100, menos del 0,3% de las 30.000 a 50.000 horas-GPU que reporta PEAR). Las herramientas utilizadas solo miden y ejecutan, con señales equivalentes a las de un robot real, sin planificador ni comprobación de éxito. El modelo aprende a alcanzar, recuperarse y finalizar tareas: antes del RL, un límite de tokens cortaba el 47,1% de los episodios de LIBERO; después, ninguno. Además, reduce el consumo a 23,1K tokens por episodio de LIBERO (frente a 46,6K antes del RL) y entre un 41% y un 53% menos que PEAR en la familia LIBERO.

## Capacidades

- Generación de texto y razonamiento multi-paso en el contexto de control robótico.
- Comprensión de imagen y texto (pipeline image-text-to-text), necesaria para interpretar observaciones visuales del entorno.
- Uso de herramientas (tool calling / function calling) para medir el estado y ejecutar acciones sobre el robot.
- Comportamiento agéntico: planificación, seguimiento de objetivos, recuperación de errores y finalización de tareas.
- Razonamiento espacial y capacidades generales mantenidas tras el RL (puntuaciones de 90,7 en general, 78,1 en espacial y 73,2 en agéntico).
- Capacidad de operar con etiquetas think (modo de razonamiento interno) según el formato de interacción descrito en la model card.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Manipulación robótica en simulación (LIBERO): el modelo resuelve tareas de brazo robótico mediante llamadas a herramientas que miden el estado y ejecutan acciones, alcanzando un 68,1% de éxito con 23,1K tokens por episodio.
- Transferencia zero-shot a simuladores no vistos: en RoboLab, no utilizado en entrenamiento, eleva el éxito establecido del 20,8% al 35,8%, lo que permite desplegar el agente en nuevos entornos simulados sin reentrenar.
- Control de humanoides en gemelo digital: en el gemelo digital del G1-D es el único agente comparado que completa algún episodio (32,5%), útil para validar políticas antes del despliegue físico.
- Operación de robot real: en el Unitree G1-D real completa las tres tareas evaluadas (abrir un cajón y colocar un bloque, apilar bloques en un plato, clasificar bloques en contenedores y escribir en una pizarra) en una ejecución por tarea y sin demostraciones.
- Automatización de tareas de pick-and-place en almacén: el modelo puede interpretar la escena, decidir la secuencia de acciones y recuperarse de fallos gracias a su bucle de razonamiento y a las herramientas de medición.
- Integración como agente en pipelines de robótica con tool calling: al exponer herramientas de medición y ejecución, puede incrustarse en arquitecturas existentes de control robótico que reporten estado y reciban comandos.
- Investigación en reinforcement learning para agentes encarnados: el bajo coste de entrenamiento (82 horas-GPU H100 equivalentes) y la ausencia de demostraciones lo hacen adecuado como base para experimentos de RL con crédito focalizado.

## Benchmarks y rendimiento

| Benchmark | Simple-RUA | Modelo base Qwen4-35B-A3B | PEAR | Fast-RUA (receta SFT) |
|---|---|---|---|---|
| LIBERO (éxito establecido) | 68,1% | 45,6% | no disponible | no disponible |
| LIBERO-PRO (éxito establecido) | 64,2% | no disponible | 47,4% | no disponible |
| LIBERO-PRO (flag del simulador) | 67,2% | no disponible | 66,7% | no disponible |
| RoboLab (éxito establecido) | 35,8% | 20,8% | no disponible | no disponible |
| Gemelo digital G1-D | 32,5% | no disponible | 0% (ningún episodio) | no disponible |
| G1-D real (tareas completadas) | 3/3 | no disponible | 0/3 | 1/3 (modelo 27B) |
| General | 90,7 | 89,4 | no disponible | no disponible |
| Espacial | 78,1 | 78,4 | no disponible | no disponible |
| Agéntico | 73,2 | 71,6 | no disponible | no disponible |

Notas: LIBERO es el único conjunto de entrenamiento; el resto son evaluaciones zero-shot. El éxito es "Settled" (se cuenta solo si el objetivo se mantiene tras estabilizarse la escena), excepto en RoboTwin 2.0, que usa el flag del simulador. Los conjuntos LIBERO usan 10 veces el límite oficial de pasos. El modelo Fast-RUA de 27B entrenado con SFT y RL se compara en la página del proyecto.

## Requisitos de hardware

- El tamaño del repositorio es de 113,7 GB, coherente con pesos en safetensors de un modelo de aproximadamente 35B parámetros totales; no se dispone de datos de cuantización publicados.
- Para inferencia en precisión completa (bf16/fp16) se estima un requisito de VRAM del orden de 70 GB o superior, lo que exige GPU de clase A100/H100 de 80 GB o reparto en varias GPU; esta estimación es aproximada y no está confirmada en la model card.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantización; no se han publicado pesos GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: al estar en formato transformers y safetensors, es compatible con vLLM, TGI y transformers; llama.cpp y Ollama requerirían conversión a GGUF no disponible oficialmente.
- Latencia y throughput: no disponibles. El entrenamiento RL usó 32 GPU H20 durante 17,2 horas (82 horas-GPU equivalentes a H100).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Simple-RUA | ~35B (MoE, ~3B activos) | no disponible | 68,1% | Apache 2.0 | Hugging Face (OneTN/Simple-RUA) |
| PEAR | no disponible | no disponible | 47,4% (LIBERO-PRO, Settled) | no disponible | no disponible |
| Fast-RUA (27B) | 27B | no disponible | 1/3 tareas reales G1-D | no disponible | no disponible |
| Qwen4-35B-A3B (base) | ~35B (MoE, ~3B activos) | no disponible | 45,6% | no disponible | Hugging Face (Qwen/Qwen4-35B-A3B) |

PEAR y Fast-RUA son los agentes comparados en la model card; no se dispone de sus especificaciones completas. Simple-RUA destaca por combinar un coste de entrenamiento RL muy reducido, ausencia de demostraciones y transferencia zero-shot a robot real.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se ha validado su comportamiento en otros idiomas.
- El entrenamiento RL se realizó solo sobre 40 tareas simuladas de LIBERO; el rendimiento fuera de ese dominio depende de la transferencia zero-shot, que se ha demostrado en un número limitado de entornos y tareas.
- Riesgo de alucinación en la interpretación de observaciones visuales y en la planificación de acciones; en robótica real esto puede traducirse en ejecuciones erróneas.
- Las evaluaciones en robot real se hicieron con una sola ejecución por tarea, lo que limita la significancia estadística de los resultados.
- No se han publicado datos de cuantización, longitud de contexto ni requisitos de hardware oficiales, lo que dificulta el despliegue en producción.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo base Qwen4-35B-A3B puede tener sus propias condiciones que conviene verificar antes de un uso comercial.
- El modelo está orientado a robótica y agentes; su uso como modelo generalista de texto puede no estar optimizado y no se han publicado benchmarks generales más allá de las puntuaciones agregadas (general, espacial, agéntico).

## Enlaces

- Hugging Face: https://huggingface.co/OneTN/Simple-RUA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del proyecto: https://lin-future.github.io/simple-rua/
- Repositorio de código: https://github.com/Lin-future/simple-rua
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
