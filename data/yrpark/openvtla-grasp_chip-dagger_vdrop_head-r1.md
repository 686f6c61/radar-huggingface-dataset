# yrpark/openvtla-grasp_chip-dagger_vdrop_head-r1

## Resumen

`openvtla_grasp_chip_dagger_vdrop_head` (r1) es un ajuste fino por DAgger del modelo `yrpark/openvtla-grasp_chip`, un policy de robotica basado en la familia openpi/pi0.5 y en la arquitectura OpenViTac para manipulacion tactil en simulacion. Lo desarrolla el usuario yrpark y esta pensado para una tarea concreta: el agarre de una ficha (grasp_chip) con un dedo GelSight que aporta senal tactil. No es un modelo de lenguaje general, sino una politica visomotora que mapea observaciones (imagenes de camara y lecturas tactiles) a acciones de robot.

La innovacion principal es el "contact-gated camera dropout": durante el entrenamiento, cuando el detector de contacto indica que el dedo esta tocando el objeto, la camara base se elimina por completo de la entrada con probabilidad 0,5. Esto fuerza a la politica a que la accion sea decidible tambien a partir del tacto, y no solo de la vision. En inferencia se usan todas las camaras.

El modelo parte del checkpoint step 19999 de `openvtla_grasp_chip` y se entrena con 59 episodios (26.336 frames) mezclados 50:50 entre demostraciones y datos DAgger. Es relevante como ejemplo de ajuste con correcciones humanas y de integracion de modalidad tactil en politicas de agarre, aunque su evaluacion en simulador esta pendiente y su alcance es muy especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | openpi / pi0.5 con backbone OpenViTac (gemma_2b + gemma_300m), adaptadores LoRA |
| Parametros totales | no disponible (repo de 6,4 GB; incluye pesos y assets) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con norm stats) |

## Arquitectura y entrenamiento

El modelo se construye sobre la familia openpi (pi0.5), con dos componentes tipo Gemma (2B y 300M) adaptados mediante LoRA (`gemma_2b_lora` y `gemma_300m_lora`). La entrada combina imagenes de camara con senal tactil codificada en 18 tokens tactiles (pooling `cls_pool2`). La salida es una secuencia de acciones con horizonte 50, entrenada con flow matching como funcion de perdida de imitacion (behavior cloning).

El entrenamiento parte del step 19999 de `yrpark/openvtla_grasp_chip` conservando sus estadisticas de normalizacion. Los datos son 59 episodios (26.336 frames) de `openvitac/grasp_chip_gelsight` (demostraciones) y `openvitac/grasp_chip_dagger_gelsight` (DAgger), muestreados 50:50. Se ejecutan 5.000 pasos con batch 64, semilla 42, LR 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, en una NVIDIA B200 durante aproximadamente 3 horas. La perdida final de entrenamiento registrada es 0,0003 (ultimos 5 pasos logueados, hasta el paso 4950). El rasgo tecnico distintivo es el contact-gated camera dropout descrito en el resumen, que actua solo en entrenamiento y no anade termino de perdida.

## Capacidades

- Generacion de acciones de robot para la tarea de agarre de ficha en simulacion (grasp_chip).
- Fusion de vision y tacto: usa imagenes de camara y lecturas de sensor GelSight.
- Robustez a oclusion de camara: entrenado para decidir la accion solo con tacto en frames de contacto.
- Condicionamiento por deteccion de contacto mediante el detector `contact_probes/grasp_chip.npz`.
- Imitacion de politicas (behavior cloning) con flow matching y horizonte de 50 acciones.
- No se documentan capacidades de lenguaje, codigo, matematicas, tool calling ni agentes multi-paso.

## Casos de uso

- Investigacion en agarre tactil: servir la politica en un checkout de `tactile_base` para reproducir el experimento de agarre de ficha y comparar con el modelo base sin DAgger.
- Estudio de robustez ante perdida de vision: el dropout de camara permite analizar como se comporta la politica cuando la vision falla y el tacto debe sostener la decision.
- Ajuste con correcciones humanas: sirve de plantilla para aplicar DAgger sobre un policy preentrenado y medir la mejora en tareas de contacto.
- Benchmark interno de politicas visomotrices: usar el checkpoint como referencia en experimentos de manipulacion con sensor GelSight en simulador.
- Desarrollo de pipelines de entrenamiento: el repo incluye `train_log.txt` y estructura de checkpoint openpi, util para replicar el flujo con LoRA y flow matching.
- Base para nuevos fine-tunes: al conservar norm stats del modelo original, se puede partir de este checkpoint para variantes de la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente. El unico dato de rendimiento es la perdida final de entrenamiento (0,0003 en los ultimos pasos logueados), que no constituye una metrica de evaluacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 6,4 GB y el entrenamiento se hizo en una NVIDIA B200.
- GPU recomendadas: NVIDIA B200 (usada para el fine-tune); para inferencia no se especifica.
- Cabe en GPU consumer: no confirmado; no hay datos de cuantizacion ni de requisitos minimos.
- Despliegue: mediante `scripts/serve_policy.py` de `tactile_base` con `uv run`, apuntando al directorio `checkpoints/openvtla_grasp_chip_dagger_vdrop_head/r1/4999`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_grasp_chip_dagger_vdrop_head (r1) | no disponible | horizonte 50 | pendiente en simulador | other | Hugging Face |
| yrpark/openvtla-grasp_chip (base) | no disponible | horizonte 50 | no disponible | other | Hugging Face |
| Otros policies openpi/pi0.5 | no disponible | no disponible | no disponible | segun modelo | no disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especifico: solo cubre la tarea grasp_chip en simulacion; no es generalizable a otras tareas sin reentrenamiento.
- Evaluacion en simulador pendiente: no hay evidencia publicada de exito de la politica.
- No es un modelo linguistico: no soporta generacion de texto, codigo ni tool calling.
- Licencia "other": es necesario revisar los terminos del autor antes de uso comercial o redistribucion.
- Dependencia del codigo `tactile_base` (commit b9d783e) y del detector de contacto para reproducir el comportamiento.
- El dropout de camara solo se aplica en entrenamiento; en inferencia se usan todas las camaras, por lo que el comportamiento con vision degradada no esta garantizado.
- Riesgo de sobreajuste a los 59 episodios y a la distribucion del simulador; no se documenta validacion fuera de distribucion.
- No se documentan sesgos, pero al ser un modelo de robotica el riesgo relevante es de fallo fisico en el agarre, no de sesgo linguistico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_vdrop_head
- Modelo base: https://huggingface.co/yrpark/openvtla-grasp_chip
- Codigo tactile_base: https://github.com/YuriPark0123/tactile_base
