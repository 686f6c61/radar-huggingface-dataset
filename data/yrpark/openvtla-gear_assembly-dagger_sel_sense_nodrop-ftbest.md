# yrpark/openvtla-gear_assembly-dagger_sel_sense_nodrop-ftbest

## Resumen

`openvtla-gear_assembly_dagger_sel_sense_nodrop-ftbest` es un modelo de vision-lenguaje-accion (VLA) para robotica, desarrollado por el usuario de Hugging Face `yrpark` dentro del proyecto `tactile_base`. Se trata de un fine-tuning del modelo `openvtla-gear_assembly-dagger_sel_vdrop_head-r1` (a su vez derivado de la familia `openpi` / `pi0.5` con extensiones `openvitac`) orientado a la tarea concreta de ensamblaje de engranajes (`gear_assembly`) con supervision tactil y entrenamiento DAgger.

La caracteristica tecnica mas destacable es el uso de una mezcla de expertos (MoE) por sentido (`per-sense MoE`), documentada en `docs/moe.md` del repositorio `YuriPark0123/tactile_base`, combinada con una variante de configuracion `sel_sense_nodrop`. El repositorio ocupa 19,5 GB e incluye checkpoints en los pasos 3000 y 5000, estadisticas de normalizacion, estado del optimizador y registros de entrenamiento.

El modelo es relevante como ejemplo de adaptacion de politicas VLA a tareas de manipulacion fina con informacion tactil, aunque se encuentra en una fase temprana de publicacion: no hay evaluacion en simulador todavia ("Simulator evaluation: pending"), no tiene descargas ni likes, y la licencia es `other` sin terminos detallados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en `pi0.5` / `openpi` con extension `openvitac` y MoE por sentido (`per-sense MoE`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | checkpoints por paso (`params/`, `assets/`, `norm stats`, `train_state`); formato de serializacion no especificado |

## Arquitectura y entrenamiento

El modelo parte de la familia `openpi` (`pi0.5`) con la extension `openvitac`, y aplica una arquitectura MoE por sentido: cada modalidad sensorial (incluida la tactil) dispone de su propio conjunto de expertos, segun se describe en `docs/moe.md` del repositorio `YuriPark0123/tactile_base`. La configuracion concreta es `openvtla_gear_assembly_dagger_sel_sense_nodrop`, que indica una seleccion de sentidos con la variante `nodrop`.

El entrenamiento se realizo en dos fases sobre un modelo ya entrenado con DAgger (`yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1`, paso 4999). La primera fase (`2999/`) cubre 3000 pasos con un schedule coseno de learning rate de 2,5e-5 a 2,5e-6. La segunda (`4999/`, marcada como la recomendada para uso) reanuda desde el paso 3000 durante 2000 pasos adicionales con `--lr-schedule.decay-steps 5000`, lo que hace que el LR vuelva a subir hasta aproximadamente 1,1e-5 en el paso 3000 y decaiga de nuevo a 2,5e-6 en el paso 5000. El autor advierte explicitamente de que `4999/` no es equivalente a un entrenamiento continuo de 5000 pasos, y que estos resultados no son directamente comparables con ejecuciones de 5000 pasos desde el modelo base.

El repositorio incluye ademas `contribution/` (paso 3000) y `contribution_5k/`, generados con `scripts/sense_contribution.py` sobre fotogramas de entrenamiento, para analizar la contribucion de cada sentido. Para inferencia solo se necesitan las carpetas `params/` y `assets/`.

## Capacidades

- Generacion de acciones de robot para tareas de manipulacion (politica VLA), en concreto ensamblaje de engranajes.
- Procesamiento multimodal con integracion de informacion tactil mediante MoE por sentido.
- Entrenamiento con DAgger (aprendizaje por agregacion de datos), lo que implica capacidad de corregir desviaciones respecto a la politica del experto.
- Analisis de contribucion por sentido mediante las utilidades incluidas en el repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Ensamblaje de engranajes en linea de produccion: el modelo actua como politica de control para insertar y encajar engranajes, usando la señal tactil para detectar contacto y ajustar la accion; es adecuado porque el fine-tuning se ha realizado especificamente sobre esa tarea.
- Investigacion en manipulacion tactil: sirve como referencia para estudiar el efecto de un MoE por sentido frente a una politica monolitica, gracias a los scripts de contribucion por sentido incluidos.
- Evaluacion de tecnicas DAgger en robotica: el checkpoint permite comparar una politica entrenada con DAgger frente a variantes sin agregacion de datos, ya que el autor documenta la cadena de fine-tuning.
- Integracion en simuladores de robotica: el modelo puede cargarse en un pipeline de simulacion para validar politicas antes de transferirlas a hardware real, aunque la evaluacion en simulador esta pendiente segun la model card.
- Desarrollo de politicas VLA con sensores adicionales: la configuracion `per-sense MoE` es reutilizable como plantilla para anadir nuevas modalidades sensoriales a un modelo `pi0.5`.
- Reproduccion de experimentos de aprendizaje por imitacion: los logs de entrenamiento (`train_log.txt`, `train_log_5k.txt`) y el estado del optimizador permiten reproducir o continuar el entrenamiento desde el paso 5000.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Simulator evaluation: pending".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 19,5 GB e incluye checkpoints, estadisticas y estado del optimizador, por lo que el peso real de `params/` y `assets/` es menor que el tamano total del repo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el proyecto se apoya en el ecosistema `openpi` (`pi0.5`), por lo que el despliegue previsible pasa por los scripts de inferencia de ese proyecto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/openvtla-gear_assembly-dagger_sel_sense_nodrop-ftbest` | no disponible | no disponible | sin evaluacion publicada | other | Hugging Face, 0 descargas |
| `yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base del fine-tuning) |
| `pi0.5` / `openpi` (familia base) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | repositorio `openpi` |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto, pero no hay evaluacion de robustez de la politica en entornos no vistos.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la licencia es `other` y la model card no detalla los terminos; es necesario consultar el repositorio `tactile_base` o contactar con el autor antes de cualquier uso comercial.
- La evaluacion en simulador esta pendiente, por lo que no hay evidencia publicada de rendimiento en la tarea objetivo.
- El checkpoint `4999/` no equivale a un entrenamiento continuo de 5000 pasos: el learning rate se reinicio al reanudar, lo que introduce una diferencia respecto a una ejecucion ininterrumpida.
- Los resultados no son directamente comparables con ejecuciones de 5000 pasos desde el modelo base, segun advierte el propio autor.
- El modelo tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-12), por lo que no hay validacion externa de la comunidad.
- No se especifican formatos de cuantizacion ni requisitos de hardware, lo que dificulta planificar su despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel_sense_nodrop-ftbest
- Modelo base del fine-tuning: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1
- Repositorio de codigo: https://github.com/YuriPark0123/tactile_base
- Documentacion del MoE por sentido: `docs/moe.md` dentro de https://github.com/YuriPark0123/tactile_base
- Script de contribucion por sentido: `scripts/sense_contribution.py` dentro de https://github.com/YuriPark0123/tactile_base
