# yrpark/pi05-vision-gear_assembly-dagger_sel_hcut_wcut-r1

## Resumen

`pi05-vision-gear_assembly-dagger_sel_hcut_wcut-r1` es un checkpoint de politica robotica (vision-language-action, VLA) desarrollado por el usuario `yrpark` sobre la base de pi0.5 de Physical Intelligence, dentro del ecosistema openpi. Se trata de un fine-tune con DAgger del modelo `yrpark/pi05-vision-gear_assembly`, entrenado sobre el entorno de simulacion OpenViTac para la tarea de ensamblaje de engranajes (gear assembly). Su particularidad es que es un modelo estrictamente vision-only: no recibe tokens tactiles en ningun momento.

El modelo funciona como control experimental frente a las variantes tactiles del mismo autor: usa la senal de contacto unicamente como puerta de gating, de modo que cuando el detector de contacto se activa se eliminan las camaras de entrada (`base_0_rgb`, `left_wrist_0_rgb`) tanto en entrenamiento como en inferencia. En contacto, la politica solo dispone de propiocepcion e instruccion de lenguaje.

Es relevante para investigadores en robotica manipulativa que quieran aislar la contribucion de la vision frente a la del tacto en tareas de ensamblaje con contacto fisico. El repo ocupa 6,3 GB e incluye el checkpoint final de openpi (paso 4999) con pesos y estadisticas de normalizacion, pero no el `train_state`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (VLA basada en flow matching) con adaptadores LoRA sobre gemma_2b y gemma_300m |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` + `assets/` con norm stats) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `yrpark/pi05-vision-gear_assembly` en el paso 19999, conservando sus estadisticas de normalizacion. Sobre esa base se aplica un fine-tune con LoRA (`gemma_2b_lora` y `gemma_300m_lora`) usando perdida de flow matching (behavior cloning). El entrenamiento se realizo durante 5.000 pasos con batch de 64, semilla 42, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, con horizonte de 50.

Los datos combinan demos de `openvitac/gear_assembly_gelsight` y episodios DAgger de `openvitac/gear_assembly_dagger_sel_gelsight` (15 episodios, 4.551 frames), muestreados al 50:50 entre demo y DAgger. La innovacion clave es el gating por contacto: un detector de contacto (`src/openpi/tactile/contact_probes/gear_assembly.npz`) calculado en linea en inferencia elimina las camaras de entrada cuando el gripper no esta abierto y se detecta contacto. El modelo nunca ve la senal tactil; esta solo decide que entradas visuales se retiran. El entrenamiento se ejecuto en una NVIDIA B200 entre el 6 de diciembre de 2026 a las 05:38 y las 08:19 KST, con perdida final de entrenamiento de 0,0126-0,0137 en los ultimos cinco pasos registrados (hasta el paso 4950).

## Capacidades

- Control robotico de manipulacion para ensamblaje de engranajes en simulacion (OpenViTac).
- Generacion de acciones mediante flow matching condicionada por vision, propiocepcion e instruccion de lenguaje.
- Politica vision-only: no procesa ni consume tokens tactiles.
- Gating dinamico por contacto: retira camaras cuando el detector de contacto se activa.
- Aprendizaje por imitacion con datos mixtos de demostracion y DAgger.
- Soporte de instrucciones en lenguaje natural (idioma no especificado).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision general fuera del dominio de la tarea.

## Casos de uso

- Investigacion de ablacion vision vs. tacto: sirve como control vision-only para comparar contra las variantes tactiles del mismo autor sobre datos y ajustes identicos.
- Ensamblaje de engranajes en simulacion: ejecuta la politica entrenada en el entorno OpenViTac mediante `scripts/serve_policy.py` con la configuracion indicada.
- Estudio de robustez ante perdida de vision en contacto: al retirar las camaras durante el contacto, permite analizar como responde una politica que solo dispone de propiocepcion y lenguaje.
- Reproduccion de experimentos DAgger: el checkpoint y las norm stats permiten reproducir la evaluacion en simulador (pendiente segun el autor).
- Base para nuevos fine-tunes: al conservar las estadisticas de normalizacion del modelo original, puede servir de punto de partida para experimentos posteriores en el mismo dominio.
- Docencia y formacion en VLA: ejemplo concreto de pipeline openpi con gating por contacto y entrenamiento LoRA documentado paso a paso en `docs/dagger.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluacion en simulador figura como pendiente en la model card. El unico dato de rendimiento es la perdida final de entrenamiento (0,0126-0,0137 en los ultimos pasos registrados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200; no se especifican requisitos de inferencia.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: servidor de politicas de openpi/tactile_base mediante `uv run scripts/serve_policy.py policy:checkpoint`, con el checkpoint colocado en `checkpoints/pi05_vision_gear_assembly_dagger_sel_hcut_wcut/r1/4999`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-vision-gear_assembly-dagger_sel_hcut_wcut-r1 (este) | no disponible | no disponible | loss final 0,0126-0,0137; eval pendiente | other | Hugging Face (0 descargas) |
| yrpark/pi05-vision_gear_assembly (modelo base) | no disponible | no disponible | no disponible | other | Hugging Face |
| Variantes tactiles del mismo autor (OpenViTac gear_assembly) | no disponible | no disponible | no disponible | other | Hugging Face |

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre la tarea de ensamblaje de engranajes en simulacion OpenViTac; no es un modelo de proposito general.
- Evaluacion en simulador pendiente: no hay evidencia publicada de rendimiento en tarea.
- Sin senal tactil: al ser vision-only con gating, en contacto la politica pierde las camaras y depende solo de propiocepcion y lenguaje, lo que puede degradar el control en fases de contacto.
- Dependencia del detector de contacto: el gating se calcula en linea con `contact_probes/gear_assembly.npz`; errores del detector alteran las entradas del modelo.
- Licencia "other": no se detallan condiciones de uso comercial; debe revisarse antes de cualquier despliegue productivo.
- Idiomas soportados no especificados.
- Sin descargas ni likes: modelo recien publicado, sin validacion comunitaria.
- El repo no incluye `train_state`, por lo que no permite reanudar el entrenamiento tal cual.
- Riesgo de sobreajuste a las 15 episodios / 4.551 frames del dataset de fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-gear_assembly-dagger_sel_hcut_wcut-r1
- Modelo base: https://huggingface.co/yrpark/pi05-vision_gear_assembly
- Repositorio de codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` (en el repositorio tactile_base)
- Dataset de demos: `openvitac/gear_assembly_gelsight`
- Dataset DAgger: `openvitac/gear_assembly_dagger_sel_gelsight`
