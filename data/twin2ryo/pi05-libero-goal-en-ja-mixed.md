# twin2ryo/pi05-libero-goal-en-ja-mixed

## Resumen
`twin2ryo/pi05-libero-goal-en-ja-mixed` es un checkpoint de JAX/Orbax para la biblioteca openpi de Physical Intelligence: una adaptacion de π0.5 (modelo vision-language-action, VLA) afinada sobre las 10 tareas del banco de simulacion LIBERO-Goal. El autor, `twin2ryo`, no es Physical Intelligence: es un modelo de investigacion independiente derivado del checkpoint base `pi05_base`.

La particularidad del modelo es el tratamiento del idioma de las instrucciones: en lugar de entrenar las 10 tareas en ambos idiomas, 5 tareas se entrenaron con instrucciones en ingles y las otras 5 con instrucciones en japones, manteniendo identicas las observaciones (imagenes, estados) y las acciones, que provienen de las demostraciones originales de LIBERO-Goal. Solo cambia el texto de la instruccion. El objetivo es estudiar si un VLA preentrenado en ingles puede seguir instrucciones en japones en tareas concretas, y como se degrada cuando la tarea y el idioma no coinciden con la combinacion vista en el entrenamiento.

El modelo resuelve el problema de que una instruccion en lenguaje natural actue como condicionamiento de una politica de control robotico de extremo a extremo: dado un prompt de tarea, el estado y la imagen, predice una secuencia de acciones de horizonte 10. Su relevancia es acotada: no es un modelo de produccion, sino un experimento reproducible sobre mezcla de idiomas en politicas VLA, con un repositorio de 5,3 GB y cero descargas o likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (vision-language-action, base PaliGemma/Gemma sobre transformer, con accion como secuencia tokenizada; `Pi0Config(pi05=True)`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en Orbax, bfloat16) |
| Idiomas soportados | en, ja |
| Licencia | gemma (Gemma Terms of Use); incluye `LICENSE` Apache 2.0 y `LICENSE_GEMMA.txt` de openpi |
| Formato de pesos | Orbax (JAX), bfloat16 |

Datos adicionales del entrenamiento y del repo:

| Parametro | Valor |
|---|---|
| Checkpoint inicial | `gs://openpi-assets/checkpoints/pi05_base/params` |
| Tamano del repositorio | 5,3 GB |
| Horizonte de accion | 10 |
| Libreria | openpi |
| Pipeline | robotics |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
El modelo parte de `pi05_base`, el checkpoint base de π0.5 publicado por Physical Intelligence, y se define con `Pi0Config(pi05=True, action_horizon=10, discrete_state_input=False)`. π0.5 es una politica VLA de extremo a extremo: consume imagenes, estado discreto desactivado en este caso y un prompt textual de tarea, y produce una secuencia de acciones de longitud 10. El modelo base se apoya en la familia PaliGemma/Gemma, tal como indica la propia model card en la seccion de licencia.

El entrenamiento se hizo con el flujo de openpi sobre el dataset `libero_m/libero_goal_mix_s1` con `prompt_from_task=True` y `extra_delta_transform=False`, que se traduce en cantidades de entrenamiento: batch de 64 durante 23.000 pasos (el checkpoint final es el paso 22999), optimizador AdamW con recorte de gradiente 1.0 y EMA 0.999, y schedule coseno con 10.000 pasos de warm-up y pico de 5e-5, con decaimiento a 5e-5 segun los datos facilitados (el valor de decaimiento coincide con el pico en la model card; conviene verificarlo antes de reproducir el entrenamiento).

La innovacion tecnica no esta en la arquitectura, sino en el diseno del dataset: se asignan idiomas por tarea. T1 (abrir el cajon central del armario), T2 (poner el bol en el fogon), T6 (empujar el plato hacia la parte delantera del fogon) y T7 (poner el queso crema en el bol) y T10 (poner la botella en la rejilla) se entrenaron en ingles; T3 (botella sobre el armario), T4 (abrir el cajon superior y meter el bol dentro), T5 (bol sobre el armario), T8 (encender el fogon) y T9 (bol sobre el plato) se entrenaron en japones. Es decir, el conjunto de instrucciones japonesas se ha restringido a cinco tareas concretas, y las imagenes, estados y acciones son los mismos que en LIBERO-Goal, sin datos de robot real.

## Capacidades
- Generacion de acciones roboticas condicionadas por instruccion textual: produce planes de accion de horizonte 10 a partir de observaciones visuales y estado.
- Seguimiento de instrucciones en ingles y en japones, pero con cobertura desigual: solo se ha entrenado cada tarea en un idioma.
- Ejecucion de las 10 tareas de LIBERO-Goal en entorno simulado (abrir cajones, colocar objetos sobre fogon, armario, plato o rejilla, encender el fogon, empujar el plato).
- No se ha documentado tool calling ni function calling.
- No se ha documentado soporte de agentes, planificacion multi-paso ni modos de razonamiento explicitos.
- No se ha documentado vision mas alla de la percepcion inherente al VLA, ni audio.

## Casos de uso
- Evaluacion de mezcla de idiomas en politicas VLA: usar el checkpoint para medir, en un benchmark fijo como LIBERO-Goal, cuanto cae la tasa de exito cuando se pide en japones una tarea entrenada en japones frente a una entrenada en ingles. Es el proposito principal del autor.
- Reproduccion de referencia para investigacion en openpi: el checkpoint se descarga con `snapshot_download` y se carga con `policy_config.create_trained_policy`, por lo que sirve como punto de comparacion reproducible en experimentos de fine-tuning.
- Estudio de transferencia between-languages en instrucciones cortas: comparar el par de instrucciones ingles/japones de cada tarea de la tabla de la model card y aislar el efecto del idioma sin variar imagenes ni acciones.
- Linea base de un pipeline de simulacion en robotica: validar la configuracion `Pi0Config(pi05=True, action_horizon=10, discrete_state_input=False)` y las estadisticas de normalizacion `normalization_stats.json` antes de escalar a datasets propios.
- Analisis de la brecha sim-to-real antes de apostar por un modelo: al estar restringido a 10 tareas de LIBERO-Goal, sirve para acotar expectativas y cuantificar que parte del rendimiento de π0.5 proviene del preentrenamiento base y no del fine-tuning.
- Acotar el alcance de un entrenamiento con instrucciones localizadas: la asignacion 5 en ingles / 5 en japones es una plantilla util para disenar experimentos de localizacion de un VLA con presupuesto de datos limitado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible: la model card no incluye tasas de exito de LIBERO-Goal, ni metricas por tarea, ni comparativas con `pi05_base` u otros modelos.

## Requisitos de hardware
- No se ha publicado la VRAM necesaria para inferencia. El repositorio pesa 5,3 GB y los parametros estan en Orbax a bfloat16, por debajo de 2 bytes por parametro, lo que da un orden de magnitud (unos 5,3 GB de pesos mas estado de inferencia y observaciones); el modelo completo en bfloat16 puede superar holgadamente eso.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; no se especifica GPU de prueba ni si una RTX 4090 o similar es suficiente.
- Opciones de despliegue: openpi con JAX/Orbax; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo. El script de uso descarga el checkpoint con `huggingface_hub.snapshot_download` y carga la politica con `openpi.policies.policy_config`.
- Latencia y throughput: no disponibles.
- El identificador de datos necesario para replicar el entrenamiento es `libero_m/libero_goal_mix_s1`, y la configuracion debe anadirse a `_CONFIGS` en `src/openpi/training/config.py`.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Entrenamiento | Licencia | Estado |
|---|---|---|---|---|---|---|
| `twin2ryo/pi05-libero-goal-en-ja-mixed` | π0.5 (`pi05_base`) | no disponible | no disponible | Fine-tuning en 10 tareas LIBERO-Goal, 5 en ingles y 5 en japones | gemma | Modelo de investigacion independiente |
| `pi05_base` (Physical Intelligence) | π0.5 | no disponible | no disponible | Checkpoint base de π0.5 | gemma | Publicado por Physical Intelligence |
| Otros fine-tunings de π0.5 sobre LIBERO-Goal | π0.5 | no disponible | no disponible | Fine-tuning en LIBERO-Goal, idioma unico | gemma | No disponible en la informacion facilitada |

La comparativa en rendimiento no puede hacerse: no hay tasas de exito publicadas ni datos de parametros y contexto para ninguno de los modelos. La diferencia verificable frente a `pi05_base` es el idioma de las instrucciones de entrenamiento (mezcla 5 ingles / 5 japones en lugar de solo ingles, segun la asignacion de tareas) y el checkpoint concreto del que se parte.

## Limitaciones y advertencias
- Entrenado unicamente en las 10 tareas simuladas de LIBERO-Goal. No esta destinado a robots reales ni a otras tareas.
- No asumir que una tarea funciona en un idioma en el que no fue entrenada: cada tarea solo vio un idioma, y el propio autor advierte de este riesgo.
- El checkpoint no incluye el estado del optimizador: no se puede reanudar el entrenamiento de forma exacta, aunque se cargan los parametros de inferencia.
- La model card indica un pico de learning rate de 5e-5 y decaimiento a 5e-5, valores identicos; no permite reproducir el schedule sin aclaracion del autor.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados; no hay tasas de error por tarea.
- Restricciones de licencia: el modelo se distribuye bajo los Gemma Terms of Use (ai.google.dev/gemma/terms) por estar construido sobre PaliGemma/Gemma, ademas del Apache 2.0 que acompana a openpi. Los pesos derivan de `pi05_base`, modificado mediante fine-tuning.
- Repositorio sin descargas ni likes en el momento de la ficha, con un solo autor independiente; no es una version oficial de Physical Intelligence.
- No hay datos de context length ni de cuantizaciones GGUF/4-bit; no se puede desplegar con los binarios clasicos de inferencia de texto.

## Enlaces
- Hugging Face: https://huggingface.co/twin2ryo/pi05-libero-goal-en-ja-mixed
- Repositorio de openpi: https://github.com/Physical-Intelligence/openpi
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Dentro del repositorio del modelo: `params/` (parametros de inferencia, Orbax, bfloat16) y `assets/libero_m/libero_goal_mix_s1/norm_stats.json` (estadisticas de normalizacion)
