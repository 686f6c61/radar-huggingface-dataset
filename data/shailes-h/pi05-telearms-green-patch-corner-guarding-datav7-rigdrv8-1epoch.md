# shailes-h/pi05-telearms-green-patch-corner-guarding-datav7-rigdrv8-1epoch

## Resumen

pi05-telearms-green-patch-corner-guarding-datav7-rigdrv8-1epoch es un ajuste fino completo del modelo fundacional de robótica `lerobot/pi05_base`, desarrollado por el usuario shailes-h. Se trata de una política visomotora (vision-language-action, VLA) especializada en una única tarea bimanual de manipulación con el robot YAM: colocar cubos en las esquinas de una superficie verde ("Green Patch Corner Guarding"). El modelo parte de la arquitectura pi0.5 de Physical Intelligence, que combina un backbone PaliGemma `gemma_2b` con un experto de acciones `gemma_300m` y genera trayectorias mediante flow matching.

El interés de esta ficha es acotado: no es un modelo de propósito general, sino un artefacto de investigación reproducido con una receta concreta (TeleArms teleop, filtrado dr-rig v7, re-renderizado con domain randomisation v8). Sirve como referencia para quien quiera replicar un pipeline de fine-tuning VLA en LeRobot o evaluar el efecto del domain randomisation en políticas bimanuales. El repositorio pesa 9,4 GB y contiene 4.143.404.816 parámetros en bfloat16.

El modelo se entrenó durante una sola época (303 pasos de optimización, 620.544 muestras vistas) sobre 442 episodios y 688.272 fotogramas a 30 fps, en un nodo de 8 GPU NVIDIA B200 durante aproximadamente 60 minutos. La pérdida final de entrenamiento fue de 0,028.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (VLA): PaliGemma `gemma_2b` como backbone vision-language + experto de acciones `gemma_300m`, flow matching |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tokenizer max length 200 para la instrucción de tarea) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (instrucción de tarea en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), más `config.json`, `policy_preprocessor*`, `policy_postprocessor*`, `train_config.json`, `telearms_recipe.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5: un backbone PaliGemma `gemma_2b` que procesa tres cámaras RGB (frontal, muñeca izquierda, muñeca derecha) a 224×224 junto con la instrucción textual, y un experto de acciones `gemma_300m` que genera chunks de 50 acciones mediante flow matching con 10 pasos de denoising en inferencia. El estado se representa en 32 dimensiones y las acciones son objetivos articulares absolutos de 14 dimensiones (2 × 6 articulaciones + 2 pinzas), aunque se entrenan como acciones relativas (las pinzas quedan excluidas de la transformación relativa) y se rellenan hasta 32.

El ajuste fino es completo: los 4.143.404.816 parámetros son entrenables, sin congelar el codificador visual y sin LoRA/PEFT. Se usó AdamW (β=(0,9; 0,95), ε=1e-08, weight decay 0,01), clipping de norma global 1,0, LR pico 0,0002 con warmup lineal de 30 pasos y después constante. El entrenamiento se hizo con DDP en 8 GPU B200, batch global 2048 (128 por GPU × acumulación 2), gradient checkpointing activado y atención SDPA. Las regularizaciones incluyen dropout de estado p=0,3, ruido gaussiano σ=0,05 y hasta tres aumentos de imagen simultáneos (ColorJitter, SharpnessJitter, RandomAffine). Los datos provienen de demostraciones de teleoperación TeleArms filtradas con la receta dr-rig v7 y re-renderizadas con domain randomisation v8 (shadow map de 2048).

## Capacidades

- Generación de acciones motoras bimanuales de 14 dimensiones (12 articulaciones + 2 pinzas) condicionadas por visión e instrucción textual.
- Percepción visomotora con tres cámaras obligatorias: frontal, muñeca izquierda y muñeca derecha.
- Ejecución de una instrucción de tarea concreta en inglés: colocar un cubo cerca de cada esquina visible de la superficie verde, en cualquier orden de color, con tolerancia de 5 cm en X e Y.
- Chunking de acciones: predice 50 pasos de acción por inferencia con 10 pasos de flow matching.
- No soporta tool calling ni function calling (no es un LLM de propósito general).
- No soporta agentes multi-paso ni razonamiento simbólico.
- Capacidades multilingües: no disponibles; la instrucción de tarea está en inglés.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera de la política robótica.

## Casos de uso

- Investigación en políticas VLA: servir como punto de partida o referencia para estudiar el efecto del domain randomisation v8 frente a versiones anteriores de la misma receta en tareas bimanuales.
- Replicación de pipelines LeRobot: el repositorio incluye `train_config.json` y `telearms_recipe.json` con huellas de dataset, episodios y variantes de prompt, lo que permite reproducir el ajuste fino paso a paso.
- Evaluación de generalización visomotora: al usar tres cámaras y aumentos agresivos de imagen, es útil para medir robustez ante cambios de iluminación, contraste y pequeñas traslaciones en el entorno de laboratorio.
- Benchmark interno de tareas de pick-and-place bimanual: la instrucción de colocar cubos en cuatro esquinas con tolerancia de 5 cm ofrece una métrica de éxito objetiva y repetible.
- Estudio de eficiencia de entrenamiento: con 303 pasos y 60 minutos en 8 B200, es un caso práctico para analizar curvas de pérdida y estabilidad con LR constante tras warmup.
- Base para fine-tuning posterior en tareas de "corner guarding" o manipulación de superficies delimitadas: al ser un full fine-tune, puede adaptarse a variantes de la misma familia de tareas con pocos datos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de "Held-out eval loss" sin valores (filas con guiones), por lo que no hay métricas de evaluación cuantitativas. El único dato numérico de rendimiento es la pérdida final de entrenamiento: 0,028 (norma de gradiente 0,058, LR 2,0e-04, época 0,98).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: no disponible de forma explícita; con 4.143.404.816 parámetros en bfloat16, los pesos ocupan aproximadamente 8,3 GB, a lo que hay que sumar activaciones y buffers del pipeline LeRobot.
- GPU recomendadas: el entrenamiento se realizó en 8 NVIDIA B200; para inferencia se recomienda al menos una GPU con suficiente memoria para los pesos en bfloat16 (A100 40 GB, H100, B200 o similar).
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo; no hay datos publicados de cuantización a 8 o 4 bits para este checkpoint.
- Opciones de despliegue: la model card solo documenta carga mediante `lerobot.policies.pi05.modeling_pi05.PI05Policy.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a una política robótica de este tipo.
- Latencia y throughput: no disponibles. El entrenamiento reportó ~10,4 s/paso con batch global 2048 en 8 B200, dato de entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-telearms-green-patch-corner-guarding-datav7-rigdrv8-1epoch | 4.143.404.816 | no disponible | Corner guarding bimanual YAM | no disponible | Hugging Face (shailes-h) |
| lerobot/pi05_base | no disponible en la informacion | no disponible | Política VLA fundacional | no disponible | Hugging Face (lerobot) |
| shailes-h/pi05-telearms-yam-cube-v5-s2r-red-left-of-blue-1epoch | no disponible en la informacion | no disponible | Tarea YAM de cubos (receta de referencia) | no disponible | Hugging Face (shailes-h) |

La comparativa detallada con alternativas de otros autores no está disponible en la información proporcionada. Los dos modelos de la tabla son el checkpoint base y la receta previa citada por el autor, no necesariamente comparables en rendimiento.

## Limitaciones y advertencias

- Modelo altamente especializado: solo ejecuta la tarea "Green Patch Corner Guarding" con el robot YAM bimanual; no es un modelo de propósito general.
- Requiere exactamente tres cámaras (`camera_front`, `camera_left`, `camera_right`) a 224×224; la ausencia de cualquiera de ellas invalida la inferencia.
- La instrucción de tarea está en inglés y con una formulación muy concreta; no hay evidencia de robustez ante paráfrasis o cambios de idioma.
- Riesgo de alucinación motora: como toda política VLA, puede generar trayectorias plausibles pero incorrectas fuera de la distribución de entrenamiento (iluminación, disposición de cubos, fondo).
- Sesgos conocidos: no documentados en la model card; el dataset es de teleoperación en un entorno de laboratorio concreto, lo que limita la generalización.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor antes de cualquier despliegue en producción.
- Entrenado solo 1 época con pérdida final de 0,028 pero sin métricas de éxito publicadas en held-out; el rendimiento real en tarea no está validado cuantitativamente.
- Sin datos de cuantización ni de despliegue en GPU de consumo; la única vía documentada es LeRobot con `PI05Policy`.
- El checkpoint se publicó en 2026-12-04 y no tiene descargas ni likes, por lo que no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shailes-h/pi05-telearms-green-patch-corner-guarding-datav7-rigdrv8-1epoch
- Dataset de entrenamiento: https://huggingface.co/datasets/shailes-h/telearms-green-patch-corner-guarding-datav7-rigdrv8
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Receta de referencia citada por el autor: https://huggingface.co/shailes-h/pi05-telearms-yam-cube-v5-s2r-red-left-of-blue-1epoch
