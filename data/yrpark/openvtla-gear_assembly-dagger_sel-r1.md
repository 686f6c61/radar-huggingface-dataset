# yrpark/openvtla-gear_assembly-dagger_sel-r1

## Resumen

`yrpark/openvtla-gear_assembly-dagger_sel-r1` es un ajuste fino por DAgger del modelo `yrpark/openvtla-gear_assembly`, un policy de robotica basado en la familia OpenPI (pi0.5) y en el framework OpenViTac para manipulacion tactil en simulacion. Lo desarrolla el usuario de Hugging Face yrpark y resuelve una tarea muy concreta: el ensamblaje de engranajes (gear assembly) con senal tactil GelSight en un entorno simulado. El modelo parte del checkpoint de 19.999 pasos del modelo base y se afina con una mezcla 50:50 de demostraciones y datos de DAgger.

La relevancia es acotada pero clara para quien investiga en visio-tacto-linguistico-action (VTLA): muestra como aplicar correccion interactiva (DAgger) sobre un policy preentrenado sin reentrenar desde cero, usando LoRA sobre los componentes gemma_2b y gemma_300m. El entrenamiento se hizo en una sola NVIDIA B200 durante 5.000 pasos con un batch de 64 y un horizonte de 50 pasos, con una perdida final de flow matching de 0,0005-0,0006.

No es un modelo de lenguaje general: es un policy de control para un simulador especifico, con inferencia identica a la del modelo base. El repositorio ocupa 6,4 GB e incluye solo el checkpoint final (carpeta `4999/`) con `params/` para inferencia y `assets/` con las estadisticas de normalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenPI (pi0.5) con adaptadores LoRA sobre gemma_2b y gemma_300m, framework OpenViTac con tokens tactiles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robotico, no conversacional) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` y `assets/`); sin safetensors ni GGUF declarados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del policy base `openvtla-gear_assembly`, construido sobre OpenPI (variante pi0.5) y el stack OpenViTac. La entrada combina observaciones visuales y tactiles: se usan 18 tokens tactiles obtenidos con `cls_pool2` a partir de senales GelSight. El ajuste se hace con LoRA sobre dos modulos Gemma (2B y 300M), lo que permite adaptar el policy sin actualizar todos los pesos. La funcion de perdida es flow matching (behavior cloning), coherente con el modelo base.

Los datos de entrenamiento combinan las demos `openvitac/gear_assembly_gelsight` con el conjunto DAgger `openvitac/gear_assembly_dagger_sel_gelsight` (15 episodios, 4.551 frames), muestreados 50:50. El entrenamiento duro 5.000 pasos con batch 64, semilla 42, LR 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, sobre una NVIDIA B200. Se conservan las estadisticas de normalizacion del modelo base (step 19999). La perdida final de entrenamiento registrada esta entre 0,0005 y 0,0006 en los ultimos pasos. La evaluacion en simulador esta pendiente segun la model card.

## Capacidades

- Control de robot para la tarea de ensamblaje de engranajes en simulacion, con horizonte de accion de 50 pasos.
- Percepcion visio-tactil: integra imagenes y senales tactiles GelSight (18 tokens tactiles).
- Aprendizaje por imitacion con correccion interactiva (DAgger) sobre un policy preentrenado.
- Ajuste eficiente mediante LoRA (gemma_2b_lora y gemma_300m_lora).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM.
- No hay capacidades multilingues declaradas: no es un modelo de texto conversacional.
- No se documentan modos especiales (thinking, vision general, audio) mas alla del pipeline visio-tactil de control.

## Casos de uso

- Investigacion en aprendizaje por imitacion: servir como referencia de como aplicar DAgger sobre un policy OpenPI preentrenado para reducir el error de distribucion en tareas de contacto.
- Ensamblaje simulado de engranajes: desplegar el checkpoint en `tactile_base` con `scripts/serve_policy.py` para evaluar el comportamiento del policy en el simulador `gear_assembly`.
- Estudio de senales tactiles: analizar como los 18 tokens tactiles (cls_pool2) influyen en la politica de agarre y ensamblaje.
- Baseline para comparativas de fine-tuning: medir el efecto de 5.000 pasos de DAgger con LoRA frente al modelo base en la misma tarea.
- Reproducibilidad de experimentos: el repo incluye `train_log.txt` y estadisticas de normalizacion, util para replicar el ajuste con la misma semilla y configuracion.
- Transferencia a otras tareas de contacto: reutilizar el esquema LoRA + DAgger en tareas de insercion o montaje con sensores GelSight similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion en simulador esta pendiente y solo reporta la perdida de entrenamiento final (0,0005-0,0006 en los ultimos pasos registrados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 6,4 GB, pero no se detalla el consumo en GPU.
- GPU de entrenamiento documentada: 1x NVIDIA B200.
- GPU recomendadas para inferencia: no disponible; por el stack OpenPI/pi0.5 se espera necesitar GPU de datacenter, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada.
- Despliegue: `tactile_base` con `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_gear_assembly_dagger_sel --policy.dir checkpoints/openvtla_gear_assembly_dagger_sel/r1/4999`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yrpark/openvtla-gear_assembly-dagger_sel-r1 | no disponible | no disponible | Ensamblaje de engranajes (sim, tactil) | other | Hugging Face |
| yrpark/openvtla-gear_assembly (base) | no disponible | no disponible | Ensamblaje de engranajes (sim, tactil) | other | Hugging Face |
| Otros policies OpenPI/pi0.5 publicos | no disponible | no disponible | Control robotico general | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (ensamblaje de engranajes) y un unico simulador; no generaliza a otras tareas sin reentrenamiento.
- Evaluacion en simulador pendiente: no hay evidencia publicada de rendimiento real.
- No es un modelo de lenguaje: no admite conversacion, tool calling ni generacion de texto libre.
- Licencia "other": es necesario revisar los terminos del autor antes de cualquier uso comercial.
- Dependencia fuerte del stack `tactile_base` y de la configuracion `openvtla_gear_assembly_dagger_sel`; la inferencia requiere replicar esa configuracion.
- El checkpoint no incluye `train_state/`, por lo que no se puede reanudar el entrenamiento tal cual desde el repo.
- Riesgo de sobreajuste a las 15 episodios de DAgger (4.551 frames); la diversidad de datos es limitada.
- No se documentan sesgos, pero al ser un policy de simulacion no se debe asumir validez en robot real sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-gear_assembly
- Repositorio de codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` (dentro del repo tactile_base)
