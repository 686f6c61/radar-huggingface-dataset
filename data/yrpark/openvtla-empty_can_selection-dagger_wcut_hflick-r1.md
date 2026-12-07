# yrpark/openvtla-empty_can_selection-dagger_wcut_hflick-r1

## Resumen

`openvtla_empty_can_selection_dagger_wcut_hflick-r1` es un ajuste fino mediante DAgger del modelo `yrpark/openvtla-empty_can_selection`, un policy de robotica basado en OpenViTac para la tarea de simulacion `empty_can_selection`. Lo desarrolla el usuario yrpark sobre el ecosistema openpi (la infraestructura de politica de Physical Intelligence para modelos pi0.5) y la libreria propia tactile_base, e incorpora senal tactil procedente de sensores GelSight. El modelo parte del checkpoint de 19.999 pasos del modelo base y se reentrena con una mezcla 50:50 de demostraciones originales y datos DAgger, lo que lo convierte en un ejemplo de correccion iterativa de politicas con intervencion humana.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje generalista, sino un checkpoint de investigacion para una tarea concreta de manipulacion robotica en simulacion, con evaluacion en simulador aun pendiente. Su interes tecnico esta en la combinacion de vision, tacto y una estrategia de "camera cut" en contacto: cuando el detector tactil indica contacto, las camaras se eliminan de la entrada y la accion debe decidirse solo con informacion tactil, lo que fuerza representaciones multimodales robustas.

El repositorio ocupa 6,4 GB y contiene unicamente el checkpoint final (paso 4999) en formato openpi, con pesos y estadisticas de normalizacion, pero sin estado de entrenamiento. No hay pipeline declarado, ni idiomas, ni descargas, y la licencia figura como "other" sin texto adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenViTac sobre openpi (pi0.5), con adaptadores LoRA sobre gemma_2b y gemma_300m |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de texto) |
| Licencia | other (sin texto de licencia especificado) |
| Formato de pesos | checkpoint openpi (`params/` + `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo es un policy de imitacion entrenado con flow matching (behavior cloning) sobre la base openpi/pi0.5, con adaptadores LoRA aplicados a los componentes gemma_2b_lora y gemma_300m_lora. La entrada combina imagenes de camaras (base_0_rgb y left_wrist_0_rgb) con senal tactil de sensores GelSight, codificada en 18 tokens tactiles mediante cls_pool2. El entrenamiento parte del checkpoint de 19.999 pasos del modelo `openvtla-empty_can_selection` y conserva sus estadisticas de normalizacion.

El ajuste DAgger utiliza una mezcla 50:50 de demostraciones originales (`openvitac/empty_can_selection_gelsight`) y datos de correccion (`openvitac/empty_can_selection_dagger_gelsight`), con 88 episodios y 20.984 fotogramas en total. Se entrenan 5.000 pasos con batch 64, semilla 42, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, en una unica NVIDIA B200 durante aproximadamente tres horas. La innovacion principal es la estrategia de contacto: en fotogramas con contacto (pinza no abierta y detector tactil `empty_can_selection.npz` activo) se elimina la camara left_wrist_0_rgb tanto en entrenamiento como en inferencia; ademas, en entrenamiento se aplica un dropout de base_0_rgb con probabilidad 0,5 en esas condiciones, de modo que la accion debe ser decidible solo con tacto. La perdida final de entrenamiento se situa en 0,0021-0,0022 en los ultimos pasos registrados.

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea `empty_can_selection` en simulacion.
- Fusion multimodal de vision (camaras base y muneca) y tacto (GelSight) en una unica politica.
- Decision de accion basada exclusivamente en tacto cuando hay contacto, gracias al camera cut.
- Razonamiento de accion multi-paso con horizonte de 50 pasos.
- Adaptacion mediante DAgger a correcciones humanas sobre el comportamiento base.
- No dispone de tool calling, function calling ni capacidades de agente en el sentido de LLM.
- Capacidades multilingues no aplicables: no es un modelo de lenguaje.
- No se documentan modos de pensamiento, vision general, audio ni otras capacidades fuera de la tarea.

## Casos de uso

- Investigacion en aprendizaje por imitacion con tacto: sirve como referencia reproducible de un pipeline DAgger completo sobre openpi, con configuracion, semilla y log de entrenamiento documentados.
- Seleccion de latas vacias en simulacion robotica: el modelo ejecuta la politica entrenada para esta tarea concreta, util para comparar variantes de politica en el mismo entorno.
- Estudio de robustez ante oclusion: el camera cut permite analizar como se comporta la politica cuando la vision desaparece en contacto y solo queda informacion tactil.
- Desarrollo de politicas guiadas por contacto: el detector tactil y el gating de camaras son un patron reutilizable para tareas de agarre y ensamblaje donde la vision es poco fiable.
- Base para nuevos ajustes DAgger: al conservar estadisticas de normalizacion y partir de un checkpoint intermedio, es un punto de partida para iteraciones adicionales de correccion.
- Evaluacion de infraestructura openpi/tactile_base: el checkpoint y los comandos de servicio permiten validar el despliegue de politicas pi0.5 con sensores tactiles en un checkout de tactile_base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente. El unico dato cuantitativo es la perdida final de entrenamiento (0,0021-0,0022 en los ultimos cinco pasos registrados, hasta el paso 4950), que no constituye una medida de rendimiento de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint ocupa 6,4 GB en disco, pero no se especifica el consumo en memoria de la politica servida.
- GPU de entrenamiento documentada: 1x NVIDIA B200, unas 3 horas y 11 minutos para 5.000 pasos.
- GPU recomendadas para inferencia: no disponible; por el uso de gemma_2b y gemma_300m con LoRA, se requiere una GPU con memoria suficiente para ambos componentes, pero no se aportan cifras.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de openpi/tactile_base mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_empty_can_selection_dagger_wcut_hflick --policy.dir checkpoints/openvtla_empty_can_selection_dagger_wcut_hflick/r1/4999`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_empty_can_selection_dagger_wcut_hflick (r1) | no disponible (LoRA sobre gemma_2b y gemma_300m) | horizonte 50 | Si (GelSight, 18 tokens) | other | Hugging Face, checkpoint openpi |
| yrpark/openvtla-empty_can_selection | no disponible | no disponible | Si | other | Hugging Face |
| openpi / pi0.5 (base de Physical Intelligence) | no disponible en esta ficha | no disponible | No por defecto | no disponible | Repositorio openpi |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (`empty_can_selection`) en simulacion; no generaliza a otras tareas ni a robot real sin reentrenamiento.
- Evaluacion en simulador pendiente: no hay evidencia publicada de exito en la tarea.
- El checkpoint no incluye `train_state/`, por lo que no se puede reanudar el entrenamiento desde el estado guardado.
- Licencia "other" sin texto: es necesario contactar con el autor antes de cualquier uso comercial o redistribucion.
- Riesgo de sobreajuste a la distribucion de demostraciones y datos DAgger (88 episodios, 20.984 fotogramas), con posible degradacion fuera de esa distribucion.
- El camera cut elimina informacion visual en contacto; si el detector tactil falla, la politica puede recibir entradas inconsistentes.
- No se documentan sesgos, idiomas ni comportamiento etico al no ser un modelo de lenguaje.
- Sin descargas ni validacion de la comunidad: la reproducibilidad depende del codigo tactile_base en el commit f26255b.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_wcut_hflick-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-empty_can_selection
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` dentro de tactile_base (no se proporciona URL directa)
- Dataset de demostraciones: `openvitac/empty_can_selection_gelsight` (no se proporciona URL directa)
- Dataset DAgger: `openvitac/empty_can_selection_dagger_gelsight` (no se proporciona URL directa)
- Detector de contacto: `src/openpi/tactile/contact_probes/empty_can_selection.npz` dentro de tactile_base (no se proporciona URL directa)
