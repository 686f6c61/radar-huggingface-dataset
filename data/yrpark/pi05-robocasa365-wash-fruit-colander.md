# yrpark/pi05-robocasa365-wash-fruit-colander

## Resumen

`pi05-robocasa365-wash-fruit-colander` es un checkpoint de política robótica publicado por el usuario yrpark sobre el repositorio `openpi` de Physical Intelligence. Se trata de una especialización single-task de pi0.5 (es decir, pi-0.5), inicializada desde `pi05_base` y ajustada mediante LoRA sobre un backbone Gemma 2B junto con un action expert de 300M de parámetros, para ejecutar la tarea `WashFruitColander` del benchmark RoboCasa365 con un robot PandaOmron.

La política consume tres vistas de cámara (agentview-left como vista base, eye-in-hand de muñeca y agentview-right), un vector de estado de 16 dimensiones y un prompt de texto con la descripción de la tarea, y produce acciones de 12 dimensiones propias de RoboCasa (empaquetadas a 32) con un horizonte de 50 pasos. El entrenamiento utilizó 507 episodios en formato LeRobot v2.1 durante 20.000 pasos con batch 64.

Es relevante porque muestra el patrón actual de adaptación eficiente por LoRA de modelos visión-lenguaje-acción (VLA) preentrenados a tareas concretas de manipulación, reduciendo el coste frente a entrenar una política desde cero. El repositorio ocupa 6,3 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política VLA pi0.5 (openpi): backbone Gemma 2B con adaptadores LoRA + action expert de 300M parámetros |
| Parámetros totales | No disponible (backbone Gemma 2B + 300M del action expert; el número exacto con LoRA no se detalla) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoints `params` de openpi; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | No disponibles (el prompt de entrada es texto; el idioma no se especifica) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint propietario de openpi: `19999/params` y `19999/assets` (estadísticas de normalización); repo de 6,3 GB |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño pi0.5 de openpi: un modelo visión-lenguaje Gemma 2B que actúa como backbone y un action expert separado de 300M de parámetros que genera las acciones. En este checkpoint el ajuste se realizó con LoRA sobre el backbone, congelando el resto, lo que constituye una adaptación de bajo coste sobre el modelo base `pi05_base`. La observación combina tres flujos de imagen (agentview-left, eye-in-hand y agentview-right) con un vector de estado de 16 dimensiones, y el prompt textual describe la tarea.

El entrenamiento se llevó a cabo sobre las demostraciones target/composite de `WashFruitColander` del benchmark RoboCasa365, en plataforma PandaOmron, con 507 episodios en formato LeRobot v2.1. Se ejecutaron 20.000 pasos con batch 64, optimizador AdamW con clipping 1.0 y una planificación coseno de learning rate de 5e-5 a 5e-6 con 1.000 pasos de warm-up. No se documentan datos de pretraining adicionales, composición del dataset más allá de los episodios citados, ni fases de RLHF o DPO.

## Capacidades

- Control robótico de manipulación en una única tarea: ejecutar la secuencia `WashFruitColander` (lavado de fruta en escurridor) con el robot PandaOmron.
- Fusión multimodal de tres cámaras (vista lateral izquierda, muñeca eye-in-hand y vista lateral derecha) más estado propioceptivo de 16 dimensiones.
- Condicionamiento por prompt de texto con la descripción de la tarea.
- Generación de acciones continuas de 12 dimensiones (empaquetadas a 32) con horizonte de 50 pasos.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes autónomos, visión general fuera del control robótico, audio ni modo think.

## Casos de uso

- Investigación en manipulación robótica: reproducción del experimento `WashFruitColander` en RoboCasa365 como línea base single-task para comparar políticas VLA.
- Evaluación de adaptación por LoRA: usar el checkpoint como ejemplo de ajuste de bajo rango sobre pi0.5 y medir la brecha con respecto a un ajuste completo.
- Integración en pipelines de simulación RoboCasa con el robot PandaOmron, cargando el checkpoint `19999/params` y las estadísticas normalizadas de `19999/assets`.
- Benchmarking de políticas VLA: comparar esta política especializada frente a políticas generalistas en la misma tarea del benchmark RoboCasa365.
- Transferencia de tarea: punto de partida para adaptar la política a tareas análogas de lavado o manipulación de objetos en escurridores mediante nuevos episodios.
- Reproducibilidad académica: validar la configuración `pi05_robocasa_WashFruitColander` del archivo `src/openpi/training/config.py` de tactile_base.
- Depuración de sistemas de observación multimodal: análisis de la contribución de cada cámara (eye-in-hand frente a vistas laterales) y del estado de 16 dimensiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe la configuración de entrenamiento, pero no reporta tasas de éxito, recompensas medias ni métricas de RoboCasa365.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repo de 6,3 GB sugiere pesos en precisión completa o mixta, y el backbone Gemma 2B más el action expert de 300M son inferiores a 4.000 millones de parámetros.
- GPU recomendadas: no documentadas. Por tamaño del backbone (Gemma 2B + 300M), cabría en GPU consumer de 16 GB o más, aunque no hay datos confirmados.
- Opciones de despliegue: el ecosistema `openpi` (checkpoints `params` y `assets`); no se documentan soportes de vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `yrpark/pi05-robocasa365-wash-fruit-colander` | pi0.5 con LoRA (Gemma 2B + 300M) | WashFruitColander (RoboCasa365) | No disponible | Hugging Face |
| `pi05_base` (openpi) | pi0.5 (Gemma 2B + 300M) | Política generalista VLA | No disponible en la información | openpi |
| Otros checkpoints RoboCasa365 de openpi | No disponible | Otras tareas de RoboCasa365 | No disponible | No disponible |

No se dispone de resultados comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una política single-task: no se documenta generalización a otras tareas distintas de `WashFruitColander`.
- Licencia no especificada: antes de uso comercial es necesario verificar la licencia del repositorio y la del modelo base `pi05_base` de openpi.
- No hay métricas de éxito ni de robustez publicadas, por lo que no se conoce su fiabilidad real.
- Dependiente de la observación exacta esperada: tres cámaras específicas, vector de estado de 16 dimensiones y prompt de texto con la descripción de la tarea.
- Al ser un LoRA sobre el modelo base, puede heredar sesgos y errores de pi0.5 y de los datos de demostración (507 episodios), con riesgo de sobreajuste al entorno de recogida.
- Sin soporte documentado de cuantización ni de despliegue en runtimes estándar de llm, lo que complica la producción fuera de openpi.
- El repositorio no presenta descargas ni likes y fue creado y actualizado el mismo día, lo que limita la validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-wash-fruit-colander
- Repositorio openpi (referenciado en la model card): no disponible
- Benchmark RoboCasa365: no disponible
- Paper de pi0.5: no disponible
