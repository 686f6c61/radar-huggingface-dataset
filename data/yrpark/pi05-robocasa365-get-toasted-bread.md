# yrpark/pi05-robocasa365-get-toasted-bread

## Resumen

`yrpark/pi05-robocasa365-get-toasted-bread` es un checkpoint de política robótica basado en pi0.5 (framework openpi), especializado en una única tarea del benchmark RoboCasa365: `GetToastedBread`. Lo publica el usuario yrpark como adaptación mediante LoRA de un modelo `pi05_base`, que combina un backbone de lenguaje Gemma 2B con un experto de acciones de aproximadamente 300 millones de parámetros.

El modelo recibe tres vistas de cámara (agentview-left, eye-in-hand y agentview-right), un vector de estado de 16 dimensiones y una descripción de la tarea en lenguaje natural, y produce acciones de 12 dimensiones del entorno RoboCasa (con relleno hasta 32) con un horizonte de ejecución de 50 pasos. Se entrenó sobre 506 episodios de demostraciones del conjunto `GetToastedBread` (robot PandaOmron, formato LeRobot v2.1) durante 20.000 pasos con batch 64.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación que ilustra el flujo de ajuste fino de pi0.5 para tareas concretas de manipulación robótica en RoboCasa365, útil para reproducir experimentos de imitación visual-motora y comparar configuraciones de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5): backbone Gemma 2B con LoRA + experto de acciones (~300M) |
| Parametros totales | No disponible (repo de 6,3 GB; incluye pesos y assets) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en inglés según la model card) |
| Licencia | No disponible |
| Formato de pesos | Pesos openpi (`19999/params`) con assets de normalización (`19999/assets`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue el diseño pi0.5 de openpi: un modelo de lenguaje Gemma 2B adaptado con LoRA actúa como backbone multimodal que procesa las tres vistas de cámara, el estado de 16 dimensiones y el prompt textual, y un experto de acciones de ~300M parámetros genera las acciones continuas de 12 dimensiones (rellenadas a 32) con horizonte 50. La configuración de entrenamiento se registra como `pi05_robocasa_GetToastedBread` en `src/openpi/training/config.py` del repositorio `tactile_base`.

El ajuste se realizó sobre 506 episodios de demostraciones de la tarea `GetToastedBread` de RoboCasa365 (robot PandaOmron, LeRobot v2.1), durante 20.000 pasos con batch 64, optimizador AdamW con clipping 1.0 y schedule coseno de learning rate de 5e-5 a 5e-6 con 1.000 pasos de warm-up. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni el número total de tokens o composición del dataset más allá de los episodios citados.

## Capacidades

- Generación de acciones robóticas de 12 dimensiones para el entorno RoboCasa a partir de observaciones visuales y estado proprioceptivo.
- Procesamiento multimodal de tres cámaras simultáneas (agentview-left, eye-in-hand, agentview-right).
- Condicionamiento por prompt en lenguaje natural (descripción de la tarea).
- Ejecución de una única tarea: `GetToastedBread` (tostar pan). No se documenta generalización a otras tareas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, visión general fuera del entorno robótico, audio ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de imitación en RoboCasa365: cargar el checkpoint con la configuración `pi05_robocasa_GetToastedBread` de openpi y evaluar la tasa de éxito en la tarea `GetToastedBread` frente a la línea base `pi05_base`.
- Ajuste fino posterior (fine-tuning) como punto de partida: al estar adaptado con LoRA sobre `pi05_base`, puede servir de inicialización para tareas cercanas de manipulación de alimentos en el mismo entorno.
- Estudio de políticas visual-motoras con múltiples cámaras: permite analizar cómo influye la vista eye-in-hand frente a las vistas de agente en tareas de precisión como colocar pan en una tostadora.
- Benchmarking de infraestructura de entrenamiento: el pipeline (20.000 pasos, batch 64, LoRA sobre Gemma 2B + experto de 300M) es un caso reproducible para medir throughput y coste de ajuste de políticas VLA.
- Generación de datos sintéticos de trayectorias: ejecutando la política en simulación se pueden recolectar rollouts para análisis de fallos o para entrenamiento de modelos de recompensa.
- Docencia e investigación en robótica: ejemplo concreto y acotado de cómo se adapta un modelo VLA de propósito general a una tarea específica mediante LoRA y demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa por tamaño (Gemma 2B + experto de ~300M, repo de 6,3 GB), la inferencia en precisión nativa requiere del orden de 8-12 GB de VRAM, pero es una estimación no confirmada por el autor.
- GPU recomendadas: no disponible. Por tamaño del modelo, cabría esperar ejecución en GPUs consumer de gama alta (RTX 3090/4090) y en GPUs de datacenter (A100, H100) para entrenamiento o evaluación a mayor throughput.
- Cabe en GPU consumer: probablemente sí en RTX 3090/4090, aunque no está documentado.
- Opciones de despliegue: openpi (framework del autor), con la configuración `pi05_robocasa_GetToastedBread` en `src/openpi/training/config.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que en general no están orientados a políticas VLA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/pi05-robocasa365-get-toasted-bread` | Gemma 2B + ~300M (experto) | No disponible | `GetToastedBread` (RoboCasa365) | No disponible | Hugging Face (0 descargas, 0 likes) |
| `pi05_base` (openpi) | Gemma 2B + ~300M (experto) | No disponible | Política VLA generalista | No disponible en esta ficha | Repositorio openpi |
| Otras políticas RoboCasa365 (p. ej. pi0, ACT, Diffusion Policy) | No disponible | No disponible | Tareas RoboCasa | No disponible | No disponible en esta búsqueda |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: solo está entrenado para `GetToastedBread`; no se espera que funcione en otras tareas de RoboCasa365 sin reentrenamiento.
- Licencia no especificada: no se indica la licencia del checkpoint, lo que impide confirmar si se permite uso comercial. Además, hereda las condiciones de `pi05_base` y de Gemma 2B, que deben verificarse por separado.
- Sin métricas publicadas: no hay tasas de éxito ni benchmarks que permitan valorar su calidad frente a la línea base.
- Riesgo de sobreajuste a las 506 demostraciones y al entorno de simulación concreto (PandaOmron, LeRobot v2.1); la transferencia a robot real no está documentada.
- Dependencia de prompts en inglés y de la configuración exacta de openpi (`pi05_robocasa_GetToastedBread`) y de los assets de normalización incluidos en `19999/assets`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- No se documentan sesgos, pero al ser un modelo derivado de un LLM (Gemma 2B) y entrenado con datos simulados, puede presentar comportamientos frágiles ante distribuciones de observación distintas a las de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-get-toasted-bread
- Repositorio openpi (framework citado en la model card): no se proporciona URL en la información disponible
- Repositorio `tactile_base` (configuración `pi05_robocasa_GetToastedBread`): no se proporciona URL en la información disponible
- Benchmark RoboCasa365: no se proporciona URL en la información disponible
- Paper de pi0.5: no se proporciona URL en la información disponible
