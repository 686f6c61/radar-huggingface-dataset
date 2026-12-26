# yrpark/pi05-robocasa365-store-leftovers-in-bowl

## Resumen

`yrpark/pi05-robocasa365-store-leftovers-in-bowl` es un checkpoints de robótica de tipo vision-language-action (VLA) basado en pi0.5, publicado por el usuario yrpark sobre el framework openpi de Physical Intelligence. Ajusta un modelo `pi05_base` mediante LoRA sobre un backbone Gemma 2B y un action expert de 300M de parámetros para ejecutar una única tarea: almacenar restos de comida en un bol dentro del entorno RoboCasa365 (`StoreLeftoversInBowl`), con el robot PandaOmron.

El modelo recibe tres cámaras (vista cenital izquierda, vista de la mano y vista cenital derecha), un estado de 16 dimensiones y una instrucción textual, y produce acciones de 12 dimensiones del entorno RoboCasa rellenadas a 32, con horizonte de planificación de 50 pasos. El ajuste se realizó sobre 503 episodios en formato LeRobot v2.1 durante 20.000 pasos con batch 64.

Su relevancia es acotada: no es un modelo de propósito general, sino un experimento reproducible de fine-tuning de pi0.5 para una tarea concreta del benchmark RoboCasa365. Es útil para quien quiera evaluar la receta de LoRA sobre pi0.5 o reproducir la configuración de entrenamiento en robótica doméstica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (openpi): backbone Gemma 2B con LoRA y action expert de 300M de parametros |
| Parametros totales | No disponible de forma explicita; el backbone Gemma 2B mas el action expert de 300M suponen aproximadamente 2.3B, mas adaptadores LoRA no cuantificados |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las instrucciones son descripciones de tarea en ingles, segun la model card) |
| Licencia | No disponible |
| Formato de pesos | `19999/params` con archivos de assets para normalizacion; repo de 6.3 GB |

Otros detalles declarados en la model card:

| Elemento | Valor |
|---|---|
| Entradas | agentview-left (base), eye-in-hand (wrist), agentview-right, estado 16-d, prompt textual |
| Salidas | Acciones RoboCasa de 12 dimensiones, padded a 32, horizonte 50 |
| Dataset de entrenamiento | RoboCasa365 `StoreLeftoversInBowl` (PandaOmron), 503 episodios, LeRobot v2.1 |
| Configuracion | `pi05_robocasa_StoreLeftoversInBowl` en `tactile_base` (`src/openpi/training/config.py`) |

## Arquitectura y entrenamiento

pi0.5 es una arquitectura vision-language-action que combina un modelo de lenguajes (Gemma 2B) con un action expert de 300M de parámetros para generar trayectorias de acción continuas a partir de imágenes, estado del robot e instrucciones en lenguaje natural. En este caso, el autor parte del registro `pi05_base` de openpi y aplica LoRA para adaptar el modelo a una sola tarea.

El ajuste se ejecutó durante 20.000 pasos con batch de 64, tasa de aprendizaje coseno de 5e-5 a 5e-6 con 1.000 pasos de warm-up, y AdamW con recorte de gradiente de 1.0. Los datos provienen de 503 episodios de la tarea `StoreLeftoversInBowl` del benchmark RoboCasa365 recogidos con el robot PandaOmron. La model card no detalla la composición del dataset, la procedencia de los episodios (teleoperación o política) ni si hubo fases de refuerzo o preferencias.

## Capacidades

- Control robótico de una única tarea: colocar restos de comida en un bol en el entorno RoboCasa365.
- Fusión de tres flujos visuales con el estado propioceptivo del robot de 16 dimensiones.
- Condicionamiento por prompt en lenguaje natural (descripción de la tarea).
- Generación de acciones continuas de 12 dimensiones, con relleno a 32, y horizonte de 50 pasos.
- Adaptación mediante LoRA sobre un backbone de lenguaje preentrenado (Gemma 2B).

## Casos de uso

- Evaluación del ajuste de pi0.5 con LoRA: sirve como referencia reproducible para medir cómo afecta un adaptador de bajo rango a la tasa de éxito en una tarea RoboCasa365 concreta frente al modelo base.
- Reproducción de la receta de entrenamiento: el autor documenta hiperparámetros (20.000 pasos, batch 64, lr 5e-5 a 5e-6, AdamW clip 1.0) y la configuración `pi05_robocasa_StoreLeftoversInBowl`, lo que permite repetir el ajuste sobre los mismos 503 episodios.
- Extensión a tareas domésticas relacionadas: la misma tubería openpi puede usarse como punto de partida para tareas de manipulación con alimentación y almacenamiento en RoboCasa antes de ampliar el dataset con otros objetos o recipientes.
- Pruebas de integración de openpi: verifica el pipeline de inferencia multi-cámara con entradas `agentview-left`, `eye-in-hand` y `agentview-right` en un robot PandaOmron.
- Línea base negativa o comparativa entre tareas: útil para contrastar la dificultad relativa de `StoreLeftoversInBowl` frente a otras tareas de RoboCasa365 con el mismo modelo base.
- Prototipado académico de VLA a pequeña escala: el precio de entrada (adaptadores LoRA sobre un backbone congelado) lo hace adecuado para laboratorios con presupuesto de GPU limitado que quieran experimentar en simulación antes de pasar a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de simulación ni comparativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 6.3 GB en disco y el backbone Gemma 2B más el action expert de 300M, con adaptadores LoRA, cabe en torno a los 6-8 GB en precisión de 16 bits, aunque esta cifra no está confirmada en la información proporcionada.
- GPU recomendadas: no disponibles; pi0.5 en openpi suele ejecutarse en GPU de datacenter o de gama alta para tiempo real, pero la model card no ofrece una lista concreta.
- Cabida en GPU de consumo: no confirmada en la información disponible; con cuantización a 8 bits o 4 bits podría entrar en GPU de consumo, pero no hay datos publicados al respecto.
- Opciones de despliegue: framework openpi (checkpoint en formato `params` con assets de normalización); no se mencionan conversiones a GGUF, ONNX o TensorRT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pi05-robocasa365-store-leftovers-in-bowl | VLA pi0.5 + LoRA, tarea unica | No disponible (backbone Gemma 2B + 300M action expert) | No disponible | No disponible | No disponible | Hugging Face (checkpoint openpi) |
| pi05_base (openpi) | VLA pi0.5 base | Similar al anterior | No disponible | No disponible | No disponible | Registro openpi |
| prompt generico: checkpoints RoboCasa365 de otros autores | VLA/RoboCasa | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no es un modelo generalista; fuera de `StoreLeftoversInBowl` y del entorno RoboCasa365 no hay garantías de funcionamiento.
- Sin licencia declarada en Hugging Face: el uso comercial queda sujeto a verificar la licencia de pi0.5, openpi y Gemma 2B, ninguno de cuyos términos está detallado en la model card.
- Sin benchmark ni métricas de éxito publicadas: no hay evidencia cuantitativa de la calidad del ajuste.
- Reproducibilidad limitada: no se detalla la procedencia de los 503 episodios, el split de entrenamiento ni si los datos se generaron con teleoperación o con política.
- Dependencia del entorno y de la cámara: la inferencia depende de la alineación exacta de las tres vistas y del estado de 16 dimensiones del robot PandaOmron.
- Riesgo de alucinación y sesgos no cuantificado: como modelo VLA, puede generar trayectorias inválidas i raras en posiciones no cubiertas por el dataset; no hay análisis publicado de modos de fallo.
- Idioma: la model card no declara idiomas soportados, y las instrucciones de tarea están en inglés.
- Tamaño del repo grande (6.3 GB) para un ajuste de una sola tarea: incluye pesos y assets de normalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-store-leftovers-in-bowl
- openpi (framework): referenciado en la model card, sin enlace directo proporcionado
- RoboCasa365: referenciado en la model card, sin enlace directo proporcionado
- Gemma 2B: referenciado como backbone, sin enlace directo proporcionado
- No se encontraron otros enlaces en la información proporcionada.
