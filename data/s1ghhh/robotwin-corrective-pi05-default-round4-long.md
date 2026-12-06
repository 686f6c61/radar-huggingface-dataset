# s1ghhh/robotwin-corrective-pi05-default-round4-long

## Resumen

robotwin-corrective-pi05-default-round4-long es un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario s1ghhh en Hugging Face. Se trata de un ajuste fino de π0.5 (pi05), la política VLA de Physical Intelligence, empaquetado en formato LeRobot y entrenado sobre 10 tareas del simulador RoboTwin 2.0. El modelo no genera texto conversacional: recibe observaciones visuales y estado del robot y produce acciones motrices, por lo que su pipeline declarado es `robotics`.

El checkpoint corresponde a la ronda 4 de una cadena de entrenamiento denominada "default-demo chain". Parte de `default-round3-long` y se entrena con 500 demostraciones nuevas de escena limpia (50 por tarea, con semillas nuevas) más las 500 demostraciones oficiales clean_50 de RoboTwin 2.0 (50 por tarea), con muestreo plano, batch global de 32 y 6000 pasos. El autor indica que el test de lista fija se detuvo antes de tiempo porque el proyecto se pausó, de modo que no se publican cifras de evaluación.

El modelo tiene 4.143.404.816 parámetros (aproximadamente 4,14 mil millones) según los pesos en safetensors, y el repositorio ocupa 9,4 GB. Es relevante como artefacto reproducible de investigación en manipulación robótica simulada, aunque su estado es claramente intermedio: cero descargas, cero likes, sin licencia declarada y sin métricas de éxito publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (pi05), política visión-lenguaje-acción; detalles internos no disponibles |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robótica; el componente de lenguaje deriva de PaliGemma) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de π0.5, una política VLA que combina un backbone de visión-lenguaje con un cabezal de acciones. La model card no detalla la arquitectura interna (número de capas, mecanismo de atención, esquema de flow matching o discretización de acciones); solo indica que los pesos están "as trained" en formato LeRobot. El preprocesador de política referencia el tokenizador `google/paligemma-3b-pt-224`, lo que confirma que el componente lingüístico-visual se apoya en PaliGemma de 3B con resolución de entrada 224 px.

El entrenamiento se realizó sobre 10 tareas de RoboTwin 2.0 con un total de 1000 demostraciones: 500 nuevas de escena limpia (50 por tarea, semillas nuevas) y 500 oficiales clean_50 (50 por tarea). Se usó muestreo plano, batch global de 32 y 6000 pasos, partiendo del checkpoint `default-round3-long`. No se documenta el uso de RLHF, DPO ni ninguna fase de alineación; es aprendizaje por imitación supervisado sobre demostraciones. El autor modificó los JSON del checkpoint para anular `pretrained_path` en `config.json` y sustituir `tokenizer_name` por el id del hub, y no incluyó `train_config.json`.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones a partir de observaciones visuales y estado del robot para 10 tareas concretas de RoboTwin 2.0.
- Percepción visual: procesa imágenes a 224 px mediante el backbone PaliGemma.
- Condicionamiento por instrucción en lenguaje natural: al heredar la pila de π0.5, acepta descripciones de tarea como entrada (comportamiento esperado, no verificado en esta ficha).
- Ejecución en simulación: diseñado y entrenado para el simulador RoboTwin 2.0, no para un robot físico concreto.
- Integración con LeRobot: cargable mediante la librería `lerobot` con su pipeline de políticas.
- No dispone de tool calling, function calling, razonamiento multi-paso explícito, modo thinking, audio ni generación de texto libre documentados.

## Casos de uso

- Reproducción de experimentos en RoboTwin 2.0: cargar el checkpoint con LeRobot y evaluar las 10 tareas entrenadas para comparar con `default-round3-long` y otras rondas de la cadena.
- Punto de partida para ajuste fino adicional: al ser una ronda intermedia de una cadena, sirve como inicialización para nuevas rondas con más demostraciones o escenas distintas.
- Estudio de curvas de aprendizaje en VLA: comparar rondas 1 a 4 de la cadena permite analizar el efecto del volumen de datos (500 frente a 1000 demostraciones) en tareas de manipulación.
- Investigación en sim-to-real: usar el modelo como baseline simulado antes de transferir políticas a un robot físico, aunque no hay evidencia publicada de transferencia.
- Docencia y divulgación: ejemplo práctico de pipeline completo LeRobot con un VLA de 4B parámetros para quienes aprenden robótica basada en aprendizaje.
- Auditoría de artefactos de investigación: analizar cómo se publican checkpoints intermedios (rutas locales sustituidas, configuración de entrenamiento omitida) y qué metadatos faltan para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el test de lista fija se detuvo antes de tiempo por la pausa del proyecto y que no se ofrecen cifras de test.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB solo para pesos (4,14B parámetros), más memoria para activaciones y buffers de imagen; en la práctica, 12-16 GB es un mínimo razonable.
- GPU recomendadas: A100, H100 o L40S para evaluación por lotes en simulación; RTX 4090 (24 GB) para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y potencialmente en GPUs de 16 GB con cuantización, aunque no se documentan recetas de cuantización para este checkpoint.
- Despliegue: la vía prevista es la librería `lerobot` con su pipeline de políticas; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no están orientados a políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-default-round4-long | 4,14B | no disponible | VLA para 10 tareas RoboTwin 2.0 | no disponible | Hugging Face (0 descargas) |
| π0.5 original (Physical Intelligence) | no disponible en esta ficha | no disponible | VLA generalista | no disponible en esta ficha | Referencia de la que deriva este ajuste |
| Otras rondas de la cadena default-demo (round1-3) | 4,14B (presumiblemente) | no disponible | VLA para las mismas 10 tareas | no disponible | Mismo autor en Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes, por lo que la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Sin métricas de evaluación: el autor confirma que el test se detuvo antes de tiempo; no hay evidencia de tasa de éxito en ninguna tarea.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribución; hay que contactar con el autor antes de cualquier uso productivo.
- Sesgos desconocidos: al entrenarse solo con demostraciones de escena limpia de RoboTwin 2.0, el modelo probablemente falla ante iluminación, oclusiones o disposiciones de objetos no vistas; no se documenta ninguna evaluación de robustez.
- Riesgo de sobreajuste a las 10 tareas: no es un modelo generalista; fuera de esas tareas no hay garantía de comportamiento sensato.
- Solo simulación: no hay evidencia de transferencia a robots físicos ni de calibración con hardware real.
- Reproducibilidad limitada: `train_config.json` no está incluido y se anularon rutas de preentrenamiento en los JSON, lo que dificulta reconstruir el entrenamiento exacto.
- Artefacto de investigación con nula tracción (0 descargas, 0 likes): no ha sido validado por la comunidad.
- El componente de lenguaje hereda los sesgos de PaliGemma; no se ha realizado ninguna fase de alineación específica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-default-round4-long
- Librería LeRobot: https://github.com/huggingface/lerobot
- Tokenizador referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- Simulador RoboTwin 2.0: no disponible en la información proporcionada
- π0.5 de Physical Intelligence: no disponible en la información proporcionada
