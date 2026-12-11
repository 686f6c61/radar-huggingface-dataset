# qj-robots/PoliWAM-preview-v0

## Resumen

PoliWAM-preview-v0 es un modelo de política robótica (world-action model) desarrollado por qj-robots que parte del modelo generativo de vídeo Wan2.2-TI2V-5B de Alibaba. El modelo predice secuencias continuas de acciones de manipulación a partir de observaciones multi-cámara recientes, una instrucción en lenguaje natural y el estado del robot. En lugar de entrenar una política desde cero, aprovecha el espacio latente de vídeo de Wan para anticipar la evolución futura de la escena y decodifica las acciones directamente desde las características espacio-temporales del DiT.

La arquitectura combina un backbone DiT de Wan congelado (con adaptadores LoRA de rango 16) y una cabeza de acción ligera de unos 10,8 millones de parámetros, que representa aproximadamente el 0,22% del total del modelo. El modelo completo tiene 11.396.182.243 parámetros (11,4 mil millones) en formato BF16 con los LoRA ya fusionados, y ocupa 22,8 GB en el repositorio. Está pensado para el benchmark de manipulación LIBERO y se distribuye como vista previa (preview-v0).

Es relevante porque ejemplifica una línea de investigación emergente: reutilizar modelos generativos de vídeo como world models para control robótico, con un coste de adaptación muy bajo (solo se entrena la cabeza de acción y los LoRA). El modelo alcanza un 74,8% de éxito en la evaluación cerrada de LIBERO-Goal (374/500), lo que lo sitúa como una referencia interesante para investigar políticas basadas en modelos de mundo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de Wan2.2-TI2V-5B con cabeza de acción ligera y LoRA |
| Parámetros totales | 11.396.182.243 (11,4 mil millones) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 9 frames de observación (3 latentes) + 16 frames futuros (4 latentes); 16 pasos de acción por inferencia |
| Tipos de cuantización | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Wan-AI/Wan2.2-TI2V-5B-Diffusers |
| Cabeza de acción | 2 capas, ~10,8M parámetros (0,22% del backbone) |
| Pasos de difusión | 4 (Euler) |
| Dimensión de acción | 7 (OSC_POSE: 6 incrementales + 1 pinza) |
| Frecuencia de control | 20 Hz (entrada de historia) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de world-action model. Las observaciones de cámara de muñeca y externa se concatenan en un lienzo RGB de 512 × 256; los 9 frames más recientes (incluido el actual) se codifican con un VAE causal de Wan en 3 latentes de observación. Las instrucciones de tarea se codifican con un codificador UMT5 congelado, y el estado del robot de 8 dimensiones se inyecta en el decodificador de acciones. El mismo DiT de Wan ejecuta un bucle de difusión configurable (4 pasos en esta versión) donde la actualización de Euler solo afecta a los latentes futuros inicializados desde ruido gaussiano, mientras que los latentes de observación permanecen fijos. Una cabeza de acción ligera fusiona la consulta de acción con el estado actual y aplica atención cruzada con sesgo temporal suave sobre los tokens espacio-temporales de la última pasada del DiT, regresando directamente las acciones continuas en una sola pasada.

El entrenamiento se realiza en dos fases: preentrenamiento en el dataset abierto DROID y postentrenamiento en LIBERO-Goal. Durante el entrenamiento se congelan el VAE de Wan, el codificador UMT5 y los pesos base del DiT, y solo se entrenan las consultas del DiT, la proyección de valores mediante LoRA (rango 16, alpha 32) y la cabeza de acción. La función de pérdida combina una pérdida de acción L1 normalizada y una pérdida auxiliar de vídeo (flow matching) ponderada con factor 0,1. En el postentrenamiento de LIBERO se reutilizan los LoRA y la capa intermedia de la cabeza de acción, reinicializando solo la última capa para emitir comandos OSC de 7 dimensiones y recalculando las estadísticas de normalización. Las curvas de preentrenamiento en DROID muestran una reducción de la L1 de acción normalizada de 0,358 a 0,079 y del MSE de flujo de vídeo de 0,333 a 0,300.

## Capacidades

- Predicción de acciones robóticas continuas de 7 dimensiones (traslación, rotación y pinza) para manipulación de objetos.
- Comprensión de instrucciones en lenguaje natural para guiar la tarea.
- Fusión de observaciones multi-cámara (muñeca y vista externa) en un único lienzo visual.
- Anticipación de la evolución futura de la escena mediante el espacio latente de vídeo del modelo de mundo.
- Control de bucle cerrado con re-planificación: predice 16 pasos y ejecuta los 8 primeros antes de reobservar.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM; es una política de control motor.
- Capacidades multilingües: no disponibles (depende del codificador UMT5, pero no se documentan idiomas).
- No dispone de modo thinking, visión general ni audio; la visión está limitada a las cámaras del robot.

## Casos de uso

- Manipulación robótica en simulación LIBERO: el modelo está entrenado y evaluado específicamente para tareas de cocina y manipulación de objetos en el benchmark LIBERO-Goal, con un 74,8% de éxito en 500 episodios.
- Investigación en world models para robótica: sirve como base para estudiar cómo el espacio latente de vídeo de un modelo generativo puede guiar políticas de control, gracias a su bajo coste de adaptación (solo LoRA y cabeza de acción).
- Re-planificación en bucle cerrado: con 16 pasos predichos y ejecución de 8, el modelo puede reaccionar a cambios en la escena a 20 Hz, adecuado para tareas que requieren corrección continua.
- Transferencia desde DROID: el preentrenamiento en DROID permite adaptar el modelo a nuevos dominios de manipulación con un postentrenamiento ligero, útil para laboratorios que quieran fine-tunear sobre sus propios datasets.
- Evaluación comparativa de políticas: como referencia open source (pesos publicados) para comparar con otras políticas robóticas en LIBERO u otros entornos.
- Prototipado de asistentes domésticos: tareas como abrir cajones, colocar botellas o apilar recipientes, dentro de las capacidades observadas en la evaluación.
- Docencia e investigación académica: el modelo y sus curvas de entrenamiento documentadas permiten estudiar el efecto de la pérdida auxiliar de vídeo en el aprendizaje de políticas.

## Benchmarks y rendimiento

Evaluación cerrada en LIBERO-Goal (10 tareas × 50 estados iniciales oficiales, semilla 42, máximo 300 pasos de control, ejecución de 8 de cada 16 pasos predichos):

| Tarea | Éxito |
|---|---|
| Abrir la cocina | 49/50 (98%) |
| Abrir el cajón central del armario | 46/50 (92%) |
| Poner la botella de vino encima del armario | 46/50 (92%) |
| Empujar el plato frente a la cocina | 46/50 (92%) |
| Poner el bol sobre la cocina | 43/50 (86%) |
| Abrir el cajón superior y meter el bol | 36/50 (72%) |
| Poner la botella de vino en la estantería | 36/50 (72%) |
| Poner el bol sobre el plato | 35/50 (70%) |
| Poner el bol encima del armario | 23/50 (46%) |
| Meter el queso crema en el bol | 14/50 (28%) |
| **Total** | **374/500 (74,8%)** |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 23 GB solo para pesos, más activaciones y latentes de vídeo; se recomienda al menos 24 GB y preferiblemente 40-80 GB para margen.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB), L40S (48 GB). En RTX 4090 (24 GB) el modelo en BF16 queda muy justo y puede requerir cuantización u offloading, no documentado por el autor.
- No cabe en GPUs de consumo con menos de 24 GB sin cuantización, y no se documentan pesos GGUF ni versiones cuantizadas.
- Opciones de despliegue: carga directa con `transformers` (`AutoModel` y `AutoProcessor` con `trust_remote_code=True`), según el ejemplo de la model card. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles. El bucle de difusión usa 4 pasos y la cabeza de acción una sola pasada, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PoliWAM-preview-v0 | 11,4 mil millones (10,8M cabeza de acción) | 9 frames + 16 acciones | 74,8% en LIBERO-Goal | no disponible | Hugging Face |
| Políticas basadas en diffusion policy (p. ej. Diffusion Policy) | típicamente decenas de millones | ventanas cortas de observación | no disponible en esta ficha | varía | open source |
| Políticas basadas en VLA (p. ej. OpenVLA) | ~7 mil millones | imagen + instrucción | no disponible en esta ficha | varía | open source |

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Es una vista previa (preview-v0) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor antes de cualquier despliegue comercial.
- El modelo está entrenado y evaluado exclusivamente en LIBERO-Goal (simulación); no hay evidencia de transferencia a robots reales.
- El rendimiento es muy desigual entre tareas: del 98% al 28%, con tareas de manipulación fina (meter queso crema en un bol) claramente por debajo.
- Depende de la configuración exacta del entorno LIBERO (cámaras, resolución 512 × 256, controlador OSC_POSE, 20 Hz); cambios en la cámara o el robot pueden degradar el rendimiento.
- Riesgo de alucinación visual: al predecir futuros en el espacio latente de vídeo, puede generar planes inviables si la escena difiere de la distribución de entrenamiento.
- Idiomas soportados no documentados; las instrucciones en lenguaje natural dependen del codificador UMT5 y no se especifica qué lenguas funcionan.
- No es un modelo de propósito general: no genera texto, código ni razona; cualquier uso fuera del control robótico no está soportado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qj-robots/PoliWAM-preview-v0
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Dataset DROID: https://droid-dataset.github.io/
- Dataset LIBERO: https://huggingface.co/datasets/yifengzhu-hf/LIBERO-datasets
- README en inglés: https://huggingface.co/qj-robots/PoliWAM-preview-v0/blob/main/README.en.md
