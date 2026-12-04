# yrpark/openvtla-grasp_chip-dagger_vdrop_wrist-r1

## Resumen

`openvtla_grasp_chip_dagger_vdrop_wrist` (r1) es un checkpoint de politica robotica (vision-language-action, VLA) entrenado por el usuario yrpark sobre la base OpenViTac `grasp_chip`, un modelo de simulacion para tareas de agarre con sensores tactiles GelSight. Se trata de un fine-tune con DAgger sobre el checkpoint `yrpark/openvtla-grasp_chip` (paso 19999), usando el framework `tactile_base` y la infraestructura `openpi` con la arquitectura pi0.5.

La innovacion principal es un mecanismo de "contact-gated camera dropout": durante el entrenamiento, en las frames en las que el gripper esta en contacto con el objeto (gripper no abierto, dedo a menos de 0.035 m y el detector de contacto `grasp_chip.npz` activo), la camara `left_wrist_0_rgb` se elimina por completo de la entrada con probabilidad 0.5. Esto fuerza al modelo a que la accion sea decidible tambien a partir de la senal tactil, no solo de la vision. En inferencia se usan todas las camaras.

El modelo es relevante como ejemplo de investigacion en manipulacion robotica multimodal con tacto, y como referencia de como combinar DAgger con politicas VLA preentrenadas. No obstante, es un checkpoint de investigacion en fase temprana: la evaluacion en simulador esta pendiente y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi) con backbone Gemma (gemma_2b_lora + gemma_300m_lora), adaptacion LoRA; tokens tactiles (cls_pool2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizon de accion: 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con norm stats); repo de 6.4 GB |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `yrpark/openvtla-grasp_chip` (paso 19999) y se fine-tunea con DAgger. La arquitectura subyacente es pi0.5 de openpi, con backbones Gemma de 2B y 300M adaptados mediante LoRA (`gemma_2b_lora` + `gemma_300m_lora`). La entrada combina camaras RGB (incluida `left_wrist_0_rgb`) y senal tactil GelSight representada como 18 tokens tactiles mediante `cls_pool2`. La perdida es flow matching (behavior cloning).

Los datos de entrenamiento combinan demos `openvitac/grasp_chip_gelsight` y DAgger `openvitac/grasp_chip_dagger_gelsight` (59 episodios, 26.336 frames), muestreados 50:50. El entrenamiento se ejecuto durante 5k pasos con batch 64, semilla 42, LR 2.5e-05 con cosine decay a 2.5e-06 (warmup 200), horizonte 50, en 1x NVIDIA B200 (aproximadamente 2 h 54 min). La perdida final de entrenamiento fue de 0.0006-0.0007 en los ultimos 5 pasos registrados (hasta el paso 4950). La innovacion tecnica destacable es el contact-gated camera dropout descrito en el resumen, que no anade una perdida extra.

## Capacidades

- Generacion de acciones de manipulacion robotica (politica VLA) condicionada por vision y tacto.
- Percepcion tactil via GelSight con 18 tokens tactiles.
- Toma de decisiones robusta a la ausencia de la camara de muneca en frames de contacto (entrenada explicitamente para ello).
- Aprendizaje por imitacion con DAgger (correccion de errores de politica).
- No se documentan capacidades de texto general, codigo, matematicas ni tool calling: es un modelo especifico de accion.
- Soporte de agentes / multi-step: no disponible como capacidad general; el horizonte de accion es de 50 pasos.
- Capacidades multilingues: no disponibles (no es un modelo de lenguaje conversacional).

## Casos de uso

- Investigacion en manipulacion con tacto: servir el checkpoint para reproducir experimentos de agarre en simulador usando `serve_policy.py` con la config `openvtla_grasp_chip_dagger_vdrop_wrist`.
- Estudio de robustez sensorial: analizar como el contact-gated camera dropout afecta a la politica cuando la vision de la muneca no esta disponible en frames de contacto.
- Base para nuevos fine-tunes DAgger: partir de este checkpoint (paso 4999) para anadir demos o correcciones en tareas de agarre con GelSight.
- Evaluacion de politicas VLA con tacto: comparar el comportamiento de este r1 frente al checkpoint base `openvtla-grasp_chip` en el simulador.
- Desarrollo de pipelines openpi: usar el checkpoint como ejemplo de integracion de LoRA y tokens tactiles en `tactile_base`.
- Docencia y divulgacion: ilustrar el flujo DAgger + flow matching en un caso concreto de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluacion en simulador figura como pendiente en la model card. El unico dato de rendimiento es la perdida final de entrenamiento (0.0006-0.0007 en los ultimos 5 pasos registrados), que no constituye una metrica de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo pesa 6.4 GB y el entrenamiento se hizo en 1x NVIDIA B200, lo que sugiere que la inferencia requiere GPU de datacenter.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento); por tamano de checkpoint, probablemente A100/H100 son adecuadas, aunque no se documenta.
- ¿Cabe en GPU de consumo? No disponible; no se documenta soporte para RTX 4090 u otras consumer.
- Opciones de despliegue: `scripts/serve_policy.py` de `tactile_base` con `policy:checkpoint`; no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_grasp_chip_dagger_vdrop_wrist (r1) | no disponible | no disponible (horizon 50) | evaluacion pendiente | other | Hugging Face (yrpark) |
| yrpark/openvtla-grasp_chip (base) | no disponible | no disponible | no disponible | other | Hugging Face (yrpark) |
| Otros modelos VLA con tacto (p. ej. familias pi0/openpi) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Checkpoint de investigacion en fase temprana: la evaluacion en simulador esta pendiente y no hay benchmarks publicados.
- Licencia "other": no se especifican los terminos exactos; es necesario revisar las condiciones antes de cualquier uso comercial.
- Entrenado exclusivamente en simulacion (`grasp_chip`); no hay evidencia de transferencia a robot real.
- El contact-gated camera dropout solo se aplica en entrenamiento; en inferencia se usan todas las camaras, por lo que el comportamiento fuera de esa distribucion no esta caracterizado.
- Dataset limitado (59 episodios, 26.336 frames): riesgo de sobreajuste y de baja generalizacion a variaciones de objeto, iluminacion o sensor.
- No se documentan sesgos, idiomas ni capacidades de lenguaje general; no debe usarse como modelo de texto.
- El checkpoint no incluye `train_state/`, solo `params/` y `assets/`; no es reanudable para entrenamiento tal cual.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero la politica puede generar acciones no validas fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_vdrop_wrist-r1
- Checkpoint base: https://huggingface.co/yrpark/openvtla-grasp_chip
- Codigo `tactile_base`: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger: `docs/dagger.md` en el repositorio `tactile_base`
- Dataset demos: `openvitac/grasp_chip_gelsight`
- Dataset DAgger: `openvitac/grasp_chip_dagger_gelsight`
