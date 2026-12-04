# yrpark/openvtla-gear_assembly-dagger_sel_vdrop-r1

## Resumen

`openvtla_gear_assembly_dagger_sel_vdrop-r1` es un modelo de politica visio-tactil para manipulacion robotica, desarrollado por el usuario yrpark sobre la base de OpenPI y el modelo pi0.5. Se trata de un fine-tune con DAgger del checkpoint `yrpark/openvtla-gear_assembly`, orientado a la tarea concreta de ensamblaje de engranajes (gear assembly) en simulacion. El modelo combina vision y tacto (sensores GelSight) para producir acciones de control del robot, y su innovacion principal es un mecanismo de dropout de camaras condicionado por el contacto fisico.

El modelo parte de un VLA (vision-language-action) basado en Gemma 2B como backbone de accion y Gemma 300M como componente auxiliar, adaptado mediante LoRA. No es un modelo de lenguaje general: es un checkpoint de politica entrenado para una tarea especifica, con horizonte de accion de 50 pasos y 18 tokens tactiles. Su relevancia radica en la tecnica de entrenamiento: fuerza al modelo a decidir acciones a partir del tacto cuando las camaras desaparecen, mejorando la robustez ante oclusiones.

El checkpoint final corresponde al paso 4999 de un entrenamiento de 5000 pasos con loss de flow matching. La evaluacion en simulador esta pendiente segun la model card, por lo que no hay resultados de rendimiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (backbone Gemma 2B + Gemma 300M, adaptadores LoRA), con encoder visio-tactil OpenViTac |
| Parametros totales | no disponible (backbone Gemma 2B + 300M con LoRA; total exacto no publicado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (ver caveats en la model card) |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con norm stats) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `yrpark/openvtla-gear_assembly` (paso 19999, cuyas norm stats se conservan) mediante DAgger. La arquitectura subyacente es pi0.5, un VLA que combina un backbone de lenguaje Gemma 2B con un modulo Gemma 300M, ambos adaptados con LoRA (`gemma_2b_lora` + `gemma_300m_lora`). La entrada incluye imagenes de camara y senales tactiles de sensores GelSight codificadas en 18 tokens tactiles (cls_pool2). La salida es una secuencia de acciones con horizonte 50, entrenada con loss de flow matching (behavior cloning).

El entrenamiento uso datos de demostraciones `openvitac/gear_assembly_gelsight` mas datos DAgger `openvitac/gear_assembly_dagger_sel_gelsight` (15 episodios, 4551 frames), muestreados 50:50. Se ejecutaron 5000 pasos con batch 64, semilla 42, learning rate 2.5e-05 con decaimiento coseno hasta 2.5e-06 y warmup de 200 pasos, en una NVIDIA B200 durante aproximadamente 3 horas. La innovacion destacable es el dropout de camaras condicionado por contacto: en frames donde el gripper no esta abierto, el dedo esta a menos de 0.035 m y el detector de contacto dispara, cada camara se elimina por completo de la entrada con probabilidad 0.3, sin loss adicional. En inferencia se usan todas las camaras.

## Capacidades

- Generacion de acciones de control robotico para tareas de ensamblaje de engranajes en simulacion.
- Fusion multimodal vision + tacto: integra imagenes de camara y senales de sensores GelSight.
- Decision de acciones a partir unicamente del tacto cuando las camaras se eliminan (robustez ante oclusion).
- Ejecucion de politicas con horizonte de 50 pasos de accion.
- Fine-tuning con DAgger para correccion de errores de la politica base.
- No soporta tool calling, function calling ni razonamiento multi-paso general.
- No es un modelo multilingue ni de generacion de texto libre.

## Casos de uso

- Ensamblaje de engranajes en simulacion: el modelo ejecuta la politica de insercion y encaje de piezas usando vision y tacto, adecuado porque fue entrenado especificamente para esta tarea con datos de demostracion y DAgger.
- Investigacion en manipulacion visio-tactil: sirve como punto de partida para estudiar el efecto del dropout de camaras condicionado por contacto en la robustez de politicas.
- Baseline para experimentos DAgger: el checkpoint permite comparar contra la politica base `openvtla-gear_assembly` en igualdad de condiciones.
- Pruebas de robustez ante oclusion: el entrenamiento con dropout de camaras hace al modelo candidato para escenarios donde la vision se degrada y el tacto debe compensar.
- Desarrollo de pipelines de serving con tactile_base: el checkpoint se integra en un checkout de tactile_base y se sirve con `serve_policy.py`.
- Reproduccion de experimentos: la model card documenta configuracion, semilla y log completo, lo que permite replicar el entrenamiento en hardware similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion en simulador esta pendiente. El unico dato de rendimiento es la loss de entrenamiento final: 0.0015-0.0016 en los ultimos 5 pasos registrados (hasta el paso 4950).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 6.4 GB, pero el consumo en GPU no esta documentado).
- GPU de entrenamiento: 1x NVIDIA B200 (documentado, ~3 horas para 5000 pasos).
- GPU recomendadas para inferencia: no disponible; por el tamano del backbone (Gemma 2B) se requiere una GPU con memoria suficiente, pero no hay cifras publicadas.
- Cabe en GPU consumer: no confirmado; no hay datos de cuantizacion ni de requisitos minimos.
- Opciones de despliegue: `scripts/serve_policy.py` de tactile_base con `uv run`, usando el checkpoint en `checkpoints/openvtla_gear_assembly_dagger_sel_vdrop/r1/4999`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_gear_assembly_dagger_sel_vdrop-r1 | no disponible (Gemma 2B + 300M con LoRA) | horizonte 50 pasos | Ensamblaje visio-tactil | other | Hugging Face |
| yrpark/openvtla-gear_assembly | no disponible | horizonte 50 pasos | Ensamblaje visio-tactil | other | Hugging Face |
| pi0.5 (base OpenPI) | no disponible | no disponible | VLA general | no disponible | OpenPI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea (ensamblaje de engranajes en simulacion); no generaliza a otras tareas sin reentrenamiento.
- Evaluacion en simulador pendiente: no hay evidencia publicada de exito en la tarea.
- Licencia "other": es necesario revisar los terminos exactos en la model card y en el repositorio antes de cualquier uso comercial.
- Entrenado con solo 15 episodios DAgger (4551 frames); el dataset es reducido y puede limitar la robustez.
- Depende de sensores tactiles GelSight y de un entorno de simulacion concreto; no es desplegable en robot real sin adaptacion.
- Riesgo de sobreajuste a la configuracion de camaras y al detector de contacto `gear_assembly.npz`.
- No dispone de informacion sobre sesgos, idiomas ni cuantizacion.
- El checkpoint `train_state/` no esta incluido, lo que impide reanudar el entrenamiento desde este repo.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly_dagger_sel_vdrop-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-gear_assembly
- Codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger: `docs/dagger.md` en el repositorio tactile_base
- Dataset de demostraciones: `openvitac/gear_assembly_gelsight`
- Dataset DAgger: `openvitac/gear_assembly_dagger_sel_gelsight`
