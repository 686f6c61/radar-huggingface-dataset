# s1ghhh/robotwin-corrective-pi05-random-default

## Resumen

robotwin-corrective-pi05-random-default es un modelo de visión-lenguaje-acción (VLA) publicado por el usuario s1ghhh en Hugging Face, derivado de π0.5 (pi05) de Physical Intelligence y distribuido en formato LeRobot. Está entrenado para ejecutar 10 tareas del benchmark de manipulación robótica RoboTwin 2.0, con un total de 4.143.404.816 parámetros (aproximadamente 4,1 mil millones) y un repositorio de 9,4 GB en safetensors.

El modelo forma parte de un experimento comparativo controlado: se entrenó con el mismo número de demostraciones por tarea que una variante "corrective-judge", pero sustituyendo las demostraciones correctivas por demostraciones por defecto en escenas aleatorizadas, más 500 demostraciones oficiales de escena limpia (clean_50, 50 por tarea), partiendo del modelo base durante 3000 pasos. Sobre una lista fija de 1000 episodios de test (10 tareas × clean/randomized × 50 semillas fijas), obtiene un 76,4 % de éxito en escenas limpias, un 59,2 % en aleatorizadas y un 67,8 % global.

Es relevante ahora porque documenta, con una evaluación reproducible de semillas fijas, cuánto aportan las demostraciones correctivas frente a las demostraciones por defecto en el ajuste fino de un VLA sobre RoboTwin 2.0, un dato útil para quien diseñe pipelines de recogida de datos para robótica. No es un modelo de propósito general: es un checkpoint de investigación para evaluación en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (pi05), política visión-lenguaje-acción con backbone PaliGemma (3B) y cabeza de acciones; formato LeRobot |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (las instrucciones de tarea derivan del tokenizador `google/paligemma-3b-pt-224`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio LeRobot, 9,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5 en el formato de LeRobot: una política VLA que combina un backbone de visión-lenguaje PaliGemma de 3B parámetros con una cabeza de predicción de acciones, lo que explica los ~4,1 mil millones de parámetros totales. El `config.json` apunta como tokenizador a `google/paligemma-3b-pt-224`, y el `pretrained_path` local fue sustituido por `null` en la publicación.

El entrenamiento se realizó por ajuste fino desde el modelo base π0.5 durante 3000 pasos, sobre 10 tareas de RoboTwin 2.0. La composición del dataset es el punto central del experimento: el mismo número de demostraciones por tarea que la variante con datos correctivos, pero con demostraciones por defecto en escenas aleatorizadas en su lugar, más 500 demostraciones oficiales de escena limpia (clean_50, 50 por tarea). No se incluye `train_config.json` en el repositorio, por lo que no se dispone de detalles adicionales de hiperparámetros, composición exacta del dataset ni si hubo etapas de RLHF o DPO. Los pesos publicados son los del entrenamiento sin modificaciones.

## Capacidades

- Control robótico de manipulación por imitación: genera acciones a partir de observaciones visuales e instrucciones de tarea para 10 tareas concretas de RoboTwin 2.0.
- Percepción visión-lenguaje: al estar construido sobre PaliGemma, procesa imágenes junto con instrucciones en lenguaje natural.
- Ejecución en escenas limpias y aleatorizadas: el modelo fue entrenado específicamente para generalizar a escenas con disposición aleatoria de objetos.
- Integración con LeRobot: los pesos y la configuración siguen el formato de la librería `lerobot`, lo que permite cargarlo con sus utilidades de política.
- Evaluación reproducible: asociado a una lista fija de 1000 episodios con 50 semillas por condición.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, audio ni modo thinking.

## Casos de uso

- Evaluación comparativa de estrategias de datos: usar este checkpoint como referencia "sin datos correctivos" frente a variantes con demostraciones correctivas, manteniendo constantes el número de demos y los pasos de entrenamiento, para medir el efecto de la calidad de las demostraciones.
- Investigación en generalización a escenas aleatorizadas: el 59,2 % de éxito en randomized frente al 76,4 % en clean permite estudiar la brecha de robustez ante cambios de disposición de objetos.
- Reproducción de resultados de RoboTwin 2.0: la lista fija de 1000 episodios y semillas permite replicar exactamente las tasas de éxito reportadas en un entorno de simulación.
- Línea base para ajuste fino posterior: al estar en formato LeRobot y partir de π0.5, sirve como punto de partida para añadir tareas o datos propios y comparar contra el rendimiento original.
- Estudio de recogida de datos en robótica: cuantifica cuánto rinde entrenar con demostraciones por defecto en escenas aleatorizadas más un conjunto limpio oficial, informando decisiones sobre coste de teleoperación y anotación.
- Docencia y prototipado en simulación: permite montar un pipeline completo de política VLA (observación, instrucción, acción) en RoboTwin 2.0 sin entrenar desde cero.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre una lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas, una semilla de entrenamiento):

| Escenario | Tasa de éxito |
|---|---|
| Clean | 76,4 % |
| Randomized | 59,2 % |
| Global | 67,8 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas directas con la variante correctiva.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,14 mil millones de parámetros en safetensors, los pesos en fp32 ocupan unos 16,6 GB y en bf16 unos 8,3 GB; a ello hay que sumar el estado del entorno de simulación y los buffers de observación.
- GPU recomendadas: A100 o H100 para evaluación a gran escala de los 1000 episodios; una RTX 4090 (24 GB) es suficiente para cargar los pesos en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 y previsiblemente en GPUs de 16 GB si se aplica cuantización, aunque no se documentan recetas de cuantización para este checkpoint.
- Opciones de despliegue: librería `lerobot` (formato nativo del repositorio); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no están orientados a políticas VLA de acción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-random-default | 4,14 B | no disponible | 67,8 % global en RoboTwin 2.0 (1000 episodios) | no disponible | Hugging Face (s1ghhh) |
| Variante corrective-judge del mismo autor | no disponible | no disponible | no disponible en esta ficha | no disponible | referenciada en la model card |
| π0.5 base (Physical Intelligence) | ~3 B de backbone PaliGemma más cabeza de acciones | no disponible | no disponible | no disponible | modelo base del que deriva este checkpoint |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoría (VLA para manipulación) en parámetros, contexto y rendimiento verificables.

## Limitaciones y advertencias

- Ámbito restringido: entrenado únicamente para 10 tareas de RoboTwin 2.0; no es un modelo de propósito general ni se ha validado en robots físicos según la información disponible.
- Brecha clean/randomized: la caída del 76,4 % al 59,2 % indica sensibilidad a la disposición de objetos en escenas aleatorizadas.
- Una sola semilla de entrenamiento: los resultados provienen de un único entrenamiento, por lo que la varianza entre semillas no está caracterizada.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas no disponibles: no se documenta el soporte multilingüe de las instrucciones de tarea.
- Repositorio incompleto para reproducción: falta `train_config.json` y el `pretrained_path` está a `null`, lo que dificulta replicar el entrenamiento exacto.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser una política de acción, el fallo se manifiesta como acciones incorrectas más que como texto inventado.
- Sin datos de cuantización ni de latencia: no hay garantías documentadas de despliegue en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-random-default
- Librería LeRobot: https://github.com/huggingface/lerobot
- Tokenizador referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- RoboTwin 2.0: no disponible en la información proporcionada
- π0.5 de Physical Intelligence: no disponible en la información proporcionada
