# yrpark/openvtla-empty_can_selection-dagger_hcut_wcut-r1

## Resumen

`openvtla_empty_can_selection_dagger_hcut_wcut-r1` es un ajuste fino mediante DAgger del modelo `yrpark/openvtla-empty_can_selection`, desarrollado por el usuario de Hugging Face yrpark dentro del ecosistema OpenViTac y sobre la base del framework openpi (familia pi0.5). Se trata de una politica visio-tactil para manipulacion robotica en simulacion, especializada en la tarea `empty_can_selection` (seleccion de latas vacias) con sensores GelSight. El modelo parte del checkpoint en el paso 19999 del modelo base y se entrena durante 5000 pasos adicionales con una mezcla 50:50 de demostraciones originales y datos DAgger.

La innovacion principal es el llamado "contact camera cut": cuando el efector esta en contacto con el objeto (pinza cerrada y detector tactil activo), las camaras `base_0_rgb` y `left_wrist_0_rgb` se eliminan de la entrada, tanto en entrenamiento como en inferencia. Esto obliga al modelo a depender de la senal tactil durante las fases de contacto, lo que resulta relevante para el desarrollo de politicas robustas que no dependan exclusivamente de la vision.

El modelo se distribuye como un checkpoint openpi de aproximadamente 6,4 GB, con pesos y estadisticas de normalizacion, y esta pensado para servirse mediante el script `serve_policy.py` del repositorio tactile_base. No se han publicado resultados de evaluacion en simulador (marcados como pendientes) ni datos de benchmarks, y el modelo no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | openpi (familia pi0.5) con backbone Gemma (gemma_2b_lora + gemma_300m_lora) y modulo tactil OpenViTac |
| Parametros totales | no disponible (repo de 6,4 GB; incluye pesos y assets) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos, 18 tokens tactiles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de politica robotica, no linguistico) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo se construye sobre openpi (implementacion de la familia pi0.5), combinando un backbone Gemma de 2B parametros con adaptadores LoRA y un modulo Gemma de 300M con LoRA, junto con un encoder tactil OpenViTac que produce 18 tokens tactiles mediante `cls_pool2`. La cabeza de accion se entrena con flow matching como funcion de perdida de comportamiento (BC), con un horizonte de 50 pasos. El ajuste fino emplea LoRA sobre ambos modulos Gemma, lo que reduce el coste de entrenamiento respecto a un fine-tuning completo.

Los datos de entrenamiento combinan las demostraciones de `openvitac/empty_can_selection_gelsight` con el dataset DAgger `openvitac/empty_can_selection_dagger_gelsight` (88 episodios, 20.984 frames), muestreados 50:50 entre demostracion y DAgger. El entrenamiento se ejecuta durante 5000 pasos con batch de 64, semilla 42, learning rate de 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, en una unica NVIDIA B200 durante aproximadamente tres horas (del 5 al 6 de diciembre de 2026, hora coreana). La perdida final de entrenamiento se situa en 0,0021-0,0022 en los ultimos pasos registrados. La innovacion tecnica destacable es el contact camera cut: un detector de contacto (`empty_can_selection.npz`) calculado en linea en inferencia elimina las camaras de entrada cuando la pinza esta cerrada y hay contacto tactil, forzando al modelo a usar la modalidad tactil en esas fases.

## Capacidades

- Manipulacion robotica visio-tactil en simulacion para la tarea de seleccion de latas vacias (`empty_can_selection`).
- Generacion de trayectorias de accion con horizonte de 50 pasos mediante flow matching.
- Fusion de entrada visual (camaras `base_0_rgb` y `left_wrist_0_rgb`) y tactil (GelSight, 18 tokens).
- Conmutacion dinamica de modalidad: eliminacion de camaras durante fases de contacto mediante detector tactil en linea.
- Aprendizaje por imitacion con datos DAgger, lo que permite corregir errores de la politica base en estados de visitacion.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues; es un modelo de politica, no un LLM de proposito general.

## Casos de uso

- Investigacion en manipulacion tactil: el modelo sirve como referencia para estudiar como una politica aprende a depender de la senal tactil cuando se enmascara la vision durante el contacto, comparando con el modelo base sin contact camera cut.
- Evaluacion de tecnicas DAgger: al estar entrenado con una mezcla 50:50 de demostraciones y datos DAgger, es util para analizar el efecto de la agregacion de datos en la robustez de politicas visio-tactiles.
- Benchmark de simulacion `empty_can_selection`: punto de partida reproducible (semilla 42, configuracion documentada) para experimentos comparativos en OpenViTac.
- Desarrollo de pipelines de inferencia openpi: el checkpoint se integra directamente en tactile_base mediante `serve_policy.py`, sirviendo como ejemplo de despliegue de politicas con estadisticas de normalizacion empaquetadas.
- Estudio de enmascaramiento sensorial: el contact camera cut permite investigar estrategias de dropout de modalidad en tiempo de inferencia para mejorar la generalizacion.
- Base para fine-tuning posterior: al conservar las estadisticas de normalizacion del modelo original y usar LoRA, es un punto de partida ligero para nuevos ajustes en tareas relacionadas de manipulacion con tacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending"). El unico dato de rendimiento es la perdida de entrenamiento final de 0,0021-0,0022 en los ultimos cinco pasos registrados (hasta el paso 4950), que no constituye una metrica de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 6,4 GB, lo que da una cota inferior orientativa del espacio en disco necesario para los pesos.
- GPU de entrenamiento documentada: 1x NVIDIA B200 (aproximadamente 3 horas para 5000 pasos con batch 64).
- GPU recomendadas para inferencia: no disponible; por el tamano del backbone Gemma 2B con LoRA, se requiere una GPU con memoria suficiente para cargar los pesos completos, aunque no se especifica la VRAM exacta.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: script `scripts/serve_policy.py` del repositorio tactile_base (commit 0b372d3), invocado con `uv run` y la configuracion `openvtla_empty_can_selection_dagger_hcut_wcut`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de politica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Entrenamiento | Contexto/horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_empty_can_selection_dagger_hcut_wcut-r1 | openpi pi0.5 + OpenViTac | DAgger 50:50, 5k pasos, LoRA | Horizonte 50, 18 tokens tactiles | other | Hugging Face (0 descargas) |
| yrpark/openvtla-empty_can_selection | openpi pi0.5 + OpenViTac | Demostraciones (paso 19999) | Horizonte 50 | other | Hugging Face |
| Otros modelos de politica visio-tactil | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de informacion sobre alternativas comparables de la misma categoria en la documentacion proporcionada. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Evaluacion pendiente: no hay resultados de simulador ni de robot real, por lo que no se puede afirmar su rendimiento fuera del conjunto de entrenamiento.
- Especificidad de tarea: el modelo esta entrenado exclusivamente para `empty_can_selection` en simulacion con sensores GelSight; no es generalizable a otras tareas sin fine-tuning.
- Dependencia del detector de contacto: el contact camera cut requiere que el detector tactil (`empty_can_selection.npz`) funcione correctamente en inferencia; fallos del detector alteran la entrada del modelo.
- Licencia "other": no se detallan los terminos exactos en la informacion disponible, por lo que el uso comercial requiere revisar la licencia del repo y de las dependencias (openpi, Gemma, OpenViTac).
- Sin datos de sesgo ni alucinacion: al ser un modelo de politica, no aplican las categorias habituales de sesgo linguistico, pero no se documenta su comportamiento fuera de distribucion.
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion externa disponible.
- El checkpoint no incluye `train_state/`, por lo que no es directamente reanudable para entrenamiento sin pasos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_hcut_wcut-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-empty_can_selection
- Repositorio de codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` (dentro del repositorio tactile_base)
- Detector de contacto: `src/openpi/tactile/contact_probes/empty_can_selection.npz` (dentro del repositorio tactile_base)
