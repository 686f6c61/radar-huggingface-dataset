# yrpark/openvtla-grasp_chip-dagger_state_v2-r2_s43

## Resumen

openvtla_grasp_chip_dagger_state_v2 (r2_s43) es un modelo de politica visomotactil para manipulacion robotica, desarrollado por el usuario yrpark y publicado en Hugging Face. Se trata de un fine-tune mediante DAgger del checkpoint base `yrpark/openvtla-grasp_chip`, que combina la arquitectura pi0.5 (vision-language-action) con el encoder tactil AnyTouch2 sobre sensores GelSight Mini. El modelo resuelve una tarea concreta de grasping: agarrar una ficha (chip) y colocarla en un plato, en el simulador OpenViTac con el entorno `grasp_chip`.

La innovacion principal es un token de estado de contacto. Una cabeza de eventos clasifica el estado tactil actual (no agarrado, agarrado en el aire, ficha sobre el plato, liberada en el plato, apretada) a partir de las ultimas 4 tramas tactiles, y la distribucion de clases predicha se inyecta en el experto de acciones como un unico token de prefijo con embedding aprendido e inicializado a cero. En entrenamiento se usa la etiqueta real con probabilidad 0.5 en las tramas etiquetadas; en inferencia se usa siempre la prediccion.

El modelo es un artefacto de investigacion muy especifico: repo de 6,4 GB, 0 descargas, licencia "other" y evaluacion en simulador pendiente en el momento de la publicacion. Su relevancia es acotada al ambito de la investigacion en manipulacion tactil y no constituye un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action) + encoder tactil AnyTouch2; fine-tune con LoRA (gemma_2b_lora + gemma_300m_lora) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de accion: 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no conversacional) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadisticas de normalizacion); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `yrpark/openvtla-grasp_chip` en el paso 19999, conservando sus estadisticas de normalizacion. Sobre esa base se aplica un fine-tune con LoRA de 5.000 pasos, batch de 64, semilla 43, learning rate 2,5e-5 con decaimiento coseno hasta 2,5e-6 y warmup de 200 pasos. El horizonte de accion es de 50 y se emplean 18 tokens tactiles con `cls_pool2`. La perdida combina flow matching (behavior cloning) con 0,1 veces la entropia cruzada softmax de la cabeza de estado de contacto, ponderada por frecuencia de clase inversa a la raiz cuadrada.

Los datos provienen de demostraciones scriptadas del dataset `openvitac/grasp_chip_gelsight` y de episodios DAgger de `openvitac/grasp_chip_dagger_gelsight` (r1+r2: 59 episodios, 26.336 tramas), muestreados 50:50. Las etiquetas de estado proceden de `tactile/event_v2_phase5.npy` con cinco clases; las tramas de demostracion quedan sin etiquetar (-1). El mecanismo del token de contacto usa la etiqueta real con probabilidad 0,5 en entrenamiento (`tactile_state_teacher`) y la prediccion en inferencia; no se aplica enmascaramiento de vision. El entrenamiento se ejecuto en una NVIDIA B200 entre el 1 de diciembre de 2026 a las 15:45 y las 18:43 (hora coreana), con perdida final de entrenamiento entre 0,0075 y 0,0092 en los ultimos cinco pasos registrados (hasta el paso 4950, incluyendo el termino de entropia cruzada).

## Capacidades

- Generacion de acciones roboticas para una tarea de grasping y colocacion de una ficha en un plato, condicionada por vision y tacto.
- Clasificacion del estado de contacto tactil en cinco clases mediante una cabeza de eventos dedicada.
- Integracion de informacion tactil de sensores GelSight Mini (ultimas 4 tramas) como tokens dentro del experto de acciones.
- Aprendizaje por imitacion con correccion humana mediante DAgger, orientado a reducir el error de distribucion covariable.
- No dispone de capacidades de texto, codigo, matematicas, vision general, tool calling ni razonamiento multi-paso fuera del bucle de control robotico.
- Capacidades multilingues: no aplicables.

## Casos de uso

- Investigacion en manipulacion tactil: servir como punto de partida reproducible para estudiar el efecto de un token de estado de contacto en politicas visomotactiles, con configuracion y semilla documentadas.
- Experimentos de ablation: comparar este fine-tune con el checkpoint base `openvtla-grasp_chip` para aislar la contribucion de la cabeza de eventos y del teacher forcing al 0,5.
- Benchmark interno de DAgger: evaluar en el simulador OpenViTac como mejora la agregacion de episodios DAgger (r1+r2) frente a demostraciones puramente scriptadas.
- Prototipado de pipelines de grasping con sensores GelSight Mini: reutilizar el checkpoint para validar la integracion de AnyTouch2 y el preprocesado de 18 tokens tactiles.
- Reproduccion de entrenamiento: el repo incluye `train_log.txt` y referencia al codigo `tactile_base` (commit c91979b), lo que permite reproducir el fine-tune con LoRA en hardware de datacenter.
- Base para nuevos fine-tunes: al conservar las estadisticas de normalizacion del checkpoint original, puede servir de inicializacion para otras tareas de grasping con tacto en el mismo simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending"). El unico dato de rendimiento es la perdida final de entrenamiento (0,0075-0,0092 en los ultimos pasos registrados), que no constituye una metrica de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 6,4 GB, lo que da una cota inferior del espacio en disco necesario; la VRAM depende del checkpoint pi0.5 completo y no se documenta.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200. Para inferencia no se especifican requisitos.
- Cabe en GPU de consumo: no disponible; no se confirma ni se descarta.
- Opciones de despliegue: servidor propio de openpi mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_grasp_chip_dagger_state_v2 --policy.dir checkpoints/openvtla_grasp_chip_dagger_state_v2/r2_s43/4999`, dentro de un checkout de `tactile_base`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_grasp_chip_dagger_state_v2 (r2_s43) | no disponible | no disponible (horizonte 50) | Grasping visomotactil en simulador | other | Hugging Face, 0 descargas |
| yrpark/openvtla-grasp_chip (base) | no disponible | no disponible | Grasping visomotactil en simulador | no disponible | Hugging Face |
| Otros modelos VLA open source (p. ej. pi0.5, OpenVLA) | no disponible en la informacion proporcionada | no disponible | Control robotico general | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre la tarea `grasp_chip` en el simulador OpenViTac con sensor GelSight Mini; no es un modelo de proposito general.
- Evaluacion en simulador pendiente: no hay evidencia publicada de exito en la tarea, solo perdida de entrenamiento.
- Dataset muy pequeno: 59 episodios DAgger y 26.336 tramas, con demostraciones scriptadas; riesgo de sobreajuste y de baja generalizacion a variaciones del entorno.
- Dependencia de etiquetas de estado: las tramas de demostracion quedan sin etiquetar (-1) y el teacher forcing al 0,5 puede introducir discrepancias entre entrenamiento e inferencia.
- Licencia "other": no se especifican terminos de uso comercial; es necesario contactar con el autor o revisar el repo antes de cualquier uso en produccion.
- Sin datos de sesgos, alucinacion o limitaciones de idioma aplicables, al no ser un modelo de lenguaje conversacional.
- Repo sin descargas ni likes y con fecha de creacion muy reciente: no hay validacion independiente por parte de la comunidad.
- El checkpoint no incluye `train_state/`, por lo que no es posible reanudar el entrenamiento desde el artefacto publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_state_v2-r2_s43
- Checkpoint base: https://huggingface.co/yrpark/openvtla-grasp_chip
- Codigo `tactile_base`: https://github.com/YuriPark0123/tactile_base
- Documentacion del metodo (referencia `docs/dagger.md`, seccion "contact-state token"): no disponible como enlace directo en la informacion proporcionada.
