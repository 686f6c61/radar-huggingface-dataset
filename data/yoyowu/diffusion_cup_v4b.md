# YoyoWu/diffusion_cup_v4b

## Resumen

YoyoWu/diffusion_cup_v4b es una política de difusión (diffusion policy) para robótica entrenada con la librería LeRobot 0.4.4 sobre el dataset YoyoWu/cup_stacking_v3. El modelo resuelve la tarea de apilar vasos (cup stacking) en simulación, y se ha entrenado desde cero con 282 demostraciones de la versión V3, sin añadir nuevas demostraciones. Es relevante como ejemplo reproducible de entrenamiento de políticas visuomotoras con muestreo temporal consciente del movimiento (motion-aware temporal sampling) y de comparación entre checkpoints (100k y 160k pasos).

El repositorio contiene la política entrenada hasta 160k pasos en la raíz y la de 100k en `checkpoint-100000/`, cada una con una carpeta `training_state/` para reanudar el entrenamiento con el muestreador personalizado. El tamaño del repositorio es de 6,4 GB en formato safetensors. La model card indica explícitamente que el uso es solo en simulación y que un único seed de evaluación no establece una mejora general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: política visuomotora) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una Diffusion Policy implementada en LeRobot 0.4.4, entrenada desde cero sobre 282 demostraciones del dataset YoyoWu/cup_stacking_v3. El entrenamiento usó semilla 1000, tamaño de batch 8, y se ejecutó hasta 100k pasos y luego se reanudó hasta 160k pasos. La innovación destacada en la model card es el uso de muestreo temporal consciente del movimiento (motion-aware temporal sampling), un muestreador personalizado cuyo estado de entrenamiento se incluye en cada checkpoint para permitir la reanudación.

No se dispone de información sobre el número total de tokens, la composición del dataset más allá de las 282 demostraciones, ni sobre el uso de RLHF o DPO (no aplica en este tipo de política). El repositorio incluye notas de experimento y reproducción enlazadas en la model card.

## Capacidades

- Generación de acciones visuomotoras para la tarea de apilar vasos en simulación.
- Política de difusión condicionada por observaciones (no se detalla la modalidad exacta de entrada en la información disponible).
- Entrenamiento reanudable: cada checkpoint incluye `training_state/` para continuar con el muestreador personalizado.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se indica modo de pensamiento (thinking), visión general, audio ni otras capacidades especiales.

## Casos de uso

- Evaluación de políticas de difusión en simulación: el modelo sirve como referencia para comparar checkpoints (100k frente a 160k) en la tarea de apilar vasos, con resultados reportados de 37/50 y 41/50 episodios emparejados respectivamente.
- Reproducción de experimentos de entrenamiento: al incluir `training_state/` y notas de reproducción, permite reanudar el entrenamiento con el mismo muestreador y semilla (1000, batch 8).
- Estudio de muestreo temporal: útil para investigar el efecto del motion-aware temporal sampling frente a la versión V3 del mismo dataset (36/50 a 100k y 41/50 a 160k).
- Integración en pipelines de LeRobot: al estar en formato safetensors y usar la librería lerobot, puede cargarse en flujos de evaluación de políticas robóticas dentro de ese ecosistema.
- Benchmark interno de tareas de manipulación: la tarea de cup stacking con 4 entornos y semilla 42 sirve como prueba controlada para comparar arquitecturas de política.
- Docencia y proyectos de IA física: el repositorio enlaza notas de un curso (physical-ai26-course-project) y puede usarse como ejemplo práctico de entrenamiento de políticas de difusión.

## Benchmarks y rendimiento

La model card reporta resultados en 50 episodios emparejados con semilla 42 y 4 entornos:

| Modelo | Checkpoint | Éxitos |
|---|---|---|
| R4B (este modelo) | 100k | 37/50 |
| R4B (este modelo) | 160k | 41/50 |
| V3 | 100k | 36/50 |
| V3 | 160k | 41/50 |

La propia model card advierte que un único seed de evaluación no establece una mejora general. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 6,4 GB, pero la información indica que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería indicada es lerobot; no se detallan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de política).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Resultado (100k / 160k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YoyoWu/diffusion_cup_v4b (R4B) | Diffusion Policy (LeRobot 0.4.4) | 282 demos V3, muestreo temporal consciente del movimiento | 37/50 / 41/50 | no disponible | Hugging Face |
| V3 (referencia en la model card) | Política sobre el mismo dataset | 282 demos V3 | 36/50 / 41/50 | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables fuera de la referencia V3 mencionada en la model card.

## Limitaciones y advertencias

- Uso solo en simulación: la model card indica explícitamente "Simulation only".
- Evaluación limitada: los resultados provienen de un único seed (42) y 4 entornos; la propia model card advierte que no establece una mejora general.
- Licencia no disponible: no se especifican restricciones ni permisos de uso comercial.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido habitual; no se reporta.
- Limitaciones de contexto o idioma: no aplica (política visuomotora).
- Caveat para producción: el modelo está entrenado desde cero con 282 demostraciones y no se ha validado fuera de simulación; el recuento de parámetros no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/YoyoWu/diffusion_cup_v4b
- Dataset: YoyoWu/cup_stacking_v3 (referenciado en la model card)
- Notas de experimento y reproducción: https://github.com/yoyo-hyw/physical-ai26-course-project/tree/main/round4_results
