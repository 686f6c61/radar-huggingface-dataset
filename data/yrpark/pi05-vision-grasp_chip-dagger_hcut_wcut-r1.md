# yrpark/pi05-vision-grasp_chip-dagger_hcut_wcut-r1

## Resumen

`pi05-vision-grasp_chip-dagger_hcut_wcut-r1` es un ajuste fino por imitación del modelo de robotica `yrpark/pi05-vision-grasp_chip`, desarrollado por el usuario yrpark sobre la base pi0.5 de openpi. Se trata de una política visuomotora para una tarea de grasping de una ficha (chip) en simulación, entrenada con una mezcla al 50:50 de demostraciones humanas y datos de DAgger, y limitada a entradas visuales y propioceptivas (sin tokens táctiles).

El modelo actúa como control experimental "vision-only" frente a los modelos táctiles del mismo autor sobre idénticos datos y ajustes. La peculiaridad técnica es la "contact camera cut": cuando el gripper entra en contacto con el objeto (detectado por un detector de contacto basado en GelSight), las cámaras `base_0_rgb` y `left_wrist_0_rgb` se eliminan de la entrada tanto en entrenamiento como en inferencia, de modo que en fase de contacto la política solo dispone de propiocepción e instrucción de lenguaje.

Es relevante para investigadores en manipulación robótica que comparan políticas con y sin modalidad táctil, así como para quienes trabajan con el stack openpi y quieren reproducir experimentos de DAgger con LoRA sobre pi0.5. El repositorio ocupa 6,3 GB y contiene únicamente el checkpoint final en formato openpi (no safetensors ni GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi): vision-language-action sobre Gemma 2B + Gemma 300M, con LoRA (`gemma_2b_lora` + `gemma_300m_lora`) |
| Parametros totales | no disponible (repo de 6,3 GB; el checkpoint incluye pesos y estadísticas de normalización) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint openpi sin cuantizar; no se publican variantes GGUF) |
| Idiomas soportados | no disponible (la instrucción de lenguaje se usa como condicionamiento de la tarea) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | checkpoint openpi (`4999/params/` y `4999/assets/` con estadísticas de normalización; sin `train_state/`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `yrpark/pi05-vision-grasp_chip` en el paso 19999, conservando sus estadísticas de normalización. Sobre esa base se aplica un ajuste fino con LoRA (adaptadores de bajo rango sobre los componentes Gemma 2B y Gemma 300M) usando pérdida de flow matching (behavior cloning). El entrenamiento consta de 5000 pasos con batch 64, semilla 42, learning rate 2,5e-5 con decaimiento coseno hasta 2,5e-6 y warmup de 200 pasos, con horizonte de predicción de 50 acciones.

Los datos combinan demostraciones de `openvitac/grasp_chip_gelsight` y episodios de DAgger de `openvitac/grasp_chip_dagger_gelsight`, con un total de 59 episodios y 26 336 fotogramas muestreados al 50:50 entre demostración y DAgger. La innovación principal es el enmascaramiento condicional de cámaras por contacto: un detector de contacto (`src/openpi/tactile/contact_probes/grasp_chip.npz`) calculado en línea en inferencia decide cuándo retirar las cámaras de la entrada. El entrenamiento se ejecutó en una NVIDIA B200 entre las 18:24 y las 21:09 KST del 2026-12-05, con pérdida final de entrenamiento entre 0,0097 y 0,0101 en los últimos pasos registrados.

## Capacidades

- Generación de acciones robóticas de manipulación (grasping de una ficha) condicionadas por observaciones visuales y propiocepción.
- Política visuomotora pura: no consume señales táctiles; el detector de contacto se usa solo como puerta de enmascaramiento.
- Condicionamiento por instrucción de lenguaje (tarea codificada en el prompt).
- Ejecución de políticas de imitación entrenadas con demostraciones y DAgger, con capacidad de recuperación ante estados de fuera de distribución gracias a los datos de DAgger.
- Enmascaramiento dinámico de entradas visuales en fase de contacto (contact camera cut), robustez ante oclusión por el propio gripper.
- No soporta tool calling, function calling, agentes multi-paso ni otras capacidades de lenguaje general; es un modelo de acción, no un asistente conversacional.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en manipulación con comparación táctil vs. visual: sirve como control exacto (mismos datos, mismos hiperparámetros) frente a los modelos táctiles del autor para aislar la contribución de la modalidad táctil.
- Reproducción de experimentos DAgger en openpi: el checkpoint y el log de entrenamiento permiten replicar el pipeline de ajuste fino con LoRA sobre pi0.5 en una sola GPU B200.
- Evaluación de enmascaramiento por contacto: útil para estudiar cómo afecta a la política perder las cámaras en el momento crítico del agarre, un escenario realista cuando el gripper ocluye la escena.
- Desarrollo de políticas de grasping en simulación GelSight: base para transferir o comparar con entornos reales que usen sensores táctiles GelSight.
- Benchmark interno de referencia para nuevos ajustes: al conservar las estadísticas de normalización del modelo base, facilita comparaciones controladas de nuevas variantes.
- Formación y docencia en VLA (vision-language-action): ejemplo completo y documentado de ajuste fino de pi0.5 con instrucciones de servicio (`scripts/serve_policy.py`) y configuración reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la evaluación en simulador está pendiente ("Simulator evaluation: pending"). El único dato de rendimiento reportado es la pérdida final de entrenamiento (0,0097-0,0101 en los últimos cinco pasos registrados, hasta el paso 4950).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 6,3 GB y el checkpoint incluye pesos de Gemma 2B y Gemma 300M con adaptadores LoRA, por lo que se espera un consumo en el rango de 8-16 GB en precisión nativa, aunque no se confirma en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en 1x NVIDIA B200; para inferencia se recomienda una GPU con al menos 16-24 GB (A100, H100, L40S, RTX 4090) según la precisión elegida.
- Cabe en GPU de consumo: probablemente en RTX 4090 y GPUs con 24 GB o más, aunque no hay confirmación oficial.
- Opciones de despliegue: servidor de políticas de openpi/tactile_base mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config pi05_vision_grasp_chip_dagger_hcut_wcut --policy.dir checkpoints/pi05_vision_grasp_chip_dagger_hcut_wcut/r1/4999`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato de checkpoint).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-vision-grasp_chip-dagger_hcut_wcut-r1 | no disponible (Gemma 2B + 300M con LoRA) | no disponible (horizonte 50) | pérdida de entrenamiento 0,0097-0,0101; evaluación en simulación pendiente | other | Hugging Face (yrpark) |
| yrpark/pi05-vision-grasp_chip | no disponible | no disponible (horizonte 50) | no disponible | other | Hugging Face (modelo base del ajuste) |
| Modelos táctiles del mismo autor (grasp_chip, GelSight) | no disponible | no disponible | no disponible | other | Hugging Face (referenciados en la model card) |
| pi0.5 base (openpi) | no disponible | no disponible | no disponible | otra licencia de openpi (no confirmada) | openpi (repositorio público) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo resuelve la tarea `grasp_chip` en simulación; no es un modelo de propósito general.
- Evaluación en simulador pendiente: no hay evidencia publicada de éxito de la política en la tarea.
- Dependencia del detector de contacto: el enmascaramiento de cámaras se calcula en línea con `grasp_chip.npz`; un fallo del detector altera las entradas en inferencia.
- En fase de contacto la política pierde toda información visual y depende solo de propiocepción y lenguaje, lo que puede degradar la precisión del agarre.
- Sesgos conocidos: no disponibles (no se documentan análisis de sesgo).
- Riesgo de alucinación: no aplica en el sentido de texto generado, pero existe riesgo de acciones fuera de distribución ante estados no vistos.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: licencia "other" sin texto de licencia en la información disponible; es necesario consultar el repositorio del autor antes de cualquier uso comercial.
- Checkpoint incompleto para reanudar entrenamiento: no incluye `train_state/`, solo `params/` y `assets/`.
- Reproducibilidad: requiere el checkout de `tactile_base` en el commit `0b372d3` y la configuración exacta para el servicio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-grasp_chip-dagger_hcut_wcut-r1
- Modelo base: https://huggingface.co/yrpark/pi05-vision-grasp_chip
- Repositorio de código tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger referenciada: `docs/dagger.md` dentro de tactile_base
- Log de entrenamiento: `train_log.txt` dentro del repositorio del modelo
- Dataset de demostraciones: `openvitac/grasp_chip_gelsight`
- Dataset DAgger: `openvitac/grasp_chip_dagger_gelsight`
- openpi (stack base): no disponible en la información proporcionada
