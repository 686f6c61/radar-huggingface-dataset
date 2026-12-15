# satheesh18/nemotron-lightning-bugfix-grpo-v4

## Resumen

Nemotron 3.5 Lightning bug-fix agent (online GRPO, v4) es un ajuste fino del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, desarrollado por satheesh18 para la competición White Circle Halo (pista ft-nemotron). El modelo está especializado en la resolución automática de bugs en repositorios pequeños de Python mediante el uso de herramientas (leer, listar, editar, escribir y ejecutar tests), con el objetivo de reducir el número de llamadas a herramientas necesarias para resolver cada tarea.

Se trata de un modelo de arquitectura híbrida Nemotron-H con 31.577.940.288 parámetros totales (aproximadamente 31,6 mil millones), de los cuales solo una fracción está activa en cada paso de inferencia al tratarse de una arquitectura MoE (Mezcla de Expertos) con aproximadamente 3 mil millones de parámetros activos, según indica el sufijo A3B del nombre del modelo base. El ajuste se realizó mediante GRPO (Group Relative Policy Optimization) online en el entorno Halo 1.3.0, con LoRA de rango 32 fusionado en los pesos finales en formato bf16.

El modelo es relevante ahora porque demuestra una mejora sustancial en la tasa de resolución de bugs frente al modelo base: pasa del 68,3% al 84,8% en el conjunto agregado de 424 tareas de evaluación, y del 51,1% al 77,2% en el conjunto fuera de distribución QuixBugs, manteniendo además una reducción en el número de llamadas a herramientas por episodio. Su licencia OpenMDW 1.1 permite su uso y redistribución bajo los términos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer híbrido con capas Mamba/SSM y atención, MoE) |
| Parametros totales | 31.577.940.288 (aproximadamente 31,6 B) |
| Parametros activos | Aproximadamente 3 B (sufijo A3B en el modelo base) |
| Longitud de contexto | Hasta 40960 tokens en la configuración de servicio recomendada |
| Tipos de cuantizacion | No disponible (el modelo se publica en bf16; no se especifican cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (licencia "other" con nombre openmdw-1.1) |
| Formato de pesos | safetensors (bf16, LoRA r32 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3.5 Lightning 30B-A3B, una arquitectura híbrida Nemotron-H que combina capas de atención con capas de espacio de estados (Mamba/SSM) y una estructura de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parámetros activos sobre 31,6 mil millones totales. El ajuste se realizó con GRPO online (pérdida DAPO) en Halo 1.3.0 durante 36 pasos de 32 episodios cada uno, con LoRA de rango 32 entrenada sobre 4 GPU H200 (trainer con EP2 en dos GPU y dos servidores vLLM 0.32.0 que recibían actualizaciones de pesos en vivo). Una particularidad técnica destacable es que Halo rechazaba el RL online para Nemotron; la solución consistió en propagar el sesgo `gate.e_score_correction_bias` del router junto con los pesos.

Los datos de entrenamiento provienen del conjunto satheesh18/halo-bugfix-v4, compuesto por 900 tareas de corrección de bugs mutadas a partir de MBPP+, la mitad de ellas de nivel difícil con dos bugs y un informe en prosa únicamente. Ningún elemento de entrenamiento es duplicado exacto o casi exacto de un elemento de evaluación. La recompensa se basa en que los tests ocultos pasen en un sandbox limpio que contiene solo los archivos fuente del repositorio, de modo que editar tests o plantar archivos no otorga recompensa; además, los episodios resueltos pagan un pequeño coste por cada llamada a herramienta más allá de la tercera, incentivando la eficiencia.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de depuración de código Python.
- Uso de herramientas (tool calling): leer archivos, listar directorios, editar, escribir y ejecutar tests.
- Razonamiento multi-paso y comportamiento de agente en episodios de hasta 12 turnos.
- Modo de razonamiento con presupuesto de pensamiento (thinking budget de 3072 tokens en la configuración de evaluación).
- Resolución de bugs tanto a partir de informes estructurados como de informes en prosa.
- Capacidad de trabajar con repositorios pequeños de varias funciones, incluyendo casos con dos bugs simultáneos.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Corrección automática de bugs en repositorios Python pequeños: el modelo puede recibir un repositorio y un informe de bug, inspeccionar los archivos con herramientas y aplicar una edición que haga pasar los tests ocultos, con una tasa de resolución del 84,8% en el conjunto de evaluación agregado.
- Integración en pipelines de CI/CD para parcheo automático: gracias al soporte de tool calling y al parser `qwen3_coder`, el modelo puede conectarse a un servidor vLLM y ejecutar tests en un sandbox para validar sus propias ediciones antes de proponer un parche.
- Agentes de depuración con presupuesto de herramientas limitado: el entrenamiento con penalización por llamadas a herramientas más allá de la tercera lo hace adecuado para entornos donde cada invocación tiene coste, reduciendo las llamadas medias de 8,21 a 6,78 en el conjunto test_fresh.
- Evaluación de modelos de razonamiento agéntico: el modelo y su receta sirven como referencia reproducible para investigar GRPO online con actualizaciones de pesos en vivo en arquitecturas MoE híbridas.
- Asistencia a desarrolladores en tareas de refactorización y corrección guiada: el modelo puede leer un repositorio, localizar la función defectuosa y proponer una edición mínima, útil como copiloto en entornos de desarrollo integrados.
- Procesamiento de informes de bug en prosa: el nivel difícil del entrenamiento incluye informes en prosa sin especificación estructurada, lo que permite usar el modelo con descripciones de bugs redactadas por usuarios humanos.
- Investigación en aprendizaje por refuerzo con recompensas basadas en tests: el diseño de recompensa (tests ocultos en sandbox limpio más coste por herramienta) es directamente reutilizable para entrenar agentes de código en otros dominios.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la tasa de resolución (tests ocultos superados) y al número de llamadas a herramientas por episodio sobre 424 tareas de evaluación retenidas, media de las semillas 0, 1 y 2, en bf16 sobre vLLM 0.32.0, con un máximo de 12 turnos y presupuesto de pensamiento de 3072 tokens.

| Split | Base solve | v4 solve | Base calls | v4 calls |
|---|---|---|---|---|
| All 424 tasks pooled | 0.683 | 0.848 | no disponible | no disponible |
| test_fresh (130) | 0.769 | 0.882 | 8.21 | 6.78 |
| hard: 2 bugs, prose report (88) | 0.458 | 0.663 | 11.44 | 10.35 |
| HumanEval+ bugs, out of distribution (146) | 0.813 | 0.961 | 8.33 | 6.63 |
| QuixBugs, out of distribution (60) | 0.511 | 0.772 | 10.60 | 8.56 |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 63 GB de pesos, por lo que se requiere al menos una GPU con 80 GB de memoria (A100 80GB, H100 80GB) para cargar el modelo completo sin cuantizar.
- GPU recomendadas: H200 (usadas en el entrenamiento), H100 80GB, A100 80GB. El modelo base se sirve con vLLM 0.32.0.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en bf16 sin cuantización; no se proporcionan pesos cuantizados oficiales en la información disponible.
- Opciones de despliegue: vLLM 0.32.0 con los parámetros recomendados (`--mamba-ssm-cache-dtype float32 --enable-prefix-caching --enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser nemotron_v3 --max-model-len 40960`). No se mencionan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Solve rate (424 tareas) | Licencia |
|---|---|---|---|---|---|
| satheesh18/nemotron-lightning-bugfix-grpo-v4 | 31,6 B | ~3 B | 40960 tokens | 0.848 | OpenMDW 1.1 |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 31,6 B | ~3 B | no disponible | 0.683 | no disponible en la información proporcionada |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los bugs del conjunto de entrenamiento son mutaciones de funciones Python individuales en repositorios de pocas funciones, no bugs en proyectos reales de gran tamaño; la generalización a repositorios grandes no está demostrada.
- El nivel difícil (dos bugs e informe en prosa) se queda en 0.663 con una dispersión amplia entre semillas.
- El modelo se entrenó una sola vez (una única semilla), lo que limita la confianza estadística en los resultados.
- Riesgo de alucinación en la localización de bugs y en las ediciones propuestas: el modelo puede generar parches incorrectos o modificar archivos no relevantes.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el entrenamiento se centra en código Python y probablemente en inglés, pero no se especifica.
- Restricciones de licencia: OpenMDW 1.1; es necesario revisar los términos de dicha licencia antes de uso comercial.
- El requisito de VRAM (aproximadamente 63 GB en bf16) limita el despliegue a GPU de centro de datos; no hay cuantizaciones oficiales publicadas.
- La configuración de servicio requiere parámetros específicos de vLLM (parser `qwen3_coder`, `mamba-ssm-cache-dtype float32`) que deben respetarse para un funcionamiento correcto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satheesh18/nemotron-lightning-bugfix-grpo-v4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Writeup de la competición: https://huggingface.co/spaces/satheesh18/nemotron-lightning-bugfix-grpo-writeup
- Repositorio Halo: https://github.com/whitecircle/halo
- Repositorio de código, receta y evaluación (rama work): https://github.com/satheesh18/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/satheesh18/halo-bugfix-v4
- Dataset de evaluación: https://huggingface.co/datasets/satheesh18/halo-bugfix-eval-v4
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
