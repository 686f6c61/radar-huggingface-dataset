# Physical-AI-G3-2026-Fall/juggling-act-catch

## Resumen

Juggling-act-catch es una política robótica basada en ACT (Action Chunking Transformer) entrenada para atrapar una pelota lanzada al aire con una taza sujetada por un brazo robótico izquierdo. Forma parte del proyecto Juggling Relay Arm, desarrollado por el grupo Physical-AI-G3-2026-Fall en el marco del programa Physical AI (TAICA, otoño 2026), y se distribuye a través de Hugging Face con la librería LeRobot.

El modelo resuelve una tarea de control visuomotor de precisión: a partir de dos cámaras a 320 × 240 píxeles y el estado articular, predice secuencias de acciones (chunks de 25 pasos) que permiten interceptar una pelota en vuelo. Con 51,6 millones de parámetros, un backbone ResNet18 y un transformer encoder-decoder ligero, es un ejemplo compacto de imitación de políticas para manipulación dinámica.

Su relevancia radica en el rendimiento reportado: 97 de 100 lanzamientos de evaluación atrapados (intervalo del 95 %: 92-99 %), frente a 100 del experto programado y 28 de una taza estática. Es un caso de estudio útil para evaluar ACT en tareas de control rápido con planificación cada 0,1 s.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer): backbone ResNet18, encoder de 4 capas, decoder de 1 capa |
| Parámetros totales | 51.593.863 (51,6 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control con chunk_size 25 y 3 frames apilados) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

La política sigue la arquitectura ACT de LeRobot 0.4.4 con los tamaños por defecto: backbone ResNet18 para extracción visual, un encoder transformer de 4 capas y un decoder de 1 capa que genera chunks de 25 acciones. La entrada combina dos cámaras a 320 × 240 píxeles, cada una con tres fotogramas en escala de grises apilados en los canales de color (instante actual, hace 40 ms y hace 80 ms), junto con el estado articular del brazo. En inferencia se usa `n_action_steps = 5`, lo que implica replanificar cada 0,1 s.

El entrenamiento se realizó durante 16.000 de 20.000 pasos, seleccionados mediante 50 lanzamientos de validación independientes (46 de 50 atrapados). Se usó batch 32, AdamW con lr 1e-4 (5e-5 para el backbone), schedule coseno, precisión bfloat16, semilla 1000 y una partición 90/10 de episodios. Los datos provienen del dataset `Physical-AI-G3-2026-Fall/juggling-catch-round1`.

## Capacidades

- Control visuomotor de precisión: intercepción de una pelota en vuelo con una taza mediante un brazo robótico.
- Predicción de chunks de acciones (25 pasos) con replanificación cada 0,1 s.
- Fusión de información temporal mediante apilado de 3 fotogramas (0, 40 y 80 ms) en dos cámaras.
- Condicionamiento en estado articular del brazo.
- Inferencia en simulación MuJoCo a través del código del proyecto.
- No soporta generación de texto, tool calling, agentes, multilingüismo ni capacidades multimodales fuera del par de cámaras y el estado articular.

## Casos de uso

- Investigación en imitación de políticas: reproducir el experimento de ACT en una tarea dinámica de captura y comparar con el experto programado (100/100) y la línea base estática (28/100).
- Benchmark de control visuomotor rápido: usar la métrica de 97/100 atrapados como referencia para evaluar variantes de ACT, cambios de backbone o estrategias de chunking.
- Desarrollo de manipuladores con objetos en movimiento: servir de punto de partida para tareas de recepción, lanzamiento o relay entre brazos en robótica de laboratorio.
- Validación de pipelines LeRobot: probar el flujo de descarga, carga de checkpoints y evaluación con `juggling.evaluate` en entornos simulados.
- Docencia en robótica basada en aprendizaje: ejemplo completo y reproducible de entrenamiento de una política ACT con dataset propio y métricas de selección.
- Estudio de robustez temporal: analizar el efecto de `n_action_steps` y del apilado de fotogramas en la tasa de captura mediante reevaluaciones controladas.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tasa de captura en evaluación (100 lanzamientos, semillas 10000-10099) | 97/100 (intervalo del 95 %: 92-99 %) |
| Tasa de captura en selección (50 lanzamientos) | 46/50 |
| Experto programado (referencia) | 100/100 |
| Taza estática (línea base) | 28/100 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en bfloat16 y el repo de 0,2 GB, la huella es reducida y cabe en GPUs de consumo.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cualquier GPU con unos pocos GB de VRAM es suficiente, aunque no se especifica hardware de referencia.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: LeRobot 0.4.4 con el código del proyecto (rama `stage1-catch`) y simulación MuJoCo; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles; se indica replanificación cada 0,1 s con `n_action_steps = 5`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juggling-act-catch (ACT) | 51,6 M | Captura de pelota con taza, 2 cámaras 320×240 | 97/100 capturas | no disponible | Hugging Face (LeRobot) |
| Experto programado del proyecto | no aplica | Misma tarea | 100/100 | no disponible | Código del proyecto |
| Taza estática (línea base) | no aplica | Misma tarea | 28/100 | no disponible | Código del proyecto |

No se dispone de comparativas con otras políticas ACT públicas de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- Dependencia del código del proyecto: la política espera las imágenes apiladas que renderiza la simulación del proyecto; debe ejecutarse con la rama `stage1-catch`.
- Entrenada exclusivamente en simulación (MuJoCo); no hay evidencia de transferencia a hardware real.
- Tarea muy específica: solo captura con el brazo izquierdo y una taza; no generaliza a otras tareas sin reentrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Riesgo de sobreajuste a las condiciones de lanzamiento del dataset; el intervalo de confianza (92-99 %) indica variabilidad en la tasa de captura.
- Sin datos de sesgos, idiomas ni cuantizaciones; no aplica como modelo de lenguaje.
- El checkpoint corresponde a 16.000 de 20.000 pasos; no se documenta el rendimiento del modelo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Physical-AI-G3-2026-Fall/juggling-act-catch
- Dataset de entrenamiento: https://huggingface.co/datasets/Physical-AI-G3-2026-Fall/juggling-catch-round1
- Repositorio de código: https://github.com/Hemlock-white/Juggling-Relay-Arm (rama `stage1-catch`, archivo `docs/juggling_relay.md`)
