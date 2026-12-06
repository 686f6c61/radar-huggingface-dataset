# yrpark/pi05-vision-grasp_chip-dagger_hcut_wflick-r1

## Resumen

`pi05-vision-grasp_chip-dagger_hcut_wflick-r1` es un checkpoint de politica robotica entrenado por el usuario yrpark sobre la base pi0.5 de Physical Intelligence, adaptada mediante fine-tuning con DAgger para una tarea concreta de manipulacion: agarrar una ficha (grasp_chip) en simulacion. El modelo es la variante "vision-only" del proyecto OpenViTac, es decir, un control deliberado sin tokens tactiles que sirve de referencia frente a los modelos multimodales del mismo autor entrenados con datos de tacto.

El modelo parte del checkpoint `yrpark/pi05-vision-grasp_chip` (paso 19999) y se afina con 5.000 pasos de entrenamiento adicionales sobre 59 episodios (26.336 fotogramas) mezclados 50:50 entre demostraciones humanas y datos DAgger. Usa LoRA sobre los modulos gemma_2b_lora y gemma_300m_lora, con una perdida de flow matching (behavior cloning). El resultado es un checkpoint de 6,3 GB listo para servirse con la herramienta `serve_policy.py` del repositorio tactile_base.

Su relevancia es metodologica: al eliminar por completo la entrada tactil, permite aislar la contribucion de la modalidad tactil en los modelos gemelos del mismo autor. Ademas incorpora un mecanismo de "contact gate" que retira la camara base cuando el detector de contacto se activa, de modo que en contacto la politica solo dispone de propriocepcion, lenguaje y la camara de muneca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action, flow matching) con LoRA sobre gemma_2b y gemma_300m |
| Parametros totales | no disponible (repo de 6,3 GB; base pi0.5) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de lenguaje natural, idioma no especificado) |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | checkpoint openpi (directorio `params/` + `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo se apoya en pi0.5, una politica vision-language-action que combina un backbone de lenguaje Gemma (variantes de 2B y 300M) con codificadores visuales y un cabezal de acciones entrenado por flow matching. En esta variante concreta se aplica LoRA sobre ambos modulos Gemma, lo que reduce el coste de ajuste y conserva las estadisticas de normalizacion del checkpoint de partida.

El entrenamiento parte del paso 19999 de `pi05-vision-grasp_chip` y ejecuta 5.000 pasos con batch 64, semilla 42, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, con horizonte de 50. Los datos combinan demostraciones `openvitac/grasp_chip_gelsight` y datos DAgger `openvitac/grasp_chip_dagger_gelsight` en proporcion 50:50. La innovacion principal es el enmascaramiento de camaras condicionado al contacto: en entrenamiento e inferencia, cuando el detector de contacto `grasp_chip.npz` se activa y la pinza no esta abierta, se elimina la camara `base_0_rgb` de la entrada; ademas, solo en entrenamiento, se aplica dropout de la camara `left_wrist_0_rgb` con probabilidad 0,5 en fotogramas de contacto. La perdida final registrada se situa en 0,0048-0,0053 en los ultimos pasos.

## Capacidades

- Generacion de acciones de manipulacion robotica (politica de control) a partir de observaciones visuales y proprioceptivas.
- Percepcion visual pura: procesa camara base y camara de muneca, sin entrada tactil.
- Condicionamiento por lenguaje natural para especificar la tarea.
- Razonamiento de accion multi-paso con horizonte de 50 pasos.
- Ejecucion en simulacion sobre el entorno OpenViTac `grasp_chip`.
- Control de contacto mediante un detector externo que modula las entradas visuales.
- No soporta tool calling, function calling ni agentes de proposito general: es una politica de robot, no un LLM conversacional.

## Casos de uso

- Control de agarre en simulacion: la politica genera comandos de pinza y brazo para sujetar una ficha, usando vision y propriocepcion; es adecuada porque fue entrenada especificamente sobre el dataset `grasp_chip_gelsight`.
- Baseline de ablacion para investigacion tactil: al ser vision-only, sirve para medir cuanto aporta la modalidad tactil comparandola con los modelos gemelos del mismo autor entrenados con tacto.
- Evaluacion de DAgger en politicas VLA: el checkpoint incorpora datos DAgger mezclados con demostraciones, lo que permite estudiar el efecto del entrenamiento interactivo en la tasa de exito.
- Prueba de mecanismos de enmascaramiento de sensores: el contact gate y el dropout de camara son un caso de estudio para tecnicas de robustez ante perdida de sensores en tiempo de inferencia.
- Despliegue en pipelines de simulacion con openpi: se sirve con `serve_policy.py` y puede integrarse en bucles de evaluacion automatizados del simulador.
- Reproduccion de experimentos: el checkpoint incluye estadisticas de normalizacion y el log completo de entrenamiento, lo que facilita replicar el ajuste con LoRA sobre la misma base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending"). El unico dato de rendimiento es la perdida de entrenamiento final (0,0048-0,0053).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo ocupa 6,3 GB, lo que sugiere que el checkpoint en precision de entrenamiento requiere al menos ese orden de magnitud.
- GPU recomendadas: el autor entreno con 1x NVIDIA B200; para inferencia se puede usar una GPU con memoria suficiente para el checkpoint completo (A100 40/80 GB o H100 como opciones conservadoras).
- Cabe en GPU de consumo: no confirmado; probablemente no en tarjetas de 8-16 GB sin cuantizacion, que no esta documentada.
- Opciones de despliegue: `scripts/serve_policy.py` del repositorio tactile_base (openpi); no se documentan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-vision-grasp_chip-dagger_hcut_wflick-r1 | no disponible (base pi0.5) | no disponible | Grasp_chip vision-only | other | Hugging Face, 0 descargas |
| yrpark/pi05-vision-grasp_chip (base) | no disponible (base pi0.5) | no disponible | Grasp_chip vision-only | other | Hugging Face |
| Modelos gemelos OpenViTac con tacto (mismo autor) | no disponible | no disponible | Grasp_chip con tacto | other | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para la tarea `grasp_chip` en simulacion; no generaliza a otras tareas ni a robot real sin reentrenamiento.
- Evaluacion en simulador pendiente: no hay evidencia publicada de tasa de exito.
- Al ser vision-only, pierde informacion tactil que en tareas de contacto fino puede ser critica; el contact gate elimina ademas la camara base durante el contacto, reduciendo aun mas la informacion disponible.
- El detector de contacto `grasp_chip.npz` se ejecuta en linea en inferencia, por lo que el modelo depende de un componente externo que puede fallar.
- Licencia "other" sin terminos detallados: es necesario revisar las condiciones del autor y de la base pi0.5 antes de cualquier uso comercial.
- Riesgo de sobreajuste a la distribucion de datos DAgger y a las condiciones del simulador.
- No es un modelo de lenguaje general: no debe usarse para generacion de texto, codigo ni tareas conversacionales.
- Idiomas soportados no documentados; la entrada de lenguaje depende de lo que la base pi0.5 haya visto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-grasp_chip-dagger_hcut_wflick-r1
- Checkpoint base: https://huggingface.co/yrpark/pi05-vision-grasp_chip
- Repositorio de codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger (referenciada en la model card): `docs/dagger.md` dentro del repositorio tactile_base
