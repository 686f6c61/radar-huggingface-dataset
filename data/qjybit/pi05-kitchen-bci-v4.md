# qjybit/pi05-kitchen-bci-v4

## Resumen

`qjybit/pi05-kitchen-bci-v4` es un conjunto de checkpoints de un modelo Vision-Language-Action (VLA) para manipulacion robotica bimanual, derivado de la familia OpenPI pi0.5 y publicado por el usuario qjybit. El modelo controla un sistema de dos brazos Franka FR3 con efector tipo UMI (16 grados de libertad, tres camaras: una global y dos en muneca, a 25 Hz) en tareas de cocina de horizonte largo y multiples granularidades. El repositorio ocupa 24,9 GB e incluye dos checkpoints de inferencia (`15000/` y `21999/`) con los pesos en formato Orbax y los metadatos de checkpoint.

Su relevancia radica en la combinacion de tres elementos poco frecuentes en el ecosistema abierto: entrenamiento con *real-time chunking* (RTC) para tolerar retardos de inferencia de hasta 480 ms, muestreo jerarquico de prompts multigranularidad y un flujo de entrenamiento completo documentado (repositorio de codigo y de simulacion/evaluacion publicados, configuracion de entrenamiento y dataset de 10,25 millones de anclas activas). El checkpoint final alcanza un 57,1 % de exito (44 de 77) en una bateria cerrada de 16 tareas con semillas no vistas. La licencia es Apache 2.0, lo que facilita su reutilizacion en entornos de investigacion y despliegue.

El modelo esta pensado para investigadores y desarrolladores en robotica que trabajen con manipulacion bimanual a alta frecuencia (25 Hz) y necesiten un punto de partida reproducible, no para uso generalista de texto o vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en pi0.5/OpenPI: backbone VLM (SigLIP + Gemma) + Action Expert con adaRMSNorm |
| Parametros totales | Aproximadamente 3,35 mil millones (2,92B en el backbone VLM + 430M en el Action Expert) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (el modelo opera por chunks de accion de 50 pasos y ventanas de observacion de 3 camaras; no se especifica contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en Orbax; no se documenta en la model card ningun formato cuantizado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Orbax (`params/`, `assets/`, `_CHECKPOINT_METADATA`); no se incluyen shards de optimizador AdamW de 30 GB `train_state/` |

## Arquitectura y entrenamiento

El modelo combina un backbone de vision-lenguaje con un modulo de generacion de acciones. El backbone VLM consta de un codificador visual SigLIP y un transformer Gemma con aproximadamente 2,92 mil millones de parametros; el Action Expert, de 430 millones de parametros, se encarga de producir los chunks de accion con un horizonte de 50 pasos (2,0 s a 25 Hz). El entrenamiento se realizo con el repositorio OpenPI, rama `feature/kitchen-bci-rtc`, commit `6f5e1f7`, sobre 4 GPU B300 con `batch_size=1024` y 22.000 pasos, equivalentes a unas 2,2 epocas sobre 10,25 millones de anclas activas ponderadas.

Como innovaciones tecnicas destacan: entrenamiento con real-time chunking (RTC), con `rtc_training_max_delay = 12`, que permite condicionar el chunk de accion con un prefijo limpio de entre 0 y 480 ms mediante `adarms_cond` por token; muestreo jerarquico de prompts en cuatro granularidades (grueso 35 %, atomico 30 %, puente jerarquico 20 % y plan restante de Markov 15 %) con mezcla controlada de parafrasis del 75 %; un recorte adaptativo de la cola (`TailTrimConfig`) que elimina anclas finales de asentamiento o nitidez, conservando el 96,22 % de fotogramas dinamicos; y una estrategia diferencial de learning rate (backbone VLM congelado 1.000 pasos de warmup y despues a 0,1x, es decir, 2e-5; Action Expert con 1,0x en decaimiento coseno de 2e-4 a 2e-5, con `ema_decay = 0.999`). El dataset de entrenamiento es `qjybit/kitchen-bci-v4`. La funcion de perdida reportada es de flow matching: 0,000343 en el checkpoint intermedio y 0,000214 en el final.

## Capacidades

- Generacion de acciones roboticas bimanuales para manipulacion conjunta con dos brazos Franka FR3 y efector UMI (16 grados de libertad).
- Entrada multimodal con tres camaras (global + dos en muneca) a 25 Hz, integradas como observacion visual junto al prompt.
- Prediccion de chunks de accion de 50 pasos (2 s) con real-time chunking para tolerar retardos de inferencia de hasta 480 ms.
- Manejo de prompts jerarquicos multigranularidad: descripciones gruesas, atomicas, puentes jerarquicos y planes restantes de tipo Markov.
- Ejecucion de tareas de cocina de horizonte largo en entornos simulados y de evaluacion real, segun los repositorios publicados por el autor.
- Capacidad de generalizar a semillas no vistas en la suite de evaluacion cerrada de 16 tareas.
- El checkpoint `15000/` ofrece un equilibrio intermedio entre transiciones de horizonte multietapa y tolerancia al contacto; el `21999/` es el punto de partida recomendado con mejor tasa de exito.
- No se documentan capacidades de tool calling, agentes de texto, razonamiento simbolico ni generacion de codigo: es un modelo especifico de robotica.

## Casos de uso

- Investigacion en manipulacion bimanual con VLA: el modelo sirve como referencia publica y reproducible para comparar estrategias de real-time chunking, dado que documenta configuracion exacta de entrenamiento y checkpoints intermedios. Adecuado por su licencia Apache 2.0 y repositorios de codigo abiertos.
- Entrenamiento y evaluacion de politicas en simulacion de cocina: el repositorio `MR-Chou-SH/BCI_Intelligent_Robot` (rama `feature/data-collection-improve`) permite reproducir la suite de 16 tareas y medir tasas de exito equivalentes al 57,1 % reportado.
- Despliegue en robot dual-arm Franka FR3 con UMI: el checkpoint `21999/` puede integrarse en un bucle de control a 25 Hz usando `RTCMode.TRAINED` con `execution_chunk = 15` (0,60 s) y pasando el retardo medido por chunk, disenado precisamente para ese regimen.
- Transferencia a nuevas tareas de cocina: la combinacion de prompts jerarquicos y parafrasis del 75 % permite condicionar tareas con descripciones gruesas o atomicas sin reentrenar el backbone, usando el checkpoint intermedio `15000/` cuando se prioriza tolerancia al contacto.
- Benchmark interno de arquitecturas VLA: al estar documentados los parametros (2,92B + 430M), el horizonte de accion (50 pasos) y la funcion de perdida, sirve como linea base cuantitativa frente a otros VLA de OpenPI o similares.
- Estudio de robustez frente a retardo de inferencia: el entrenamiento con `rtc_training_max_delay = 12` permite evaluar experimentalmente como degrada el exito al aumentar la latencia del servidor de inferencia entre 0 y 480 ms.
- Recoleccion de datos asistida: el dataset `qjybit/kitchen-bci-v4` y el flujo de recorte adaptativo de cola pueden reutilizarse para disenar nuevos pipelines de anotacion de anclas activas en tareas de cocina.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exito en suite cerrada de 16 tareas con semillas no vistas (checkpoint `21999/`) | 57,1 % (44/77) |
| Configuracion de evaluacion | `RTCMode.TRAINED`, `execution_chunk=15`, `delay=6` |
| Flow-matching loss (checkpoint `15000/`, 1,5 epocas) | 0,000343 |
| Flow-matching loss (checkpoint `21999/`, 2,2 epocas) | 0,000214 |
| Fotogramas dinamicos conservados tras recorte adaptativo de cola | 96,22 % |
| Pasos de entrenamiento y epocas | 22.000 pasos, 2,2 epocas, `batch_size=1024` sobre 4x B300 |
| Anclas activas ponderadas en el dataset | 10,25 millones |

No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo. Tampoco se ofrecen comparaciones numericas con otros VLA en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio de checkpoints ocupa 24,9 GB, lo que sugiere un requisito de memoria en el orden de decenas de GB si se carga completo en precision de entrenamiento; no se indica el minimo exacto ni el consumo tras cuantizacion.
- GPU recomendadas por el autor: 4x NVIDIA B300 para entrenamiento (`batch_size=1024`, 22.000 pasos). No se especifican GPU recomendadas para inferencia ni el throughput esperado.
- Uso en GPU de consumo: no se documenta compatibilidad con tarjetas consumer (RTX 4090, etc.); sin datos de cuantizacion ni de ejecucion con llama.cpp u Ollama, no puede afirmarse que quepa.
- Opciones de despliegue: los pesos estan en Orbax (`params/`, `assets/`, `_CHECKPOINT_METADATA`) y el codigo de inferencia reside en `bitqjy/openpi`, rama `feature/kitchen-bci-rtc`, commit `6f5e1f7`. No se documenta soporte en vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: se recomienda `execution_chunk = 15` (0,60 s a 25 Hz) y soporte de retardo de hasta 480 ms en entrenamiento; no se publican cifras de latencia por chunk ni de throughput. La evaluacion usa `delay=6` como valor medido en la suite cerrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qjybit/pi05-kitchen-bci-v4` | ~2,92B VLM + 430M Action Expert | Horizonte de accion 50 pasos (2 s a 25 Hz) | 57,1 % (44/77) en 16 tareas no vistas | Apache-2.0 | Hugging Face + OpenPI (rama especifica) |
| OpenPI pi0.5 | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | Proyecto OpenPI (referencia base) |
| Otros VLA de OpenPI | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos comparativos de otros modelos VLA de la misma categoria (por ejemplo, variantes de pi0, Octo o RDT) que permitan una comparacion cuantitativa, por lo que la tabla se limita a la referencia a la familia OpenPI pi0.5, de la que este checkpoint deriva.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigacion publicado por un usuario individual (`qjybit`) con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni proceso de validacion externo.
- El rendimiento reportado (57,1 % de exito) procede de una unica suite cerrada de 16 tareas en la simulacion del autor; no hay validacion independiente ni datos de transferencia a robots fisicos.
- Los idiomas soportados no estan documentados; el modelo trabaja con prompts de tarea en el dataset de cocina, pero se desconoce su cobertura linguistica fuera de ese dominio.
- El repo omite los shards de optimizador AdamW (30 GB) para inferencia: el reentrenamiento completo desde este repositorio no es directo.
- El modelo depende de una rama y commit concretos de OpenPI (`feature/kitchen-bci-rtc`, `6f5e1f7`) y del repositorio de simulacion `feature/data-collection-improve`; divergencias de version pueden romper la reproducibilidad.
- No se han publicado datos de cuantizacion, VRAM minima ni compatibilidad con GPU de consumo, lo que dificulta estimar costes de despliegue.
- La latencia de inferencia debe medirse en el propio entorno y pasarse por chunk: el diseno asume retardos entre 0 y 480 ms; fuera de ese rango la tasa de exito no esta caracterizada.
- Riesgo de sobreajuste a la morfologia Franka FR3 + UMI y a la cocina simulada: no hay evidencia de capacidad de generalizacion a otros robots, tareas o configuraciones de camaras.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos de los modelos base SigLIP y Gemma implicados en el backbone, cuyas licencias no se detallan en esta model card.

## Enlaces

- Hugging Face: https://huggingface.co/qjybit/pi05-kitchen-bci-v4
- Dataset: https://huggingface.co/datasets/qjybit/kitchen-bci-v4
- Repositorio de codigo (OpenPI, rama `feature/kitchen-bci-rtc`, commit `6f5e1f7`): https://github.com/bitqjy/openpi
- Repositorio de simulacion y evaluacion (rama `feature/data-collection-improve`, commit `6a04bbc`): https://github.com/MR-Chou-SH/BCI_Intelligent_Robot
