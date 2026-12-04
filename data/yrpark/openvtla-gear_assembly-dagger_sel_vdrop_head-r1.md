# yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1

## Resumen

`openvtla_gear_assembly_dagger_sel_vdrop_head` (r1) es un ajuste fino mediante DAgger del modelo `yrpark/openvtla-gear_assembly`, un policy de robotica basado en OpenViTac y en la arquitectura pi0.5 de OpenPI. Lo desarrolla el usuario de Hugging Face yrpark y esta orientado a una tarea muy concreta de manipulacion: el ensamblaje de engranajes (gear assembly) en simulacion, con entrada visual y tactoril (sensores GelSight). El problema que aborda es el de la robustez ante el fallo de la camara: en lugar de depender solo de la vision, entrena al policy para que la accion sea decidible tambien a partir del tacto.

La innovacion principal es un "contact-gated camera dropout": durante el entrenamiento, cuando el gripper esta en contacto con la pieza (gripper no abierto, dedo a menos de 0.035 m y el detector de contacto `gear_assembly.npz` se activa), se elimina por completo la camara `base_0_rgb` de la entrada con probabilidad 0.5, sin anadir ninguna perdida extra. En inferencia se usan todas las camaras. El modelo parte del checkpoint `yrpark/openvtla-gear_assembly` en el paso 19999 y se entrena con LoRA sobre los modulos `gemma_2b_lora` y `gemma_300m_lora`.

El repositorio ocupa 6.4 GB e incluye el checkpoint final de OpenPI en el directorio `4999/`. No hay descargas ni likes registrados, la evaluacion en simulador esta pendiente y la licencia figura como "other", por lo que su uso comercial requiere revisar los terminos del proyecto original. Es, por tanto, un artefacto de investigacion muy especializado, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy de robotica OpenViTac sobre pi0.5 (OpenPI), con adaptadores LoRA sobre gemma_2b y gemma_300m |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no conversacional) |
| Licencia | other |
| Formato de pesos | checkpoint OpenPI (`4999/params/` para inferencia, `4999/assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo se construye sobre pi0.5 a traves de OpenPI y anade una rama tactoril de OpenViTac. La entrada combina imagenes de camara (`base_0_rgb`, entre otras) y senales de tacto de sensores GelSight, codificadas en 18 tokens tactoriles mediante `cls_pool2`. La salida es una secuencia de acciones de horizonte 50, generada con flow matching como funcion de perdida (behavior cloning). El ajuste se aplica con LoRA sobre los modulos `gemma_2b_lora` y `gemma_300m_lora`, sin reentrenar los pesos completos.

El entrenamiento parte del paso 19999 del modelo base y conserva sus estadisticas de normalizacion. Los datos combinan demostraciones de `openvitac/gear_assembly_gelsight` y episodios DAgger de `openvitac/gear_assembly_dagger_sel_gelsight` (15 episodios, 4.551 frames), muestreados 50:50. Se ejecutan 5.000 pasos con batch 64, semilla 42, learning rate de 2.5e-05 con decaimiento coseno hasta 2.5e-06 y warmup de 200 pasos, durante aproximadamente 3 horas y 14 minutos en una NVIDIA B200. La perdida final de entrenamiento se situa entre 0.0005 y 0.0006 en los ultimos pasos registrados (hasta el paso 4950). El mecanismo de dropout de camara condicionado al contacto se aplica solo en entrenamiento, sin termino adicional en la perdida.

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea de ensamblaje de engranajes en simulacion.
- Percepcion multimodal que combina vision (camaras) y tacto (GelSight), con 18 tokens tactoriles.
- Robustez ante la ausencia de la camara principal: la accion puede decidirse solo con tacto cuando hay contacto.
- Ejecucion de politicas de horizonte 50 pasos con flow matching.
- Ajuste fino eficiente mediante LoRA sobre los modulos gemma.
- Aprendizaje por imitacion con datos de demostracion y DAgger.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, al tratarse de un policy de robotica y no de un modelo de lenguaje general.

## Casos de uso

- Ensamblaje de engranajes en simulacion: el modelo ejecuta la politica entrenada para insertar y encajar engranajes con realimentacion visual y tactoril, adecuado porque fue entrenado especificamente para esta tarea.
- Investigacion en aprendizaje por imitacion con DAgger: sirve como punto de partida para estudiar como la correccion humana iterativa mejora la politica frente al behavior cloning puro.
- Estudio de robustez sensorial: el dropout de camara condicionado al contacto permite analizar cuanto depende la politica de la vision frente al tacto en fases de contacto.
- Benchmark de fusion viso-tactil: util como referencia para comparar arquitecturas que integran GelSight con politicas tipo pi0.5.
- Transferencia a tareas de insercion precisa: el esquema de contacto y dropout puede reutilizarse en tareas de montaje que requieran tolerancia al fallo de camara.
- Reproduccion de experimentos: el repositorio incluye el log completo de entrenamiento y el checkpoint final, lo que facilita replicar el ajuste con tactile_base.
- Evaluacion de LoRA en politicas roboticas: permite medir el coste y beneficio de ajustar solo adaptadores frente al entrenamiento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluacion en simulador figura como pendiente. El unico dato de rendimiento es la perdida final de entrenamiento (0.0005-0.0006 en los ultimos pasos registrados hasta el paso 4950), que no constituye una metrica de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 6.4 GB en disco, pero no se especifica el consumo en memoria.
- GPU de entrenamiento documentada: 1x NVIDIA B200.
- GPU recomendadas para inferencia: no disponible; no se indica hardware minimo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de politicas de OpenPI mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_gear_assembly_dagger_sel_vdrop_head --policy.dir checkpoints/openvtla_gear_assembly_dagger_sel_vdrop_head/r1/4999` dentro de un checkout de tactile_base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_gear_assembly_dagger_sel_vdrop_head (r1) | Policy OpenViTac/pi0.5 con LoRA | no disponible | horizonte 50 | other | Hugging Face (0 descargas) |
| yrpark/openvtla-gear_assembly | Policy OpenViTac/pi0.5 base | no disponible | no disponible | no disponible | Hugging Face |
| pi0.5 (OpenPI) | Policy de robotica generalista | no disponible | no disponible | no disponible | OpenPI |

La comparacion cuantitativa con alternativas no esta disponible porque no se han publicado metricas de evaluacion para este checkpoint ni se dispone de datos de rendimiento de los modelos de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre la tarea de ensamblaje de engranajes en simulacion, no tareas generales.
- Evaluacion en simulador pendiente: no hay evidencia publicada de exito en la tarea, solo perdida de entrenamiento.
- Licencia "other": es imprescindible revisar los terminos del proyecto original (pi0.5/OpenPI, OpenViTac, tactile_base) antes de cualquier uso comercial.
- Dependencia de un ecosistema concreto: requiere el checkout de tactile_base en el commit a0ef02f y el servidor de OpenPI para funcionar.
- El checkpoint no incluye `train_state/`, por lo que no es directamente reanudable para entrenamiento sin pasos adicionales.
- Riesgo de sobreajuste a la simulacion y a los sensores GelSight empleados; la transferencia a robot real no esta documentada.
- El dropout de camara solo se aplica en entrenamiento; en inferencia se usan todas las camaras, de modo que el comportamiento ante fallo real de camara en produccion no esta validado.
- Sin datos sobre sesgos, alucinacion o cobertura idiomatica, al no ser un modelo de lenguaje.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-gear_assembly
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` dentro de tactile_base
- Detector de contacto: `src/openpi/tactile/contact_probes/gear_assembly.npz` dentro de tactile_base
