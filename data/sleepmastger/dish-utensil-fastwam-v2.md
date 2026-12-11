# SleepMastger/dish-utensil-fastwam-v2

## Resumen

Dish-utensil FastWAM v2 es un modelo de visión-lenguaje-acción (VLA) orientado a manipulación robótica, publicado por el usuario SleepMastger en Hugging Face. Resuelve una tarea muy concreta: dado un par de cámaras RGB de un brazo Franka y una instrucción en lenguaje natural, generar trayectorias de acción de 7 dimensiones para recoger cubiertos de un escurridor y colocarlos en platos de colores. Se trata de un bundle de pesos derivado de la familia FastWAM, que combina un experto de vídeo basado en Wan2.2 con un experto de acción (ActionDiT) en una arquitectura Mixture of Transformers (MoT).

El modelo se entrenó desde cero sobre un dataset propio de 100 episodios teleoperados (50 con tenedor y 50 con cuchara, a 10 Hz, 42.863 frames). La versión v2 no cambia los datos ni la normalización respecto a v1: solo reetiqueta la instrucción de tarea, lo que implica que solo difieren la cadena de texto y su embedding T5 cacheado. El entrenamiento completo cubre 30 épocas (40.200 pasos) con checkpoints cada 5 épocas.

Es relevante como ejemplo de pipeline VLA reproducible y de bajo presupuesto (4 GPUs, batch global 32, bf16 con DeepSpeed ZeRO-1), pero conviene subrayar que, según la propia model card, el modelo aún no se ha evaluado sobre un robot real. El repositorio ocupa 72,3 GB y no es autónomo: requiere el VAE de Wan2.2 y el código FastWAM incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastWAM: Mixture of Transformers (MoT) con experto de vídeo de 30 capas (Wan2.2 base) y experto de acción de 30 capas (ActionDiT, init por interpolación lineal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se especifica si el MoT es disperso) |
| Longitud de contexto | 128 tokens (stack de texto Wan2.2); horizonte de 33 observaciones y 32 transiciones de acción |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`; no se documentan GGUF, AWQ ni similares) |
| Idiomas soportados | no disponible (la instrucción de tarea está en inglés y es byte-exacta) |
| Licencia | no disponible (la model card indica que no se afirma licencia para el código upstream incluido, que mantiene sus términos originales) |
| Formato de pesos | PyTorch `.pt` (checkpoints `step_006700.pt` a `step_040200.pt`), más `conditioning/text_embedding.pt` y `dataset_stats.json` |

## Arquitectura y entrenamiento

FastWAM es una arquitectura híbrida de generación de vídeo y acción. El experto de vídeo parte de Wan2.2 (modelo de generación vídeo-texto de 5B) y el experto de acción es un ActionDiT inicializado por interpolación lineal de los pesos del experto de vídeo. Ambos se organizan como un Mixture of Transformers de 30 capas cada uno. El modelo se entrenó desde cero, sin reanudar desde LIBERO, durante 30 épocas (40.200 pasos) con batch global 32, LR coseno de 1e-4 y bf16 con DeepSpeed ZeRO-1 sobre 4 GPUs.

La condición de tarea se inyecta mediante un embedding T5 cacheado (`conditioning/text_embedding.pt`) con contexto de 128 tokens. El pipeline resuelto fija `load_text_encoder: false`, por lo que ese tensor cacheado forma parte obligatoria del bundle de inferencia y la instrucción debe coincidir byte a byte con la cadena de entrenamiento (el runtime busca el embedding por SHA-256 del prompt formateado). La entrada son dos cámaras RGB de 256x256 (agentview y wrist), redimensionadas a 224x224 y concatenadas horizontalmente a 224x448. El estado es de 8 dimensiones (posición y orientación del efector final más anchuras reales de pinza) y la acción de 7 dimensiones (delta XYZ, delta de rotación y pinza); en este dataset los deltas de rotación son idénticamente cero por teleoperación solo traslacional. La pinza se remapea de `{-1:open, +1:close}` a `{1:open, 0:close}` y la máscara de delta/padding es `[true, true, true, true, true, true, false]`, con el canal de pinza tratado como absoluto.

## Capacidades

- Generación de acciones robóticas de 7 dimensiones a partir de observaciones visuales y una instrucción de tarea.
- Manipulación de objetos concretos: recogida de cubiertos de un escurridor y colocación en platos de colores (tenedor en plato rosa, cuchara en plato gris).
- Procesamiento de dos vistas RGB simultáneas (agentview y muñeca) concatenadas en una única imagen de 224x448.
- Condicionamiento por texto mediante embedding T5 cacheado (sin codificador de texto en tiempo de inferencia).
- Modelado de horizonte temporal de 33 observaciones con 32 transiciones de acción a 10 Hz.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; la instrucción está fijada en inglés y debe coincidir exactamente.

## Casos de uso

- Automatización de tareas de recogida y colocación en cocina: el modelo puede generar trayectorias para retirar cubiertos de un escurridor y depositarlos en platos designados, aprovechando su horizonte de 32 transiciones a 10 Hz para planificar el movimiento completo.
- Investigación en VLA de bajo presupuesto: sirve como referencia reproducible de entrenamiento desde cero con 4 GPUs y DeepSpeed ZeRO-1, útil para replicar pipelines FastWAM con datasets propios.
- Evaluación de arquitecturas MoT vídeo-acción: permite estudiar cómo un experto de vídeo preentrenado (Wan2.2) transfiere a un experto de acción inicializado por interpolación lineal.
- Benchmark de generalización de instrucciones: al ser una versión reetiquetada, permite comparar el efecto de cambiar solo la cadena de tarea sobre el comportamiento aprendido en el mismo dataset.
- Prototipado de control de pinza con anchuras reales: el estado de 8 dimensiones incluye anchuras físicas (0,0002 a 0,080 m), lo que facilita integrar el modelo en pilas de control que necesiten realimentación de agarre.
- Docencia y demostraciones de robótica teleoperada: el bundle incluye código de preprocesado e implementación del modelo, lo que permite trazar el flujo completo desde las cámaras hasta la acción.
- Base para fine-tuning en tareas de manipulación de utensilios: los checkpoints intermedios cada 5 épocas permiten explorar distintos puntos de partida para adaptaciones posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo aún no se ha evaluado sobre un robot real, por lo que no hay tasas de éxito ni métricas de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 72,3 GB e incluye seis checkpoints; el peso de un único checkpoint no se detalla.
- GPU recomendadas: no disponibles. El entrenamiento se realizó con 4 GPUs y DeepSpeed ZeRO-1, pero no se especifica el modelo de GPU.
- ¿Cabe en GPU de consumo? No disponible; sin conocer el número de parámetros ni el tamaño por checkpoint no puede determinarse.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El bundle se distribuye como código PyTorch con `training_code/` y `config.yaml`, y requiere el VAE de Wan2.2 y el código FastWAM.
- Latencia y throughput: no disponibles.
- Advertencia de seguridad: los ficheros `.pt` pueden contener objetos serializados con pickle; deben cargarse solo en entornos de confianza.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (VLA para manipulación de utensilios) ni datos de rendimiento que permitan establecer una comparación rigurosa con alternativas como OpenVLA, π0 o RT-2.

## Limitaciones y advertencias

- El modelo no ha sido evaluado sobre un robot real; no hay evidencia publicada de éxito en tarea.
- La instrucción de tarea debe coincidir byte a byte con la cadena de entrenamiento; cualquier variación rompe la búsqueda del embedding cacheado por SHA-256.
- El modelo no es autónomo: depende de `Wan-AI/Wan2.2-TI2V-5B`, del VAE correspondiente y del código FastWAM incluido.
- Entrenado con solo 100 episodios y dos objetos (tenedor y cuchara); se espera una generalización muy limitada a otros utensilios, posiciones o entornos.
- Los deltas de rotación son idénticamente cero en el dataset, por lo que el modelo no ha aprendido rotaciones de muñeca.
- El canal de pinza es absoluto (no delta) y usa convención remapeada `{1:open, 0:close}`; un uso incorrecto de la convención invalida las acciones.
- Licencia no disponible: no se afirma licencia para el código upstream, que mantiene sus términos originales; el uso comercial queda sin garantías.
- Riesgo de alucinación y sesgos: no documentados, pero al ser un modelo de acción sobre datos escasos y teleoperados, puede producir trayectorias no físicas fuera de la distribución de entrenamiento.
- Idiomas: no disponible; la única condición de texto validada está en inglés.
- Los checkpoints `.pt` pueden contener objetos pickled; deben cargarse solo en entornos de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SleepMastger/dish-utensil-fastwam-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/SleepMastger/dish-utensil-manipulation
- Modelo base de vídeo: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
