# yrpark/openvtla-gear_assembly-dagger_event_r5-r5

## Resumen

`openvtla-gear_assembly-dagger_event_r5-r5` es un ajuste fino por DAgger del modelo base `yrpark/openvtla-gear_assembly`, un modelo de politica visomotora-tactil (VLA, vision-language-action) construido sobre la arquitectura pi0.5 de OpenPI y el framework OpenViTac. Lo desarrolla el usuario de Hugging Face `yrpark` y esta orientado a la tarea de ensamblaje de engranajes (`gear_assembly`) en simulacion, incorporando senales tactiles procedentes de sensores GelSight. El modelo no genera texto ni responde a instrucciones: produce acciones motoras a partir de observaciones visuales y tactiles, por lo que su evaluacion se realiza en bucle cerrado dentro de un simulador o entorno robotico.

El ajuste parte del checkpoint del modelo base en el paso 19999 y anade entrenamiento con datos de DAgger (intervenciones humanas sobre estados visitados por la politica), combinando demostraciones originales y episodios correctivos en una proporcion 50:50. La innovacion principal es la incorporacion de una cabeza auxiliar de clasificacion de eventos tactiles (`event_v2_contact`, 4 clases) entrenada con entropia cruzada softmax ponderada, ademas de la perdida principal de flow matching. El repositorio ocupa 6.4 GB y contiene un unico checkpoint final en el directorio `4999/`.

Es relevante para investigadores en robotica manipulativa que trabajen con politicas VLA tactiles y quieran reproducir o comparar estrategias de correccion tipo DAgger sobre modelos pi0.5. La evaluacion en simulador esta pendiente segun la model card, por lo que no hay resultados de rendimiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5 (OpenPI) con ramas Gemma 2B y Gemma 300M, ajuste LoRA; entrada visual + tactil |
| Parametros totales | no disponible (repo de 6.4 GB; pesos base pi0.5 + adaptadores LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en formato openpi; sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de accion, sin salida de lenguaje natural) |
| Licencia | other (licencia personalizada del autor, sin terminos detallados en la model card) |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura pi0.5 de OpenPI, un transformer de politica visomotora que combina un backbone de lenguaje Gemma 2B con un modulo Gemma 300M, ambos adaptados mediante LoRA (`gemma_2b_lora` y `gemma_300m_lora`). Sobre esta base, OpenViTac anade procesamiento de senales tactiles: 18 tokens tactiles generados con `cls_pool2` a partir de lecturas de sensores GelSight. La salida es una secuencia de acciones con horizonte 50, generada mediante flow matching como perdida de comportamiento (BC).

El entrenamiento parte del paso 19999 del modelo base `openvtla-gear_assembly` (conservando sus estadisticas de normalizacion) y aplica DAgger durante 5000 pasos con batch 64, semilla 42, tasa de aprendizaje 2.5e-05 con decaimiento coseno hasta 2.5e-06 y warmup de 200 pasos. Los datos combinan demostraciones de `openvitac/gear_assembly_gelsight` y episodios DAgger de `openvitac/gear_assembly_dagger_r5_gelsight` (122 episodios, 38.146 frames) muestreados 50:50. La perdida total es flow matching mas 0.1 veces la entropia cruzada softmax de una cabeza de clasificacion de eventos tactiles con 4 clases y pesos por clase (1.43, 1.04, 0.67, 0.87). El entrenamiento se ejecuto en una unica NVIDIA B200 y la perdida final registrada se situa entre 0.0134 y 0.0153 en los ultimos pasos. El codigo corresponde a `tactile_base` en el commit 31fac83.

## Capacidades

- Generacion de acciones motoras para manipulacion robotica (ensamblaje de engranajes) a partir de observaciones visuales y tactiles.
- Percepcion tactil integrada mediante 18 tokens derivados de sensores GelSight.
- Clasificacion auxiliar de eventos y estados de contacto (4 clases: `event_v2_contact`) como cabeza secundaria.
- Control en bucle cerrado con horizonte de accion de 50 pasos.
- Aprendizaje por imitacion con correccion DAgger, orientado a recuperarse de estados fuera de distribucion.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso en lenguaje natural ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del pipeline visomotriz-tactil descrito.

## Casos de uso

- Ensamblaje de engranajes en simulacion: el modelo ejecuta la politica entrenada dentro del simulador OpenViTac para la tarea `gear_assembly`, sirviendo como referencia de ajuste DAgger sobre el modelo base.
- Investigacion en aprendizaje por imitacion con correccion humana: permite estudiar como influye el muestreo 50:50 entre demostraciones y episodios DAgger en la robustez de la politica.
- Fusion visomotora-tactil: util para experimentos que comparan politicas con y sin senal tactil GelSight en tareas de insercion y encaje con tolerancias ajustadas.
- Deteccion de contacto mediante cabeza auxiliar: la cabeza de 4 clases puede emplearse para monitorizar estados de contacto durante la ejecucion y como senal de diagnostico.
- Reproducibilidad de experimentos pi0.5: el checkpoint y la configuracion (`openvtla_gear_assembly_dagger_event_r5`, exp `r5`) permiten replicar el ajuste con el codigo `tactile_base`.
- Base para nuevos ajustes DAgger: al conservar las estadisticas de normalizacion y el formato openpi, sirve como punto de partida para iteraciones adicionales de correccion sobre la misma tarea.
- Evaluacion comparativa de estrategias de entrenamiento: util en estudios que miden el efecto de la perdida auxiliar de eventos tactiles frente a flow matching puro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente. El unico dato numerico de rendimiento es la perdida final de entrenamiento (0.0134-0.0153 en los ultimos pasos registrados hasta el paso 4950), que no constituye una medida de rendimiento en tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo pesa 6.4 GB y el modelo base pi0.5 con adaptadores LoRA requiere previsiblemente una GPU con al menos 16-24 GB en precision completa, aunque no se confirma en la model card.
- GPU de entrenamiento documentada: 1x NVIDIA B200.
- GPU recomendadas para servicio: no especificadas; por tamano del backbone (Gemma 2B + Gemma 300M con LoRA), una A100, H100 o L40S son opciones razonables, sin confirmacion del autor.
- Compatibilidad con GPU de consumo: no confirmada; posible en RTX 4090 (24 GB) si el pipeline openpi cabe en memoria, pero no hay datos publicados.
- Opciones de despliegue: servidor de politicas de `tactile_base` mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_gear_assembly_dagger_event_r5 --policy.dir checkpoints/openvtla_gear_assembly_dagger_event_r5/r5/4999`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Tactil | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `yrpark/openvtla-gear_assembly-dagger_event_r5-r5` | VLA pi0.5 + OpenViTac, ajuste DAgger | no disponible (LoRA sobre Gemma 2B + 300M) | horizonte 50 | Si (GelSight, 18 tokens) | other | Hugging Face, checkpoint openpi |
| `yrpark/openvtla-gear_assembly` (modelo base) | VLA pi0.5 + OpenViTac | no disponible | horizonte 50 | Si (GelSight) | other | Hugging Face |
| OpenPI pi0.5 (referencia) | VLA generalista | no disponible en la informacion | no disponible | No por defecto | no disponible | Repositorio OpenPI |
| Otros modelos VLA tactiles de la familia OpenViTac | VLA con entrada tactil | no disponible | no disponible | Si | no disponible | no disponible |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible, ya que no se publican parametros exactos ni resultados de evaluacion.

## Limitaciones y advertencias

- La evaluacion en simulador esta pendiente: no hay evidencia publicada de exito en la tarea ni de tasas de exito frente al modelo base.
- Entrenado exclusivamente para la tarea `gear_assembly` en simulacion; no es un modelo generalista y no debe esperarse transferencia directa a otros objetos o entornos sin reentrenamiento.
- Depende de sensores GelSight y del pipeline `tactile_base`; sin esa configuracion de hardware y software el checkpoint no es utilizable.
- No incluye `train_state/` en el repositorio, por lo que no es posible reanudar el entrenamiento desde este checkpoint tal cual.
- Licencia `other` sin terminos detallados en la model card: es necesario contactar con el autor o revisar el repositorio para aclarar el uso comercial.
- Riesgo de sobreajuste a la distribucion de demostraciones y a los estados corregidos por DAgger; el rendimiento fuera de esa distribucion no esta caracterizado.
- Sin datos sobre sesgos, idiomas ni alucinacion aplicables, al no ser un modelo de lenguaje generativo.
- El checkpoint esta fechado en 2026-12-02 y tiene 0 descargas y 0 likes: no hay validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_event_r5-r5
- Modelo base: https://huggingface.co/yrpark/openvtla-gear_assembly
- Codigo `tactile_base`: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada en la model card: `docs/dagger.md` del repositorio `tactile_base`
- Dataset de demostraciones: `openvitac/gear_assembly_gelsight` (referenciado en la model card)
- Dataset DAgger: `openvitac/gear_assembly_dagger_r5_gelsight` (referenciado en la model card)
- OpenPI (framework base): no disponible en la informacion proporcionada
