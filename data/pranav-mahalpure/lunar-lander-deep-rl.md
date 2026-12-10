# Pranav-Mahalpure/lunar-lander-deep-rl

## Resumen

`lunar-lander-deep-rl` es un agente de aprendizaje por refuerzo profundo entrenado con Proximal Policy Optimization (PPO) mediante la librería Stable-Baselines3 sobre el entorno `LunarLander-v3` de Gymnasium. El modelo resuelve una tarea de control continuo-discreto: pilotar un modulo de aterrizaje bidimensional hasta una plataforma entre dos banderas, gestionando empuje principal, propulsores de orientacion y velocidad de descenso. Lo desarrolla el usuario de Hugging Face Pranav-Mahalpure y se publica como un artefacto de referencia reproducible, no como un modelo de lenguaje.

La arquitectura es deliberadamente compacta: una politica `MlpPolicy` con redes separadas de actor y critico, dos capas ocultas de 64 unidades y activacion `Tanh`, sobre un espacio de observacion de 8 dimensiones y un espacio de acciones discreto de 4 valores. El entrenamiento consume 500.000 pasos de entorno con semilla fija y selecciona el mejor checkpoint en 490.000 pasos. El resultado declarado es una tasa de aterrizaje exitoso del 97,0 % en 300 episodios deterministas, con recompensa media de 256,42 ± 47,91.

Su relevancia es acotada pero clara: sirve como baseline verificado y reproducible para experimentos de RL en `LunarLander-v3`, como ejemplo de evaluacion rigurosa (distincion entre modo determinista y estocastico, criterio estricto de aterrizaje) y como pieza didactica para comparar variantes de hiperparametros. No es un modelo generativo ni procesa lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critico PPO con `MlpPolicy` (redes MLP separadas, `net_arch=[64, 64]`, activacion `Tanh`) |
| Parametros totales | no disponible (redes de 64x64 unidades; orden de decenas de miles de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observacion de 8 dimensiones por paso; limite de episodio de 1.000 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint `model.zip` de Stable-Baselines3; no se publican variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (checkpoint nativo de Stable-Baselines3, serializado con PyTorch) |

## Arquitectura y entrenamiento

El agente implementa PPO, un algoritmo on-policy de actor-critico con objetivo surrogate recortado (`clip_range=0.2`). La politica `MlpPolicy` de Stable-Baselines3 2.9.2 (backend PyTorch 2.15.0+cpu) instancia un `ActorCriticPolicy` con dos perceptrones multicapa independientes de dos capas y 64 unidades por capa con `Tanh`. La cabeza del actor es una capa `Linear(64 -> 4)` que produce logits categoricos sobre las cuatro acciones (no hacer nada, propulsor izquierdo, motor principal, propulsor derecho); la del critico es una `Linear(64 -> 1)` que estima la funcion de valor V(s).

El entrenamiento recoge rollouts de 1024 pasos, estima ventajas con Generalized Advantage Estimation (`gamma=0.99`, `gae_lambda=0.98`) y realiza 10 epocas de actualizacion por rollout con `batch_size=64`, tasa de aprendizaje constante de 1,5e-4 y bonus de entropia `ent_coef=0.01`. El presupuesto total es de 500.000 timesteps con semilla 42. Un `EvalCallback` evalua 10 episodios deterministas cada 10.000 pasos y guarda el mejor checkpoint, que corresponde al paso 490.000. La innovacion metodologica destacable no esta en la arquitectura sino en la disciplina experimental: la model card documenta una fase de optimizacion de hiperparametros (fase 4) en la que bajar la tasa de aprendizaje de 3e-4 a 1,5e-4 elevo la tasa de aterrizaje determinista del 95,0 % al 97,0 %, redujo la desviacion tipica de recompensa un 28,6 % (de 67,06 a 47,91) y casi redujo a la mitad los choques (de 15/300 a 8/300).

## Capacidades

- Control de aterrizaje en `LunarLander-v3`: politica completa para el entorno, desde el descenso inicial hasta el contacto con la plataforma.
- Razonamiento secuencial de horizonte corto: decision por paso sobre cuatro acciones discretas a partir de ocho observaciones (posicion, velocidad, angulo, velocidad angular y contacto de patas).
- Inferencia determinista: el autor recomienda explicitamente ejecutar con `deterministic=True`, modo en el que el agente selecciona la accion de mayor probabilidad.
- Reproducibilidad: semilla, hiperparametros, versiones de librerias y criterio de evaluacion estan documentados en la model card.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio, thinking mode ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Baseline de referencia en `LunarLander-v3`: usar el checkpoint como punto de comparacion fijo (97,0 % de aterrizaje, recompensa 256,42 ± 47,91) al evaluar nuevos algoritmos (SAC, TD3, A2C) o variantes de PPO sobre el mismo entorno.
- Docencia de aprendizaje por refuerzo: ilustrar el ciclo completo de PPO (rollouts, GAE, recorte del surrogate, bonus de entropia) con un entorno Box2D ligero que se entrena en CPU en minutos y cuyo comportamiento es facil de visualizar.
- Estudio de sensibilidad a hiperparametros: reproducir el barrido de tasa de aprendizaje documentado (3e-4 frente a 1,5e-4) y medir su efecto sobre la varianza de recompensa y la tasa de choque, con semillas fijas para aislar el ruido.
- Validacion de infraestructura de evaluacion: emplear el criterio estricto de aterrizaje del autor (`terminated=True`, `truncated=False`, `game_over=False`, `lander.awake=False`, recompensa terminal +100) para verificar que un pipeline de evaluacion propio clasifica correctamente exitos, choques y timeouts.
- Prueba de integracion de Stable-Baselines3 y Gymnasium: smoke test para comprobar que las versiones de `stable-baselines3`, `gymnasium` y `box2d` del entorno de produccion cargan y ejecutan un `model.zip` sin errores.
- Generacion de datos de demostracion: recolectar trayectorias etiquetadas (exito, choque, timeout) para entrenar o validar tecnicas de imitation learning o de reward shaping en el mismo entorno.
- Comparacion determinista frente a estocastica: cuantificar la caida de rendimiento al muestrear acciones (73,0 % de aterrizaje, recompensa 208,27 ± 104,38) como ejemplo de por que la politica de evaluacion debe fijarse antes de medir.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Modo | Episodios | Valor |
|---|---|---|---|
| Recompensa media | Determinista (bloques 100, 1000, 5000) | 300 | 256,42 ± 47,91 |
| Tasa de aterrizaje | Determinista (bloques 100, 1000, 5000) | 300 | 97,0 % (291/300) |
| Tasa de choque | Determinista (bloques 100, 1000, 5000) | 300 | 2,67 % (8/300) |
| Tasa de timeout | Determinista (bloques 100, 1000, 5000) | 300 | 0,33 % (1/300) |
| Recompensa media | Determinista (bloque 100) | 100 | 266,48 ± 32,08 |
| Tasa de aterrizaje | Determinista (bloque 100) | 100 | 99,0 % (99/100) |
| Recompensa media | Determinista (bloque 1000) | 100 | 256,75 ± 42,07 |
| Tasa de aterrizaje | Determinista (bloque 1000) | 100 | 97,0 % (97/100) |
| Recompensa media | Determinista (bloque 5000) | 100 | 246,02 ± 62,28 |
| Tasa de aterrizaje | Determinista (bloque 5000) | 100 | 95,0 % (95/100) |
| Recompensa media | Estocastico (`deterministic=False`) | 100 | 208,27 ± 104,38 |
| Tasa de aterrizaje | Estocastico (`deterministic=False`) | 100 | 73,0 % (73/100) |
| Tasa de choque | Estocastico (`deterministic=False`) | 100 | 21,0 % (21/100) |
| Tasa de timeout | Estocastico (`deterministic=False`) | 100 | 6,0 % (6/100) |

Referencia del entorno: el umbral de resolucion de `LunarLander-v3` es una recompensa media de episodio igual o superior a 200. El modelo lo supera ampliamente en modo determinista. No se han publicado comparaciones con otros agentes en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en la practica; el checkpoint es una MLP de dos capas de 64 unidades y se ejecuta en CPU sin problema. El autor entreno con PyTorch 2.15.0+cpu.
- GPU recomendadas: ninguna necesaria. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aceleraria el entrenamiento, pero la inferencia es trivial en CPU.
- GPU consumer: si, cabe en cualquier GPU consumer y en CPU. No requiere memoria dedicada significativa.
- Despliegue: `stable-baselines3` con `PPO.load()` sobre el `model.zip` descargado via `huggingface_hub.hf_hub_download`; entorno `gymnasium` 1.4.0 con `box2d` 2.3.10. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explicita; por la arquitectura (dos MLP de 64x64 y 8 entradas) la inferencia por paso es del orden de microsegundos en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `Pranav-Mahalpure/lunar-lander-deep-rl` | PPO (MlpPolicy) | LunarLander-v3 | no disponible (MLP 64x64) | no aplica | 97,0 % aterrizaje, 256,42 ± 47,91 (300 episodios deterministas) | no disponible | Hugging Face |
| Agentes PPO de referencia de Stable-Baselines3 RL Zoo | PPO (MlpPolicy) | LunarLander-v3 | no disponible | no aplica | no disponible en la informacion proporcionada | MIT (RL Zoo) | GitHub / RL Zoo |
| Agentes DQN de referencia de Stable-Baselines3 RL Zoo | DQN (MlpPolicy) | LunarLander-v3 | no disponible | no aplica | no disponible en la informacion proporcionada | MIT (RL Zoo) | GitHub / RL Zoo |

No se dispone de datos verificados de benchmarks de terceros para establecer una comparacion cuantitativa fiable con otros agentes sobre `LunarLander-v3`; la comparativa se limita a categoria, algoritmo y disponibilidad.

## Limitaciones y advertencias

- Especificidad de tarea: el agente solo opera sobre `LunarLander-v3` con el espacio de observacion y accion exactos del entorno; no es transferible a otros entornos ni a tareas de lenguaje.
- Dependencia del modo de inferencia: usar `deterministic=False` degrada la tasa de aterrizaje del 97,0 % al 73,0 % y dispara los choques del 2,67 % al 21,0 %. En produccion debe fijarse `deterministic=True`.
- Varianza entre semillas: la recompensa media varia de 266,48 (bloque 100) a 246,02 (bloque 5000), con desviacion tipica de hasta 62,28; el rendimiento no es uniforme en todo el espacio de estados iniciales.
- Riesgo de sobreajuste al checkpoint: el modelo se selecciono como mejor de 10 episodios deterministas cada 10.000 pasos; la metrica de seleccion es mas laxa que la evaluacion final de 300 episodios, lo que puede inflar ligeramente la percepcion de calidad.
- Licencia no disponible: no se declara licencia, por lo que el uso comercial queda en un limbo legal y requiere contactar con el autor.
- Verificacion: los resultados del model-index estan marcados como `verified: false`; no hay evaluacion independiente publicada.
- Sesgos: no aplica el concepto habitual de sesgo linguistico, pero la politica hereda los sesgos de la distribucion de estados del entorno y de la semilla 42 usada en el entrenamiento.
- Alucinacion: no aplica; el agente no genera texto. El riesgo equivalente es una politica confiada en estados atipicos que produzca acciones suboptimas sin senal de incertidumbre.
- Repositorio de 0,0 GB y sin descargas ni likes: la huella es minima y no hay evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pranav-Mahalpure/lunar-lander-deep-rl
- Stable-Baselines3 (documentacion y repositorio): https://github.com/DLR-RM/stable-baselines3
- Stable-Baselines3 RL Zoo (agentes de referencia): https://github.com/DLR-RM/rl-baselines3-zoo
- Gymnasium `LunarLander-v3`: https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Paper de PPO (Schulman et al., 2017): https://arxiv.org/abs/1707.06347
- Paper de GAE (Schulman et al., 2015): https://arxiv.org/abs/1506.02438
- PyTorch: https://pytorch.org/
- Box2D: https://box2d.org/
