# openrobobench/so101-block4cm-into-bin-act

## Resumen

`so101-block4cm-into-bin-act` es una política de robótica entrenada con el algoritmo ACT (Action Chunking Transformer) de LeRobot, publicada por OpenRoboBench como baseline oficial de la misión M01 (`so101_back_sim.block4cm_into_bin_v2`). El modelo controla un brazo robótico SO-ARM101 en simulación para la tarea de introducir un bloque de 4 cm en una caja, tomando como entrada imágenes de dos cámaras (frontal y de muñeca) y las 6 posiciones articulares actuales, y produciendo 6 objetivos articulares como salida.

Con 51.668.614 parámetros y un backbone visual ResNet-18, el modelo no está pensado para ganar el leaderboard, sino para servir de referencia verificable: permite comprobar que el servidor de políticas, la conexión y el pipeline de evaluación funcionan antes de sustituirlo por un modelo propio. Su relevancia radica en que fija una puntuación reproducible (68 % de éxito, 136/200 episodios) bajo el mismo juez y los mismos seeds ocultos que la evaluación oficial de OpenRoboBench.

El repositorio ocupa 0,2 GB, se distribuye en formato safetensors con configuración de LeRobot v0.7.0 y se libera bajo licencia CC BY 4.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone visual ResNet-18 |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica; ventana de observación por paso, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`) con preprocesador y postprocesador en safetensors/JSON |

## Arquitectura y entrenamiento

El modelo implementa ACT, un transformer de chunking de acciones que combina un backbone visual ResNet-18 (inicializado desde pesos ImageNet de torchvision, BSD-3-Clause) con un codificador-decodificador de acciones. La política predice chunks de 100 acciones; en ejecución local con LeRobot (`select_action`) aplica ensamblado temporal con coeficiente 0,05, promediando predicciones solapadas para suavizar el movimiento. Cuando se sirve mediante `predict_action_chunk` en un policy server, no se realiza ese promediado y se envían chunks completos.

El entrenamiento se realizó sobre 50 demostraciones de la misión registradas en simulación (11.329 fotogramas a 30 fps), durante 20.000 pasos con batch de 16, optimizador AdamW y tasa de aprendizaje de 1e-05. Las entradas son imágenes de cámara frontal y de muñeca junto con las 6 posiciones articulares; la salida son 6 objetivos articulares. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Control robótico de manipulación: genera trayectorias de 6 articulaciones para el brazo SO-ARM101 en la tarea de introducir un bloque de 4 cm en una caja.
- Política visuomotora: fusiona observaciones de dos cámaras (frontal y muñeca) con el estado articular actual.
- Predicción por chunks: emite bloques de 100 acciones, con ensamblado temporal opcional en inferencia local.
- Ejecución en simulación: diseñado y evaluado en el entorno simulado de OpenRoboBench (`so101_back_sim.block4cm_into_bin_v2`).
- Integración con LeRobot: carga mediante LeRobot v0.7.0 y `lerobot-policy-server`.
- Sin capacidades de texto, visión general, tool calling, agentes ni multilingüismo: es exclusivamente una política de control.

## Casos de uso

- Validación de infraestructura de evaluación: usar el baseline para comprobar que el policy server, la conexión y el pipeline de práctica de OpenRoboBench funcionan correctamente antes de desplegar un modelo propio, ya que su puntuación de referencia (68 %) es conocida y reproducible.
- Punto de partida para fine-tuning: partir de estos pesos ACT entrenados con 50 demostraciones para adaptar la política a variantes de la tarea (otro tamaño de bloque, otra posición de caja) con un coste de datos reducido.
- Referencia en investigación comparativa: emplear el modelo como línea base en experimentos de manipulación sim-a-real o de aprendizaje por imitación, comparando métricas de éxito bajo el mismo juez y seeds.
- Docencia y formación en robótica: demostrar el flujo completo de una política visuomotora LeRobot (entrada multimodal, chunking de acciones, ensamblado temporal) en un entorno simulado sin necesidad de hardware.
- Benchmarking de servidores de inferencia: medir latencia y throughput de `predict_action_chunk` frente a `select_action` con ensamblado temporal, usando un modelo de tamaño conocido (51,7 M de parámetros).
- Pruebas de reproducibilidad: verificar la integridad de los artefactos mediante los SHA-256 publicados de `config.json`, `model.safetensors` y los ficheros de pre/postprocesado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de exito oficial (M01, seeds ocultos) | 68 % (136/200 episodios) |
| Rango del 95 % | 61–74 % |
| Configuracion evaluada | chunks de 100 acciones, como en el leaderboard |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no son aplicables a una política de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y un repo de 0,2 GB, la huella en memoria es del orden de cientos de MB, apta para GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente por el tamaño del modelo.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (el tamaño de pesos es inferior a 1 GB).
- Opciones de despliegue: LeRobot v0.7.0 (`select_action` local o `lerobot-policy-server --model.repo_or_path=<carpeta>`); el kit de práctica incluye `run_public_seeds.py`.
- Latencia y throughput estimados: no disponibles.
- Entorno del kit: Linux o Mac con Apple Silicon, Python 3.12 vía `uv`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna, el propio baseline se define frente a las políticas enviadas al leaderboard de la misión M01 de OpenRoboBench, pero no se incluyen cifras de esos competidores.

| Modelo | Parametros | Contexto | Rendimiento M01 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-block4cm-into-bin-act | 51.668.614 | no disponible | 68 % (136/200) | CC BY 4.0 | Hugging Face |
| Alternativas del leaderboard M01 | no disponible | no disponible | no disponible | no disponible | OpenRoboBench |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 50 demostraciones de una única tarea en simulación, el comportamiento fuera de esa distribución no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la política puede generar trayectorias inválidas ante observaciones fuera de distribución (iluminación, posiciones iniciales o variantes de objeto no vistas).
- Limitaciones de contexto o idioma: no tiene capacidades de lenguaje; la ventana de observación es por paso y no se documenta un contexto extendido.
- Generalización limitada: el modelo está especializado en la tarea `block4cm_into_bin` del entorno `so101_back_sim`; no se aportan evidencias de transferencia a robot real ni a otras misiones.
- Diferencia de comportamiento según ruta de inferencia: `select_action` aplica ensamblado temporal (coeff 0,05) y suaviza el movimiento, mientras que `predict_action_chunk` en un policy server no promedia; los resultados pueden diferir entre ambas rutas.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución obligatoria ("OpenRoboBench baseline (so101_m01_act)"); LeRobot (Apache-2.0) no está incluido en el repositorio y el backbone ResNet-18 original es BSD-3-Clause.
- Caveat de producción: el autor indica explícitamente que el modelo no está optimizado para ganar y debe sustituirse por un modelo propio tras validar la infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openrobobench/so101-block4cm-into-bin-act
- Leaderboard y misión M01: https://openrobobench.org/board/7
- Ejecución de un episodio M01 en local: https://openrobobench.org/data?practice=m01
- Página de envío: https://openrobobench.org/submit
- Guía paso a paso: https://openrobobench.org/guide
- Kit de práctica (simulación): https://openrobobench.org/kits/so101_back_sim.block4cm_into_bin_v2.tar.gz
- Sitio de OpenRoboBench: https://openrobobench.org
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
