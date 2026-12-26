# twin2ryo/pi05-libero-goal-ja

## Resumen

`twin2ryo/pi05-libero-goal-ja` es un fine-tuning del modelo vision-language-action (VLA) π0.5 de Physical Intelligence, adaptado para ejecutar las 10 tareas del benchmark LIBERO-Goal recibiendo instrucciones unicamente en japones. Lo desarrolla el usuario independiente twin2ryo y se publica como checkpoint de JAX/Orbax compatible con la libreria openpi, no como release oficial de Physical Intelligence.

El modelo parte de los pesos `pi05_base` y se entrena con las demostraciones simuladas de LIBERO-Goal, sustituyendo el texto de las instrucciones por su equivalente en japones mientras imagenes, estados y acciones permanecen iguales. El resultado es un checkpoint de 5,3 GB en bfloat16 con horizonte de accion de 10 pasos, pensado para investigacion en robotica simulada y evaluacion multilingue de politicas VLA.

Su relevancia radica en que explora si un modelo VLA preentrenado en ingles puede transferir su control motor a instrucciones en japones mediante fine-tuning supervisado, algo poco cubierto en la literatura abierta de robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5, construida sobre PaliGemma/Gemma) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16) |
| Idiomas soportados | japones (entrenamiento solo con instrucciones en japones) |
| Licencia | Gemma Terms of Use (con LICENSE Apache 2.0 y LICENSE_GEMMA.txt incluidos) |
| Formato de pesos | Orbax (JAX), bfloat16 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `pi05_base` con la configuracion `Pi0Config(pi05=True, action_horizon=10, discrete_state_input=False)`. Toma imagenes, estado del robot e instruccion textual, y produce una secuencia de 10 acciones. El entrenamiento utiliza las demostraciones del dataset `libero_m/libero_goal_ja` de LeRobot, donde solo cambia el texto de la instruccion (en japones) respecto a las 10 tareas originales de LIBERO-Goal.

Hiperparametros declarados: batch size 64, 23.000 pasos (checkpoint final en el paso 22999), optimizador AdamW con gradient clipping 1.0, EMA 0.999 y learning rate con schedule coseno, 10.000 pasos de warm-up y pico de 5e-5. El repositorio incluye solo los parametros de inferencia en Orbax (bfloat16) y el fichero `norm_stats.json`; no se incluye el estado del optimizador, por lo que no se puede reanudar el entrenamiento de forma exacta.

## Capacidades

- Generacion de acciones roboticas de 10 pasos a partir de observaciones visuales y estado.
- Comprension de instrucciones en japones para las 10 tareas de LIBERO-Goal.
- Control de tareas de manipulacion simulada: abrir cajones, colocar bol, botella, plato, queso crema, encender el conon.
- Integracion con el ecosistema openpi (carga mediante `policy_config.create_trained_policy`).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision general ni audio.

## Casos de uso

- Evaluacion de transferencia linguistica en VLA: medir si un policy preentrenado en ingles mantiene exito al recibir instrucciones solo en japones en las 10 tareas de LIBERO-Goal.
- Investigacion en robotica simulada: usar el checkpoint como baseline para comparar fine-tunings multilingues frente al `pi05_base` original.
- Reproduccion de experimentos: el repo aporta norm stats y configuracion de entrenamiento para replicar el setup con openpi.
- Desarrollo de pipelines de evaluacion LIBERO: integrar el policy en entornos de simulacion para medir tasas de exito por tarea.
- Estudio de coste de adaptacion: comparar 23.000 pasos de fine-tuning sobre un dataset pequeno (10 tareas) frente a reentrenamientos completos.
- Prototipado de interfaces en japones para robotica: validar la viabilidad de comandos naturales en japones antes de portar la idea a robots reales.
- Docencia y demos: ejemplo compacto (5,3 GB) de como se estructura un checkpoint openpi y su configuracion de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint ocupa 5,3 GB en bfloat16, por lo que la inferencia requiere al menos esa cantidad mas el overhead de activaciones.
- GPU recomendadas: no disponible; al ser JAX/Orbax, se asume compatibilidad con GPUs NVIDIA con soporte bfloat16 (por ejemplo A100/H100), aunque no se confirma en la informacion.
- Cabe en GPU consumer: no confirmado; el tamano de pesos (5,3 GB) es compatible con GPUs de 12 GB o mas, pero no se detalla.
- Opciones de despliegue: openpi (carga via `snapshot_download` y `policy_config.create_trained_policy`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `twin2ryo/pi05-libero-goal-ja` | no disponible | no disponible | no disponible | Gemma Terms | HF (openpi) |
| `pi05_base` (Physical Intelligence) | no disponible | no disponible | no disponible | Gemma Terms | checkpoint `gs://openpi-assets/checkpoints/pi05_base` |
| Otros fine-tunings LIBERO-Goal en openpi | no disponible | no disponible | no disponible | segun autor | no disponible |

No se dispone de datos numericos para comparar rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con las 10 tareas simuladas de LIBERO-Goal; no esta pensado para robots reales ni para otras tareas.
- No asumir que una tarea funcione en un idioma distinto al de entrenamiento (solo japones).
- No es un release oficial de Physical Intelligence; es un modelo de investigacion independiente.
- No se incluye el estado del optimizador, por lo que no se puede reanudar el entrenamiento exactamente.
- Licencia Gemma Terms of Use: revisar restricciones de uso comercial y cumplimiento de los terminos antes de desplegar.
- Sin benchmarks publicados ni metricas de exito reportadas; riesgo de rendimiento inferior al `pi05_base` en tareas o idiomas no cubiertos.
- Posible sobreajuste a las instrucciones japonesas fijas del dataset, con poca generalizacion a variantes linguisticas.

## Enlaces

- Hugging Face: https://huggingface.co/twin2ryo/pi05-libero-goal-ja
- openpi (GitHub): https://github.com/Physical-Intelligence/openpi
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
