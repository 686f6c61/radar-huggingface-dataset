# UCR-VLG/EMCoP

## Resumen

EMCoP (Efficient Multi-Task Cooperative Perception) es un conjunto de cinco pesos entrenados para conduccion cooperativa V2X, desarrollado por el grupo UCR-VLG y publicado bajo el identificador `UCR-VLG/EMCoP` en Hugging Face. No es un modelo de lenguaje: es una politica conjunta de comunicacion y planificacion de trayectorias que aprende que informacion deben intercambiar los vehiculos entre si para mantener la calidad de la planificacion mientras se reduce el volumen de comunicacion.

El paquete incluye una politica de comunicacion (`policy.safetensors`), un planificador de trayectorias (`planner.safetensors`), un detector de objetos DiscoNet (`detection.safetensors`), un modelo de segmentacion DiscoNet (`segmentation.safetensors`) y un predictor de movimiento CMP (`motion.safetensors`). Se evalua sobre el conjunto de datos V2X-Sim 2.0 y se distribuye con licencia Apache 2.0.

Su relevancia actual reside en el uso de aprendizaje por refuerzo para decidir dinamicamente que mensajes compartir en entornos cooperativos multi-tarea, un problema critico en sistemas V2X donde el ancho de banda es limitado y la latencia afecta directamente a la seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de percepcion cooperativa y planificacion; componentes DiscoNet y CMP) |
| Parametros totales | No disponible (el recuento no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cinco ficheros: policy, planner, detection, segmentation, motion) |

## Arquitectura y entrenamiento

EMCoP combina varios modulos especializados: un detector de objetos y un modelo de segmentacion basados en DiscoNet, un predictor de movimiento CMP y un planificador de trayectorias, coordinados por una politica conjunta entrenada mediante aprendizaje por refuerzo. La politica decide que informacion comparten los vehiculos en cada paso, de modo que las tareas de percepcion y la planificacion mantengan su calidad con menor trafico de comunicacion.

El entrenamiento se realiza sobre datos de conduccion cooperativa del dataset V2X-Sim 2.0. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas adicionales como RLHF o DPO, por lo que esos datos figuran como no disponibles. La innovacion principal es el enfoque multi-tarea con una politica de comunicacion aprendida por refuerzo y la opcion `--policy-only` para evaluar EMCoP-RL sin omision de actualizaciones.

## Capacidades

- Percepcion cooperativa multi-vehiculo a partir de datos V2X.
- Deteccion de objetos mediante DiscoNet.
- Segmentacion semantica mediante DiscoNet.
- Prediccion de movimiento con CMP.
- Planificacion de trayectorias.
- Politica de comunicacion aprendida por refuerzo que selecciona que compartir.
- Evaluacion multi-tarea conjunta sobre V2X-Sim 2.0.
- No dispone de generacion de texto, tool calling, agentes conversacionales ni capacidades multilingues.

## Casos de uso

- Investigacion en percepcion cooperativa V2X: el modelo permite reproducir experimentos sobre V2X-Sim 2.0 y comparar politicas de comunicacion en entornos simulados.
- Estudio de reduccion de ancho de banda: la politica aprendida permite analizar cuanto trafico puede omitirse sin degradar la planificacion de trayectorias.
- Evaluacion de planificadores de trayectorias: el componente `planner.safetensors` sirve para medir la calidad de la planificacion bajo distintas condiciones de comunicacion.
- Benchmarking de deteccion y segmentacion cooperativa: los modelos DiscoNet incluidos permiten establecer lineas base en tareas de percepcion multi-vehiculo.
- Prediccion de movimiento en escenarios simulados: el predictor CMP se emplea para evaluar la anticipacion de trayectorias de agentes cercanos.
- Docencia y formacion en conduccion autonoma cooperativa: el paquete ofrece un caso completo de integracion de percepcion, prediccion y planificacion en un unico flujo reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0,3 GB, pero el recuento de parametros no esta verificado y no debe usarse para inferir requisitos de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo oficial es la evaluacion mediante `python -m emcop.run evaluate` tras la instalacion descrita en el repositorio de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Uso restringido a investigacion sobre datos de conduccion cooperativa grabados; la model card advierte explicitamente de que no debe emplearse para controlar vehiculos en carreteras publicas.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento conversacional ni tool calling.
- Solo se declara soporte de ingles como idioma.
- No se detallan sesgos conocidos ni tasas de alucinacion; en un modelo de percepcion y planificacion, los errores se manifiestan como fallos de deteccion, segmentacion o planificacion.
- La licencia Apache 2.0 permite uso comercial, pero la advertencia de seguridad limita su aplicacion a entornos reales de conduccion.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- La evaluacion depende del dataset V2X-Sim 2.0 y de la preparacion de datos descrita en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/UCR-VLG/EMCoP
- Paper: https://arxiv.org/pdf/2612.29142
- Pagina del proyecto: https://ucr-vision-and-learning-group.github.io/EMCoP/
- Codigo y setup: https://github.com/UCR-Vision-and-Learning-Group/EMCoP
- Dataset V2X-Sim 2.0: https://huggingface.co/datasets/ai4ce-drive/V2X-Sim-2.0
