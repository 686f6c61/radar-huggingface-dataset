# zchn/smolvla_green_grip_PG81

## Resumen

PG81 es una política de control robótico (visuomotor policy) construida sobre SmolVLA, el modelo de visión-lenguaje-acción de LeRobot para robótica de bajo coste. La desarrolla el usuario zchn y está afinada específicamente para una tarea concreta: que un brazo SO-101 agarre una caja verde. Forma parte de un proyecto de "face loop" en el que el brazo construye caras tipo emoji usando dos cajas verdes como ojos y una barra como boca; PG81 se encarga únicamente de los agarres, mientras que otros scripts gestionan los transportes y las colocaciones.

El modelo parte de `lerobot/smolvla_base` y se ha afinado durante 2.000 pasos sobre 360 episodios de agarre, combinando datos reales del brazo con datos sintéticos generados en un gemelo MuJoCo. Con 450 millones de parámetros, es un checkpoint de investigación ligero, pensado para ejecutarse junto a LeRobot 0.6.2 sobre un único brazo SO-101 con su cámara frontal y su cámara de muñeca.

Es relevante como ejemplo de flujo de trabajo completo de robótica open source: dataset publicado, fine-tuning reproducible en hardware de consumo (se entrenó en un Mac con MPS), evaluación A/B contra un checkpoint anterior y licencia Apache 2.0. No es un modelo de propósito general, sino una política especializada y frágil fuera de su montaje.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción, VLA) sobre transformer; política tipo `smolvla` en LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (la tarea se especifica con texto en inglés: "grip the green box") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA es una política visuomotora que combina un codificador visual con un modelo de lenguaje pequeño y un cabezal de acciones que predice secuencias de acciones (action chunks). En este checkpoint, la entrada son dos cámaras (`observation.images.front` fija y `observation.images.handeye` en la muñeca) a resolución 480 x 640, más un vector de estado de 24 valores (posiciones, cargas, corrientes y velocidades de las 6 articulaciones). La salida son chunks de acciones, cada una con 6 objetivos articulares.

El entrenamiento parte de `lerobot/smolvla_base` a través de una cadena de fine-tunes: PG52 (paso 20.000, entrenado 6.000 pasos más sobre 434 episodios reales), luego PG67 (paso 6.000, no publicado) y finalmente PG81, con 2.000 pasos adicionales sobre 360 episodios de agarre del dataset DG41 (primeros 827 episodios de DG44). Se usó batch 4 y tasa de aprendizaje 1e-5 en un Mac con MPS. Los episodios mezclan agarres reales y agarres en un gemelo MuJoCo del brazo, una forma de aumento de datos (sim-to-real) que, según el autor, mejora el éxito frente a entrenar solo con datos reales. La política arranca desde una posición de "inicio de descenso" sobre la pieza, a la que llega un planificador externo.

## Capacidades

- Generación de acciones de control para un brazo SO-101: chunks de 6 objetivos articulares por paso.
- Percepción visual multimodal con dos cámaras (frontal y de muñeca) a 480 x 640.
- Condicionamiento por instrucción en lenguaje natural (la tarea "grip the green box").
- Integración de estado propioceptivo de 24 valores (posición, carga, corriente y velocidad de las 6 articulaciones).
- Ejecución de una única habilidad: agarre de una caja verde en una mesa concreta.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras modalidades (audio, vídeo general).
- Capacidades multilingües: no aplicables; el condicionamiento textual es en inglés y para una sola frase de tarea.

## Casos de uso

- Automatización de picking en un banco de laboratorio: PG81 puede agarrar una caja verde colocada en posiciones conocidas de la mesa, integrándose en un pipeline de LeRobot que mueve el brazo al punto de descenso antes de cada agarre.
- Componente de un sistema mayor de manipulación: en el proyecto "face loop" el modelo actúa como "política de ojos", encargándose solo de los agarres mientras scripts externos hacen los transportes y las colocaciones; es un ejemplo de descomposición de tareas en políticas especializadas.
- Investigación en sim-to-real: sirve como referencia para reproducir el efecto de mezclar datos reales con datos de un gemelo MuJoCo, comparando el éxito de PG81 (14/22) frente a PG75 entrenado solo con datos reales (7/21).
- Docencia y prototipado de VLA: con 450 M de parámetros y entrenamiento en un Mac, es un caso asequible para aprender el ciclo completo dataset → fine-tuning → evaluación en un brazo SO-101.
- Benchmark interno de checkpoints: la cadena PG52 → PG67 → PG81 permite evaluar el efecto de fine-tunes sucesivos con pruebas A/B sobre el brazo real.
- Reproducción de experimentos: el dataset DG44 y el `train_config.json` permiten reentrenar o auditar el proceso con la misma configuración (batch 4, lr 1e-5).

## Benchmarks y rendimiento

| Prueba | PG81 | PG75 (referencia, solo datos reales) |
|---|---|---|
| Levantar la caja en el brazo real (prueba A/B E452, 12-04-2026) | 14 de 22 intentos válidos | 7 de 21 intentos válidos |
| Construcción de caras con dos ojos (12-09-2026) | 6 de 12 caras completadas | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors (repo de 1,2 GB) cabe holgadamente en GPUs de consumo de 8 GB o menos.
- GPU recomendadas: cualquier GPU con soporte para PyTorch y LeRobot; el entrenamiento se realizó en un Mac con MPS, lo que indica que no requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores; no confirmado por el autor.
- Opciones de despliegue: LeRobot 0.6.2 con la política `smolvla`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG81 (este) | 450 M | no disponible | Agarre de caja verde con SO-101 | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | no disponible | VLA base para fine-tuning | no disponible en la información | Hugging Face |
| PG75 | no disponible | no disponible | Agarre, entrenado solo con datos reales | no disponible | no publicado (referencia interna) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no está probado para seguridad.
- Funciona solo en el montaje para el que fue entrenado: un brazo SO-101 concreto, sus cámaras y su mesa.
- Requiere un planificador externo que coloque el brazo en la posición de inicio de descenso; no gestiona la aproximación por sí mismo.
- Ejecuta una única habilidad (agarre de caja verde) y solo entiende la instrucción "grip the green box".
- Tasa de éxito limitada: 14 de 22 intentos en la prueba A/B, y 6 de 12 caras completadas en el bucle real.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de acciones erróneas o agarres fallidos ante cambios de iluminación, posición u objetos.
- Sesgos conocidos: no documentados; el modelo está sesgado hacia la distribución visual y física de los datos de entrenamiento (caja verde, mesa concreta).
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación de seguridad desaconseja su uso en producción sin evaluación propia.
- Idiomas: el condicionamiento textual está en inglés y limitado a una frase; no hay soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zchn/smolvla_green_grip_PG81
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/zchn/so101_green_grip_DG44
- LeRobot (librería): no disponible en la información proporcionada
