# wuzhoujin/ppo-vizdoom-health-gathering-supreme

## Resumen

`ppo-vizdoom-health-gathering-supreme` es una política de aprendizaje por refuerzo entrenada con PPO mediante la librería Sample Factory para el escenario `health_gathering_supreme` de ViZDoom. Lo publica el usuario `wuzhoujin` en Hugging Face y el repositorio incluye el checkpoint completo en SafeTensors con los buffers de normalización.

El modelo resuelve una tarea concreta de control visual: recibe observaciones RGB de 80 × 60 píxeles y emite una de cinco acciones discretas para maximizar el tiempo de supervivencia recogiendo objetos de salud. No es un modelo de lenguaje, sino un agente de visión-acción con 538.474 parámetros de pesos completos según los metadatos del Hub, por lo que su despliegue requiere un entorno ViZDoom y no un servidor de inferencia de texto.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible con resultados declarados por el autor (retorno medio de 12,6124 ± 5,7696 sobre 50 episodios) y asociado al Unit 8.2 del curso de Deep RL de Hugging Face, útil como referencia de entrenamiento PPO con aumentos de datos por reflexión en el entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política PPO para refuerzo visual (Sample Factory); detalles de capas no disponibles |
| Parametros totales | 538.474 (pesos completos según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el agente observa fotogramas individuales de 80 × 60 RGB y acciones repetidas durante 4 tics, no secuencias de texto) |
| Tipos de cuantizacion | No disponible (solo se distribuye SafeTensors de precisión nativa) |
| Idiomas soportados | No aplica (modelo de refuerzo sobre un simulador, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | SafeTensors (con buffers de normalización incluidos) |

Metadatos de publicación: creado el 2026-12-27, actualizado el 2026-12-27, 0 descargas y 0 likes. Tamaño del repositorio: 0,0 GB.

## Arquitectura y entrenamiento

El agente sigue el paradigma de PPO implementado en Sample Factory: una red neuronal convolucional que procesa observaciones RGB de 80 × 60 y produce un logits sobre cinco acciones discretas. La model card no detalla el número de capas, canales ni el tamaño de la cabeza de valor, por lo que esos datos quedan como no disponibles.

El entrenamiento se realizó con cuatro actores, de los cuales dos aplicaban reflexión (flip horizontal) de las observaciones e intercambiaban las acciones de giro izquierda/derecha. El checkpoint seleccionado corresponde a 5.504.000 fotogramas. En la evaluación las acciones se obtuvieron directamente de la red sobre imágenes sin modificar, con cinco semillas y diez episodios por semilla. Cada acción muestreada se repitió durante 4 tics. La métrica se calculó a partir de los retornos de supervivencia de `true_objective` con un factor de 0,01 por tic, excluyendo la bonificación por recoger salud.

## Capacidades

- Control visual discreto en el escenario `health_gathering_supreme` de ViZDoom: cinco acciones discretas (movimiento y giro).
- Toma de decisiones episódica orientada a supervivencia, con máximo retorno registrado en la evaluación de 12,6124 de media.
- Recogida de objetos de salud para prolongar la supervivencia en el mapa.
- Inferencia directa desde la red sobre imágenes RGB sin procesar.
- Integración con Sample Factory 2.2.1 y ViZDoom 1.3.3 mediante el script `evaluate.py` incluido en el repositorio.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades multilingües, visión general ni modo de pensamiento; es exclusivamente una política de refuerzo para un simulador específico.

## Casos de uso

- Reproducción de experimentos de PPO: el repositorio incluye `evaluate.py` y `evaluation.json` con retornos y semillas a precisión completa, lo que permite reproducir el resultado declarado con las versiones exactas de Sample Factory, ViZDoom, Gymnasium, NumPy y PyTorch indicadas en la model card.
- Línea base para nuevos entrenamientos en `health_gathering_supreme`: sirve como referencia de retorno medio (12,6124) frente a la que comparar políticas propias entrenadas con PPO o con otros algoritmos.
- Estudio de aumentos de datos en refuerzo visual: documenta un esquema concreto de reflexión de observaciones e intercambio de acciones de giro en dos de los cuatro actores, útil para analizar su efecto sobre la generalización.
- Investigación de robustez de políticas visuales: la evaluación se realiza sobre imágenes sin modificar, por lo que el checkpoint permite medir hasta qué punto el entrenamiento con reflexión mantiene el rendimiento en la condición original.
- Docencia y formación: está vinculado al Unit 8.2 del curso de Deep RL de Hugging Face, donde encaja como ejemplo ejecutable de entrenamiento con Sample Factory.
- Integración en bucles de evaluación automatizada de ViZDoom: el script `evaluate.py --one 41000` permite reproducir solo los diez primeros episodios, lo que agiliza comprobaciones rápidas en pipelines de validación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (evaluación local, `verified: false`):

| Métrica | Valor |
|---|---|
| Tarea | Reinforcement Learning (doom_health_gathering_supreme) |
| Mean reward | 12,6124 ± 5,7696 |
| Episodios evaluados | 50 (5 semillas × 10 episodios) |
| Media menos desviación estándar | 6,8428 |
| Checkpoint | 5.504.000 fotogramas |
| Acciones | 5 discretas, repetidas durante 4 tics |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no hay comparaciones con políticas de referencia publicadas en el repositorio.

## Requisitos de hardware

- VRAM para inferencia: no disponible como cifra en la model card. Con 538.474 parámetros de pesos completos en SafeTensors, el almacenamiento en memoria de los pesos es de aproximadamente 2 MB en FP32 (menos en FP16/BF16), por lo que el tamaño de la red no es un cuello de botella.
- GPU recomendadas: no se especifican. El coste principal en esta tarea lo impone el bucle gráfico de ViZDoom más que la propia red.
- GPU de consumo: el modelo cabe previsiblemente en cualquier GPU de consumo, incluso integrada, incluyendo RTX 4090 y GPUs de gama baja; el requisito real es ejecutar el entorno ViZDoom con su renderizado.
- Opciones de despliegue: script `evaluate.py` del repositorio con Sample Factory 2.2.1, ViZDoom 1.3.3, Gymnasium 0.29.1, NumPy 1.26.4 y PyTorch 2.11. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. El autor indica que cada acción se repite 4 tics, pero no se reportan métricas de FPS ni tiempos de evaluación.

## Comparativa con modelos similares

No hay en la información disponible datos de modelos comparables (mismas observaciones, número de acciones, entorno `health_gathering_supreme` y presupuesto de fotogramas). No obstante, la model card cita como referencia el Unit 8.2 del curso de Deep RL de Hugging Face, que sería la comparación natural para reproducir una política de la misma tarea, aunque sin resultados numéricos publicados en este repositorio.

| Modelo | Tipo | Observación / acciones | Retorno medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ppo-vizdoom-health-gathering-supreme | PPO, Sample Factory | RGB 80 × 60, 5 acciones discretas | 12,6124 ± 5,7696 | No disponible | Hugging Face |
| Otros modelos de la misma tarea | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El modelo no ha sido evaluado frente a sesgos deseables o indeseables; su dominio es un simulador.
- Riesgo de alucinación: no aplica en el sentido lingüístico; sí existe riesgo de políticas que sobreajusten al entorno entrenado y fallen ante cambios de versión o configuración.
- La propia model card advierte de que ejecuciones de entrenamiento repetidas o cambios en la versión del entorno pueden producir resultados distintos a los declarados.
- El resultado declarado procede de una evaluación local de una sola política entrenada y está marcado como no verificado (`verified: false`).
- Licencia no disponible: al no especificarse, no puede asumirse permiso de uso comercial ni redistribución. Debe consultarse con el autor antes de cualquier uso productivo.
- No hay datos de idiomas porque el modelo no procesa texto; cualquier aplicación lingüística queda fuera de su alcance.
- Dependencias frágiles: la reproducción exige versiones concretas (Sample Factory 2.2.1, ViZDoom 1.3.3, Gymnasium 0.29.1, NumPy 1.26.4, PyTorch 2.11), y desviaciones pueden invalidar el resultado.
- El autor indica explícitamente que el modelo está destinado a experimentos en el simulador nombrado, no a un uso general.
- 0 descargas y 0 likes en el Hub: no existe evidencia externa de uso o validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/wuzhoujin/ppo-vizdoom-health-gathering-supreme
- Curso de Deep RL de Hugging Face, Unit 8.2 (handson con Sample Factory): https://huggingface.co/learn/deep-rl-course/en/unit8/hands-on-sf
- Script de evaluación: `evaluate.py` en el repositorio del modelo
- Resultados por episodio y semilla: `evaluation.json` en el repositorio del modelo
