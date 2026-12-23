# zhuantai/so101-pi05-model-1-20k

## Resumen

SO101 π0.5 — Model 1, 20k es un checkpoint de política visión-lenguaje-acción (VLA) para robótica, publicado por el usuario zhuantai. Se trata de un ajuste fino (post-entrenamiento) del modelo base π0.5 de Physical Intelligence, inicializado desde `gs://openpi-assets/checkpoints/pi05_base`, orientado al control de un brazo robótico SO101 mediante aprendizaje por imitación. El modelo recibe observaciones multimodales (dos cámaras RGB y el estado articular) y predice una secuencia de acciones de 50 pasos para seis ejes del brazo.

El paquete publicado es únicamente de inferencia: 51 arrays de parámetros en FP32 con 3.353.433.872 parámetros (aproximadamente 12,49 GiB de pesos), exportados tras 20.000 actualizaciones del optimizador. No usa el formato nativo de Transformers, LeRobot safetensors ni Orbax, sino un formato propio basado en npy-pytree transmitido en streaming, y requiere el runtime específico del proyecto. Es relevante porque documenta de forma verificable un flujo completo de post-entrenamiento de una política VLA sobre hardware robótico de bajo coste, con evidencias de consistencia numérica entre el checkpoint original y la exportación.

La arquitectura subyacente es π0.5, un modelo VLA derivado de PaliGemma (3B de parámetros multimodales) que combina un backbone visión-lenguaje con un experto de acción para generar trayectorias. El modelo está etiquetado para inglés y chino y se distribuye bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (π0.5), backbone multimodal de ascendencia PaliGemma |
| Parametros totales | 3.353.433.872 (FP32, 51 arrays) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entradas de imagen redimensionadas a 224 px; horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible (exportación únicamente FP32) |
| Idiomas soportados | en, zh |
| Licencia | gemma (https://ai.google.dev/gemma/terms) |
| Formato de pesos | npy-pytree en streaming (`streamed-npy-pytree-v1`), no safetensors/GGUF/Orbax |

## Arquitectura y entrenamiento

El modelo es una política VLA basada en π0.5, cuya implementación de referencia es OpenPI (Physical Intelligence). El backbone multimodal tiene ascendencia PaliGemma y procesa dos cámaras RGB redimensionadas y con letterbox a 224 píxeles junto con el estado articular del brazo. El estado se condiciona mediante tokens discretos de estado propios de π0.5. La salida es una secuencia de acciones con horizonte 50 y seis dimensiones activas (las 26 dimensiones restantes se rellenan a 32 y se mantienen a cero en cada paso de denoising para coincidir con el entrenamiento).

El post-entrenamiento se realizó con parámetros completos en FP32, batch 1, acumulación de gradiente 1 y 20.000 actualizaciones del optimizador. Se usó warmup de 500 pasos, tasa de aprendizaje 1e-5 con decaimiento coseno hasta 1e-6 y validación cada 250 pasos. El orden de estado y acción es: shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll y gripper; los cinco primeros ejes son grados calibrados y el gripper es un porcentaje de posición 0–100. Las acciones son objetivos absolutos, no deltas ni fuerza de agarre. La normalización en tiempo de ejecución usa estadísticas q01/q99 calculadas solo sobre entrenamiento, aplicadas exactamente una vez.

Los datos de entrenamiento corresponden al conjunto inicial A50+B50 del proyecto, con partición 80/10/10 de episodios para entrenamiento, validación y test. Las 100 rutas originales de grabación no están disponibles actualmente, por lo que no es posible reproducir íntegramente el entrenamiento con los ficheros publicados. El dataset `latest A+B` publicado aparte corresponde al Model 2, no a este Model 1.

## Capacidades

- Generación de acciones robóticas: predice secuencias de 50 pasos para los seis ejes del brazo SO101 a partir de observaciones visuales y de estado.
- Control multimodal: integra dos cámaras RGB (224 px con letterbox) con el estado articular codificado como tokens discretos.
- Aprendizaje por imitación: política entrenada para reproducir demostraciones, no para razonamiento libre.
- Condicionamiento por estado: usa el estado actual del robot como entrada para generar la trayectoria.
- Acciones absolutas: emite objetivos de posición absolutos por eje, con gripper en porcentaje 0–100.
- Soporte multilingüe en las etiquetas del modelo (en, zh), aunque la tarea principal es de control robótico.
- No incluye tool calling, function calling, modo de razonamiento explícito ni capacidades de audio o visión general fuera del pipeline VLA.
- Inferencia automática alojada deshabilitada; requiere el runtime `control/posttrain_openpi_runtime.py` del proyecto.

## Casos de uso

- Manipulación robótica con brazo SO101: el modelo genera trayectorias de 50 pasos para los seis ejes a partir de dos cámaras y el estado articular, adecuado para tareas de pick-and-place supervisadas en laboratorio.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar estrategias de post-entrenamiento sobre π0.5 con un checkpoint auditado de 20.000 pasos.
- Evaluación de exportaciones de checkpoints: el paquete incluye `validation.json` y `CHECKSUMS.sha256` para verificar equivalencia numérica entre el checkpoint original y la exportación FP32.
- Desarrollo de pipelines de control con JAX/OpenPI: el runtime del proyecto permite ejecutar la política con `scripts/run_policy.py` usando calibración, rutas de cámara e intérprete JAX propios.
- Prototipado de robótica de bajo coste: el brazo SO101 y la política π0.5 permiten experimentar con VLA en hardware económico antes de escalar a plataformas mayores.
- Auditoría de reproducibilidad: los manifiestos, contratos y metadatos permiten trazar la identidad del modelo, la revisión de código y la relación con el dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única evidencia numérica publicada es la equivalencia de exportación: sobre una observación real grabada y con semilla aleatoria fija, la carga del checkpoint original y del exportado mediante el mismo runtime JAX produjo predicciones de acción 50×6 exactamente idénticas (diferencia absoluta máxima 0.0). Esta prueba no establece tasa de éxito de tareas ni identidad numérica entre máquinas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,49 GiB solo de pesos en FP32; el total en memoria será mayor por activaciones y buffers del runtime JAX.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, se requiere una GPU con al menos 16 GB de VRAM para cargar los parámetros en FP32.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño de pesos FP32 (12,49 GiB) excede la VRAM de la mayoría de GPU de consumo de 8–12 GB.
- Opciones de despliegue: runtime propio del proyecto (`control/posttrain_openpi_runtime.py`) sobre JAX y OpenPI; no es compatible con `from_pretrained` genérico, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO101 π0.5 Model 1, 20k | 3.353.433.872 (FP32) | no disponible | VLA robótica (SO101) | gemma | Exportación custom, inferencia solo con runtime del proyecto |
| π0.5 base (lerobot/pi05_base) | no disponible | no disponible | VLA robótica general | no disponible | Hugging Face (LeRobot) |
| SO101 π0.5 Model 2, 20k | no disponible | no disponible | VLA robótica (SO101) | gemma | Hugging Face (ejecución de entrenamiento separada) |

## Limitaciones y advertencias

- El paquete es únicamente de inferencia: no incluye estado del optimizador, metadatos de reanudación, grabaciones del dataset ni ficheros del tokenizador, por lo que no puede usarse con `--resume` del entrenador.
- No es un checkpoint nativo de Transformers, LeRobot safetensors ni Orbax; las APIs genéricas `from_pretrained` no cargan este directorio y la inferencia alojada automática está deshabilitada.
- Las 100 rutas originales de grabación del dataset A+B no están disponibles, de modo que no se puede reproducir completamente el entrenamiento con los ficheros publicados.
- No mezclar `data/norm_stats.json` entre modelos: las estadísticas q01/q99 son específicas de este entrenamiento.
- La calibración del dataset describe el robot grabado; copiar offsets de homing de otro robot no es una solución general de despliegue y los valores de encoder son específicos de cada dispositivo.
- Las acciones son objetivos absolutos, no deltas ni fuerza de agarre; el gripper se expresa como porcentaje de posición 0–100.
- La validación publicada solo demuestra equivalencia de exportación para una entrada de prueba, no tasa de éxito de tareas ni identidad numérica entre máquinas.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser una política de imitación, su comportamiento fuera de la distribución de entrenamiento no está caracterizado.
- Restricciones de licencia: sujeta a los términos de Gemma (https://ai.google.dev/gemma/terms); revisar condiciones de uso comercial antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/zhuantai/so101-pi05-model-1-20k
- Proyecto GitHub: https://github.com/zhantaicigu/so101-pi05-posttraining
- Código de validación (revisión fija): https://github.com/zhantaicigu/so101-pi05-posttraining/tree/5109ed8b3372a3e692c8ea27729379f869d76d04
- Instrucciones de despliegue: https://github.com/zhantaicigu/so101-pi05-posttraining/blob/5109ed8b3372a3e692c8ea27729379f869d76d04/docs/USAGE.md
- Otro modelo del proyecto (Model 2): https://huggingface.co/zhuantai/so101-pi05-model-2-20k
- Dataset latest A+B (no usado por este modelo): https://huggingface.co/datasets/zhuantai/so101-pi05-latest-ab
- OpenPI oficial: https://github.com/Physical-Intelligence/openpi
- Tarjeta de referencia π0.5: https://huggingface.co/lerobot/pi05_base
- PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
