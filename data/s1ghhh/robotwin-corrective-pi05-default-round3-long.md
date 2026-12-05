# s1ghhh/robotwin-corrective-pi05-default-round3-long

## Resumen

robotwin-corrective-pi05-default-round3-long es un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario s1ghhh en Hugging Face. Se trata de un ajuste fino del modelo π0.5 de Physical Intelligence, empaquetado en formato LeRobot, orientado a la ejecución de tareas de manipulación sobre el benchmark RoboTwin 2.0. El modelo cubre diez tareas de dicho benchmark y se distribuye con los pesos tal y como salieron del entrenamiento.

El modelo forma parte de una cadena experimental de entrenamiento por rondas: esta variante concreta es la ronda 3 de la cadena "default-demo", entrenada durante más pasos (6000 frente a 3000) que la ronda equivalente. Su relevancia es acotada: es una pieza de investigación reproducible dentro de una comparativa controlada entre variantes de datos y de duración de entrenamiento, no un modelo de propósito general.

Con 4.143.404.816 parámetros y un repositorio de 9,4 GB en safetensors, el modelo reporta un 81,6 % de éxito en escenarios limpios y un 20,8 % en escenarios aleatorizados sobre una lista fija de 1000 episodios, lo que arroja un 51,2 % agregado. La ficha del autor no documenta licencia, idiomas ni detalles de arquitectura más allá de la referencia a π0.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (vision-lenguaje-accion); detalles internos no disponibles |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de π0.5, un modelo de visión-lenguaje-acción que combina un backbone de lenguaje e imagen con una cabeza de predicción de acciones para control robótico. La model card no detalla la arquitectura interna (número de capas, mecanismo de atención, esquema de flow matching o de difusión para las acciones), por lo que esos datos deben considerarse no disponibles. El preprocesador de política referencia el tokenizador `google/paligemma-3b-pt-224`, lo que confirma el uso de PaliGemma como componente de visión-lenguaje.

El entrenamiento se realizó en el marco del benchmark RoboTwin 2.0 sobre diez tareas, partiendo de la ronda 2 del modelo por defecto y reutilizando los mismos datos que la variante `default-round3`. Se empleó muestreo plano, batch global de 32 y 6000 pasos (el doble que la ronda anterior). La lista de evaluación es fija: 1000 episodios compuestos por 10 tareas × escenarios limpio y aleatorizado × 50 semillas fijas, con una única semilla de entrenamiento. No se documentan número de tokens, composición del dataset, ni fases de RLHF o DPO.

## Capacidades

- Control robótico por imitación: predice acciones a partir de observaciones visuales y de la instrucción de tarea, en el entorno RoboTwin 2.0.
- Ejecución de diez tareas concretas del benchmark, en configuraciones de escena limpia y aleatorizada.
- Integración con el ecosistema LeRobot para carga, evaluación y despliegue de políticas.
- Procesamiento de entrada multimodal visión-lenguaje mediante el tokenizador PaliGemma.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, multilingüismo ni modos de pensamiento.

## Casos de uso

- Evaluación comparativa de políticas VLA: sirve como punto de control en una cadena de experimentos para medir el efecto de duplicar los pasos de entrenamiento (3000 frente a 6000) sobre la tasa de éxito en RoboTwin 2.0.
- Reproducción de resultados de investigación: al publicarse los pesos tal y como salieron del entrenamiento y una lista fija de semillas, permite replicar la evaluación reportada del 51,2 % agregado.
- Estudio de robustez ante aleatorización: la brecha entre el 81,6 % en escenas limpias y el 20,8 % en aleatorizadas lo convierte en un caso de análisis para investigar transferencia y generalización en manipulación.
- Base para ajuste fino en tareas de manipulación propias: al estar en formato LeRobot, puede reentrenarse sobre nuevos datasets de demostraciones siguiendo el pipeline de π0.5.
- Docencia y formación en robótica aprendida: útil para ilustrar el flujo completo de entrenamiento por imitación con modelos VLA y su evaluación por semillas fijas.
- Integración en simuladores compatibles con RoboTwin: permite desplegar la política en entornos simulados para generar trayectorias y analizar fallos por tipo de escena.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre una lista fija de 1000 episodios (10 tareas × limpio/aleatorizado × 50 semillas, una semilla de entrenamiento):

| Escenario | Tasa de exito |
|---|---|
| Limpio (clean) | 81,6 % |
| Aleatorizado (randomized) | 20,8 % |
| Agregado (all) | 51,2 % |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 4.143 millones de parámetros en safetensors, los pesos ocupan aproximadamente 8,3 GB en FP16, a lo que hay que sumar memoria para activaciones y el backbone visual.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 16-24 GB de VRAM (RTX 4090, A100 40 GB, H100) es un punto de partida razonable, aunque no confirmado.
- ¿Cabe en GPU de consumo? Probablemente en modelos con 24 GB o más, pero no hay confirmación oficial ni instrucciones de cuantización.
- Opciones de despliegue: la librería declarada es LeRobot; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-default-round3-long | 4.143 M | no disponible | 51,2 % agregado en RoboTwin 2.0 (1000 episodios) | no disponible | Hugging Face (s1ghhh) |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | no disponible en esta informacion | no disponible | Referenciado como modelo origen |
| default-round3 (variante hermana) | no disponible | no disponible | no disponible en esta informacion | no disponible | Mencionado en la model card |
| corrective-round3-long (variante hermana) | no disponible | no disponible | no disponible en esta informacion | no disponible | Mencionado en la model card |

No se dispone de datos numéricos de las variantes hermanas ni del modelo base en la información proporcionada, por lo que la comparación cuantitativa queda limitada a la referencia cualitativa de la model card.

## Limitaciones y advertencias

- Brecha de robustez muy marcada: el éxito cae del 81,6 % en escenas limpias al 20,8 % en aleatorizadas, lo que desaconseja su uso directo en entornos reales no controlados.
- Evaluación con una única semilla de entrenamiento: los resultados pueden no ser representativos de la variabilidad entre semillas.
- Ámbito restringido a diez tareas de RoboTwin 2.0; no hay evidencia de generalización fuera de ese conjunto.
- Licencia no declarada: no puede asumirse permiso para uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: no hay información sobre el idioma de las instrucciones de tarea.
- Trazabilidad incompleta: `train_config.json` no se incluye y `pretrained_path` aparece como null en `config.json`, lo que dificulta reproducir exactamente el entrenamiento.
- Sin datos publicados sobre sesgos, alucinación en el componente de lenguaje ni comportamiento ante entradas fuera de distribución.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-default-round3-long
- Librería LeRobot: no disponible en la informacion proporcionada (referenciada por la etiqueta `lerobot`)
- Modelo base π0.5 de Physical Intelligence: no disponible en la informacion proporcionada
- Benchmark RoboTwin 2.0: no disponible en la informacion proporcionada
- Tokenizador referenciado: https://huggingface.co/google/paligemma-3b-pt-224
