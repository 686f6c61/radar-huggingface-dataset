# yrpark/openvtla-insert_USB-dagger_event_v2_phase-r1

## Resumen

`openvtla-insert_USB-dagger_event_v2_phase-r1` es un ajuste fino mediante DAgger del modelo `yrpark/openvtla-insert_USB`, un modelo de politica visomotora (vision-language-action, VLA) orientado a manipulacion robotica con informacion tactil. Lo desarrolla el usuario de Hugging Face yrpark dentro del ecosistema OpenViTac y del framework openpi (la infraestructura de entrenamiento e inferencia asociada a pi0.5 de Physical Intelligence). La tarea concreta es la insercion de un conector USB en simulacion, con senal tactil procedente de sensores GelSight.

El modelo parte del checkpoint en el paso 19.999 del modelo base y se reentrena con una mezcla al 50:50 de demostraciones originales y episodios generados por DAgger (91 episodios, 14.956 fotogramas). La innovacion principal es la incorporacion de una cabeza auxiliar de clasificacion de estado tactil (`event_v2_phase`, 4 clases) que se entrena conjuntamente con la perdida de flow matching de la politica, de modo que el modelo aprende a anticipar fases de contacto durante la insercion.

El repositorio ocupa 6,4 GB e incluye unicamente el checkpoint final de inferencia (`params/` y `assets/` con las estadisticas de normalizacion), no el estado de entrenamiento. Se publica bajo licencia "other" y no declara idiomas ni pipeline estandar de Hugging Face. La evaluacion en simulador esta pendiente segun la propia model card, por lo que se trata de un artefacto de investigacion, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en openpi/pi0.5 con adaptadores LoRA (gemma_2b_lora + gemma_300m_lora) y encoder tactil; codigo en tactile_base |
| Parametros totales | no disponible (el repo pesa 6,4 GB; el backbone declarado es Gemma 2B + Gemma 300M con LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos; 18 tokens tactiles) |
| Tipos de cuantizacion | no disponible (checkpoint en formato openpi; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (modelo de accion robotica, no de dialogo) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` + `assets/` con norm stats); `train_state/` no incluido |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `openvtla-insert_USB`: una politica visomotora construida sobre openpi (pi0.5) que combina un backbone de lenguaje Gemma 2B y un componente Gemma 300M, ambos adaptados con LoRA, junto con un encoder de senal tactil (tokens tactiles obtenidos con `cls_pool2`, 18 tokens). La salida se genera mediante flow matching, el esquema de difusion/flow usado por pi0.5 para producir trayectorias de accion continuas con un horizonte de 50 pasos.

El ajuste DAgger se realizo sobre el paso 19.999 del modelo base, conservando sus estadisticas de normalizacion. Los datos combinan las demostraciones de `openvitac/insert_USB_gelsight` con los episodios de `openvitac/insert_USB_dagger_gelsight` (91 episodios, 14.956 fotogramas, muestreo 50:50). La funcion de perdida suma la perdida de flow matching (behavior cloning) y 0,1 veces la entropia cruzada softmax de una cabeza de clasificacion de estado tactil con 4 clases (`event_v2_phase`) y pesos de clase (0,53, 1,42, 0,84, 1,21). El entrenamiento duro 5.000 pasos con batch 64, semilla 42, tasa de aprendizaje 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, en una unica NVIDIA B200 durante aproximadamente 3 horas. La perdida final de entrenamiento se situo en 0,0195-0,0200 en los ultimos pasos registrados (hasta el paso 4.950).

## Capacidades

- Generacion de acciones roboticas para una tarea concreta de insercion de USB en simulacion, condicionada por observaciones visuales y tactiles.
- Percepcion tactil mediante sensores GelSight, integrada como tokens en el transformer.
- Clasificacion auxiliar de fase de contacto/evento tactil en 4 clases (`event_v2_phase`), entrenada de forma conjunta con la politica.
- Aprendizaje por imitacion con correccion humana iterativa (DAgger), que permite recuperarse de estados de error no presentes en las demostraciones originales.
- No soporta tool calling, function calling ni razonamiento multi-paso en lenguaje natural.
- No se documentan capacidades multilingues, de vision general, audio ni modo de razonamiento explicito.
- Inferencia identica a la del modelo base, servida mediante `scripts/serve_policy.py` de tactile_base.

## Casos de uso

- Investigacion en manipulacion tactil: servir como punto de partida reproducible para estudiar como la senal GelSight mejora la insercion de precision en simulacion, comparando con el modelo base sin DAgger.
- Benchmark de DAgger en robotica: el par base + fine-tune permite medir la ganancia de la correccion iterativa sobre la misma tarea y conjunto de datos.
- Desarrollo de cabezas auxiliares de estado: la cabeza `event_v2_phase` puede reutilizarse como modulo de deteccion de fases de contacto en pipelines de control de ensamblaje.
- Prototipado de politicas VLA en openpi: el checkpoint se integra directamente en tactile_base y se sirve con el script oficial, lo que facilita experimentos de inferencia sin reentrenar.
- Generacion de datos sinteticos de recuperacion: los episodios DAgger pueden analizarse para extraer estrategias de recuperacion tras fallos de alineacion del conector.
- Base para transferencia a robot real: al ser un modelo de simulacion, sirve como inicializacion para ajustes posteriores en hardware fisico con sensores tactiles equivalentes.
- Docencia y divulgacion: ejemplo completo y trazable de un pipeline VLA con perdida compuesta (flow matching + clasificacion) y registro de entrenamiento incluido (`train_log.txt`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente. El unico dato de rendimiento es la perdida final de entrenamiento (0,0195-0,0200 en los ultimos pasos registrados), que no constituye una metrica de exito en tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo pesa 6,4 GB y el backbone declarado (Gemma 2B + Gemma 300M con LoRA) sugiere un consumo en el rango de 8-16 GB en precision completa, pero no hay medicion publicada.
- GPU de entrenamiento utilizada: 1x NVIDIA B200.
- GPU recomendadas para inferencia: no documentadas; por tamano del backbone, una GPU con 16-24 GB (RTX 4090, L40S, A100) seria el minimo razonable, sin confirmacion del autor.
- Cabe en GPU de consumo: probablemente si en RTX 4090/3090 por el tamano del checkpoint, aunque no esta verificado.
- Opciones de despliegue: `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_insert_USB_dagger_event_v2_phase --policy.dir checkpoints/openvtla_insert_USB_dagger_event_v2_phase/r1/4999` dentro de un checkout de tactile_base (commit 9586b6b). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla-insert_USB-dagger_event_v2_phase-r1 | no disponible (Gemma 2B + 300M con LoRA) | horizonte 50, 18 tokens tactiles | Insercion USB con tacto (sim) | other | Hugging Face, 0 descargas |
| yrpark/openvtla-insert_USB (base) | mismo backbone | mismo horizonte | Insercion USB con tacto (sim) | other | Hugging Face |
| pi0.5 (openpi, Physical Intelligence) | no disponible | no disponible | Politica VLA generalista | no disponible | Repositorio openpi |

No se dispone de datos publicos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea (insercion de USB) y en simulacion; no generaliza a otras tareas sin reentrenamiento.
- Evaluacion en simulador pendiente: no hay evidencia publicada de tasa de exito.
- Solo se publica el checkpoint de inferencia; no se incluye `train_state/`, lo que impide reanudar el entrenamiento tal cual.
- La licencia "other" no especifica condiciones de uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Sin idiomas ni pipeline declarados; no es un modelo de lenguaje conversacional.
- Riesgo de sobreajuste a la distribucion de los 91 episodios DAgger y a las condiciones del simulador.
- Dependencia estricta del codigo tactile_base (commit 9586b6b) y del formato de checkpoint openpi para la inferencia.
- Sin descargas ni likes en el momento de la consulta: ausencia de validacion por parte de la comunidad.
- No se documentan sesgos, pero al ser un modelo de accion fisica cualquier fallo se traduce en errores de manipulacion, no en texto erroneo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-insert_USB-dagger_event_v2_phase-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-insert_USB
- Codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` dentro del repositorio tactile_base
- openpi (framework): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible
