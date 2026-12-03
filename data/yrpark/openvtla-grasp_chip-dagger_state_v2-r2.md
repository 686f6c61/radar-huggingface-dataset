# yrpark/openvtla-grasp_chip-dagger_state_v2-r2

## Resumen

OpenVTLA grasp_chip DAgger state v2 (r2) es un ajuste fino por imitacion del checkpoint base `yrpark/openvtla-grasp_chip`, un modelo de politica visomotactil construido sobre la arquitectura pi0.5 (vision-language-action) con el encoder tactil AnyTouch2. Lo desarrolla el usuario de Hugging Face yrpark sobre el framework `tactile_base` y esta especializado en una unica tarea de manipulacion robotica: la recogida de una ficha (chip) con una pinza instrumentada con sensor GelSight Mini en simulacion.

El modelo no es un LLM de proposito general ni un modelo de lenguaje: es una politica de accion que combina vision, tacto y estado del robot para predecir comandos motores. Su relevancia tecnica esta en la incorporacion de un token de estado de contacto: una cabeza de evento clasifica el estado tactil actual (no agarrado, agarrado en el aire, ficha sobre el plato, liberada, apretada) y esa distribucion entra en el experto de accion como un token de prefijo, lo que permite condicionar la politica sobre el estado de contacto inferido en lugar de solo sobre senales continuas.

El ajuste se realiza mediante DAgger (Dataset Aggregation) sobre demostraciones scriptadas, con 59 episodios y 26.336 fotogramas en total para r1 y r2. El entrenamiento usa LoRA sobre los componentes gemma_2b y gemma_300m, flow matching como perdida de imitacion y una perdida auxiliar de entropia cruzada para la cabeza de estado. La evaluacion en simulador esta pendiente segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action) con encoder tactil AnyTouch2; LoRA sobre gemma_2b_lora y gemma_300m_lora |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (directorio `params/` y `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `yrpark/openvtla-grasp_chip` en el paso 19999 y conserva sus estadisticas de normalizacion. Sobre esa base se aplica un ajuste fino con LoRA (gemma_2b_lora y gemma_300m_lora) y se anade una cabeza de evento que clasifica el estado de contacto actual a partir de la entrada tactil de AnyTouch2 (ultimos 4 fotogramas). La distribucion de clases predicha se incorpora al experto de accion como un unico token de prefijo mediante un embedding aprendido con inicializacion a cero. Durante el entrenamiento se usa el estado real con probabilidad 0,5 en los fotogramas etiquetados (mecanismo `tactile_state_teacher`); en inferencia se usa siempre la prediccion. No se aplica enmascaramiento de vision.

Los datos combinan demostraciones scriptadas de `openvitac/grasp_chip_gelsight` y episodios DAgger de `openvitac/grasp_chip_dagger_gelsight` (r1 y r2), muestreados 50:50, con etiquetas de estado en `tactile/event_v2_phase5.npy` (cinco clases: no agarrado, agarrado en el aire, ficha sobre el plato, liberada sobre el plato, apretada); los fotogramas de demostracion quedan sin etiquetar (-1). La perdida combina flow matching (imitacion) y 0,1 x entropia cruzada softmax de la cabeza de estado, con pesos de frecuencia de clase inversa a la raiz cuadrada. El entrenamiento consta de 5.000 pasos, batch 64, semilla 42, LR 2,5e-5 con decaimiento coseno hasta 2,5e-6 (warmup 200), horizonte 50 y 18 tokens tactiles (cls_pool2). Se ejecuto en una NVIDIA B200 entre el 2026-12-01 09:45 y 12:43 KST. La perdida final de entrenamiento se situa en 0,0079-0,0086 en los ultimos cinco pasos registrados (hasta el paso 4950, incluyendo el termino de entropia cruzada).

## Capacidades

- Prediccion de acciones motoras para una tarea de manipulacion concreta: agarre y deposito de una ficha con pinza instrumentada.
- Fusion multimodal de vision, tacto (GelSight Mini via AnyTouch2) y estado del robot.
- Clasificacion del estado de contacto en cinco clases y uso de esa prediccion como token de prefijo en el experto de accion.
- Ejecucion de politicas entrenadas por imitacion con flow matching y horizonte de accion de 50 pasos.
- Ajuste fino por DAgger sobre demostraciones scriptadas, lo que permite corregir errores de la politica base con intervenciones.
- No dispone de capacidades de lenguaje, tool calling, agentes, vision general, audio ni razonamiento simbolico: es una politica robotica especializada.

## Casos de uso

- Investigacion en manipulacion visomotactil: sirve como referencia reproducible para estudiar como la senal de estado de contacto mejora el control en tareas de agarre en simulacion, usando el checkpoint y el codigo `tactile_base`.
- Comparacion de estrategias de fusion tactil: permite contrastar el token de estado de contacto frente a politicas que solo usan senales tactiles continuas, manteniendo constante el resto del pipeline pi0.5.
- Entrenamiento por DAgger en entornos simulados: el modelo puede servir de punto de partida para iteraciones adicionales de agregacion de datos con intervenciones humanas o de profesor scriptado.
- Evaluacion de sensores GelSight Mini en simulacion: util para validar pipelines de procesado tactil (ultimos 4 fotogramas, 18 tokens cls_pool2) antes de trasladarlos a hardware real.
- Docencia y reproduccion de experimentos: el comando de servicio documentado y el log completo de entrenamiento permiten replicar el ajuste en una sola GPU B200 en aproximadamente tres horas.
- Base para transferencia a tareas de ensamblaje o pick-and-place: la arquitectura de prefijo de estado es reutilizable en otras tareas con fases de contacto bien definidas (por ejemplo, insercion o apilado), siempre que se reentrene la cabeza de evento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente. El unico dato cuantitativo es la perdida final de entrenamiento (0,0079-0,0086 en los ultimos cinco pasos registrados, incluyendo el termino de entropia cruzada de 0,1 x CE).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,4 GB, lo que da una cota inferior orientativa del peso de los parametros, pero no se especifica la VRAM necesaria en ejecucion.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200; no se documentan requisitos minimos para inferencia.
- Cabe en GPU de consumo: no disponible; sin datos de cuantizacion ni de VRAM pico no puede confirmarse.
- Opciones de despliegue: servidor propio del framework `tactile_base` mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_grasp_chip_dagger_state_v2 --policy.dir checkpoints/openvtla_grasp_chip_dagger_state_v2/r2/4999`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica de accion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| openvtla_grasp_chip_dagger_state_v2 (r2) | Politica VLA pi0.5 + AnyTouch2 | no disponible | no disponible (horizonte 50) | Si (GelSight Mini) | other | Hugging Face |
| yrpark/openvtla-grasp_chip | Politica VLA pi0.5 + AnyTouch2 (base) | no disponible | no disponible | Si | other | Hugging Face |
| pi0.5 (OpenPI) | Politica VLA generalista | no disponible | no disponible | No por defecto | no disponible | OpenPI |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento de alternativas para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado para una unica tarea (`grasp_chip`) en simulacion con GelSight Mini; no generaliza a otras tareas sin reentrenamiento.
- Evaluacion pendiente: no hay resultados de simulador ni de robot real, por lo que no puede afirmarse su rendimiento fuera del conjunto de entrenamiento.
- Dependencia del estado de contacto: en inferencia se usa siempre la prediccion de la cabeza de evento; errores de clasificacion se propagan directamente al experto de accion como token de prefijo.
- Datos limitados: 59 episodios y 26.336 fotogramas, con etiquetas de estado solo en parte de los fotogramas (las demostraciones scriptadas quedan sin etiquetar, -1).
- Licencia "other": no se detallan los terminos; es necesario revisar las condiciones del autor antes de cualquier uso comercial o redistribucion.
- Sin soporte de lenguaje, tool calling ni agentes: no debe evaluarse como un LLM.
- Sesgos y alucinacion: no aplican en el sentido habitual de modelos de lenguaje; el riesgo equivalente es la prediccion erronea de estado de contacto y la consiguiente accion incorrecta.
- Reproducibilidad: el checkpoint no incluye `train_state/`, solo `params/` y `assets/`; el reentrenamiento completo requiere el codigo `tactile_base` en el commit c91979b.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_state_v2-r2
- Modelo base: https://huggingface.co/yrpark/openvtla-grasp_chip
- Codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger (seccion "접촉 상태 토큰"): `docs/dagger.md` dentro del repositorio tactile_base
