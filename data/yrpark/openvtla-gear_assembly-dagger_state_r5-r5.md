# yrpark/openvtla-gear_assembly-dagger_state_r5-r5

## Resumen

`openvtla-gear_assembly-dagger_state_r5-r5` es un checkpoint de politica robotica (vision-language-action, VLA) desarrollado por yrpark. Se trata de un ajuste fino mediante DAgger del modelo `yrpark/openvtla-gear_assembly`, que a su vez parte de la familia pi0.5 (openpi) de Physical Intelligence. El modelo esta especializado en una unica tarea de simulacion: el ensamblaje de engranajes (gear assembly) con entrada tactil, dentro del ecosistema OpenViTac.

La innovacion principal es la incorporacion de un token de estado de contacto. Una cabeza de eventos clasifica el estado de contacto actual a partir de la senal tactil (AnyTouch2, ultimas 4 frames) y su distribucion de clases se inyecta en el experto de acciones como un token de prefijo con embedding aprendido (inicializado a cero). Durante el entrenamiento se usa el estado real con probabilidad 0,5 en las frames etiquetadas y se descartan los tokens de imagen con probabilidad 0,5 en las frames cuyo estado es 2 o 3, de modo que las camaras no puedan decidir en esos casos.

El checkpoint final corresponde al paso 4999 (5k pasos de entrenamiento con LoRA sobre los modulos gemma_2b y gemma_300m), con una perdida de entrenamiento de 0,0135-0,0155 en los ultimos pasos registrados. La evaluacion en simulador esta pendiente segun la model card. El repositorio ocupa 6,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en pi0.5 (openpi) con experto de acciones y cabeza de eventos tactil; ajuste LoRA sobre gemma_2b_lora y gemma_300m_lora |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos; 18 tokens tactiles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un modelo vision-language base con un experto de acciones acoplado que genera trayectorias de accion mediante flow matching. Sobre esta base, el ajuste introduce una cabeza de eventos que clasifica el estado de contacto tactil en 4 clases (etiqueta `event_v2_contact`, con pesos de clase 1,43 / 1,04 / 0,67 / 0,87) a partir de la senal AnyTouch2 de las ultimas 4 frames. La distribucion predicha se incorpora como un token de prefijo en el experto de acciones mediante un embedding aprendido inicializado a cero. La perdida combina flow matching (behavior cloning) mas 0,1 veces la entropia cruzada softmax de la cabeza de eventos.

El entrenamiento parte del paso 19999 de `yrpark/openvtla-gear_assembly` (conservando sus estadisticas de normalizacion) y usa datos de demostraciones de `openvitac/gear_assembly_gelsight` y datos DAgger de `openvitac/gear_assembly_dagger_r5_gelsight` (122 episodios, 38.146 frames), muestreados 50:50. Se ejecutaron 5k pasos con batch 64, semilla 42, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 (warmup 200), horizonte 50 y 18 tokens tactiles (cls_pool2). El entrenamiento se realizo en una NVIDIA B200 entre las 06:46 y las 09:45 KST del 2 de diciembre de 2026, sobre el codigo tactile_base en el commit 9586b6b.

## Capacidades

- Generacion de acciones roboticas para la tarea de ensamblaje de engranajes en simulacion (control de politica VLA).
- Percepcion multimodal: fusiona entrada visual (camaras) y entrada tactil (AnyTouch2, Gelsight).
- Clasificacion del estado de contacto tactil en 4 clases mediante la cabeza de eventos.
- Integracion del estado de contacto como token de prefijo en el experto de acciones.
- Entrenamiento DAgger para correccion de errores de politica respecto al comportamiento del experto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Ensamblaje de engranajes en simulacion: el modelo genera acciones de control para completar la tarea de gear assembly a partir de observaciones visuales y tactiles, siendo su proposito principal.
- Investigacion en aprendizaje por imitacion con tacto: sirve como punto de partida para estudiar como la senal tactil y el estado de contacto mejoran el control fino en tareas de contacto.
- Estudio de DAgger en politicas VLA: el checkpoint permite comparar el rendimiento de la politica ajustada con DAgger frente a la politica base entrenada solo con demostraciones.
- Desarrollo de arquitecturas con token de estado de contacto: util como referencia para disenar mecanismos que inyecten informacion de contacto en expertos de accion.
- Evaluacion de robustez ante caida de camaras: el entrenamiento con descarte de tokens de imagen en estados de contacto permite analizar politicas que dependen del tacto cuando la vision es ambigua.
- Base para ajustes posteriores en tareas tactiles: al conservar las estadisticas de normalizacion y el formato openpi, puede reutilizarse como inicializacion para otras tareas de manipulacion con tacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion en simulador esta pendiente y solo reporta la perdida de entrenamiento final (0,0135-0,0155 en los ultimos 5 pasos registrados, hasta el paso 4950).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 6,4 GB, lo que da una cota inferior aproximada para cargar los pesos, pero no se especifica el consumo real.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200. No se documentan requisitos minimos de inferencia.
- Cabe en GPU de consumo: no disponible; no se confirma soporte en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: servidor de politicas de openpi/tactile_base mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_gear_assembly_dagger_state_r5 --policy.dir checkpoints/openvtla_gear_assembly_dagger_state_r5/r5/4999`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla-gear_assembly-dagger_state_r5-r5 | no disponible | no disponible | Ensamblaje de engranajes con tacto (simulacion) | other | Hugging Face |
| yrpark/openvtla-gear_assembly | no disponible | no disponible | Ensamblaje de engranajes con tacto (simulacion) | other | Hugging Face |
| pi0.5 (openpi, Physical Intelligence) | no disponible | no disponible | Politica VLA generalista | no disponible | Repositorio openpi |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea (gear assembly en simulacion); no es un modelo generalista.
- La evaluacion en simulador esta pendiente, por lo que no hay evidencia publicada de su rendimiento real.
- La licencia es "other": es necesario revisar los terminos exactos antes de cualquier uso comercial.
- El checkpoint no incluye `train_state/`, solo `params/` y `assets/`, lo que limita reanudar el entrenamiento desde este punto.
- Depende de un entorno concreto (tactile_base, commit 9586b6b) y de un pipeline de servicio especifico de openpi.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion; al ser una politica de control, el riesgo principal es la ejecucion de acciones incorrectas en entornos no simulados.
- El uso de la prediccion de estado de contacto en inferencia (frente al estado real en entrenamiento) puede introducir errores en cascada si la cabeza de eventos falla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_state_r5-r5
- Modelo base: https://huggingface.co/yrpark/openvtla-gear_assembly
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` (dentro del repositorio tactile_base)
