# Tayhill1/wellness-ppo

## Resumen

wellness-ppo es un agente de aprendizaje por refuerzo profundo (Deep RL) entrenado con Sample Factory sobre el entorno `doom_health_gathering_supreme` de VizDoom. Lo desarrolla el usuario Tayhill1 como ejercicio local del curso de Deep RL de Hugging Face (unidad 8, hands-on de Sample Factory). No es un modelo de lenguaje: es una política recurrente que controla un agente en un escenario 3D de recogida de botiquines, aprendiendo a navegar y maximizar la recompensa del episodio.

El modelo resuelve una tarea concreta de control secuencial con observaciones visuales parciales, y su relevancia es fundamentalmente didáctica: sirve como ejemplo reproducible de un pipeline PPO con política recurrente (LSTM) entrenado con datos recogidos por workers de CPU. El checkpoint seleccionado se entrenó con 4.005.888 frames (best checkpoint a 3.966.976 frames) y alcanza una recompensa media de 12,30 ± 5,72 en 100 episodios de evaluación, frente a 4,09 ± 0,57 de una política sin entrenar.

El tamaño del modelo es de 2.927.338 parámetros, con pesos en safetensors y una copia opcional en formato compatible con inferencia de Sample Factory. No incluye activos del juego, grabaciones ni datos de replay; solo la política y su configuración saneada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política recurrente (CNN + LSTM) para RL, entrenada con PPO en Sample Factory |
| Parametros totales | 2.927.338 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (agente RL; estado recurrente reseteado por episodio) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión completa; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors (model.safetensors) y copia opcional checkpoint_p0 con diccionario de tensores y contador de frames |

## Arquitectura y entrenamiento

La política es una red neuronal recurrente que procesa observaciones visuales del entorno (frames del escenario de VizDoom) y produce acciones discretas. Sample Factory gestiona el entrenamiento asíncrono con PPO: dos workers de CPU recogen datos con cuatro entornos cada uno, y el learner optimiza lotes de 512 con una época por lote. El estado recurrente se resetea al inicio de cada episodio, y las decisiones muestreadas se repiten durante cuatro frames.

El entrenamiento consumió 4.005.888 frames y la semilla de configuración es 521. Sample Factory seleccionó el mejor checkpoint a 3.966.976 frames a partir de sus estadísticas de entrenamiento en curso, sin usar resultados de evaluación para elegirlo. La evaluación se realizó sobre 100 episodios con semilla 53118 para inicializar el flujo, y el intervalo bootstrap para la media de la política entrenada fue 11,19–13,44. No se estima variación por semilla de entrenamiento, y la evaluación online y el crédito del curso quedan sin verificar según el autor.

## Capacidades

- Control de agente en el entorno `doom_health_gathering_supreme`: navegación y recogida de botiquines para maximizar la recompensa del episodio.
- Política recurrente con memoria a corto plazo mediante LSTM, adecuada para decisiones secuenciales con observaciones parciales.
- Procesamiento de observaciones visuales (frames) del escenario 3D.
- Acciones discretas muestreadas con repetición de cuatro frames por decisión.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales fuera del entorno de entrenamiento.

## Casos de uso

- Reproducción de ejercicios del curso de Deep RL de Hugging Face: el modelo sirve como referencia para la unidad 8 (hands-on de Sample Factory), permitiendo comparar una política entrenada con una inicialización aleatoria en el mismo entorno.
- Estudio de políticas recurrentes en RL: permite analizar cómo una LSTM integra información temporal en un escenario con observaciones parciales y recompensas dispersas.
- Evaluación de pipelines PPO asíncronos: útil para medir el efecto del muestreo, la repetición de acciones y el reseteo de estado recurrente en la estabilidad del entrenamiento.
- Benchmark local de VizDoom: el agente puede ejecutarse con `python wellness.py --episodes 10` para validar la instalación del entorno y las dependencias en Python 3.12.
- Docencia y demostraciones: ejemplo mínimo de agente RL con 2,9 M de parámetros que cabe en CPU y permite ilustrar el ciclo observación-acción-recompensa sin infraestructura GPU.
- Punto de partida para fine-tuning: la política y su configuración saneada pueden reutilizarse como inicialización en variantes del mismo escenario, revisando previamente los términos del benchmark instalado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Condición | Media | Desviación estándar poblacional | Media menos SD |
|---|---:|---:|---:|
| Sin entrenar | 4,0908 | 0,5701 | 3,5207 |
| Checkpoint seleccionado | 12,3019 | 5,7231 | 6,5788 |

- Tarea: Reinforcement Learning sobre `doom_health_gathering_supreme`.
- Métrica: mean_reward = 12,3019 ± 5,7231 (100 episodios, semilla 53118).
- Objetivo local del entorno: 5.
- Intervalo bootstrap para la media de la política entrenada: 11,19–13,44.
- El autor indica que la evaluación online y el crédito del curso no están verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto; con 2,9 M de parámetros el modelo ocupa del orden de decenas de MB en precisión completa y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el entrenamiento documentado usó dos workers de CPU con cuatro entornos cada uno.
- Cabe en GPU de consumo: sí, cualquier GPU con unos pocos cientos de MB libres es suficiente; también funciona solo en CPU.
- Opciones de despliegue: Sample Factory para inferencia (copia `checkpoint_p0` con diccionario de tensores y contador de frames) y script `wellness.py` incluido en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El autor no publica medidas de latencia ni de frames por segundo en inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card únicamente compara el checkpoint seleccionado con una política de la misma arquitectura con inicialización aleatoria (sin entrenar), sin referenciar otras políticas públicas de Sample Factory o VizDoom.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wellness-ppo | 2.927.338 | No aplica | 12,30 ± 5,72 (mean_reward) | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo específico de un único entorno (`doom_health_gathering_supreme`); no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- La recompensa media tiene una desviación estándar alta (5,72), lo que indica variabilidad considerable entre episodios.
- El autor advierte que no se estima la variación por semilla de entrenamiento y que la evaluación online y el crédito del curso no están verificados.
- La selección del checkpoint se basó en estadísticas de entrenamiento en curso, no en resultados de evaluación, lo que puede introducir sesgo de selección.
- No se incluyen activos del juego, grabaciones ni datos de replay; el repositorio solo contiene la política y su configuración.
- Licencia no disponible: antes de cualquier uso comercial o redistribución deben revisarse los términos del benchmark instalado y del proyecto Sample Factory.
- No es un modelo de lenguaje: no admite prompts, tool calling ni generación de texto; las expectativas deben limitarse al control del agente en el entorno.
- El autor recomienda revisar los términos del benchmark y del proyecto Sample Factory antes de distribuir cualquier derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tayhill1/wellness-ppo
- Ejercicio del curso de Deep RL (unidad 8, hands-on Sample Factory): https://huggingface.co/learn/deep-rl-course/unit8/hands-on-sf
- Proyecto Sample Factory: https://github.com/alex-petrenko/sample-factory
