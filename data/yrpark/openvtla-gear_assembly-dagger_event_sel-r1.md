# yrpark/openvtla-gear_assembly-dagger_event_sel-r1

## Resumen

`openvtla_gear_assembly_dagger_event_sel` (r1) es un ajuste fino mediante DAgger del modelo `yrpark/openvtla-gear_assembly`, un policy de robotica basado en la familia OpenViTac y en la arquitectura pi0.5 de openpi, orientado a la tarea de simulacion de ensamblaje de engranajes (gear assembly) con percepcion tactil GelSight. Lo desarrolla el usuario de Hugging Face yrpark sobre el codigo `tactile_base`, y su proposito es mejorar la robustez del policy base incorporando datos de correccion humana (DAgger) sobre los estados de contacto detectados por el sensor tactil.

El modelo parte del checkpoint del modelo base en el paso 19999 y se entrena durante 5000 pasos adicionales con una perdida combinada de flow matching (behavior cloning) y una cabeza de clasificacion de eventos de contacto tactil (4 clases). El entrenamiento se realiza con LoRA sobre los modulos gemma_2b y gemma_300m, lo que mantiene el coste computacional acotado: una sola NVIDIA B200 durante aproximadamente tres horas.

Es relevante porque ejemplifica el pipeline completo de mejora iterativa de policies de manipulacion con feedback humano y senal tactil, un area poco cubierta por los modelos de lenguaje convencionales. No obstante, se trata de un artefacto de investigacion muy especifico: no hay evaluacion en simulador publicada (marcada como pendiente), cero descargas, y su licencia es "other" sin terminos detallados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi) con backbone Gemma (gemma_2b + gemma_300m) y adaptadores LoRA; policy vision-language-action con tokens tactiles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos; 18 tokens tactiles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con norm stats); repo de 6.4 GB |

## Arquitectura y entrenamiento

El modelo es un policy vision-language-action derivado de pi0.5 (openpi) con backbone Gemma, ajustado mediante LoRA sobre `gemma_2b_lora` y `gemma_300m_lora`. La entrada combina observaciones visuales y senal tactil GelSight; el modelo produce acciones con un horizonte de 50 pasos y utiliza 18 tokens tactiles agregados mediante `cls_pool2`. La perdida de accion es flow matching (behavior cloning), complementada con una cabeza de clasificacion softmax de estado de contacto/evento tactil con 4 clases, ponderada con un factor 0.1 y pesos de clase (0.98, 0.55, 1.55, 0.92) sobre la etiqueta `event_v2_contact`.

El entrenamiento parte del paso 19999 del modelo base `yrpark/openvtla-gear_assembly` (conservando sus estadisticas de normalizacion) y aplica DAgger con una mezcla 50:50 de demos de `openvitac/gear_assembly_gelsight` y datos de correccion `openvitac/gear_assembly_dagger_sel_gelsight` (15 episodios, 4551 frames). Se ejecutan 5000 pasos con batch 64, semilla 42, learning rate 2.5e-05 con decaimiento coseno hasta 2.5e-06 y warmup de 200 pasos, en una NVIDIA B200 durante unas tres horas. La perdida final de entrenamiento se situa entre 0.0052 y 0.0061 en los ultimos pasos registrados.

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea de ensamblaje de engranajes en simulacion.
- Percepcion tactil via sensores GelSight, con representacion en 18 tokens tactiles.
- Clasificacion de eventos/estado de contacto tactil en 4 clases mediante cabeza dedicada.
- Behavior cloning con flow matching para generar trayectorias de accion de horizonte 50.
- Mejora iterativa mediante DAgger con datos de correccion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales adicionales (vision general, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en manipulacion tactil: servir como punto de partida reproducible para estudiar el efecto de DAgger sobre policies con percepcion GelSight en tareas de ensamblaje.
- Ensamblaje de precision en simulacion: el modelo genera acciones de horizonte 50 adecuadas para insertar y encajar engranajes donde la senal visual es insuficiente y el contacto tactil es determinante.
- Deteccion de contacto en tiempo de ejecucion: la cabeza de 4 clases permite monitorizar el estado de contacto y detectar fallos de agarre o insercion durante la ejecucion.
- Baseline para comparativas de metodos de correccion: al estar entrenado sobre el mismo base y con un dataset DAgger acotado (15 episodios), sirve como referencia controlada frente a otras estrategias de mejora.
- Desarrollo de pipelines de entrenamiento con LoRA en robotica: el uso de LoRA sobre Gemma demuestra un flujo de ajuste eficiente en una sola GPU B200, replicable en laboratorios con recursos limitados.
- Integracion en `tactile_base`: el checkpoint se sirve directamente con `scripts/serve_policy.py` de `tactile_base`, lo que facilita su uso como policy desplegable en el simulador del proyecto.
- Transferencia a tareas de ensamblaje reales: como paso previo a experimentos sim-to-real, aunque requiere validacion adicional no incluida en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending"). El unico dato cuantitativo es la perdida final de entrenamiento (0.0052-0.0061 en los ultimos pasos registrados), que no constituye una metrica de rendimiento de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6.4 GB, pero el consumo en inferencia no se especifica.
- GPU de entrenamiento documentada: 1x NVIDIA B200 (aproximadamente 3 horas para 5000 pasos).
- GPU recomendadas para inferencia: no disponible; por el tamano del repo y el backbone Gemma 2B, es plausible que quepa en GPUs de consumo con suficiente VRAM, pero no se confirma en la informacion.
- Cabe en consumer GPU: no confirmado.
- Opciones de despliegue: servidor de policies de `tactile_base` mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_gear_assembly_dagger_event_sel --policy.dir checkpoints/openvtla_gear_assembly_dagger_event_sel/r1/4999`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de policy).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/openvtla-gear_assembly_dagger_event_sel` (r1) | no disponible | no disponible (horizonte 50) | evaluacion pendiente | other | Hugging Face (0 descargas) |
| `yrpark/openvtla-gear_assembly` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros policies pi0.5 / openpi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Evaluacion pendiente: no hay resultados de simulador ni de robot real, por lo que no se puede afirmar que el ajuste DAgger mejore al modelo base.
- Sesgos conocidos: no documentados; el modelo se entrena exclusivamente con demos y correcciones de una unica tarea (gear assembly) y un unico tipo de sensor (GelSight), lo que limita su generalizacion.
- Riesgo de alucinacion: en el contexto de policies de accion, el riesgo equivalente es generar trayectorias no validas o estados de contacto erroneos; no se cuantifica.
- Limitaciones de contexto e idioma: no se especifican idiomas; el modelo no es de proposito general y no se ha evaluado en tareas linguisticas.
- Restricciones de licencia: la licencia es "other" y no se detallan terminos en la model card; es necesario contactar con el autor o revisar el repositorio `tactile_base` antes de cualquier uso comercial.
- Dependencia de infraestructura: requiere el checkout de `tactile_base` en el commit a0ef02f y la configuracion `openvtla_gear_assembly_dagger_event_sel` para servirse correctamente.
- Artefacto de investigacion: cero descargas y cero likes en el momento de la consulta; sin garantias de mantenimiento ni soporte.
- Dataset DAgger reducido: 15 episodios y 4551 frames, lo que puede limitar la diversidad de correcciones y provocar sobreajuste a los escenarios cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_event_sel-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-gear_assembly
- Repositorio de codigo `tactile_base`: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` (dentro de `tactile_base`)
- Dataset de demos: `openvitac/gear_assembly_gelsight` (referenciado en la model card)
- Dataset DAgger: `openvitac/gear_assembly_dagger_sel_gelsight` (referenciado en la model card)
- Log de entrenamiento: `train_log.txt` (incluido en el repositorio)
