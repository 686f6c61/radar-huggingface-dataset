# Physical-AI-G3-2026-Fall/juggling-act-relay

## Resumen

`juggling-act-relay` es una política de control robótico basada en ACT (Action Chunking with Transformers) publicada por el grupo Physical-AI-G3-2026-Fall en el marco del proyecto Juggling Relay Arm (nivel avanzado, asignatura Physical AI, TAICA, otoño 2026). El modelo controla un brazo robótico en simulación MuJoCo para ejecutar un ciclo continuo de lanzar, atrapar y devolver una pelota (toss, catch y tip back), usando una única política para ambas manos.

Se distribuye a través de la librería LeRobot 0.4.4 con 51,6 millones de parámetros y un tamaño de repositorio de 0,2 GB. No es un modelo de lenguaje: es un modelo de robótica (pipeline `robotics`) que consume observaciones visuales y de estado articular y produce acciones de bajo nivel. Su relevancia radica en que demuestra el entrenamiento de una política ACT con datos de demostración y evaluación sistemática en simulación, con métricas de éxito publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): backbone ResNet18, encoder de 4 capas, decoder de 1 capa, chunk_size 25 |
| Parámetros totales | 51.610.255 (51,6 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de robótica; ventana de observación de 3 frames por cámara: ahora, 40 ms y 80 ms atrás) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La política sigue la arquitectura ACT de LeRobot 0.4.4 con los tamaños por defecto: backbone ResNet18 para extracción visual, encoder de 4 capas, decoder de 1 capa y `chunk_size` de 25. Las entradas son dos cámaras a 320 × 240 píxeles, cada una con tres frames en escala de grises apilados en los canales de color (instante actual, hace 40 ms y hace 80 ms), junto con el estado articular del brazo. En inferencia se usa `n_action_steps = 1` (replanificación en cada paso mediante `--replan 1`).

El entrenamiento se realizó durante 20.000 pasos de un plan de 32.000, detenido en torno al paso 23.500 tras seleccionar el mejor checkpoint sobre 30 ejecuciones de selección (27 de 30 exitosas). Se empleó batch 32, optimizador AdamW con learning rate 1e-4 (5e-5 para el backbone), schedule coseno, precisión bfloat16, semilla 1000 y una partición 90/10 de episodios. Los datos provienen del dataset `Physical-AI-G3-2026-Fall/juggling-relay-catch-practice`. El resultado reportado es de 3 ciclos completos en 60 segundos en 24 de 30 ejecuciones con perturbaciones (pushed) y 24 de 30 en condiciones calmas (seeds 10000–10029, intervalo del 95 %: 63–91 %), con 156 de 157 lanzamientos atrapados bajo perturbaciones; el experto scriptado alcanza 30 de 30.

## Capacidades

- Control robótico continuo de un brazo para un ciclo de malabares: lanzar, atrapar y devolver la pelota.
- Una única política controla ambos brazos (toss, catch y tip back).
- Percepción visual a partir de dos cámaras con apilamiento temporal de tres frames en escala de grises.
- Integración con el estado articular del brazo como entrada de observación.
- Replanificación paso a paso (`n_action_steps = 1`) para mayor reactividad ante perturbaciones.
- Evaluación reproducible en simulación MuJoCo mediante el script `juggling.relay_evaluate`.
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Investigación en aprendizaje por imitación robótica: el modelo sirve como referencia reproducible de una política ACT entrenada con demostraciones para una tarea de manipulación dinámica, permitiendo comparar configuraciones de entrenamiento y checkpoints.
- Benchmark de control en simulación MuJoCo: permite evaluar políticas de manipulación con perturbaciones (pushed) y sin ellas (calm) usando seeds fijos (10000–10029), lo que facilita comparaciones estadísticas entre métodos.
- Desarrollo de tareas de malabares y manipulación dinámica: el ciclo lanzar-atrapar-devolver es un caso de estudio para políticas que deben manejar objetos en vuelo con ventanas de reacción cortas.
- Evaluación de robustez frente a perturbaciones: los resultados con pushes (24 de 30) y el conteo de atrapadas (156 de 157) permiten medir la tolerancia de la política a alteraciones externas.
- Base para transferencia sim-to-real: al estar entrenada en MuJoCo con observaciones visuales y estado articular, puede usarse como punto de partida para experimentos de transferencia a hardware físico.
- Docencia y proyectos académicos: el repositorio incluye guía paso a paso y código de evaluación, adecuado para cursos de robótica y aprendizaje por imitación.
- Integración en pipelines de LeRobot: al cargarse con `hf download` y la librería LeRobot 0.4.4, puede incorporarse a flujos de entrenamiento y evaluación existentes del ecosistema.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Ciclos completos en 60 s (con perturbaciones, 30 ejecuciones) | 24 de 30 (intervalo del 95 %: 63–91 %) |
| Ciclos completos en 60 s (sin perturbaciones, 30 ejecuciones) | 24 de 30 |
| Lanzamientos atrapados bajo perturbaciones | 156 de 157 |
| Experto scriptado (referencia) | 30 de 30 |
| Selección de checkpoint | 27 de 30 ejecuciones de selección |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo de robótica y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros y pesos en safetensors (repositorio de 0,2 GB), la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (51,6 M de parámetros); no se especifican modelos concretos.
- Opciones de despliegue: LeRobot 0.4.4 con el código del proyecto (rama `stage3-relay`), simulación MuJoCo y el script `juggling.relay_evaluate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / observación | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| juggling-act-relay (este modelo) | 51,6 M | 2 cámaras 320×240 con 3 frames apilados + estado articular | 24/30 ciclos (pushed y calm); 156/157 atrapadas | No disponible | Hugging Face (LeRobot) |
| ACT por defecto de LeRobot 0.4.4 | Configuración base (ResNet18, 4 capas encoder, 1 capa decoder, chunk_size 25) | Depende de la tarea | No disponible | No disponible | Librería LeRobot |
| Experto scriptado del proyecto | No aplica (control scriptado) | Simulación MuJoCo | 30/30 | No disponible | Repositorio del proyecto |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en simulación MuJoCo; no hay evidencia de transferencia a hardware físico.
- Requiere el código del proyecto (rama `stage3-relay`) y las imágenes apiladas que renderiza la simulación; no funciona de forma autónoma fuera de ese entorno.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- El rendimiento no es perfecto: 24 de 30 ciclos en ambos escenarios, frente a 30 de 30 del experto scriptado; existe un margen de fallo del 6–37 % según el intervalo de confianza.
- Depende de seeds y condiciones de evaluación concretas (seeds 10000–10029); el comportamiento fuera de ese rango no está caracterizado.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingües.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de idioma por no aplicar a este tipo de modelo.
- El checkpoint se detuvo en torno al paso 23.500 de un plan de 32.000, por lo que no representa el entrenamiento completo previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Physical-AI-G3-2026-Fall/juggling-act-relay
- Dataset de entrenamiento: https://huggingface.co/datasets/Physical-AI-G3-2026-Fall/juggling-relay-catch-practice
- Repositorio del proyecto: https://github.com/Hemlock-white/Juggling-Relay-Arm (rama `stage3-relay`, archivo `docs/juggling_relay.md`)
