# yrpark/openvtla-grasp_chip-dagger_vdrop-r1

## Resumen

openvtla_grasp_chip_dagger_vdrop (r1) es un ajuste fino por DAgger del modelo `yrpark/openvtla-grasp_chip`, un policy de robotica basado en la familia OpenViTac y el framework openpi (pi0.5). El autor, yrpark, parte del checkpoint de 19.999 pasos de su modelo previo y lo reentrena con una mezcla de demostraciones y episodios de DAgger para la tarea de agarre de una ficha (grasp_chip) en simulacion con sensores tactiles GelSight.

La innovacion principal es el "contact-gated camera dropout": durante el entrenamiento, en las fases en que el gripper esta en contacto con el objeto (detectado mediante un detector de contacto tactil), cada camara se elimina por completo de la entrada con probabilidad 0,3. Asi se fuerza a que la accion sea decidible tambien a partir del tacto, sin anadir ninguna perdida adicional. En inferencia se usan todas las camaras.

El modelo tiene un tamano de repositorio de 6,4 GB, emplea ajuste fino con LoRA sobre los modulos gemma_2b_lora y gemma_300m_lora, y usa flow matching como funcion de perdida de clonacion de comportamiento. La evaluacion en simulador esta pendiente segun la model card, por lo que no hay metricas de rendimiento publicadas. La licencia es "other", sin especificar terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy de robotica basada en openpi (pi0.5) con modulos Gemma (gemma_2b_lora + gemma_300m_lora) y encoder tactil OpenViTac |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de lenguaje general) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo se construye sobre openpi (pi0.5), un policy de vision-lenguaje-accion que combina un backbone Gemma de 2B parametros (ajustado con LoRA) y un modulo Gemma de 300M, con un encoder tactil OpenViTac que aporta 18 tokens tactiles mediante `cls_pool2`. La salida es una secuencia de acciones con horizonte 50, entrenada con flow matching como perdida de clonacion de comportamiento.

El entrenamiento parte del checkpoint de 19.999 pasos de `yrpark/openvtla-grasp_chip`, conservando sus estadisticas de normalizacion. Los datos combinan las demostraciones `openvitac/grasp_chip_gelsight` y los episodios DAgger `openvitac/grasp_chip_dagger_gelsight` (59 episodios, 26.336 frames), muestreados 50:50. Se realizaron 5.000 pasos con batch 64, semilla 42, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 (warmup de 200), sobre una unica NVIDIA B200 en aproximadamente 3 horas. La perdida final de entrenamiento se situo en 0,0011-0,0014 en los ultimos pasos registrados. La innovacion clave, el contact-gated camera dropout, elimina camaras enteras de la entrada con p=0,3 solo en frames con contacto detectado (gripper no abierto, dedo a menos de 0,035 m y activacion del detector de contacto `grasp_chip.npz`).

## Capacidades

- Control robotico de agarre (grasp) de una ficha en simulacion, con salida de acciones de horizonte 50.
- Fusion multimodal de vision y tacto: integra imagenes de camaras y senales de sensores GelSight.
- Robustez a la ausencia de vision en fases de contacto, gracias al entrenamiento con dropout de camaras.
- Clonacion de comportamiento (behavior cloning) con flow matching.
- Aprendizaje por DAgger: incorpora correcciones de un experto sobre las trayectorias del policy.
- Ajuste fino eficiente con LoRA sobre los modulos Gemma.
- No soporta tool calling, agentes de lenguaje ni capacidades multilingues: es un policy de accion, no un modelo de proposito general.

## Casos de uso

- Investigacion en manipulacion robotica con tacto: sirve como punto de partida para experimentos de agarre con sensores GelSight en simulacion, ya que el checkpoint es directamente servible con el script `serve_policy.py`.
- Estudio de robustez viso-tactil: el contact-gated camera dropout permite analizar como un policy aprende a decidir acciones a partir del tacto cuando la vision falla o se ocluye.
- Baseline para DAgger: el modelo puede usarse como referencia para comparar tecnicas de agregacion de datasets en tareas de agarre.
- Desarrollo de pipelines de evaluacion en simulador: integrable en un checkout de tactile_base para lanzar rollouts y medir tasas de exito (evaluacion aun pendiente por el autor).
- Transferencia a hardware real: como policy entrenado en simulacion, puede servir de inicializacion para ajuste fino en un entorno fisico con sensores tactiles equivalentes.
- Docencia y reproduccion: el repositorio incluye el log completo de entrenamiento y la configuracion, lo que facilita reproducir el experimento en una sola GPU B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 6,4 GB y el backbone incluye un Gemma de 2B en LoRA, por lo que se requiere una GPU con memoria suficiente para cargar el checkpoint completo (orientativamente 16-24 GB, dato no confirmado por el autor).
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200; para inferencia se recomienda una GPU de datacenter (A100, H100, B200) o una consumer de gama alta con VRAM suficiente.
- Cabe en consumer GPU: no confirmado; probablemente en RTX 4090 (24 GB) si el checkpoint se carga sin cuantizar, aunque no hay dato oficial.
- Opciones de despliegue: servidor de policies de openpi mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_grasp_chip_dagger_vdrop --policy.dir checkpoints/openvtla_grasp_chip_dagger_vdrop/r1/4999` dentro de un checkout de tactile_base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_grasp_chip_dagger_vdrop r1 | no disponible | no disponible (horizonte 50) | evaluacion pendiente | other | Hugging Face (0 descargas) |
| yrpark/openvtla-grasp_chip | no disponible | no disponible | no disponible | other | Hugging Face (modelo base) |
| Otros policies openpi/pi0.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion en simulador pendiente: no hay evidencia publicada de tasa de exito ni de robustez en rollouts.
- Especifico de una unica tarea (grasp_chip) y de un unico entorno de simulacion; no es un modelo generalista.
- Dependencia de sensores tactiles GelSight y de un detector de contacto concreto (`grasp_chip.npz`); no funcionara fuera de esa configuracion sin adaptacion.
- Licencia "other" sin terminos explicitos: es necesario contactar con el autor antes de cualquier uso comercial.
- Riesgo de sobreajuste al simulador y de brecha sim-a-real no cuantificada.
- No incluye `train_state/` en el checkpoint, lo que limita reanudar el entrenamiento desde el estado exacto.
- Sin datos sobre sesgos, alucinacion o limitaciones de idioma, ya que no es un modelo de lenguaje general.
- Cero descargas y cero likes en el momento de la consulta: ecosistema de validacion practicamente nulo.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip_dagger_vdrop-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-grasp_chip
- Codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` (dentro del repositorio tactile_base)
