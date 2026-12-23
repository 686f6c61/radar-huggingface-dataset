# yrpark/pi05-robocasa365-recycle-bottles-by-type

## Resumen

`yrpark/pi05-robocasa365-recycle-bottles-by-type` es un checkpoint de política robótica (vision-language-action, VLA) derivado de pi0.5 mediante la librería openpi, especializado en una única tarea del benchmark RoboCasa365: `RecycleBottlesByType` (reciclar botellas según su tipo). Lo publica el usuario `yrpark` y está pensado para controlar un manipulador PandaOmron en el entorno de simulación RoboCasa con observaciones multi-cámara.

El modelo parte de la inicialización `pi05_base` y aplica LoRA sobre el backbone Gemma 2B junto con un experto de acciones de 300M parámetros. Se ha entrenado con 520 episodios de demostraciones en formato LeRobot v2.1, durante 20.000 pasos con batch 64 y una tasa de aprendizaje coseno de 5e-5 a 5e-6 (con 1.000 pasos de warm-up) y AdamW con clipping 1.0.

Es relevante como ejemplo de adaptación de bajo coste de un VLA generalista a una tarea concreta de manipulación mediante LoRA, y como referencia reproducible para quienes trabajan con RoboCasa365 y openpi. El repositorio ocupa 6,3 GB y contiene los pesos en `19999/params` junto con las estadísticas de normalización en `19999/assets`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (openpi): backbone Gemma 2B con LoRA + experto de acciones de 300M |
| Parametros totales | no disponible (backbone Gemma 2B + experto 300M; LoRA no cuantificado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de horizonte de acción 50) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada textual: prompt con descripción de la tarea) |
| Licencia | no disponible |
| Formato de pesos | pesos openpi (`19999/params` y `19999/assets` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un modelo de visión-lenguaje-acción que combina un backbone Gemma 2B (adaptado con LoRA) con un experto de acciones de 300M parámetros que genera las acciones de control. Las entradas son tres vistas de cámara (`agentview-left` como base, `eye-in-hand` en la muñeca y `agentview-right`), un vector de estado de 16 dimensiones y un prompt textual con la descripción de la tarea. Las salidas son acciones de 12 dimensiones del formato RoboCasa, rellenadas a 32, con un horizonte de 50 pasos.

El entrenamiento se realizó sobre 520 episodios de demostraciones de la tarea compuesta `RecycleBottlesByType` de RoboCasa365 (robot PandaOmron, formato LeRobot v2.1). Se ejecutaron 20.000 pasos con batch 64, optimizador AdamW con clipping 1.0 y schedule coseno de 5e-5 a 5e-6 con 1.000 pasos de warm-up. La configuración asociada es `pi05_robocasa_RecycleBottlesByType` en `src/openpi/training/config.py` del repositorio `tactile_base`. No se detalla en la model card si hubo etapas de RLHF, DPO ni la composición exacta del dataset más allá de los episodios indicados.

## Capacidades

- Control robótico de manipulación para la tarea `RecycleBottlesByType`: clasificar y depositar botellas en el contenedor correspondiente según su tipo.
- Política vision-language-action que consume tres vistas de cámara, estado propioceptivo de 16 dimensiones y un prompt textual de tarea.
- Generación de acciones continuas de 12 dimensiones (formato RoboCasa, rellenadas a 32) con horizonte de 50 pasos.
- Condicionamiento por prompt: la tarea se especifica mediante descripción textual.
- Adaptación LoRA sobre Gemma 2B, lo que permite ajuste específico de tarea con coste reducido.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento simbólico, visión general fuera del entorno RoboCasa ni soporte multilingüe explícito.

## Casos de uso

- Investigación en VLA de manipulación: usar el checkpoint como línea base reproducible para la tarea `RecycleBottlesByType` en RoboCasa365 y comparar variantes de LoRA, datos o hiperparámetros.
- Clasificación y reciclaje simulado de botellas: ejecutar la política en el simulador RoboCasa con un PandaOmron para evaluar tasas de éxito en la tarea compuesta de reciclaje por tipo.
- Aprendizaje por imitación con pocos datos: servir de ejemplo de ajuste de pi0.5 con 520 episodios y LoRA sobre Gemma 2B para tareas específicas de manipulación.
- Evaluación de políticas multi-cámara: estudiar la contribución de las vistas `agentview-left`, `eye-in-hand` y `agentview-right` en el rendimiento de la política.
- Base para transferencia a tareas relacionadas: reutilizar el checkpoint como inicialización para otras tareas de RoboCasa365 con objetos y contenedores similares.
- Docencia y formación en robótica: ilustrar el flujo completo de openpi (configuración, entrenamiento LoRA, normalización de estados y acciones, evaluación en simulación).
- Integración en pipelines de simulación a gran escala: desplegar la política en entornos RoboCasa para generar datos sintéticos o evaluar variantes del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 6,3 GB y el backbone es Gemma 2B más un experto de acciones de 300M, por lo que se espera que quepa en GPUs consumer de gama alta, aunque no se confirma en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada; por tamaño de modelo (Gemma 2B + 300M) es plausible en RTX 3090/4090, pero no está documentado.
- Opciones de despliegue: openpi (configuración `pi05_robocasa_RecycleBottlesByType` en `src/openpi/training/config.py` del repositorio `tactile_base`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencias conceptuales de la misma familia podrían considerarse otros checkpoints de pi0.5 en openpi y políticas VLA para RoboCasa, pero no se aportan cifras que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-robocasa365-recycle-bottles-by-type | Gemma 2B + 300M (LoRA) | no disponible | no disponible | no disponible | Hugging Face (`yrpark`) |
| Otros checkpoints pi0.5 / RoboCasa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de tarea única: entrenado exclusivamente para `RecycleBottlesByType` en RoboCasa365; no se espera generalización a otras tareas sin reentrenamiento.
- Entorno de simulación: diseñado para RoboCasa con robot PandaOmron; no hay evidencia de transferencia a robots reales.
- Licencia no especificada en la model card: es necesario contactar con el autor antes de cualquier uso comercial o redistribución.
- Sin benchmarks publicados: no hay métricas de tasa de éxito que permitan valorar su rendimiento frente a alternativas.
- Dependencia de openpi y de la configuración `pi05_robocasa_RecycleBottlesByType` en `tactile_base`; la reproducibilidad depende de disponer de ese repositorio y de sus dependencias.
- Riesgo de sobreajuste a las 520 demostraciones y al estilo de las vistas de cámara del simulador.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de distribución.
- El prompt de tarea es textual, pero no se detalla el tokenizador ni el rango de variaciones de prompt admitidas.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-recycle-bottles-by-type
- Repositorio openpi (referenciado en la model card): no disponible como URL en la información proporcionada
- Repositorio `tactile_base` (referenciado en la model card): no disponible como URL en la información proporcionada
- RoboCasa / RoboCasa365 (referenciados en la model card): no disponible como URL en la información proporcionada
