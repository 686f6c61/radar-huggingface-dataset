# yrpark/openvtla-grasp_chip-dagger_hcut_wflick-r1_s43

## Resumen

openvtla_grasp_chip_dagger_hcut_wflick (r1_s43) es un modelo de politica visomotora-tactil para control robotico de manipulacion, desarrollado por el usuario yrpark. Se trata de un fine-tune mediante DAgger del modelo base `yrpark/openvtla-grasp_chip`, que a su vez parte de la familia OpenPi (pi0.5) combinada con la arquitectura OpenViTac para fusionar vision y tacto. El modelo resuelve una tarea concreta de grasping de una ficha (chip) en simulacion, incorporando senales de sensores tactiles GelSight ademas de camaras RGB.

La innovacion principal es una estrategia de "corte de camara en contacto": cuando el efector esta en contacto con el objeto (pinza no abierta y el detector de contacto tactil se activa), las camaras de base se eliminan de la entrada, de modo que la politica debe decidir la accion a partir de la informacion tactil. Ademas, durante el entrenamiento se aplica un dropout de la camara de muneca condicionado al contacto con probabilidad 0,5, forzando al modelo a ser capaz de actuar solo con tacto.

El modelo es un fine-tune ligero (LoRA sobre los modulos gemma_2b_lora y gemma_300m_lora) con perdida de flow matching, entrenado 5.000 pasos sobre 59 episodios (26.336 frames) que combinan demostraciones y datos DAgger en proporcion 50:50. Es relevante como ejemplo de investigacion en politicas viso-tactiles con robustez ante oclusion en el momento de contacto, aunque su evaluacion en simulador esta pendiente y su alcance es muy especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenPi (pi0.5) con fusion viso-tactil OpenViTac; adaptadores LoRA (gemma_2b_lora + gemma_300m_lora) |
| Parametros totales | no disponible (fine-tune LoRA sobre el modelo base; el repo pesa 6,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de politica robotica, no de lenguaje) |
| Licencia | other (licencia personalizada, ver model card) |
| Formato de pesos | checkpoint openpi (`params/` + `assets/` con estadisticas de normalizacion); sin `train_state/` |

## Arquitectura y entrenamiento

El modelo se construye sobre OpenPi (pi0.5), una politica visomotora basada en un transformer con backbone tipo Gemma, a la que se anade la capa de fusion tactil de OpenViTac. La entrada combina camaras RGB (`base_0_rgb`, `left_wrist_0_rgb`) con 18 tokens tactiles derivados de sensores GelSight mediante `cls_pool2`. La salida es una secuencia de acciones de horizonte 50 generada por flow matching, una formulacion de difusion por flujo continuo usada como perdida de comportamiento (BC). El fine-tune aplica LoRA sobre los modulos gemma_2b_lora y gemma_300m_lora, manteniendo congelados el resto de pesos y las estadisticas de normalizacion del modelo base.

El entrenamiento parte del checkpoint `yrpark/openvtla-grasp_chip` en el paso 19999 y usa 59 episodios (26.336 frames) muestreados 50:50 entre demostraciones (`openvitac/grasp_chip_gelsight`) y datos DAgger (`openvitac/grasp_chip_dagger_gelsight`). Se ejecutaron 5.000 pasos con batch 64, semilla 43, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, en una NVIDIA B200 durante aproximadamente 3 horas. La perdida final de entrenamiento se situa en 0,0027-0,0030. La innovacion tecnica destacable es el enmascaramiento de camaras condicionado al contacto: en entrenamiento e inferencia se eliminan las camaras base cuando el detector de contacto tactil (`grasp_chip.npz`) se activa, y en entrenamiento se elimina ademas `left_wrist_0_rgb` con probabilidad 0,5 en frames de contacto (pinza no abierta y dedo a menos de 0,035 m).

## Capacidades

- Generacion de acciones roboticas de manipulacion (grasping de una ficha) a partir de observaciones multimodales de vision y tacto.
- Fusion viso-tactil: integra 18 tokens tactiles procedentes de sensores GelSight con imagenes RGB.
- Politica de control por flow matching con horizonte de accion de 50 pasos.
- Robustez ante oclusion: capacidad de decidir la accion solo con informacion tactil cuando las camaras se enmascaran en contacto.
- Deteccion de contacto en linea mediante el detector `grasp_chip.npz` para el gating de camaras.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues; es un modelo de politica, no un LLM de proposito general.

## Casos de uso

- Investigacion en politicas viso-tactiles: sirve como referencia reproducible de fine-tune DAgger con LoRA sobre OpenPi/OpenViTac para estudiar la contribucion del tacto frente a la vision en tareas de grasping.
- Manipulacion con oclusion en el punto de contacto: al eliminar las camaras base cuando hay contacto, el modelo es adecuado para escenarios donde la pinza tapa el objeto y la vision deja de ser informativa.
- Control de robots con sensores GelSight: integrable en plataformas equipadas con sensores tactiles opticos que proporcionen las senales que el modelo espera en la entrada.
- Entrenamiento por imitacion con correccion humana (DAgger): el pipeline demuestra como combinar demostraciones y datos de correccion para mejorar la robustez de la politica.
- Evaluacion de estrategias de dropout de sensores: el enmascaramiento condicionado al contacto es un caso de estudio para tecnicas de regularizacion multimodal en robotica.
- Reproduccion de experimentos en simulacion: el checkpoint y los scripts de servicio permiten replicar la inferencia en un checkout de `tactile_base` mediante `serve_policy.py`.
- Base para fine-tunes sobre nuevas tareas de grasping: al conservar las estadisticas de normalizacion del modelo base, puede servir de punto de partida para adaptaciones a otros objetos o configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending"). El unico dato de rendimiento reportado es la perdida final de entrenamiento (0,0027-0,0030 en los ultimos pasos registrados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 6,4 GB y el modelo base se apoya en un backbone Gemma 2B con adaptadores LoRA, por lo que se requiere una GPU con memoria suficiente para el backbone completo y el estado de inferencia.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200; para inferencia se recomienda una GPU de datacenter (A100, H100, B200) por el tamano del backbone.
- Cabe en GPU de consumo: no confirmado; no se documenta soporte para GPUs de consumo ni cuantizaciones.
- Opciones de despliegue: servidor de politicas de `tactile_base` mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_grasp_chip_dagger_hcut_wflick --policy.dir checkpoints/openvtla_grasp_chip_dagger_hcut_wflick/r1_s43/4999`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_grasp_chip_dagger_hcut_wflick (r1_s43) | no disponible (LoRA sobre base) | no disponible (horizonte 50) | Si (GelSight, 18 tokens) | other | Hugging Face, 0 descargas |
| yrpark/openvtla-grasp_chip (modelo base) | no disponible | no disponible | Si | other | Hugging Face |
| OpenPi (pi0.5) | no disponible | no disponible | No (vision-lenguaje-accion) | no disponible | Repositorio OpenPi |

La comparativa se limita a los modelos referenciados en la informacion disponible; no se dispone de datos de rendimiento comparables entre ellos.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: entrenado unicamente para la tarea de grasping de una ficha en simulacion; no generaliza a otras tareas sin fine-tune.
- Evaluacion pendiente: no hay resultados de simulador ni de robot real, por lo que no puede afirmarse su rendimiento en produccion.
- Dependencia de sensores concretos: requiere sensores tactiles GelSight y el detector de contacto `grasp_chip.npz`; sin estas senales el gating de camaras y la fusion tactil no funcionan como se disenaron.
- Riesgo de sobreajuste al dataset: solo 59 episodios (26.336 frames) y 5.000 pasos de entrenamiento; la diversidad de escenarios es limitada.
- Licencia "other": es necesario revisar los terminos exactos de la model card y del modelo base antes de cualquier uso comercial.
- Sin datos de sesgos, alucinacion o limitaciones de idioma aplicables: al ser un modelo de politica robotica, estas categorias no aplican del mismo modo que en un LLM, pero no se documenta ningun analisis de robustez.
- El checkpoint no incluye `train_state/`, por lo que no es directamente reanudable para entrenamiento sin partir del modelo base.
- Fecha de creacion futura (2026-12-07) en los metadatos de Hugging Face; conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_hcut_wflick-r1_s43
- Modelo base: https://huggingface.co/yrpark/openvtla-grasp_chip
- Codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` (dentro del repositorio tactile_base)
- Dataset de demostraciones: `openvitac/grasp_chip_gelsight` (referenciado en la model card)
- Dataset DAgger: `openvitac/grasp_chip_dagger_gelsight` (referenciado en la model card)
