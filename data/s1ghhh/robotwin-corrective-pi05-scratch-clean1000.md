# s1ghhh/robotwin-corrective-pi05-scratch-clean1000

## Resumen

robotwin-corrective-pi05-scratch-clean1000 es un modelo de visión-lenguaje-acción (VLA) derivado de π0.5 (pi05) y ajustado por el usuario s1ghhh para diez tareas del benchmark de manipulación robótica RoboTwin 2.0. El modelo se distribuye en formato LeRobot con pesos en safetensors y está pensado para control robótico de extremo a extremo: recibe observaciones visuales e instrucciones en lenguaje natural y emite acciones motrices.

El ajuste se realizó desde cero sobre 1000 demostraciones de escena limpia (500 demos por defecto, 50 por tarea, más 500 demos oficiales clean_50, 50 por tarea), durante 23.740 pasos con batch global de 64. La receta es idéntica a la del modelo `base` del mismo autor, que solo usó clean_50, de modo que la única diferencia entre ambos es el conjunto de datos.

El modelo cuenta con 4.143.404.816 parámetros y un repositorio de 9,4 GB. Su relevancia es acotada: es un artefacto de investigación sobre generalización de políticas VLA en entornos simulados, con un rendimiento muy desigual entre escenas limpias (82,0 % de éxito) y aleatorizadas (16,6 %), lo que lo convierte en un caso de estudio sobre sensibilidad al dominio visual más que en un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (pi05), transformer visión-lenguaje-acción con backbone PaliGemma |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de π0.5, una política VLA que combina un backbone de visión-lenguaje PaliGemma (el tokenizador referenciado en `policy_preprocessor.json` es `google/paligemma-3b-pt-224`) con una cabeza de acciones que produce comandos motrices condicionados por la observación visual y la instrucción textual. El ajuste se realizó "from scratch" sobre el proyecto del autor, con 23.740 pasos y batch global de 64, usando exclusivamente demostraciones de escena limpia de RoboTwin 2.0.

Los datos de entrenamiento son 1000 demostraciones: 500 demos por defecto (50 por cada una de las 10 tareas) más 500 demos oficiales clean_50 (50 por tarea). No se documentan detalles sobre composición del dataset más allá de esta descripción, ni sobre uso de RLHF, DPO u otras fases de alineamiento. La model card indica que los pesos no se han modificado respecto al entrenamiento y que solo se sustituyeron rutas locales por el identificador del hub en los ficheros JSON de configuración; `train_config.json` no se incluye.

## Capacidades

- Control robótico de extremo a extremo en diez tareas de manipulación del benchmark RoboTwin 2.0.
- Percepción visual y comprensión de instrucciones en lenguaje natural como entrada de la política.
- Generación de secuencias de acciones motrices condicionadas por la observación y la tarea.
- Ejecución en escenas limpias con un 82,0 % de éxito en la lista fija de evaluación.
- Capacidad limitada de generalización a escenas aleatorizadas (16,6 % de éxito).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras capacidades generales de lenguaje.

## Casos de uso

- Investigación en generalización de políticas VLA: el modelo sirve para estudiar la brecha de rendimiento entre escenas limpias y aleatorizadas (82,0 % frente a 16,6 %), comparándolo con el modelo `base` del mismo autor que solo usó clean_50.
- Reproducción de experimentos en RoboTwin 2.0: al estar en formato LeRobot y con la lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas), permite replicar la evaluación exacta del autor.
- Ablación de datos de entrenamiento: la receta idéntica respecto a `base` y la única diferencia en el dataset lo hacen adecuado para aislar el efecto de añadir 500 demos por defecto a las clean_50.
- Evaluación de robustez visual en simulación: útil para medir cuánto degrada el cambio de apariencia de escena el rendimiento de una política π0.5 ajustada.
- Punto de partida para ajuste fino posterior: los 4.143 millones de parámetros y los pesos sin cuantizar permiten continuar el entrenamiento con datos adicionales o con aumento de datos.
- Docencia y divulgación sobre VLA: ejemplo concreto de pipeline LeRobot para manipulación con instrucciones en lenguaje natural.
- No se recomienda su uso en robótica real ni en producción sin una validación adicional exhaustiva, dado el bajo rendimiento en escenas aleatorizadas.

## Benchmarks y rendimiento

Evaluación del autor sobre una lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas, una semilla de entrenamiento):

| Escenas | Éxito |
|---|---|
| Clean | 82,0 % |
| Randomized | 16,6 % |
| Todas | 49,3 % |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) ni comparativas numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión de entrenamiento (fp32/bf16): aproximadamente 8,3 GB solo para pesos en fp32 y unos 8,3 GB en bf16, más memoria para activaciones y observaciones visuales; en la práctica se recomienda reservar 16 GB o más.
- GPU recomendadas: A100 o H100 para evaluación por lotes y despliegue estable; RTX 4090 (24 GB) como opción consumer viable para inferencia en bf16.
- Cabe en GPU consumer de gama alta (RTX 4090, RTX 3090 con 24 GB); en tarjetas de 12-16 GB requeriría cuantización, que no está documentada para este modelo.
- Opciones de despliegue: ecosistema LeRobot para carga de políticas; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje y no a políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-scratch-clean1000 | 4.143 M | no disponible | 82,0 % clean / 16,6 % randomized / 49,3 % global | no disponible | Hugging Face (LeRobot) |
| π0.5 (pi05) base | no disponible en la información | no disponible | no disponible | no disponible | no disponible en la información |
| Modelo `base` del mismo autor (solo clean_50) | no disponible en la información | no disponible | no disponible | no disponible | referenciado por el autor, sin datos en la información |

No se dispone de datos suficientes para comparar con otras políticas VLA de RoboTwin 2.0.

## Limitaciones y advertencias

- Brecha severa de generalización: el éxito cae del 82,0 % en escenas limpias al 16,6 % en escenas aleatorizadas, lo que indica una fuerte dependencia de la apariencia visual del dominio de entrenamiento.
- Entrenado exclusivamente con demostraciones de escena limpia; no se ha validado en escenas con variaciones de iluminación, texturas u objetos fuera de distribución.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación expresa del autor.
- Idiomas soportados no disponibles; el modelo no está documentado como modelo multilingüe de propósito general.
- Ámbito restringido a diez tareas de RoboTwin 2.0 en simulación; no hay evidencia de transferencia a robots reales.
- Riesgo de sobreajuste al conjunto de evaluación: la métrica se obtiene sobre 50 semillas fijas por condición, sin un conjunto de validación independiente documentado.
- La model card no incluye `train_config.json` y sustituye rutas locales por el identificador del hub, lo que limita la reproducibilidad exacta del entrenamiento.
- Riesgo de alucinación en el sentido de acciones incorrectas o no físicamente plausibles: no se documentan salvaguardas ni comprobaciones de seguridad en la ejecución de acciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-scratch-clean1000
- Tokenizador referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- LeRobot (librería): https://github.com/huggingface/lerobot
- RoboTwin 2.0 (benchmark): no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada
