# yrpark/pi05-robocasa365-cutting-tool-selection

## Resumen

`yrpark/pi05-robocasa365-cutting-tool-selection` es un modelo de política robótica (visión-lenguaje-acción) derivado de pi0.5 (openpi), ajustado mediante LoRA sobre Gemma 2B y un experto de acciones de 300M de parámetros. Lo publica el usuario `yrpark` como un checkpoint de tarea única para el entorno de simulación RoboCasa365, concretamente para la tarea compuesta `CuttingToolSelection` con el robot PandaOmron.

El modelo resuelve el problema de seleccionar y manipular la herramienta de corte adecuada a partir de observaciones visuales multi-cámara (agentview-left, eye-in-hand y agentview-right), un estado de 16 dimensiones y un prompt de descripción de tarea, produciendo acciones de 12 dimensiones (rellenadas a 32) con un horizonte de 50 pasos. Se entrenó durante 20.000 pasos con batch 64, learning rate coseno de 5e-5 a 5e-6, AdamW con clip 1.0 sobre 501 episodios en formato LeRobot v2.1.

Es relevante como ejemplo de adaptación eficiente (LoRA) de un modelo fundacional de robótica a tareas concretas de manipulación, y como referencia reproducible dentro del ecosistema openpi/RoboCasa365. El repositorio ocupa 6,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje-acción (VLA) pi0.5: backbone Gemma 2B con LoRA + experto de acciones de 300M |
| Parametros totales | No disponible (backbone Gemma 2B + 300M action expert; LoRA añade parámetros adaptadores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint openpi (`19999/params` + `19999/assets` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un backbone de lenguaje Gemma 2B adaptado con LoRA que procesa las observaciones visuales de tres cámaras (agentview-left como cámara base, eye-in-hand en la muñeca y agentview-right) junto con un estado proprioceptivo de 16 dimensiones y un prompt textual de descripción de tarea. Un experto de acciones de 300M de parámetros genera las acciones de control. La salida es una acción de 12 dimensiones del entorno RoboCasa, rellenada a 32, con un horizonte de predicción de 50 pasos.

El ajuste se realizó sobre 501 episodios de demostraciones de la tarea compuesta `CuttingToolSelection` de RoboCasa365 (robot PandaOmron, formato LeRobot v2.1), partiendo de la inicialización `pi05_base`. El entrenamiento consistió en 20.000 pasos con batch de 64, learning rate coseno de 5e-5 a 5e-6 con 1.000 pasos de warm-up, optimizador AdamW con clip de gradiente 1.0. La configuración se registra como `pi05_robocasa_CuttingToolSelection` en `tactile_base` (`src/openpi/training/config.py`). No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de acciones robóticas de 12 dimensiones (rellenadas a 32) para el entorno RoboCasa con horizonte de 50 pasos.
- Percepción visual multi-cámara: tres vistas simultáneas (base, muñeca y lateral derecha).
- Condicionamiento por prompt textual de descripción de tarea.
- Integración de estado proprioceptivo de 16 dimensiones.
- Ejecución de una tarea compuesta específica: selección de herramienta de corte (`CuttingToolSelection`).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, matemáticas, visión general fuera del entorno robótico, ni capacidades multilingües.

## Casos de uso

- Investigación en manipulación robótica simulada: reproducir el checkpoint como línea base para la tarea `CuttingToolSelection` en RoboCasa365 y comparar variantes de ajuste (LoRA frente a fine-tuning completo) bajo el mismo protocolo de 501 episodios y 20.000 pasos.
- Evaluación de políticas VLA multi-cámara: usar el modelo para medir el impacto de combinar tres vistas (base, muñeca y lateral) frente a configuraciones de una o dos cámaras en tareas de selección de herramientas.
- Desarrollo de pipelines de entrenamiento con openpi: servir como ejemplo funcional de configuración `pi05_robocasa_CuttingToolSelection` en `tactile_base`, útil para validar el flujo de datos LeRobot v2.1 y la normalización de acciones.
- Benchmarking de adaptación eficiente: comparar el rendimiento de LoRA sobre Gemma 2B + experto de 300M con alternativas de ajuste completo en tareas compuestas de RoboCasa365.
- Generación de datos sintéticos de demostración: ejecutar la política en el simulador para producir trayectorias adicionales que amplíen el conjunto de 501 episodios de entrenamiento.
- Estudio de transferencia entre tareas: partir de este checkpoint ajustado en `CuttingToolSelection` para medir cuánto ayuda el preentrenamiento específico de tarea al adaptar a otras tareas compuestas del mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, el repositorio ocupa 6,3 GB en disco (checkpoint completo con parámetros y estadísticas de normalización); la inferencia en precisión completa requeriría al menos esa cantidad de memoria más los buffers de activación y las tres cámaras de entrada.
- GPU recomendadas: no disponible. Por el tamaño del backbone (Gemma 2B) y el experto de acciones (300M), cabría esperar ejecución viable en GPU de gama alta de consumo, pero no hay datos confirmados.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el checkpoint está en formato openpi (`19999/params` + `19999/assets`), por lo que el despliegue natural es mediante el stack openpi y su configuración `pi05_robocasa_CuttingToolSelection`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/pi05-robocasa365-cutting-tool-selection` | Gemma 2B + 300M action expert (LoRA) | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| `pi05_base` (openpi) | Gemma 2B + 300M action expert | No disponible | No disponible | No disponible | Referenciado como inicialización |
| Otros checkpoints RoboCasa365 de pi0.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: está ajustado exclusivamente para `CuttingToolSelection` en RoboCasa365 con robot PandaOmron; no se espera generalización a otras tareas sin reentrenamiento.
- Entrenado en simulación: no hay evidencia de transferencia a robots físicos ni de robustez ante variaciones de iluminación, cámara o dinámica del mundo real.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia de openpi, Gemma 2B y RoboCasa365 antes de cualquier despliegue.
- Sin benchmarks publicados: no hay métricas de éxito de tarea, por lo que no se puede evaluar su rendimiento frente a alternativas.
- Dataset pequeño (501 episodios): riesgo de sobreajuste a las condiciones específicas de las demostraciones.
- Idiomas no especificados: el prompt textual de tarea se asume en inglés por el contexto del entorno, pero no está documentado.
- Riesgo de alucinación en el sentido de acciones fuera de distribución: como política robótica, puede generar trayectorias no válidas ante observaciones no vistas durante el entrenamiento.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-cutting-tool-selection
- openpi (stack de referencia citado en la model card): no se proporciona URL en la información disponible.
- RoboCasa365 (entorno de entrenamiento citado): no se proporciona URL en la información disponible.
