# yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1

## Resumen

`openvtla_empty_can_selection_dagger_vdrop_wrist` (r1) es un modelo de politica robotica (vision-language-action, VLA) desarrollado por el usuario yrpark sobre el ecosistema OpenViTac y la base pi0.5 de openpi. Se trata de un fine-tune con DAgger del modelo `yrpark/openvtla-empty_can_selection`, orientado a una tarea de simulacion concreta: la seleccion de una lata vacia con un brazo robotico equipado con sensores tactiles GelSight. El modelo combina entrada visual y tactil para producir acciones de control de horizonte 50.

La innovacion principal es el "contact-gated camera dropout": durante el entrenamiento, cuando el efector esta en contacto con el objeto, la camara de muneca izquierda se elimina por completo de la entrada con probabilidad 0,5, forzando al modelo a que la accion sea decidible tambien a partir de la senal tactil. En inferencia se usan todas las camaras. Esta tecnica busca robustez ante oclusion en tareas de manipulacion de precision.

El modelo es de nicho: no es un LLM de proposito general, sino un checkpoint de investigacion para una tarea de pick-and-place en simulacion, con evaluacion en simulador aun pendiente. Su interes radica en la metodologia (DAgger + dropout condicionado por contacto sobre un VLA multimodal con tacto) mas que en su rendimiento publico, del que no hay datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (openpi), con adaptadores LoRA sobre gemma_2b_lora y gemma_300m_lora; backbone visual + encoder tactil (18 tokens, cls_pool2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no conversacional) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | checkpoint openpi (`4999/params/` para inferencia, `4999/assets/` con norm stats); `train_state/` no incluido |

## Arquitectura y entrenamiento

El modelo parte de `yrpark/openvtla-empty_can_selection` (step 19999, conservando sus norm stats) y se ajusta con DAgger. La perdida es flow matching (behavior cloning). El entrenamiento usa LoRA sobre los modulos gemma_2b_lora y gemma_300m_lora, con 5.000 pasos, batch 64, semilla 42, LR 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, horizonte 50 y 18 tokens tactiles (cls_pool2). Se ejecuto en una NVIDIA B200 durante unas 3 horas y 10 minutos (2026-12-03, 01:02 a 04:12 KST), con el codigo de tactile_base en el commit a0ef02f.

Los datos combinan demos de `openvitac/empty_can_selection_gelsight` y DAgger de `openvitac/empty_can_selection_dagger_gelsight` (88 episodios, 20.984 frames), muestreados 50:50. La innovacion destacable es el contact-gated camera dropout: en frames en contacto (pinza no abierta, dedo < 0,035 m y detector de contacto `src/openpi/tactile/contact_probes/empty_can_selection.npz` activado) se elimina `left_wrist_0_rgb` como bloque con p=0,5, sin perdida adicional, para que la accion sea inferible desde el tacto. En inferencia se usan todas las camaras. La perdida final de entrenamiento fue 0,0010 (ultimos 5 pasos registrados, hasta el paso 4950).

## Capacidades

- Generacion de acciones de control robotico para una tarea especifica de seleccion de lata vacia en simulacion.
- Fusion multimodal vision + tacto (sensores GelSight) para decidir la accion.
- Robustez ante oclusion de la camara de muneca izquierda en fases de contacto, gracias al dropout condicionado por contacto durante el entrenamiento.
- Aprendizaje por imitacion con DAgger, que permite corregir la distribucion de estados del modelo base con datos de un experto.
- No soporta tool calling, function calling, agentes multi-paso ni generacion de texto conversacional.
- Capacidades multilingues: no aplicable (no es un modelo de lenguaje).
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera de la politica de accion.

## Casos de uso

- Investigacion en manipulacion con tacto: usar el checkpoint como referencia para reproducir el pipeline DAgger + dropout condicionado por contacto sobre OpenViTac, comparando con el modelo base `openvtla-empty_can_selection`.
- Seleccion de objetos en simulacion: desplegar la politica en el simulador de OpenViTac para tareas de pick-and-place de latas vacias, aprovechando el horizonte de accion de 50.
- Estudio de robustez a oclusion: evaluar como se degrada la politica al eliminar la camara de muneca en inferencia, contrastando con el entrenamiento con dropout.
- Benchmarking de fusion viso-tactil: medir la contribucion de los 18 tokens tactiles (cls_pool2) frente a la entrada puramente visual en la tarea.
- Base para nuevos fine-tunes: partir de este checkpoint (norm stats incluidas) para adaptar la politica a objetos o configuraciones de sensores similares.
- Docencia y prototipado en robotica: servir el modelo con `scripts/serve_policy.py` de tactile_base como ejemplo reproducible de VLA con tacto en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending"). El unico dato de rendimiento es la perdida final de entrenamiento de 0,0010 (ultimos 5 pasos registrados, hasta el paso 4950), que no constituye una metrica de evaluacion de tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 6,4 GB, lo que da una cota inferior orientativa del peso del checkpoint.
- GPU de entrenamiento documentada: 1x NVIDIA B200.
- GPU recomendadas para inferencia: no disponibles; por el tamano del checkpoint (6,4 GB) es plausible su ejecucion en GPUs de gama alta con suficiente VRAM, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado; no disponible.
- Opciones de despliegue: servidor propio de openpi/tactile_base mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_empty_can_selection_dagger_vdrop_wrist --policy.dir checkpoints/openvtla_empty_can_selection_dagger_vdrop_wrist/r1/4999`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/openvtla-empty_can_selection_dagger_vdrop_wrist` (r1) | no disponible (LoRA sobre gemma_2b + gemma_300m) | horizonte 50 | Si (GelSight, 18 tokens) | other | Hugging Face, 0 descargas |
| `yrpark/openvtla-empty_can_selection` (modelo base) | no disponible | no disponible | Si | other | Hugging Face |
| pi0.5 (openpi) | no disponible en la informacion | no disponible | No por defecto | no disponible | openpi |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo resuelve una tarea concreta (seleccion de lata vacia) en simulacion; no es un modelo de proposito general.
- Evaluacion en simulador pendiente: no hay evidencia publicada de exito en la tarea.
- Licencia "other": no se detallan los terminos; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Riesgo de sobreajuste al dominio de simulacion y a la configuracion concreta de sensores GelSight; la transferencia a hardware real no esta documentada.
- El dropout de camara solo se aplica en entrenamiento; en inferencia se usan todas las camaras, por lo que el comportamiento ante camaras ausentes en produccion no esta caracterizado.
- El checkpoint no incluye `train_state/`, lo que limita la reanudacion del entrenamiento desde este punto.
- Sin datos de sesgos, idiomas ni alucinacion aplicables (no es un modelo de lenguaje), pero si existe riesgo de acciones erroneas o inseguras en entornos fisicos si se despliega sin validacion.
- Dependencia del codigo tactile_base en un commit concreto (a0ef02f) y de las norm stats incluidas en `assets/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-empty_can_selection
- Codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger (referenciada en la model card): `docs/dagger.md` del repositorio tactile_base
- Dataset de demos: `openvitac/empty_can_selection_gelsight` (referenciado, sin URL directa en la informacion)
- Dataset DAgger: `openvitac/empty_can_selection_dagger_gelsight` (referenciado, sin URL directa en la informacion)
- openpi: no disponible URL en la informacion proporcionada
