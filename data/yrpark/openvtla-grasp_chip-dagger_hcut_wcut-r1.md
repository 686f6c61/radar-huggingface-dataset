# yrpark/openvtla-grasp_chip-dagger_hcut_wcut-r1

## Resumen

openvtla_grasp_chip_dagger_hcut_wcut (r1) es un fine-tune mediante DAgger del modelo de robotica openvtla-grasp_chip, desarrollado por el usuario yrpark sobre el marco OpenViTac y la familia pi0.5 de openpi. El modelo parte del checkpoint de openvtla-grasp_chip en el paso 19999 y se entrena especificamente para una tarea de manipulacion: el agarre de una ficha (grasp_chip) en simulacion con sensores tactiles GelSight. Su proposito es mejorar la politica base incorporando datos de correccion humana mediante DAgger, una tecnica de aprendizaje por imitacion interactivo que reduce la deriva del agente fuera de distribucion.

La innovacion principal del modelo es la gestion del corte de camaras en contacto (contact camera cut): cuando el gripper esta cerrado y el detector de contacto tactil se activa, las camaras base_0_rgb y left_wrist_0_rgb se eliminan de la entrada, tanto en entrenamiento como en inferencia. Esto fuerza al modelo a depender de la senal tactil durante el contacto fisico, donde la vision resulta menos informativa.

Arquitectura pi0.5 con adaptadores LoRA sobre los modulos gemma_2b y gemma_300m, entrenada con perdida de flow matching (behavior cloning). El repositorio ocupa 6,4 GB e incluye el checkpoint final (paso 4999) con pesos de inferencia y estadisticas de normalizacion. La evaluacion en simulador esta pendiente segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pi0.5 (openpi) con adaptadores LoRA sobre gemma_2b y gemma_300m |
| Parametros totales | no disponible (depende del backbone pi0.5 base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con norm stats) |

## Arquitectura y entrenamiento

El modelo se construye sobre pi0.5, la familia de politicas vision-language-action de openpi. La adaptacion se realiza con LoRA (gemma_2b_lora + gemma_300m_lora) sobre el checkpoint base openvtla-grasp_chip en el paso 19999, cuyas estadisticas de normalizacion se conservan. El entrenamiento emplea perdida de flow matching para behavior cloning, con horizonte de accion de 50 pasos y 18 tokens tactiles (cls_pool2) procedentes de sensores GelSight. La entrada combina imagenes de camaras (base_0_rgb, left_wrist_0_rgb) y senal tactil, con el corte de camaras activado durante el contacto.

Los datos de entrenamiento combinan demostraciones del dataset openvitac/grasp_chip_gelsight y episodios de DAgger de openvitac/grasp_chip_dagger_gelsight (59 episodios, 26.336 frames), muestreados 50:50 entre demo y DAgger. El entrenamiento se ejecuto 5.000 pasos con batch 64, semilla 42, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 (warmup de 200 pasos), en una NVIDIA B200 durante aproximadamente 3 horas. La perdida final de entrenamiento se situo en 0,0044-0,0045 en los ultimos pasos registrados.

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea de agarre de ficha en simulacion.
- Fusion multimodal de vision (camaras base y muneca) y tacto (GelSight, 18 tokens tactiles).
- Deteccion de contacto en linea mediante el detector `src/openpi/tactile/contact_probes/grasp_chip.npz`, que activa el corte de camaras.
- Comportamiento de politica entrenado por imitacion (behavior cloning) con correcciones DAgger.
- No dispone de capacidades de lenguaje natural, tool calling, agentes genericos ni razonamiento multi-paso fuera del bucle de control.
- Capacidades multilingues no aplicables.

## Casos de uso

- Investigacion en aprendizaje por imitacion interactivo: el modelo sirve como referencia para estudiar como el DAgger mejora una politica base en tareas de agarre con contacto fisico.
- Manipulacion tactil en simulacion: adecuado para experimentos donde la vision se degrada durante el contacto y la senal GelSight debe asumir el control, gracias al corte de camaras.
- Benchmark de fusion viso-tactil: util para comparar arquitecturas que combinan imagenes y sensores tactiles en tareas de grasping.
- Reproduccion de experimentos openpi: el checkpoint y el script de servicio permiten replicar la inferencia con `serve_policy.py` en un checkout de tactile_base.
- Desarrollo de pipelines de evaluacion en simulador: integrable en entornos simulados para medir tasas de exito de agarre antes de transferir a hardware real.
- Estudio de adaptacion LoRA en politicas VLA: ejemplo de fine-tune eficiente (5.000 pasos, una GPU B200) sobre un backbone pi0.5 congelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion en simulador esta pendiente. Solo se reporta la perdida final de entrenamiento (0,0044-0,0045 en los ultimos pasos registrados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 6,4 GB, lo que da una cota inferior orientativa del espacio de pesos.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200; para inferencia se requiere una GPU compatible con openpi/pi0.5 (no se especifica el minimo).
- Cabe en GPU de consumo: no disponible; depende del backbone pi0.5 y de si se aplica cuantizacion, dato no proporcionado.
- Opciones de despliegue: servidor openpi mediante `uv run scripts/serve_policy.py policy:checkpoint` con el config `openvtla_grasp_chip_dagger_hcut_wcut`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_grasp_chip_dagger_hcut_wcut (r1) | no disponible (LoRA sobre pi0.5) | no disponible (horizonte 50) | Grasp_chip sim con tacto | other | Hugging Face (yrpark) |
| yrpark/openvtla-grasp_chip | no disponible | no disponible | Grasp_chip sim con tacto | other | Hugging Face (modelo base) |
| pi0.5 (openpi) | no disponible | no disponible | VLA generalista | no disponible | openpi |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre la tarea grasp_chip en simulacion; no es un modelo generalista.
- Evaluacion en simulador pendiente: no hay evidencia publicada de tasa de exito ni de transferencia a robot real.
- El corte de camaras depende de un detector de contacto concreto (`grasp_chip.npz`); un fallo del detector altera la distribucion de entrada en inferencia.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial; no se detallan en la model card.
- Riesgo de sobreajuste a la distribucion de demos y DAgger (59 episodios, 26.336 frames); cobertura limitada de escenarios.
- Sin datos sobre sesgos, idiomas ni alucinacion aplicables, al no ser un modelo de lenguaje.
- El checkpoint no incluye `train_state/`, por lo que no es directamente reanudable para entrenamiento sin pasos adicionales.
- Requiere el ecosistema tactile_base y openpi para su ejecucion; no es desplegable de forma autonoma fuera de ese entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip_dagger_hcut_wcut-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-grasp_chip
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` (dentro de tactile_base)
