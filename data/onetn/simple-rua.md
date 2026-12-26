# OneTN/Simple-RUA

## Resumen
Simple-RUA es un modelo de visión-lenguaje orientado a robótica y "embodied AI", desarrollado por investigadores de la Universidad de Hong Kong, Horizon Robotics y la Universidad de Zhejiang, y publicado por OneTN en Hugging Face. Se trata de un fine-tuning del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE de tipo qwen4_moe, 35B parámetros totales y 3B activos según la nomenclatura del modelo base), al que se le aplica reinforcement learning con RUPO (Robot-Use Policy Optimization) para que actúe como agente robótico ("robot-use agent") capaz de decidir acciones a partir de lo que sus herramientas le reportan.

El enfoque clave es minimalista: las herramientas solo miden y ejecutan (sin planificadores, habilidades preprogramadas ni comprobaciones de éxito incorporadas), y el entrenamiento de RL enseña al modelo qué acción importó y en qué token concentrar el crédito. Partiendo de Qwen4-35B-A3B sin demostraciones (0 trayectorias), la mejora en LIBERO pasa del 45,6% al 68,1% de éxito ("Settled success"), con la mitad de tokens por episodio (23,1K frente a 46,6K) y un coste de RL de 82 GPU-horas equivalentes a H100 (32 H20 durante 17,2 h).

Su relevancia actual radica en que demuestra que un modelo generalista puede convertirse en agente robótico con muy poco cómputo y sin datos de demostración, y que transfiere zero-shot a simuladores no vistos (LIBERO-PRO, LIBERO-Plus, RoboLab), a un gemelo digital del humanoide G1-D y al robot real Unitree G1-D, completando las 3 tareas reales propuestas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`, según tags de Hugging Face) |
| Parámetros totales | 35B (según el nombre del modelo base Qwen/Qwen4-35B-A3B; recuento no verificado) |
| Parámetros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) según la model card y tags |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`); tamaño del repo: 113,7 GB |

## Arquitectura y entrenamiento
Simple-RUA parte de Qwen/Qwen4-35B-A3B, un modelo MoE de 35B parámetros totales por 3B activos, con capacidad nativa de visión-lenguaje (pipeline `image-text-to-text`) y soporte de tool calling. Sobre esa base se aplica un pipeline de reinforcement learning denominado RUPO (Robot-Use Policy Optimization), que ajusta el modelo para operar como agente robótico en interacción con un conjunto de herramientas de bajo nivel que únicamente miden el estado del robot/escena y ejecutan acciones físicas, sin capacidades de planificación ni de verificación de éxito.

El entrenamiento se realizó exclusivamente en 40 tareas simuladas de LIBERO, sin demostraciones ni habilidades programadas (0 demos), consumiendo 82 GPU-horas equivalentes a H100 (32 GPUs H20 durante 17,2 horas). El objetivo de RL focaliza el crédito en los turnos, problemas y tokens que determinan el éxito de la tarea (asignación de crédito "focused"), lo que según la model card reduce un 50% los tokens por episodio y elimina los cortes por límite de tokens (antes de RL, el 47,1% de los episodios de LIBERO se truncaban; después, ninguno). El modelo mantiene las capacidades generales, espaciales y agénticas del base tras el entrenamiento.

## Capacidades
- Generación de texto y razonamiento multimodal (imagen + texto), heredadas del base Qwen4-35B-A3B.
- Percepción visual del entorno y control de un agente robótico (brazo simulado y humanoide G1-D real) a través de herramientas externas.
- Uso de herramientas (tool use / function calling) como mecanismo principal de interacción con el entorno físico: las herramientas devuelven mediciones y ejecutan movimientos.
- Razonamiento agéntico multi-paso: planificación, recuperación de errores y finalización de tareas (follow-through) aprendidos por RL.
- Capacidad de "thinking" (pausas de razonamiento antes de actuar, mencionadas explícitamente en la model card: el simulador se pausa mientras el modelo piensa).
- Transferencia zero-shot entre entornos: simulador simulado LIBERO -> LIBERO-PRO / LIBERO-Plus / RoboLab -> gemelo digital G1-D -> robot real Unitree G1-D.
- Razonamiento espacial y capacidades generales preservadas tras RL (puntuaciones general 90,7, espacial 78,1, agéntica 73,2).
- Idiomas: inglés (no se documentan otros).

## Casos de uso
- **Manipulación robótica con un brazo simulado en LIBERO**: el modelo actúa como agente de alto nivel que recibe mediciones del estado de la escena y emite acciones concretas; con 23,1K tokens por episodio y sin demostraciones, cubre las 40 tareas de LIBERO con 68,1% de éxito Settled. Aplicable en evaluación y entrenamiento de políticas robóticas en simulador.
- **Transferencia zero-shot a robots humanoides reales**: en el Unitree G1-D real, Simple-RUA completó 3 tareas (abrir un cajón y guardar un bloque verde, apilar bloques en un plato, ordenar bloques en contenedores, escribir en pizarra) sin reentrenamiento, en un único intento por tarea. Útil en prototipos donde no se dispone de demostraciones reales.
- **Agentes de automatización en simuladores no vistos (RoboLab, LIBERO-PRO, LIBERO-Plus)**: la mejora de 20,8% a 35,8% en RoboLab y los +22 a +30 puntos en LIBERO-PRO/Plus muestran robustez frente a variaciones de entorno, útil en benchmarks internos de generalización.
- **Pipelines de embodied AI con herramientas heterogéneas**: al no requerir planificadores ni habilidades preprogramadas en las herramientas, puede integrarse en arquitecturas donde el agente solo dispone de APIs de medición y ejecución; por ejemplo, en plataformas robóticas propietarias donde se expone un SDK de bajo nivel.
- **Generación de trayectorias de alto nivel con anotación del "por qué"**: RUPO asigna crédito a los tokens que importan, por lo que el modelo puede usarse para analizar qué decisiones determinan el éxito (útil en análisis de fallos y en iteración de prompts/APIs de herramientas).
- **Prototipado de tareas domésticas/manipulativas en humanoides (demonstración de digital twin -> real)**: la transferencia del gemelo digital G1-D al robot real sin reentrenamiento permite desarrollar y depurar tareas en simulación antes de pasarlas al hardware, reduciendo coste y riesgo.
- **Investigación en RL para agentes**: con 82 GPU-horas equivalentes a H100 y sin demos, resulta una base económica para estudios de asignación de crédito, longitud de trayectoria y robustez en tareas robóticas.

## Benchmarks y rendimiento
Según la model card (resultados no auditados; métrica principal "Settled success", que exige que el objetivo siga cumpliéndose tras 10 pasos de asentamiento de la escena):

| Benchmark | Qwen4-35B-A3B (base) | Simple-RUA | Comparativas citadas |
|---|---|---|---|
| LIBERO (entrenado) | 45,6% | 68,1% | — |
| LIBERO-PRO | — | 64,2% (flag 67,2%) | PEAR: 47,4% (flag 66,7%) |
| LIBERO-Plus | — | +22 a +30 puntos vs. base | — |
| RoboLab (simulador no visto) | 20,8% | 35,8% | — |
| Gemelo digital G1-D | — | 32,5% (único agente que completa algún episodio) | Fast-RUA, PEAR |
| Robot real G1-D | — | 3/3 tareas completadas | Fast-RUA (27B): 1; PEAR: 0 |
| Tokens por episodio LIBERO | 46,6K | 23,1K (−50%) | 41–53% menos que PEAR |
| Capacidades general / espacial / agéntica | 89,4 / 78,4 / 71,6 | 90,7 / 78,1 / 73,2 | — |

No se han publicado resultados de benchmarks genéricos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. El repo ocupa 113,7 GB (pesos safetensors sin cuantizar), lo que es coherente con un MoE de 35B en precisión de 16 bits; no se documentan cuantizaciones ni requisitos concretos.
- GPU recomendadas: no disponibles para inferencia. Para entrenamiento RL se usó un clúster de 32 GPU H20 durante 17,2 horas (82 GPU-horas equivalentes a H100).
- Encaje en GPU consumer: no disponible; no hay datos de cuantización publicados que permitan estimarlo con fiabilidad.
- Opciones de despliegue: pesos en formato `transformers` + safetensors; la model card no indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Dado el tamaño del repo (113,7 GB) y el uso de transformers, se desplegaría con la librería estándar o stacks compatibles con safetensors, aunque no está documentado.
- Latencia y throughput: no disponibles. Como métrica indirecta, la card reporta 23,1K tokens por episodio en LIBERO y un tiempo real de 11 minutos para una tarea completa en el G1-D (a título informativo de la complejidad de la tarea, no como throughput de inferencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Settled) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Simple-RUA | 35B totales / 3B activos (MoE, base Qwen4-35B-A3B) | No disponible | LIBERO 68,1%; RoboLab 35,8%; G1-D real 3/3 | Apache 2.0 | Hugging Face (OneTN/Simple-RUA) |
| PEAR | No disponible | No disponible | LIBERO-PRO 47,4% (flag 66,7%); G1-D real 0 | No disponible | Citado en la model card |
| Fast-RUA (receta SFT sobre la misma base) | 35B (misma base); versión propia de 27B con SFT+RL | No disponible | G1-D real 1/3 (modelo propio de 27B) | No disponible | Proyecto del autor (project page) |
| Qwen4-35B-A3B (base) | 35B / 3B activos | No disponible | LIBERO 45,6% | Apache 2.0 (según base) | Hugging Face (Qwen/Qwen4-35B-A3B) |

Fast-RUA con la receta SFT sobre la misma base se usó como comparativa y no aparece con resultados detallados en los highlights. No se dispone de otros modelos comparables de "robot-use" con datos en la información proporcionada.

## Limitaciones y advertencias
- El entrenamiento se realizó exclusivamente en LIBERO (40 tareas simuladas); el rendimiento fuera de dominio se apoya en transferencia zero-shot (LIBERO-PRO, LIBERO-Plus, RoboLab, G1-D), sin garantías formales de generalización a entornos muy distintos.
- Los resultados del robot real G1-D son de un solo intento por tarea (n=1 por tarea), por lo que la fiabilidad estadística es baja.
- La métrica "Settled success" difiere de la "flag" del simulador; Simple-RUA y PEAR tienen flags similares en LIBERO-PRO (67,2% vs 66,7%) pero Settled muy distintos (64,2% vs 47,4%), conviene verificar con la métrica adecuada.
- Riesgo de alucinación en el uso de herramientas: como las herramientas no verifican éxito ni planifican, el modelo puede ejecutar acciones consistentes con mediciones erróneas o razonamientos incorrectos; en producción se recomienda supervisión de bajo nivel.
- El idioma soportado documentado es únicamente inglés.
- Longitud de contexto y cuantizaciones no publicadas; la ausencia de estos datos dificulta planificar despliegue en producción.
- El tamaño del repositorio (113,7 GB) y la ausencia de datos de VRAM impiden garantizar despliegue en hardware limitado sin cuantización adicional (no documentada).
- Licencia Apache 2.0: permite uso comercial, pero se debe cumplir con los avisos atribución de la licencia y con la del modelo base (Qwen4-35B-A3B, Apache 2.0); el informe técnico del proyecto estaba "coming soon" en el momento de redactar.
- Los resultados son autorreportados por el equipo; no hay benchmarks independientes publicados.

## Enlaces
- Hugging Face: https://huggingface.co/OneTN/Simple-RUA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Project page: https://lin-future.github.io/simple-rua/
- Código (GitHub): https://github.com/Lin-future/simple-rua
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Informe técnico: próximamente (no disponible enlace público)
