# sitmankong/ppo-LunarLander-v2-cleanrl

## Resumen

`sitmankong/ppo-LunarLander-v2-cleanrl` es una política de aprendizaje por refuerzo profundo (PPO) entrenada para resolver el entorno LunarLander-v2 de Gymnasium. No es un modelo de lenguaje: se trata de un agente con dos redes pequeñas (actor y crítico) de dos capas ocultas de 64 unidades con activación tanh, implementadas desde cero en PyTorch como parte de la Unidad 8, Parte 1 del curso de Deep RL de Hugging Face.

El agente controla el módulo de aterrizaje de LunarLander-v2 a partir de las 8 observaciones continuas del entorno y produce 4 acciones discretas, con el objetivo de aterrizar entre las banderas minimizando el consumo de combustible. El checkpoint publicado, `lander-seed42-tuned`, se entrenó durante 1.966.080 pasos acumulados y obtuvo una recompensa media de 263,41 en una evaluación independiente de 50 episodios con política estocástica.

Su relevancia es fundamentalmente educativa y de reproducibilidad: separa explícitamente la implementación propia de PPO de la política de la Unidad 1 basada en Stable-Baselines3, e incluye el código de entrenamiento, los hiperparámetros, `results.json` con las recompensas por episodio y `selection.json` con el criterio de selección del checkpoint. El repositorio declara un tamaño de 0,0 GB y no tiene descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales fully-connected: actor y critico, cada uno con dos capas ocultas de 64 unidades y activacion tanh |
| Parametros totales | No disponible de forma explicita; orden de decenas de miles, derivado del tamano de las redes descritas |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (agente RL; la observacion de LunarLander-v2 es un vector de 8 dimensiones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de refuerzo, no generativo) |
| Licencia | No disponible |
| Formato de pesos | `model.pt` (checkpoint de PyTorch, cargable con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

La política es un agente PPO (Proximal Policy Optimization) implementado desde cero. Tanto el actor como el crítico emplean dos capas ocultas de 64 unidades con función de activación tanh. El entrenamiento combina pérdidas PPO con recorte (clipped policy y value losses), generalización de ventajas (GAE), normalización de ventajas, regularización por entropía y recorte de gradiente. El entorno se gestiona con Gymnasium 0.29.1, que expone la API original de LunarLander-v2 con la distinción entre estados `terminated` y `truncated`.

El checkpoint seleccionado se denomina `lander-seed42-tuned` y acumula 1.966.080 pasos de entrenamiento. La selección del checkpoint, los hiperparámetros y el código de entrenamiento (`train_lander.py`) se incluyen en el repositorio. La evaluación independiente se realizó con 50 semillas de episodio nuevas y política estocástica (muestreo, en coherencia con el cuaderno del curso), obteniendo una media de retorno de 263,41 con una desviación típica poblacional de 34,63 y una puntuación de curso de 228,78. El autor indica que esta implementación está separada de la política de la Unidad 1 basada en SB3.

## Capacidades

- Control de un agente en el entorno LunarLander-v2: 8 observaciones continuas de entrada y 4 acciones discretas de salida.
- Política estocástica (se muestrea la acción en lugar de tomar siempre la de mayor probabilidad), lo que coincide con el protocolo de evaluación del cuaderno del curso.
- Inferencia directa en CPU: el checkpoint se carga con `torch.load('model.pt', weights_only=True, map_location='cpu')`.
- Evaluación reproducible: la función `evaluate(agent, range(...))` permite repetir episodios con semillas concretas.
- Soporte de crédito de modelo estructurado (`model-index`) para publicar métricas en la model card.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, capacidades de agente multi-paso ni multilingüismo.

## Casos de uso

- Reproducción didáctica de PPO: permite cargar `model.pt` y ejecutar `evaluate(agent, range(40000, 40050))` para verificar la recompensa media de 263,41 en 50 semillas y compararla con la de Stable-Baselines3 de la Unidad 1.
- Comparativa de implementaciones: al estar separado del agente SB3 del curso, sirve para estudiar cómo cambian la varianza y la recompensa cuando se implementan a mano GAE, normalización de ventajas y recorte de gradiente.
- Análisis de selección de checkpoint con `selection.json`: útil para estudiar cómo se elige un checkpoint concreto entre distintos puntos de entrenamiento tras 1.966.080 pasos.
- Estudio de sensibilidad al muestreo: la evaluación con política estocástica y una desviación típica de 34,63 permite analizar la varianza de retorno y por qué la media de evaluación (263,41) difiere de la puntuación de curso (228,78).
- Prueba de bucle de entrenamiento propio: el repositorio incluye el código de entrenamiento e hiperparámetros, de modo que se puede reentrenar con semillas distintas (el checkpoint base usa la semilla 42) para estudiar la repetibilidad.
- Benchmarkeo ligero de RL en CPU: por el tamaño de las redes (dos capas de 64 unidades) y la ausencia de dependencias pesadas más allá de PyTorch y Gymnasium, es adecuado para pruebas rápidas de tuberías de RL en máquinas sin GPU.
- Material de auditoría de reproducibilidad: comparar el vídeo de reproducción incluido con los retornos individuales de `results.json` sirve como ejercicio de verificación de resultados declarados.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Tarea | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| PPO (`sitmankong/ppo-LunarLander-v2-cleanrl`) | reinforcement-learning | LunarLander-v2 | mean_reward | 263,41 +/- 34,63 | No |

El autor añade en el texto de la model card el dato de puntuación de curso de 228,78 y el detalle de que la evaluación se hizo sobre 50 semillas frescas con política estocástica. No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el checkpoint se carga explícitamente en CPU con `map_location='cpu'` y las redes tienen dos capas ocultas de 64 unidades.
- GPU recomendadas: no disponibles; el agente es lo bastante pequeño para ejecutarse íntegramente en CPU.
- Cabe en cualquier GPU de consumo, y en equipos sin GPU, dado el tamano mínimo de las redes.
- Opciones de despliegue: PyTorch (`torch.load` sobre `model.pt`) con el módulo `train_lander.py` proporcionado por el autor; Gymnasium 0.29.1 para el entorno LunarLander-v2. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, herramientas no aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sitmankong/ppo-LunarLander-v2-cleanrl` | PPO implementado a mano (PyTorch) | LunarLander-v2 | 263,41 +/- 34,63 (50 episodios, estocástico) | No disponible | Hugging Face, 0 descargas, 0 likes |
| Política SB3 de la Unidad 1 del Deep RL Course | PPO sobre Stable-Baselines3 | LunarLander-v2 | No disponible | No disponible | Referenciada por el autor, no enlazada en la información |
| Agentes PPO de referencia de CleanRL | PPO de un solo archivo | LunarLander-v2 y otros Gym | No disponible | No disponible | No enlazado en la información |

La única comparación con cifras es la que el propio autor establece con la política SB3 de la Unidad 1, subrayando que son implementaciones separadas; no se proporcionan valores de esa política. No hay otros modelos comparables con datos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Como agente entrenado en un único entorno, su especialización es total en LunarLander-v2 y no generaliza a otras tareas.
- Riesgo de alucinación: no aplica al no ser un modelo generativo; el riesgo equivalente es la sobreinterpretación de una recompensa media elevada como garantía de robustez, cuando la desviación típica es de 34,63.
- Limitaciones de contexto o idioma: no aplica idioma; el entorno se limita a observaciones de 8 dimensiones y 4 acciones discretas.
- Restricciones de licencia para uso comercial: la licencia no está disponible en el repositorio, por lo que debe consultarse con el autor antes de cualquier uso más allá de fines educativos.
- Resultados no verificados: la métrica de `model-index` está marcada con `verified: false`.
- La puntuación de curso (228,78) y la media reportada (263,41) corresponden a protocolos distintos; conviene no mezclarlas al comparar con otros agentes.
- El repositorio declara un tamano de 0,0 GB, por lo que no se detalla el inventario de archivos (`results.json`, `selection.json`, vídeo de reproducción) en la información disponible.
- La evaluación estocástica introduce varianza: para conclusiones estables conviene reproducir con el rango fijo de semillas indicado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sitmankong/ppo-LunarLander-v2-cleanrl
- Curso de Deep RL de Hugging Face (Unidad 8, Parte 1, mencionada en la model card): no disponible como enlace directo en la información proporcionada
- Entorno LunarLander-v2 (Gymnasium 0.29.1): no disponible como enlace directo en la información proporcionada
- Repositorio CleanRL de referencia: no disponible como enlace directo en la información proporcionada
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada
