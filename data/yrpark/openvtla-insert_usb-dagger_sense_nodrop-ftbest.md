# yrpark/openvtla-insert_USB-dagger_sense_nodrop-ftbest

## Resumen

openvtla_insert_USB_dagger_sense_nodrop (ftbest) es un checkpoint de política robótica entrenado mediante fine-tuning sobre el modelo openvtla-insert_USB-dagger-r1, desarrollado por el usuario yrpark en el ecosistema openpi/pi0.5 y orientado a la manipulación táctil. El modelo resuelve una tarea concreta de inserción de un conector USB, empleando una arquitectura de mezcla de expertos (MoE) por modalidad sensorial ("per-sense"), con un módulo específico para la señal táctil. Se distribuye como pesos de un modelo de visión-lenguaje-acción (VLA) para control robótico, no como un modelo de lenguaje general.

El checkpoint corresponde a 3000 pasos de entrenamiento con un scheduler coseno que decae el learning rate de 2,5e-5 a 2,5e-6, partiendo de un modelo ya entrenado con DAgger en el paso 4999. Según la propia model card, esto lo hace no directamente comparable con las ejecuciones de 5000 pasos que parten del modelo base solo con demostraciones. El repositorio ocupa 9,7 GB e incluye parámetros, estadísticas de normalización, estado del optimizador y material de análisis de contribución por sentido. La evaluación en simulador está pendiente según el autor.

Es relevante ahora porque ejemplifica el estado del arte en VLA táctiles con arquitecturas MoE por modalidad, un área emergente para tareas de precisión donde la visión sola es insuficiente, como inserciones de conectores o ensamblaje fino. No obstante, se trata de un artefacto de investigación con licencia "other" y sin métricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) con mezcla de expertos por sentido (per-sense MoE), base pi0.5 / openpi |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (repo de 9,7 GB con directorios `params/`, `assets/`, `2999/train_state/`) |

## Arquitectura y entrenamiento

El modelo se basa en la familia openpi (pi0.5), un stack de visión-lenguaje-acción para control robótico, y añade una capa de mezcla de expertos por modalidad sensorial ("sense"), donde cada sentido (visión, táctil, propiocepción) dispone de un experto dedicado según el esquema descrito en `docs/moe.md` del repositorio `YuriPark0123/tactile_base`. El checkpoint se entrena con DAgger sobre el modelo `openvtla-insert_USB-dagger-r1` (paso 4999), no sobre el modelo base solo con demostraciones, y durante 3000 pasos con learning rate coseno de 2,5e-5 a 2,5e-6.

El autor advierte explícitamente que este fine-tuning no es directamente comparable con las ejecuciones de 5000 pasos desde el modelo base, y que reanudar el entrenamiento hasta 5000 pasos con `decay-steps 5000` haría subir el LR a ~1,1e-5 y decaer de nuevo, por lo que el resultado no sería idéntico a una ejecución continua. El repositorio incluye `train_log.txt` y, para modelos `_sense`, un directorio `contribution/` con scripts de análisis de contribución por sentido sobre los frames de entrenamiento. No se detallan el volumen de datos, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control robótico de manipulación para la tarea de inserción de conector USB, con política de acción entrenada por imitación (DAgger).
- Fusión multimodal con expertos separados por sentido, incluyendo señal táctil, lo que permite explotar información de contacto durante la inserción.
- Ejecución de políticas multi-paso en entornos simulados o reales, según el stack openpi.
- Capacidades de visión-lenguaje-acción heredadas de la base pi0.5 (percepción visual e instrucciones en lenguaje), aunque no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso en el sentido de LLM: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio como modelo general: no disponible; es un modelo específico de política robótica.

## Casos de uso

- Inserción de conectores USB en líneas de ensamblaje: el modelo ejecuta la política de inserción entrenada, usando la señal táctil para detectar contacto y corregir la alineación cuando la visión es ambigua.
- Investigación en VLA táctiles: sirve como checkpoint de referencia para estudiar el efecto de la MoE por sentido frente a arquitecturas sin experto táctil, comparando con el modelo base y con variantes de 5000 pasos.
- Ablación de contribución sensorial: el directorio `contribution/` permite analizar qué aporta cada modalidad a la política, útil para diseñar nuevos modelos táctiles.
- Reanudación y ajuste fino: el estado del optimizador en `2999/train_state/` permite continuar el entrenamiento hasta 5000 pasos o adaptarlo a una tarea de inserción similar.
- Prototipado de control fino en robótica de precisión: tareas de ensamblaje con tolerancias milimétricas donde la política aprendida por imitación con DAgger reduce el coste de programación manual.
- Docencia y experimentación con openpi: el checkpoint se puede cargar en el stack openpi para reproducir el pipeline de entrenamiento y evaluación en simulador (pendiente según el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación en simulador está pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 9,7 GB e incluye estado del optimizador, por lo que el tamaño real de los pesos de inferencia es menor pero no se especifica.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: el stack openpi (scripts `scripts/train.py` y carga de `params/` y `assets/` para inferencia); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_insert_USB_dagger_sense_nodrop (ftbest) | no disponible | no disponible | sin benchmarks publicados | other | Hugging Face |
| yrpark/openvtla-insert_USB-dagger-r1 | no disponible | no disponible | no disponible | other | Hugging Face |
| Modelo base pi0.5 / openpi | no disponible | no disponible | no disponible | según openpi | GitHub / Hugging Face |

No se dispone de datos de rendimiento de ninguno de los tres, por lo que la comparación cuantitativa no es posible con la información disponible.

## Limitaciones y advertencias

- Específico de una única tarea (inserción de USB); no es un modelo general ni un LLM.
- Entrenado 3000 pasos desde un checkpoint DAgger, no desde el modelo base; el autor advierte que no es comparable con ejecuciones de 5000 pasos.
- Reanudar el entrenamiento no reproduce una ejecución continua por el reschedule del learning rate.
- Evaluación en simulador pendiente: no hay evidencia publicada de éxito en la tarea.
- Licencia "other": es necesario revisar los términos del autor antes de cualquier uso comercial.
- Sin datos de sesgos, alucinación o cobertura idiomática; al ser un modelo de política, el riesgo relevante es el fallo de la política en condiciones no vistas.
- Artefacto de investigación con 0 descargas y 0 likes; sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-insert_USB-dagger_sense_nodrop-ftbest
- Modelo de partida (r1): https://huggingface.co/yrpark/openvtla-insert_USB-dagger-r1
- Repositorio de referencia táctil: https://github.com/YuriPark0123/tactile_base
