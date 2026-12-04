# Yuxuan224284/rby1-pi05-cup-coaster-v2-1129

## Resumen

`rby1-pi05-cup-coaster-v2-1129` es un modelo de robótica basado en visión-lenguaje-acción (VLA) obtenido por ajuste fino completo del checkpoint `pi05_base` del proyecto openpi. Lo publica el usuario Yuxuan224284 en Hugging Face y resuelve una tarea muy concreta: coger un vaso y colocarlo sobre un posavasos con un robot humanoide Rainbow Robotics RBY1, usando únicamente el brazo izquierdo. El modelo parte de la arquitectura Pi0.5, que combina un backbone Gemma 2B con un experto de acciones y un codificador visual SigLIP congelado.

El interés técnico del artefacto no está en el modelo en sí, sino en el experimento que documenta: compara si traducir las imágenes de demostraciones humanas a un dominio visual sintético (mediante un "token translator" identificado como `k64_objgrip_v2`) mejora el aprendizaje frente a entrenar directamente con las imágenes humanas originales. El repositorio contiene cuatro variantes (espacio de acción de efector final o de articulaciones, con imágenes traducidas u originales) más una quinta variante que elimina los fotogramas de espera previos al agarre. La variante recomendada para uso en robot real es `ik_ours_ee`.

El modelo se entrenó con solo 25 demostraciones humanas (10.897 fotogramas a 15 Hz) y evalúa en MuJoCo sobre los mismos 25 escenarios de entrenamiento, sin generalización a escenarios nuevos más que en una prueba parcial. El tamaño del repositorio, 62,2 GB, corresponde a los cinco checkpoints en float32 (unos 12,4 GB cada uno).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA Pi0.5 (openpi): backbone Gemma 2B + action expert, vision encoder SigLIP congelado, flow matching |
| Parametros totales | 3,35 B (2,94 B entrenables + 0,41 B congelados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (`max_token_len` con valor por defecto de openpi) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (prompt de entrenamiento fijo en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (checkpoints openpi, presumiblemente formato JAX/Orbax; el repo ocupa 62,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `pi05_base` con la configuración `Pi0Config(pi05=True)` de openpi en JAX. Se entrena el backbone Gemma 2B y el experto de acciones, mientras que el codificador visual SigLIP (`PaliGemma/img`) permanece congelado y los tokens de imagen se precalculan sin aumento de datos. El horizonte de acción es de 50 pasos y la pérdida es la de `Pi0.compute_loss` basada en flow matching. El entrenamiento usa AdamW (b1 0,9, b2 0,95, eps 1e-8, weight decay 1e-10), recorte global de gradiente 1, warmup de 200 pasos hasta 2,5e-5 con decaimiento coseno hasta 2,5e-6, EMA de 0,99 (los pesos guardados son los de EMA en float32) y 2.000 pasos con batch 32 muestreando con reemplazo de los 10.897 fotogramas disponibles.

Los datos son 25 demostraciones humanas a 15 Hz, cada una convertida en una trayectoria de robot y validada en simulación. La innovación metodológica es la "etiqueta consistente de articulaciones": todas las trayectorias usan la misma orientación de pinza de 180° y la misma rama de cinemática inversa, de modo que demostraciones con posiciones de agarre parecidas producen ángulos articulares parecidos. En las variantes "ours", las imágenes de las demostraciones humanas se traducen al dominio visual del robot mediante un token translator entrenado aparte; ese traductor solo se usa para generar imágenes de entrenamiento y no interviene en inferencia. El prompt es fijo: `pick up the cup and place it on the coaster`. El estado se inyecta como estado discreto normalizado dentro del prompt, con normalización por cuantiles.

## Capacidades

- Control robótico de brazo izquierdo para la tarea de coger un vaso y depositarlo sobre un posavasos, a partir de una imagen de cámara de cabeza y del estado de articulaciones.
- Predicción en dos espacios de acción alternativos: pose de efector final de 10 dimensiones (posición, seis componentes de rotación como dos columnas de la matriz de rotación y apertura de pinza) o siete articulaciones del brazo izquierdo más pinza.
- Acciones delta para las siete articulaciones (relativas al estado actual) y absolutas para la pinza en la variante de articulaciones.
- Condicionamiento por prompt de lenguaje fijo; no se documenta capacidad multilingüe ni variación de instrucciones.
- Sin soporte documentado de tool calling, function calling ni razonamiento multi-paso más allá del horizonte de acción de 50 pasos.
- Sin capacidades de visión general, audio ni modo de razonamiento explícito.
- Requiere un postprocesador específico (`code/rby1_postprocess.py`) para uso en robot real.

## Casos de uso

- Manipulación pick-and-place en robot RBY1: el modelo recibe la imagen de la cámara de cabeza izquierda (800×500, reescalada a 320×200) y el estado de articulaciones, y emite comandos de efector final o de articulaciones para completar la tarea de vaso a posavasos. Es su uso directo y el único validado.
- Investigación en aprendizaje por imitación con pocos datos: sirve como referencia reproducible de ajuste fino de Pi0.5 con 25 demostraciones y 2.000 pasos, útil para comparar metodologías de traducción de dominio visual.
- Estudio de espacios de acción: las cuatro variantes permiten comparar empíricamente control en espacio de efector final frente a espacio de articulaciones sobre el mismo conjunto de datos y la misma arquitectura.
- Evaluación de técnicas de filtrado de datos: la variante `ikh_ours_ee` elimina 966 de 10.897 fotogramas (segmentos de aproximación con velocidad de TCP inferior a 0,5 cm/s) y sirve para medir el efecto de eliminar fotogramas de espera.
- Banco de pruebas de pipelines de inferencia openpi: el repositorio incluye `INFERENCE_GUIDE.md`, script de reset, comprobación de vista de cámara y postprocesado, lo que permite montar un bucle de control completo en un RBY1 real.
- Reproducción de evaluaciones en MuJoCo: los 25 escenarios y los criterios de éxito (postura del vaso, contacto con el posavasos, desplazamiento del posavasos) están definidos, lo que permite replicar la comparación entre variantes.
- Docencia y prototipado en robótica con hardware humanoide: al estar bajo Apache 2.0, se puede reutilizar como punto de partida para otras tareas de manipulación con el mismo robot.

## Benchmarks y rendimiento

Resultados en MuJoCo sobre 25 escenarios de entrenamiento, una ejecución por escenario (seed 0). Criterio "relajado": vaso erguido (≤10°), centrado en el posavasos, en contacto con él y sin tocar la mesa, posavasos desplazado <3 cm. Criterio "más amplio": solapamiento entre base del vaso y posavasos, inclinación ≤15°, contacto con el posavasos, desplazamiento <3 cm.

| Variante | Relajado | Más amplio | Vaso elevado >2 cm |
|---|---|---|---|
| `ik_ours_ee` | 12/25 | 15/25 | 21/25 |
| `ik_raw_ee` | 3/25 | 3/25 | 8/25 |
| `ik_ours_joint` | 5/25 | 6/25 | 11/25 |
| `ik_raw_joint` | 0/25 | 0/25 | 4/25 |
| `ikh_ours_ee` | 10/25 | 11/25 | 19/25 |

Con postprocesado (`code/rby1_postprocess.py`), mismos 25 escenarios:

| Variante | Relajado | Más amplio |
|---|---|---|
| `ik_ours_ee` | 11/25 | 13/25 |
| `ik_raw_ee` | 2/25 | 3/25 |
| `ik_ours_joint` | 3/25 | 5/25 |
| `ik_raw_joint` | 0/25 | 1/25 |

Comparaciones pareadas entre variantes "ours" y "raw": en efector final, 9:0 en criterio relajado (p = 0,004), 12:0 en el más amplio (p = 0,0005) y 14:1 en elevación (p = 0,001); en articulaciones, 5:0 (p = 0,06) y 6:0 (p = 0,03). El postprocesado no cambia de forma significativa los resultados (por ejemplo, `ik_ours_ee` pasa de 12 a 11 en relajado, p = 1,0). En 25 colocaciones nuevas no vistas, `ikh_ours_ee` obtiene 8/25 y 9/25 frente a 5/25 y 9/25 de `ik_ours_ee` (4:1, p = 0,38, no significativo). El autor advierte que repetir la simulación del mismo modelo puede variar en 1 o 2 éxitos por errores numéricos de GPU. No se han publicado resultados de benchmarks estándar de lenguaje o código en la información disponible.

## Requisitos de hardware

- Pesos en float32 de aproximadamente 12,4 GB por checkpoint; el repositorio completo ocupa 62,2 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; con pesos en float32 hay que prever al menos unos 12,4 GB solo para parámetros, más activaciones y buffers del pipeline openpi.
- GPU recomendadas: no disponible. Por tamaño, encaja en GPUs de 24 GB o más (RTX 4090, L40S, A100, H100); no se documenta soporte en GPUs de consumo de gama media.
- Despliegue: el modelo está pensado para el stack openpi en JAX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VLA de este tipo. El repositorio incluye `INFERENCE_GUIDE.md` con el bucle de control para el robot.
- Latencia y throughput: no disponibles.
- Requisitos adicionales de sistema: robot RBY1 con brazo izquierdo, cámara de cabeza izquierda en el topic `left_head_image` a 800×500 sin rectificar, y capacidad de fijar torso y cabeza en la postura de reset.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rby1-pi05-cup-coaster-v2-1129` (este) | 3,35 B (2,94 B entrenables) | no disponible | Pick-and-place vaso a posavasos con RBY1 | Apache 2.0 | Hugging Face, 0 descargas |
| `pi05_base` (openpi) | no disponible en la información | no disponible | VLA generalista base | no disponible en la información | Checkpoint openpi |
| Otras variantes del mismo repo (`ik_raw_ee`, `ik_ours_joint`, etc.) | 3,35 B | no disponible | Misma tarea, distinto espacio de acción o dominio visual | Apache 2.0 | Mismo repositorio |

No se dispone de datos de otros modelos comparables de la misma categoría (VLA para RBY1) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo se ha validado en la tarea concreta de vaso a posavasos con el brazo izquierdo del RBY1; no hay evidencia de generalización a otras tareas, objetos o brazos.
- El prompt es fijo (`pick up the cup and place it on the coaster`); no se documenta comportamiento con otras instrucciones.
- El éxito en simulación es bajo en términos absolutos: la mejor variante logra 15/25 en el criterio más amplio y 12/25 en el relajado, sobre los mismos escenarios de entrenamiento.
- La generalización a colocaciones nuevas es limitada y la mejora de `ikh_ours_ee` frente a `ik_ours_ee` en ese escenario no es estadísticamente significativa (p = 0,38).
- El uso en robot real exige cumplir estrictamente el protocolo: reset a la postura de `reset/pi05_start_posture.yaml`, torso y cabeza inmóviles durante el episodio, cámara de cabeza izquierda sin rectificar, conversión BGR a RGB, reescalado a 320×200, canales de muñeca a cero con máscara falsa y postprocesador nuevo por episodio. Cualquier desviación saca al modelo de la distribución de entrenamiento.
- La vista de cámara debe comprobarse con `reset/check_camera_view.py` antes de cada experimento; una desviación de varios píxeles indica un montaje distinto al de entrenamiento.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de acción, el equivalente es la ejecución de trayectorias plausibles pero incorrectas.
- Resultados de simulación con variabilidad de 1 a 2 éxitos entre ejecuciones idénticas por errores numéricos de GPU, lo que limita la precisión de las comparaciones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de checkpoints base de openpi cuya licencia no se detalla en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yuxuan224284/rby1-pi05-cup-coaster-v2-1129
- Guía de inferencia en el repo: `INFERENCE_GUIDE.md` (referenciada en la model card)
- Postura de reset: `reset/pi05_start_posture.yaml` y su versión JSON
- Script de reset: `reset/reset_to_start.py`
- Comprobación de vista de cámara: `reset/check_camera_view.py` y referencia `reset/reference_head_left_800x500.png`
- Postprocesado: `code/rby1_postprocess.py`
- Utilidades de cinemática inversa: `code/rby1_ee_ik.py`
- Proyecto openpi (checkpoint base `pi05_base`): no disponible en la información proporcionada
- Paper de Pi0.5: no disponible en la información proporcionada
