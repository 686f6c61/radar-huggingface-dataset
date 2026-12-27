# wuzhoujin/a2c-panda-reach-dense

## Resumen

`a2c-panda-reach-dense` es una política de aprendizaje por refuerzo entrenada con el algoritmo Advantage Actor-Critic (A2C) mediante la librería Stable-Baselines3 y publicada por el usuario `wuzhoujin` en Hugging Face. El modelo resuelve la tarea `PandaReachDense-v3` del entorno panda-gym, en la que un brazo robótico simulado (Franka Emika Panda) debe alcanzar una posición objetivo aleatoria con recompensa densa basada en la distancia al objetivo.

El entrenamiento se realizó con cuatro workers que recolectaron 250.000 transiciones, y la evaluación se llevó a cabo sobre 30 episodios con semillas explícitas, congelando las estadísticas de normalización de observaciones y usando recompensas brutas en test. El modelo es muy pequeño (en torno a 10.271 parámetros según los metadatos del Hub) y está pensado exclusivamente como experimento reproducible en simulación, no como un componente para producción ni para robótica real.

Su relevancia es limitada: se trata de un artefacto de ejemplo asociado a la Unit 6 del Hugging Face Deep RL Course, útil como referencia pedagógica de un pipeline completo de entrenamiento y evaluación con Stable-Baselines3 en un entorno estándar de control robótico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico A2C (red neuronal de múltiples entradas con Stable-Baselines3) |
| Parametros totales | 10.271 (según metadatos de pesos completos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entorno de RL episódico; observación por paso, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (solo pesos en safetensors) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | SafeTensors (incluye política multi-entrada y medias/varianzas de los tres grupos de observación) |

## Arquitectura y entrenamiento

La política sigue el esquema clásico de A2C implementado en Stable-Baselines3: un actor que estima una distribución sobre acciones continuas y un crítico que estima la función de valor, entrenados conjuntamente con ventajas n-pasos. Al ser un entorno robótico, la política gestiona entradas multimodales (observaciones del espacio de la tarea, estado de las articulaciones y pixelado opcional según la tarea), por lo que el archivo safetensors almacena tanto los pesos de la política como las medias y varianzas de los tres grupos de observación, congeladas para la evaluación.

El entrenamiento utilizó cuatro workers en paralelo que recolectaron un total de 250.000 transiciones bajo la recompensa densa de `PandaReachDense-v3`. No se declara el uso de técnicas de ajuste adicionales como RLHF o DPO, ni detalles sobre composición del dataset más allá de las transiciones generadas por el propio entorno. La evaluación siguió un protocolo explícito: 30 episodios con semillas fijas, sin renormalización en test y con recompensas brutas.

## Capacidades

- Control robótico simulado en el entorno `PandaReachDense-v3`: lleva el efector final del brazo Panda a un objetivo aleatorio en el plano.
- Generación de acciones continuas para espacios de acción de tipo caja (box), propias de entornos de robótica.
- Política multi-entrada adaptada a observaciones compuestas (estado de la tarea y juntas, con soporte para entradas de imagen en los grupos normalizados).
- Evaluación reproducible con SafeTensors y versiones concretas de dependencias (Python 3.12, panda-gym 3.0.7, PyBullet 3.2.5, Gymnasium 1.4.0, Stable-Baselines3 2.9.2, PyTorch 2.11, NumPy 2.2.3).
- No soporta tool calling, función calling ni agentes de razonamiento multi-paso: no es un LLM.
- No tiene capacidades multilingües, de generación de texto, de código ni de visión en el sentido de modelos de lenguaje.

## Casos de uso

- Reproducción de experimentos de RL: sirve como referencia para validar un pipeline A2C en `PandaReachDense-v3` con las mismas versiones de librerías y obtener el retorno declarado (-0,2136 ± 0,1075) sobre los 30 episodios de test.
- Docencia y formación: encaja en la Unit 6 del Hugging Face Deep RL Course como ejemplo práctico de entrenamiento con Stable-Baselines3 y evaluación con semillas explícitas.
- Línea base (baseline) para algoritmos de RL: puede usarse como referencia A2C frente a PPO, SAC o TD3 entrenados en el mismo entorno con el mismo número de transiciones.
- Estudio de normalización de observaciones: al publicar medias y varianzas de los tres grupos de observación, permite analizar el impacto de congelar las estadísticas en test frente a recalcularlas.
- Pipeline de evaluación reproducible: el script `evaluate.py` y el archivo `evaluation.json` sirven como plantilla para verificar artefactos de RL antes de integrarlos en un repositorio experimental.
- Desarrollo de entornos y wrappers: puede usarse para probar cambios en panda-gym o en wrappers de recompensa, comparando caídas de rendimiento frente a la política original.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Reinforcement Learning | PandaReachDense-v3 | Mean reward | -0,21363340 +/- 0,10748618 |

Detalle de la evaluación local declarada en la model card:

| Episodios | Retorno medio | SD poblacional | Media menos SD |
|---:|---:|---:|---:|
| 30 | -0,2136 | 0,1075 | -0,3211 |

No se han publicado resultados de benchmarks adicionales en la información disponible. El autor advierte de que ejecuciones de entrenamiento repetidas o cambios en la versión del entorno pueden producir resultados distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, del orden de decenas de MB. La política tiene alrededor de 10.271 parámetros y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no necesita GPU; una CPU básica es suficiente. Cualquier GPU consumer (RTX 3060, RTX 4090) está sobradamente capacitada.
- Cabe en cualquier GPU consumer y también en CPU sin aceleración dedicada.
- Opciones de despliegue: Python con Stable-Baselines3 2.9.2, PyTorch 2.11, panda-gym 3.0.7, PyBullet 3.2.5, Gymnasium 1.4.0 y SafeTensors, ejecutando `python evaluate.py`. No aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La evaluabilidad real depende de PyBullet y del coste de simulación por episodio, no del modelo en sí.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| a2c-panda-reach-dense | ~10.271 | No disponible | -0,2136 ± 0,1075 (PandaReachDense-v3) | No disponible | Hugging Face |
| Alternativas A2C/PPO/SAC en PandaReachDense-v3 | No disponible | No disponible | No disponible | No disponible | No disponibles |

No se han localizado modelos comparables en la información proporcionada. Cualquier comparación numérica frente a PPO o SAC en el mismo entorno requeriría ejecuciones propias bajo las mismas versiones de librerías.

## Limitaciones y advertencias

- Licencia no declarada: no se conoce si se permite su uso comercial o la redistribución de derivados.
- Uso exclusivamente en simulación: la propia model card indica que el controlador es solo para simulación y está pensado para experimentos en el simulador nombrado.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión ni multilingües, más allá de las entradas del entorno.
- Sensibilidad a la reproducibilidad: el autor advierte de que repeticiones de entrenamiento o cambios en la versión del entorno pueden alterar los resultados; las versiones de dependencias están fijadas.
- Sesgo y generalización: no hay datos sobre sesgos ni sobre transferencia a entornos distintos de `PandaReachDense-v3`; la robustez fuera de la distribución de entrenamiento no está documentada.
- Evaluación limitada: solo 30 episodios con semillas explícitas y recompensas brutas; no se reportan intervalos de confianza formales ni múltiples semillas de entrenamiento.
- Riesgo en producción: no se recomienda su uso directo en robótica real; requiere transferencia y simulación a realidad no documentada.
- Descargas y likes en el Hub: 0 descargas y 0 likes, lo que sugiere escaso uso externo y falta de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wuzhoujin/a2c-panda-reach-dense
- Curso de referencia (Hugging Face Deep RL Course, Unit 6): https://huggingface.co/learn/deep-rl-course/en/unit6/hands-on
- Script de evaluación: `evaluate.py` (en el repositorio del modelo)
- Resultados detallados por episodio y semillas: `evaluation.json` (en el repositorio del modelo)
