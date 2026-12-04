# yrpark/openvtla-empty_can_selection-dagger_vdrop_head-r1

## Resumen

`openvtla_empty_can_selection_dagger_vdrop_head` (r1) es un modelo de politica robotica (vision-language-action, VLA) desarrollado por el usuario `yrpark` y publicado en Hugging Face. Se trata de un fine-tune mediante DAgger del modelo base `yrpark/openvtla-empty_can_selection`, que a su vez parte de la familia OpenPi/pi0.5 y de la integracion tactil OpenViTac. El modelo resuelve una tarea concreta de manipulacion en simulacion: la seleccion de una lata vacia (`empty_can_selection`) con un brazo robotico equipado con sensores tactiles GelSight.

La relevancia tecnica del modelo reside en su estrategia de entrenamiento: incorpora un *contact-gated camera dropout* que, durante el entrenamiento, elimina por completo la imagen de la camara base (`base_0_rgb`) en un 50 % de los frames en los que el robot esta en contacto fisico con el objeto. De este modo, la politica se ve obligada a aprender a decidir la accion a partir de la informacion tactil, no solo visual. En inferencia se usan todas las camaras. Es un ejemplo de investigacion aplicada sobre fusion viso-tactil en politicas VLA.

El modelo es un checkpoint de investigacion (5 000 pasos de entrenamiento adicionales sobre el modelo base) sin evaluacion en simulador publicada todavia, con licencia `other` y orientado a experimentacion en el ecosistema `tactile_base` / OpenPi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5 / OpenPi, con adaptadores LoRA (gemma_2b_lora + gemma_300m_lora) y tokens tactiles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de politica robotica, no de lenguaje general) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` + `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `yrpark/openvtla-empty_can_selection` (paso 19999, cuyas estadisticas de normalizacion se conservan) dentro del stack OpenPi/pi0.5. Usa adaptadores LoRA sobre los modulos `gemma_2b_lora` y `gemma_300m_lora`, con un horizonte de accion de 50 pasos y 18 tokens tactiles obtenidos mediante `cls_pool2`. La funcion de perdida es *flow matching* (behavior cloning).

El entrenamiento combina demos de `openvitac/empty_can_selection_gelsight` y datos de DAgger de `openvitac/empty_can_selection_dagger_gelsight` (88 episodios / 20 984 frames), muestreados 50:50. Se realizaron 5 000 pasos con batch 64, semilla 42, learning rate 2.5e-05 con decaimiento coseno hasta 2.5e-06 (warmup de 200), sobre 1 GPU NVIDIA B200 en aproximadamente 3 horas (2026-12-04, hora coreana). La innovacion destacable es el *contact-gated camera dropout*: en frames de contacto (pinza no abierta, dedo < 0.035 m y detector de contacto `empty_can_selection.npz` activo) se elimina `base_0_rgb` con probabilidad 0.5, sin perdida adicional, forzando a la politica a decidir tambien a partir del tacto. La perdida final de entrenamiento fue 0.0006 en los ultimos 5 pasos registrados.

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea `empty_can_selection` en simulacion.
- Fusion viso-tactil: integra imagenes de camaras y senales de sensores GelSight.
- Toma de decisiones guiada por contacto: entrenado para actuar cuando la vision se oculta en frames de contacto.
- Behavior cloning con flow matching para prediccion de trayectorias de accion.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no es un modelo de lenguaje general).
- Capacidades especiales: dropout de camara condicionado por contacto (solo entrenamiento); inferencia con todas las camaras.

## Casos de uso

- Investigacion en fusion viso-tactil: servir como punto de partida para estudiar como afecta el enmascaramiento de la camara en frames de contacto al aprendizaje de politicas.
- Benchmark de robustez ante oclusion: evaluar la politica en escenarios donde la camara base queda tapada por el propio brazo o el objeto.
- Reproduccion de experimentos DAgger: reentrenar o comparar contra el modelo base usando el mismo pipeline `tactile_base` y el config indicado.
- Desarrollo de pipelines de manipulacion con GelSight: integrar el checkpoint en un entorno simulado para validar la cadena de percepcion tactil.
- Base para fine-tuning en tareas de seleccion de objetos: adaptar el checkpoint a variantes de la tarea (otras latas u objetos) mediante nuevos demos.
- Estudio de eficiencia de LoRA en VLA: analizar el coste y rendimiento de adaptar solo adaptadores `gemma_2b_lora`/`gemma_300m_lora` frente a un fine-tune completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion en simulador esta pendiente (`Simulator evaluation: pending`). El unico dato de rendimiento es la perdida final de entrenamiento (0.0006 en los ultimos 5 pasos registrados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 6.4 GB, lo que da una referencia del orden de magnitud de los pesos.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200; no se especifican requisitos minimos de inferencia.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: servidor OpenPi mediante `scripts/serve_policy.py policy:checkpoint` dentro de un checkout de `tactile_base`; el checkpoint debe colocarse en `checkpoints/openvtla_empty_can_selection_dagger_vdrop_head/r1/4999`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/openvtla-empty_can_selection_dagger_vdrop_head` (r1) | no disponible | no disponible | VLA viso-tactil, `empty_can_selection` | other | Hugging Face |
| `yrpark/openvtla-empty_can_selection` (base) | no disponible | no disponible | VLA viso-tactil, `empty_can_selection` | other | Hugging Face |
| OpenPi / pi0.5 (familia base) | no disponible | no disponible | VLA general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion sin evaluacion en simulador publicada; no hay evidencia de rendimiento en tarea.
- Especifico de una unica tarea (`empty_can_selection`) y de un entorno de simulacion con sensores GelSight; no es generalizable sin reentrenamiento.
- Licencia `other`: es necesario revisar los terminos exactos antes de cualquier uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma, al no ser un modelo de lenguaje general.
- El *contact-gated camera dropout* solo se aplica en entrenamiento; el comportamiento en inferencia depende de usar todas las camaras.
- El checkpoint no incluye `train_state/`, solo `params/` y `assets/`; no es reanudable para entrenamiento tal cual.
- Dependencia estricta del codigo `tactile_base` (commit b9d783e) y del config `openvtla_empty_can_selection_dagger_vdrop_head`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_vdrop_head-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-empty_can_selection
- Repositorio de codigo `tactile_base`: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` (dentro del repo `tactile_base`)
