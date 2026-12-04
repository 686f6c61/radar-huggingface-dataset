# yrpark/openvtla-grasp_chip-dagger-r2

## Resumen

openvtla_grasp_chip_dagger (r2) es un fine-tune del modelo base OpenVTLA `yrpark/openvtla-grasp_chip`, construido sobre la arquitectura pi0.5 con extensiones de percepcion tactil AnyTouch2. Lo desarrolla el usuario de Hugging Face yrpark y esta orientado a una tarea robotica muy concreta: el agarre de una ficha (grasp_chip) en simulacion con sensores tactiles GelSight Mini. No es un modelo de lenguaje general, sino una politica visomotora y tactil (vision-language-action, VLA) para control de manipulacion.

El modelo se ha entrenado mediante DAgger (Dataset Aggregation) sobre el checkpoint base en el paso 19999, combinando demostraciones scriptadas y datos de correccion recogidos en dos rondas. La perdida es exclusivamente de flow matching (behavior cloning), con ajuste fino mediante LoRA sobre los modulos gemma_2b_lora y gemma_300m_lora. El entrenamiento se ejecuto en una unica GPU NVIDIA B200 durante aproximadamente tres horas.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (repo de 6,4 GB, codigo en tactile_base) para estudiar el ajuste fino con DAgger de politicas VLA con entrada tactil. La evaluacion en simulador esta pendiente segun la propia model card, por lo que no debe considerarse un modelo validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (VLA) con extension tactil AnyTouch2 y codificador OpenViTac; ajuste fino LoRA sobre gemma_2b_lora y gemma_300m_lora |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de lenguaje) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadisticas de normalizacion); no se incluye `train_state/` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `yrpark/openvtla-grasp_chip` en el paso 19999, conservando sus estadisticas de normalizacion. La arquitectura es una politica VLA pi0.5 aumentada con percepcion tactil: se incorporan 18 tokens tactiles obtenidos mediante `cls_pool2` a partir de senales de sensores GelSight Mini, procesadas con la libreria AnyTouch2 y el codificador OpenViTac. El horizonte de prediccion es de 50 pasos.

Los datos de entrenamiento combinan demostraciones scriptadas del dataset `openvitac/grasp_chip_gelsight` con datos DAgger de `openvitac/grasp_chip_dagger_gelsight`, muestreados 50:50. El conjunto DAgger (rondas r1 y r2) consta de 59 episodios y 26.336 fotogramas (25 segmentos de correccion y 34 exitos del modelo base), con anotacion del evento `event_impact` (272 positivos frente a 26.064 negativos). El ajuste fino se realizo durante 5.000 pasos, con batch de 64, tasa de aprendizaje 2,5e-5 con decaimiento coseno hasta 2,5e-6 y 200 pasos de warmup, usando unicamente perdida de flow matching. La perdida final de entrenamiento registrada fue de 0,0002 en los ultimos cinco pasos logueados (hasta el paso 4950). La cabeza de eventos se usa solo durante el entrenamiento; la inferencia es identica a la del modelo base.

## Capacidades

- Generacion de acciones de manipulacion robotica (politica visomotora) para la tarea de agarre de ficha en simulacion.
- Percepcion tactil integrada mediante 18 tokens procedentes de sensores GelSight Mini.
- Percepcion visual a traves del codificador OpenViTac.
- Prediccion de trayectorias de accion con horizonte de 50 pasos mediante flow matching.
- Aprendizaje por imitacion con correcciones humanas (DAgger), lo que permite refinar el comportamiento del modelo base.
- Anotacion interna de eventos de impacto (`event_impact`) durante el entrenamiento, no expuesta en inferencia.
- No se documentan capacidades de lenguaje, razonamiento simbolico, codigo, tool calling ni agentes multi-paso.

## Casos de uso

- Investigacion en aprendizaje por imitacion con DAgger: el modelo sirve como referencia reproducible para estudiar como las correcciones humanas mejoran una politica base en tareas de agarre.
- Manipulacion robotica con feedback tactil en simulacion: permite evaluar el efecto de incorporar tokens tactiles en una politica VLA frente a variantes puramente visuales.
- Desarrollo de pipelines de recogida y etiquetado de datos: el repositorio documenta el procedimiento (`docs/dagger.md`) para recolectar episodios con perturbaciones de deslizamiento no registradas.
- Reproduccion de experimentos: el checkpoint y el codigo (tactile_base, commit 14d4c57) permiten replicar el entrenamiento en una B200 en unas tres horas.
- Base para nuevos fine-tunes: al conservar las estadisticas de normalizacion del modelo base, puede reutilizarse como punto de partida para otras tareas de agarre con sensores GelSight.
- Evaluacion comparativa de estrategias de muestreo de datos: la mezcla 50:50 entre demostraciones scriptadas y DAgger permite analizar el impacto de la proporcion de datos de correccion.
- Despliegue en entornos de simulacion controlados mediante el servidor `serve_policy.py` de tactile_base, para pruebas de politica antes de transferir a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente. El unico dato de rendimiento es la perdida final de entrenamiento (0,0002, solo flow loss), que no constituye una metrica de evaluacion de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 6,4 GB, pero no se especifica el consumo en inferencia ni el numero de parametros.
- GPU de entrenamiento documentada: 1x NVIDIA B200 (entrenamiento de 5.000 pasos en aproximadamente 3 horas).
- GPU recomendadas para inferencia: no disponible; por la naturaleza del modelo (pi0.5 con modulos Gemma) es previsible que requiera GPU de datacenter, pero no hay dato confirmado.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor propio de tactile_base mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_grasp_chip_dagger --policy.dir checkpoints/openvtla_grasp_chip_dagger/r2/4999`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Estado |
|---|---|---|---|---|---|
| openvtla_grasp_chip_dagger (r2) | no disponible | no disponible | vision + tactil (GelSight Mini) | other | checkpoint publicado, evaluacion pendiente |
| yrpark/openvtla-grasp_chip (base) | no disponible | no disponible | vision + tactil | other | checkpoint base del que deriva este fine-tune |
| pi0.5 (arquitectura de referencia) | no disponible en la informacion | no disponible | vision + lenguaje + accion | no disponible | arquitectura subyacente |

No se dispone de datos de rendimiento de ninguno de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a la relacion de dependencia y a la modalidad de entrada.

## Limitaciones y advertencias

- La evaluacion en simulador esta pendiente: no hay evidencia publicada de que el fine-tune supere al modelo base en la tarea.
- El alcance es extremadamente estrecho: una unica tarea (grasp_chip) en simulacion con un sensor tactil concreto (GelSight Mini).
- La licencia es "other": no se especifican los terminos exactos, por lo que el uso comercial requiere consultar al autor antes de cualquier despliegue.
- No se documentan sesgos, pero al ser un modelo de politica entrenado con datos simulados, es probable que no generalice a condiciones reales no vistas (iluminacion, friccion, variaciones del objeto).
- Riesgo de sobreajuste a la distribucion de demostraciones scriptadas y a las perturbaciones concretas de DAgger (59 episodios, 26.336 fotogramas).
- La cabeza de eventos (`event_impact`) no esta disponible en inferencia, lo que limita la interpretabilidad del comportamiento.
- No se incluye `train_state/`, por lo que no es posible reanudar el entrenamiento desde el checkpoint publicado.
- No hay informacion sobre idiomas ni sobre capacidades de lenguaje; no debe emplearse como modelo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger-r2
- Modelo base: https://huggingface.co/yrpark/openvtla-grasp_chip
- Dataset de entrenamiento: https://huggingface.co/datasets/yrpark/openvitac-openvtla-data
- Codigo (tactile_base): https://github.com/YuriPark0123/tactile_base
