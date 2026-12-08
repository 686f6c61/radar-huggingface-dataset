# SionJang/ppo-LunarLander-v3

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) para resolver el entorno LunarLander-v3 de Gymnasium. Lo publica SionJang y se distribuye como un archivo `.zip` de stable-baselines3 con una política `MlpPolicy`, es decir, una red neuronal de perceptrón multicapa que mapea las ocho observaciones del estado del módulo lunar a cuatro acciones discretas (no hacer nada, encender motor izquierdo, encender motor principal, encender motor derecho).

El interés del artefacto es doble. Por un lado, el agente alcanza una recompensa media de 274,83 con una desviación típica de 19,90 sobre 100 episodios deterministas con semillas no vistas en entrenamiento, y un 100 % de aterrizajes exitosos, superando claramente a un Double DQN previo del mismo autor (223,49 de media, 75 % de aterrizajes). Por otro, la model card documenta de forma explícita que el experimento fue diseñado, programado, entrenado y evaluado por un agente de IA (Rich, sobre Claude Code), con revisión humana de cada paso.

La relevancia práctica está en la reproducibilidad y en el coste: el entrenamiento completo se ejecutó en una CPU de portátil (Intel i7-11800H) en 26,4 minutos para una semilla y 84,3 minutos para las tres semillas reportadas, sin GPU. El repositorio incluye el script `train_ppo.py` y `results.json` para replicar la ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal MLP (política y función de valor) entrenada con PPO; `MlpPolicy` de stable-baselines3 |
| Parametros totales | No disponible (no se publica el recuento; típicamente del orden de decenas de miles en `MlpPolicy` para LunarLander, pero el autor no lo indica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entorno de RL con observaciones de 8 dimensiones por paso) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye como `.zip` de PyTorch, no como pesos cuantizables |
| Idiomas soportados | No aplica (agente de control, no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.zip` de stable-baselines3 (serialización con pickle de Python) |

## Arquitectura y entrenamiento

El agente emplea PPO con `MlpPolicy` sobre stable-baselines3 2.9.2. La configuración parte de los hiperparámetros de RL Baselines3 Zoo para LunarLander: 16 entornos paralelos, `n_steps=1024`, `batch_size=64`, `gamma=0.999`, `gae_lambda=0.98`, `n_epochs=4` y `ent_coef=0.01`. El autor introduce dos cambios que elevan el rendimiento: ampliar el entrenamiento de 1 a 2 millones de timesteps y aplicar un decaimiento lineal de la tasa de aprendizaje desde 3e-4 hasta 0. Según la model card, ambos cambios eliminan el episodio de colisión aislado de 47 puntos observado en la ejecución de 1M de pasos y elevan la media de tres semillas de 257,53 a 271,68.

El entrenamiento se realizó íntegramente en CPU (Intel i7-11800H) con Python 3.12, PyTorch 2.13.0 (CPU), Gymnasium 1.3.0 y Box2D 2.3.10. No se menciona ningún uso de RLHF, DPO ni técnicas de alineación, algo esperable en un agente de RL clásico. La evaluación se fija con 100 episodios, acciones deterministas y semillas 10000–10099, ninguna de ellas usada en entrenamiento, lo que constituye un protocolo de evaluación razonablemente riguroso para este tipo de artefactos.

## Capacidades

- Control de un agente en el entorno LunarLander-v3: selección de una de cuatro acciones discretas a partir de observaciones continuas de 8 dimensiones.
- Aterrizaje consistente: 100 % de aterrizajes exitosos en la evaluación de 100 episodios (recompensa del paso final superior a +50).
- Estabilidad entre semillas: media de 271,68 y 300/300 episodios con éxito al promediar tres semillas de entrenamiento.
- Ejecución determinista: `model.predict(obs, deterministic=True)` produce trayectorias reproducibles.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje, ni capacidades multilingües; no es un LLM.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Docencia y tutoriales de RL: sirve como referencia funcional de PPO en un entorno clásico de control continuo-discreto, con código de carga mínimo y resultados reproducibles en CPU.
- Verificación de pipelines de RL: al incluir `train_ppo.py` y `results.json`, permite comprobar que una instalación de stable-baselines3, Gymnasium y Box2D funciona correctamente comparando la media obtenida con la reportada.
- Baseline para comparación de algoritmos: su media de 274,83 y su desviación de 19,90 ofrecen un punto de referencia sólido frente a alternativas como Double DQN (223,49) en el mismo conjunto de semillas.
- Demostración de entrenamiento en hardware modesto: útil para ilustrar que un agente competente en LunarLander se entrena en menos de media hora en una CPU de portátil, sin GPU.
- Estudio de reproducibilidad y agentes de IA: el repositorio documenta el reparto de roles entre un agente de IA y un revisor humano, y puede usarse como caso de análisis sobre flujos de trabajo asistidos por IA en investigación.
- Pruebas de integración en entornos de simulación: puede incrustarse en scripts de evaluación de Gymnasium para validar el bucle `reset`/`step`/`predict` antes de escalar a entornos más complejos.
- Generación de datos de demostración: las trayectorias deterministas del agente pueden servir para grabar vídeos o generar datos de imitación en experimentos docentes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente por Hugging Face). Evaluación sobre 100 episodios deterministas con semillas 10000–10099, no usadas en entrenamiento.

| Modelo | Recompensa media | Desviación típica | Mínimo | Aterrizajes exitosos |
|---|---|---|---|---|
| Este modelo (PPO, semilla 1) | 274,83 | 19,90 | 235,64 | 100 % |
| Double DQN previo del autor | 223,49 | 88,69 | 18,71 | 75 % |

Estabilidad entre semillas de entrenamiento de la misma receta:

| Semilla | Media | Desviación típica | Mínimo | Episodios ≥ 200 |
|---|---|---|---|---|
| 0 | 267,51 | 20,53 | 227,72 | 100 % |
| 1 (este modelo) | 274,83 | 19,90 | 235,64 | 100 % |
| 2 | 272,70 | 22,30 | 217,98 | 100 % |
| Media de 3 semillas | 271,68 | — | — | 300/300 |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU. El tamaño del repositorio es de 0,0 GB según Hugging Face, coherente con una MLP pequeña.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente; el entrenamiento reportado se completó en un Intel i7-11800H.
- GPU de consumo: no es necesario; el artefacto no aprovecha CUDA de forma significativa.
- Despliegue: carga mediante `stable_baselines3.PPO.load` tras descargar el `.zip` con `huggingface_hub.hf_hub_download`. Requiere Gymnasium 1.3.0 y Box2D 2.3.10 para el entorno.
- Latencia y throughput: no publicados. Dado el tamaño de la política y la naturaleza paso a paso del bucle de entorno, la latencia vendrá dominada por el simulador Box2D más que por la inferencia de la red.
- Tiempo de entrenamiento: 26,4 minutos para una semilla; 84,3 minutos para las tres semillas, en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Recompensa media | Aterrizajes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SionJang/ppo-LunarLander-v3 | PPO | 274,83 | 100 % | MIT | Hugging Face |
| SionJang/lunarlander-v3-double-dqn | Double DQN | 223,49 | 75 % | No disponible en la información | Hugging Face |
| Políticas de referencia de RL Baselines3 Zoo | PPO (hiperparámetros base) | ~257,53 (según el autor, ejecución de 1M pasos) | No disponible | MIT (código) | GitHub |

No se dispone de comparaciones con otros agentes publicados en Hugging Face para LunarLander-v3 en la información proporcionada.

## Limitaciones y advertencias

- Ámbito muy restringido: el agente solo es válido para LunarLander-v3 con la versión de Gymnasium y Box2D indicadas; cambios en la dinámica o en el espacio de observaciones invalidan la política.
- No es un modelo de lenguaje ni un modelo generativo: no admite prompts, tool calling, razonamiento ni capacidades multilingües.
- Resultados no verificados: la métrica `mean_reward` aparece con `verified: false` en el model-index; la evaluación la realizó el propio autor.
- Riesgo de seguridad al cargar pesos: el `.zip` usa pickle de Python, por lo que solo debe cargarse desde fuentes de confianza, tal como advierte la propia model card.
- Sesgos de evaluación: aunque las semillas de evaluación no se usaron en entrenamiento, el protocolo es del propio autor y no ha sido replicado por terceros.
- Sin datos sobre robustez ante perturbaciones, cambios de parámetros físicos o distribución distinta a la del entorno original.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía alguna sobre el comportamiento del agente.
- Alucinación: no aplica en el sentido de LLM, pero el agente puede ejecutar acciones subóptimas fuera del régimen de evaluación (por ejemplo, con acciones estocásticas o semillas atípicas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SionJang/ppo-LunarLander-v3
- Repositorio de recetas y código de entrenamiento: https://github.com/sionjang101-create/cpu-rl-recipes
- Modelo Double DQN previo del mismo autor: https://huggingface.co/SionJang/lunarlander-v3-double-dqn
