# yrpark/pi05-vision-insert_USB-dagger_hcut_wcut-r1

## Resumen

pi05_vision_insert_USB_dagger_hcut_wcut (r1) es un ajuste fino mediante DAgger del modelo yrpark/pi05-vision-insert_USB, un modelo de politica visomotora basado en la arquitectura pi0.5 (openpi) orientado a tareas de manipulacion robotica en simulacion. Lo desarrolla el usuario yrpark y esta especializado en la tarea insert_USB del entorno OpenViTac, un escenario de insercion de precision en el que el robot debe alinear y encajar un conector USB.

La particularidad de esta variante es que es estrictamente vision-only: no utiliza tokens tactiles en ningun momento. Su proposito declarado es servir como control experimental frente a los modelos que si incorporan tacto, empleando exactamente los mismos datos y ajustes de entrenamiento. Ademas aplica un mecanismo de contact camera cut: cuando el detector de contacto indica que el agarre esta en contacto, las camaras base_0_rgb y left_wrist_0_rgb se eliminan de la entrada, tanto en entrenamiento como en inferencia.

El modelo parte del checkpoint paso 19999 de su predecesor, se entrena con perdida de flow matching (behavior cloning) durante 5000 pasos con LoRA sobre los modulos gemma_2b_lora y gemma_300m_lora, y se distribuye como checkpoint de openpi de 6,3 GB. Es relevante para investigadores en robotica de imitacion que necesiten una linea base sin tacto para comparar el valor anadido de la modalidad tactil en tareas de contacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi) con adaptadores LoRA (gemma_2b_lora + gemma_300m_lora); politica visomotora con flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (incluye entrada de lenguaje como condicionamiento) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (directorio `params/` y `assets/` con norm stats); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura pi0.5 del ecosistema openpi, una politica de accion basada en flow matching que combina un backbone de lenguaje (Gemma 2B y Gemma 300M, ambos adaptados con LoRA) con entradas visuales y de propiocepcion. En esta variante no se incorporan tokens tactiles: las unicas entradas son imagenes de camara, propiocepcion y lenguaje. El ajuste fino se realiza sobre el checkpoint paso 19999 de yrpark/pi05-vision-insert_USB, conservando sus estadisticas de normalizacion.

El entrenamiento usa una mezcla 50:50 de demostraciones (openvitac/insert_USB_gelsight) y datos DAgger (openvitac/insert_USB_dagger_gelsight), con un total de 91 episodios y 14 956 fotogramas. Se ejecutan 5000 pasos con batch de 64, semilla 42, tasa de aprendizaje 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, sobre una unica NVIDIA B200 en aproximadamente 2 horas y 45 minutos. La perdida final de entrenamiento se situa en 0,0024-0,0026 en los ultimos pasos registrados. La innovacion destacable es el contact camera cut: un detector de contacto (contact_probes/insert_USB.npz) calculado en linea en inferencia decide cuando retirar las camaras de la entrada, de modo que el modelo nunca ve informacion tactil y en fase de contacto solo dispone de propiocepcion y lenguaje.

## Capacidades

- Generacion de acciones de robot para la tarea de insercion USB en simulacion (control de politica visomotora).
- Condicionamiento por lenguaje: acepta instrucciones en lenguaje natural como entrada.
- Percepcion visual mediante camaras base_0_rgb y left_wrist_0_rgb (retiradas dinamicamente en fase de contacto).
- Entrada de propiocepcion del robot.
- Razonamiento multi-paso implicito dentro del horizonte de accion de 50 pasos.
- Aprendizaje por imitacion con datos DAgger para corregir derivas de la politica.
- No soporta tool calling ni function calling.
- No dispone de vision generativa, audio ni modo thinking.

## Casos de uso

- Linea base experimental sin tacto: sirve para cuantificar cuanto aporta la modalidad tactil comparando su rendimiento con los modelos tactiles entrenados sobre los mismos datos y ajustes.
- Investigacion en imitacion con DAgger: permite estudiar el efecto del entrenamiento con datos de correccion humana en tareas de insercion de precision.
- Estudio del contact camera cut: util para analizar como afecta a la politica la retirada de camaras en fase de contacto frente a mantenerlas.
- Reproduccion de experimentos: el checkpoint y el log de entrenamiento permiten replicar el ajuste en un checkout de tactile_base con el comando de servicio documentado.
- Evaluacion de LoRA en politicas roboticas: al adaptar solo modulos gemma_2b_lora y gemma_300m_lora, es util para medir la eficiencia de LoRA frente a ajuste completo en este dominio.
- Docencia y prototipado en robotica de manipulacion: escenario acotado (insert_USB) que facilita demostrar pipelines de politica visomotora en simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion en simulador esta pendiente y solo reporta la perdida final de entrenamiento (0,0024-0,0026).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 6,3 GB, lo que da una referencia del orden de magnitud de los pesos.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una NVIDIA B200.
- Cabe en GPU de consumo: no disponible; no se especifican requisitos de inferencia.
- Opciones de despliegue: servidor de openpi mediante `uv run scripts/serve_policy.py` con la configuracion `pi05_vision_insert_USB_dagger_hcut_wcut`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_vision_insert_USB_dagger_hcut_wcut (r1) | no disponible | no disponible (horizonte 50) | No (vision-only) | other | Hugging Face |
| yrpark/pi05-vision-insert_USB | no disponible | no disponible | No | other | Hugging Face |
| Modelos tactiles de OpenViTac (insert_USB) | no disponible | no disponible | Si | no disponible | Referenciados en la model card |

## Limitaciones y advertencias

- Especializado exclusivamente en la tarea insert_USB en simulacion; no es un modelo de proposito general.
- Evaluacion en simulador pendiente: no hay evidencia publicada de su rendimiento en tarea.
- No utiliza informacion tactil, por lo que en fase de contacto dispone solo de propiocepcion y lenguaje, lo que puede degradar la precision en inserciones finas.
- El contact camera cut depende de un detector de contacto calculado en linea; fallos del detector alteran las entradas del modelo.
- Licencia "other": no se detallan condiciones de uso comercial; es necesario consultar los terminos del autor antes de cualquier despliegue productivo.
- Sesgos y riesgo de alucinacion: no documentados; al ser una politica de acciones, el riesgo se manifiesta como acciones erroneas mas que como texto inventado.
- Idiomas soportados no especificados; la entrada de lenguaje no esta validada mas alla de las instrucciones de entrenamiento.
- El checkpoint no incluye `train_state/`, solo `params/` y `assets/`, lo que limita reanudar el entrenamiento desde este artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-insert_USB-dagger_hcut_wcut
- Modelo base: https://huggingface.co/yrpark/pi05-vision-insert_USB
- Repositorio de codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: docs/dagger.md (dentro del repositorio tactile_base)
- Dataset de demostraciones: openvitac/insert_USB_gelsight
- Dataset DAgger: openvitac/insert_USB_dagger_gelsight
