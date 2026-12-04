# yrpark/openvtla-gear_assembly-dagger_sel_vdrop_wrist-r1

## Resumen

`openvtla_gear_assembly_dagger_sel_vdrop_wrist` (r1) es un ajuste fino mediante DAgger del modelo `yrpark/openvtla-gear_assembly`, desarrollado por el usuario de Hugging Face yrpark en el marco del proyecto OpenViTac, una extensión del ecosistema openpi (Physical Intelligence) orientada a manipulación robótica con percepción táctil. El modelo parte del checkpoint `pi0.5` y está especializado en una tarea concreta de simulación: el ensamblaje de engranajes (*gear assembly*) con una pinza equipada con sensores táctiles GelSight. No es un modelo de lenguaje general, sino una política visomotora y táctil (vision-language-action, VLA) que produce acciones de robot a partir de observaciones multimodales.

La innovación principal de esta versión es el *contact-gated camera dropout*: durante el entrenamiento se elimina por completo la cámara de muñeca izquierda (`left_wrist_0_rgb`) en un 50 % de los fotogramas en los que se detecta contacto físico, de modo que la política debe aprender a decidir la acción también a partir de la señal táctil. En inferencia se utilizan todas las cámaras. El modelo se entrenó con pérdida de *flow matching* (behavior cloning), 5 000 pasos, batch 64, LoRA sobre los módulos Gemma de 2B y 300M, y 18 tokens táctiles.

El repositorio ocupa 6,4 GB e incluye únicamente el checkpoint final (`4999/`) con los parámetros de inferencia y las estadísticas de normalización; no se distribuye el `train_state/`. La evaluación en simulador está pendiente según la model card, por lo que no hay métricas de éxito publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (openpi) con codificador visual, torre Gemma 2B + Gemma 300M con LoRA y fusión de tokens táctiles (OpenViTac) |
| Parametros totales | no disponible (repo de 6,4 GB, incluye pesos base y adaptadores LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de acción robótica, no de texto) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | checkpoint openpi (directorio `params/` con pesos y `assets/` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: una política visomotora que combina un *backbone* de visión-lenguaje (Gemma 2B y Gemma 300M, ambos con adaptadores LoRA `gemma_2b_lora` y `gemma_300m_lora`) con un cabezal de acciones entrenado mediante *flow matching* como objetivo de behavior cloning. Sobre esta base, OpenViTac añade una vía táctil que codifica las lecturas de los sensores GelSight en 18 tokens (agregación `cls_pool2`) que se fusionan con los tokens visuales y de lenguaje. El horizonte de predicción de acciones es de 50 pasos.

El entrenamiento parte del checkpoint `yrpark/openvtla-gear_assembly` en el paso 19 999, conservando sus estadísticas de normalización, y aplica DAgger sobre una mezcla 50:50 de demostraciones (`openvitac/gear_assembly_gelsight`) y episodios de agregación de datos (`openvitac/gear_assembly_dagger_sel_gelsight`, 15 episodios y 4 551 fotogramas). Se realizaron 5 000 pasos con batch 64, semilla 42, LR 2,5e-05 con decaimiento coseno hasta 2,5e-06 y 200 pasos de *warmup*, en una única NVIDIA B200 durante aproximadamente tres horas. La pérdida final de entrenamiento se situó en 0,0011–0,0012. La innovación destacable es el *contact-gated camera dropout*: en fotogramas con contacto detectado (pinza no abierta, dedo a menos de 0,035 m y activación del detector `gear_assembly.npz`) se suprime la cámara de muñeca izquierda con probabilidad 0,5, forzando a la política a apoyarse en la modalidad táctil.

## Capacidades

- Generación de acciones robóticas de manipulación (ensamblaje de engranajes) a partir de observaciones visuales y táctiles.
- Percepción táctil multimodal mediante sensores GelSight, integrada como 18 tokens en la entrada del transformer.
- Control visomotor con *contact-gated camera dropout*, que le permite operar con información parcial de cámara cuando hay contacto.
- Predicción de secuencias de acción con horizonte de 50 pasos.
- Ejecución de políticas entrenadas con DAgger, lo que mejora la robustez frente a estados de error respecto a la imitación pura.
- No dispone de capacidades de lenguaje general, tool calling, agentes multi-paso ni generación de texto/código: es una política de acción especializada.

## Casos de uso

- Investigación en manipulación táctil: servir como punto de partida reproducible para estudiar cómo la fusión de señales GelSight mejora el ensamblaje fino en simulación, usando el checkpoint como referencia entrenada.
- Ensamblaje de precisión en simulación: ejecutar la política en el entorno `gear_assembly` de OpenViTac para evaluar estrategias de inserción de engranajes con tolerancias ajustadas.
- Ablación de modalidades sensoriales: comparar el rendimiento con y sin cámara de muñeca izquierda para cuantificar la contribución de la señal táctil, aprovechando que el modelo fue entrenado explícitamente para esa condición.
- Base para ajuste fino con DAgger: reutilizar el checkpoint `4999/` como inicialización para nuevas rondas de agregación de datos en tareas de ensamblaje similares.
- Estudio de *camera dropout* como regularización: analizar si la supresión condicionada por contacto reduce el sobreajuste a la cámara y mejora la generalización a oclusiones.
- Pipeline de evaluación de políticas VLA: integrar el modelo en `scripts/serve_policy.py` de tactile_base para pruebas automatizadas de inferencia y comparación con otros checkpoints openpi.
- Docencia y reproducción de experimentos: el repositorio incluye el log de entrenamiento completo (`train_log.txt`), lo que facilita reproducir la configuración en hardware B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación en simulador está pendiente (*Simulator evaluation: pending*) y solo reporta la pérdida final de entrenamiento (0,0011–0,0012 en los últimos pasos registrados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 6,4 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, más overhead de activaciones y del entorno de simulación.
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA B200; para inferencia se recomienda una GPU con al menos 16–24 GB de VRAM (A100, H100, L40S, RTX 4090) aunque no hay cifras oficiales.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB, aunque no está confirmado por el autor.
- Opciones de despliegue: servidor de políticas de openpi/tactile_base mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_gear_assembly_dagger_sel_vdrop_wrist --policy.dir checkpoints/.../4999`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_gear_assembly_dagger_sel_vdrop_wrist (r1) | no disponible (LoRA sobre Gemma 2B/300M) | horizonte 50 | Ensamblaje de engranajes con tacto | other | Hugging Face (yrpark) |
| yrpark/openvtla-gear_assembly | no disponible | horizonte 50 | Ensamblaje de engranajes (base, sin DAgger) | other | Hugging Face (yrpark) |
| pi0.5 (openpi, Physical Intelligence) | no disponible | no disponible | Política VLA generalista | no disponible | Repositorio openpi |
| Otros VLA táctiles (p. ej. variantes OpenViTac) | no disponible | no disponible | Manipulación con sensores táctiles | other | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo está entrenado para la tarea `gear_assembly` en simulación; no es utilizable fuera de ese entorno sin reentrenamiento.
- Evaluación pendiente: no hay métricas de éxito en simulador ni en robot real, por lo que se desconoce su rendimiento efectivo.
- Licencia `other`: no se especifican los términos exactos; es necesario contactar con el autor o revisar el repositorio antes de cualquier uso comercial.
- Dependencia del ecosistema: requiere el checkout de `tactile_base` (commit b9d783e) y la configuración `openvtla_gear_assembly_dagger_sel_vdrop_wrist`; no es un modelo autónomo.
- No incluye `train_state/`: no se puede reanudar el entrenamiento directamente desde el checkpoint distribuido.
- Riesgo de sobreajuste a la simulación: al entrenarse solo con datos simulados, la transferencia a robot real (sim-to-real) no está validada.
- El *camera dropout* solo se aplica en entrenamiento; en inferencia se usan todas las cámaras, lo que puede crear una discrepancia entre condiciones de entrenamiento y despliegue si alguna cámara falla en producción.
- Idiomas y sesgos: no aplica en el sentido habitual, pero la política puede heredar sesgos de las demostraciones y de la distribución de estados del simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel_vdrop_wrist-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-gear_assembly
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger (referenciada en la model card): `docs/dagger.md` dentro de tactile_base
- openpi (Physical Intelligence): no disponible en la información proporcionada
- Dataset de demostraciones: `openvitac/gear_assembly_gelsight` (referenciado, sin URL directa)
- Dataset DAgger: `openvitac/gear_assembly_dagger_sel_gelsight` (referenciado, sin URL directa)
