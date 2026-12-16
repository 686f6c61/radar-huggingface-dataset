# wenqqqq/I-WAM

## Resumen

I-WAM (In-context World Action Model) es un modelo de accion mundial para robotica de manipulacion desarrollado por investigadores de la University of Macau, The University of Hong Kong, HKUST (GZ), Imperial College London y otras instituciones, con Haojian Huang como lider del proyecto. El modelo aborda el problema del aprendizaje por imitacion robotico data-efficient: a partir de un unico video RGB de demostracion humana, extrae tokens de interaccion supervisados de forma explicita (region, estado y relacion) que condicionan un modelo de accion mundial de video congelado, permitiendo ejecucion robotica en bucle cerrado en escenas novedosas sin reentrenar parametros.

La arquitectura se construye sobre Wan2.2-TI2V-5B congelado, y el entrenamiento principal emplea solo aproximadamente 4.400 pares de videos humano-robot. Segun la model card, alcanza un 51,7% de exito en siete tareas no vistas de RoboTwin 2.0 y un 57,4% de exito medio en diez tareas no vistas de robot real. El repositorio publica por ahora unicamente los pesos del alineador de progreso offline (`aligner/`), un adaptador temporal de 182.657 parametros sobre tokens de interaccion de 512 dimensiones; los checkpoints principales de I-WAM estan en preparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de accion mundial de video sobre Wan2.2-TI2V-5B congelado con tokens de interaccion supervisados; alineador temporal offline sobre tokens de 512-D |
| Parametros totales | No disponible (checkpoints principales no publicados); alineador: 182.657 parametros |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC 4.0 (para el alineador publicado); licencia de los checkpoints principales no disponible |
| Formato de pesos | safetensors (`aligner/aligner_step008308.safetensors`) |

## Arquitectura y entrenamiento

I-WAM es un modelo de accion mundial (world-action model) que combina un modelo generativo de video congelado (Wan2.2-TI2V-5B) con tokens de interaccion supervisados extraidos de video humano. El pipeline tiene dos etapas: en la etapa A se entrena un alineador de progreso offline que empareja fotogramas con el mismo progreso de tarea en videos emparejados humano-robot; en la etapa principal, el modelo de accion mundial se condiciona con los tokens de interaccion (region, estado y relacion) para ejecutar acciones roboticas en bucle cerrado. El alineador es un adaptador temporal pequeno (182.657 parametros) sobre tokens de interaccion de 512 dimensiones, preentrenado en H&R y adaptado en RH20T.

El entrenamiento principal utiliza solo aproximadamente 4.400 pares de videos humano-robot, lo que constituye la principal contribucion de eficiencia de datos del trabajo. El modelo mantiene fijos los parametros del backbone de video durante el entrenamiento, lo que reduce el coste computacional frente a un ajuste completo. No se dispone de informacion sobre numero total de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Aprendizaje en contexto a partir de un unico video RGB de demostracion humana.
- Extraccion de tokens de interaccion supervisados: region, estado y relacion.
- Ejecucion robotica en bucle cerrado en escenas novedosas con parametros fijos.
- Manipulacion robotica en tareas no vistas (evaluado en RoboTwin 2.0 y robot real).
- Condicionamiento de un modelo de accion mundial de video congelado (Wan2.2-TI2V-5B).
- Alineacion temporal de progreso entre videos humano-robot mediante el alineador offline.
- No se ha documentado soporte de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Aprendizaje por imitacion desde video humano: el modelo permite entrenar politicas roboticas a partir de videos de demostracion humana sin necesidad de teleoperacion robotica, lo que reduce el coste de recogida de datos y es adecuado porque su entrenamiento principal usa solo ~4.400 pares.
- Manipulacion robotica en escenas no vistas: el modelo ejecuta tareas en bucle cerrado en entornos nuevos gracias a los tokens de interaccion que generalizan a partir de un unico video de demostracion, con un 57,4% de exito medio en diez tareas reales no vistas.
- Benchmarking de manipulacion en simulacion: RoboTwin 2.0 con siete tareas no vistas (51,7% de exito) sirve como entorno de evaluacion reproducible para comparar metodos de world-action models.
- Alineacion temporal de videos humano-robot: el alineador offline publicado puede usarse como profesor congelado para emparejar fotogramas al mismo progreso de tarea, util en pipelines de anotacion automatica de datasets roboticos.
- Investigacion en world models: el modelo sirve como base para estudiar el condicionamiento de modelos generativos de video con tokens de interaccion supervisados, relevante para la comunidad de robotica y aprendizaje por imitacion.
- Reduccion de datos en despliegues industriales: en escenarios donde la teleoperacion es cara o inviable, el enfoque data-efficient permite adaptar politicas a nuevas tareas con un unico video de demostracion.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| RoboTwin 2.0 (7 tareas no vistas) | 51,7% de exito |
| Robot real (10 tareas no vistas) | 57,4% de exito medio |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de proposito general sino de robotica de manipulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del backbone Wan2.2-TI2V-5B congelado, de ~5B parametros, mas el alineador de 182.657 parametros; no se proporcionan cifras concretas).
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del backbone de video (~5B), se requiere previsiblemente una GPU con VRAM suficiente para modelos de video de ese orden, pero no se confirma.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponible; el repositorio de codigo (github.com/primorLee/I-WAM) incluye instrucciones de inferencia pendientes de publicacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (world-action models o aprendizaje por imitacion desde video humano) con parametros, contexto, rendimiento o licencia que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Los checkpoints principales de I-WAM (main-training y RoboTwin 2.0 post-trained) no estan publicados todavia; solo esta disponible el alineador offline.
- La licencia del alineador es CC BY-NC 4.0, que prohibe el uso comercial, porque los datos de entrenamiento incluyen escenas de RH20T-NC cuyo editor no permite uso comercial de modelos entrenados con ellos.
- La licencia de los futuros checkpoints principales no esta disponible.
- El modelo esta especializado en robotica de manipulacion; no es un modelo de proposito general y no se documentan capacidades de lenguaje, codigo o vision general.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma.
- El rendimiento reportado (51,7% en RoboTwin 2.0 y 57,4% en robot real) corresponde a tareas no vistas; no se detallan intervalos de confianza ni condiciones experimentales.
- El uso en produccion requiere precaucion: los pesos principales no estan liberados y las instrucciones de inferencia estan pendientes.

## Enlaces

- Hugging Face: https://huggingface.co/wenqqqq/I-WAM
- Pagina del proyecto: https://primorlee.github.io/I-WAM/
- Codigo: https://github.com/primorLee/I-WAM
- Dataset: https://huggingface.co/datasets/wenqqqq/I-WAM
- arXiv: https://arxiv.org/abs/2612.21000
- Pesos del alineador en el repositorio de codigo: https://github.com/primorLee/I-WAM/tree/main/aligner/weights
- Licencia del alineador: https://github.com/primorLee/I-WAM/tree/main/aligner/LICENSE.md
