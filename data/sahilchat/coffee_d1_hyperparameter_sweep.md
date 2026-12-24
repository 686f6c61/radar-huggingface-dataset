# sahilchat/coffee_d1_hyperparameter_sweep

## Resumen

Coffee D1 hyperparameter sweep es un repositorio de Hugging Face publicado por el usuario sahilchat que recoge los resultados de un barrido de hiperparametros (one-at-a-time) sobre un modelo de mundo-accion latente con codificadores congelados (SNAP multi-vista, V-JEPA, DINOv3 y Wan, con camaras frontal y de muñeca) entrenado sobre la tarea MimicGen Coffee D1. No se trata de un modelo generativo de texto al uso, sino de un paquete de checkpoints, configuraciones, registros de entrenamiento y resultados de evaluacion en bucle cerrado orientado a la investigacion en robotica y aprendizaje por imitacion.

El barrido actual explora cinco tasas de aprendizaje (de 1e-4 a 1.6e-3, con 2e-4 como linea base), tres tamanos de lote (64 como linea base, 128 y 256) y cinco volumenes de demostraciones de entrenamiento (50, 100, 250, 500 y 1.000, siendo 1.000 la linea base), todo ello con tasa de aprendizaje constante tras 1.000 pasos de calentamiento, 50.000 pasos de entrenamiento y un checkpoint cada 5.000 pasos. El repositorio se actualiza de forma incremental a medida que avanzan los entrenamientos.

Su relevancia radica en que expone de forma reproducible la sensibilidad del modelo a hiperparametros clave en una tarea concreta de manipulacion (Coffee D1 del conjunto MimicGen) y con una tuberia de evaluacion cerrada estandarizada (50 rollouts cada 10.000 pasos y 100 episodios para el checkpoint final), lo que facilita la comparacion entre configuraciones. El tamano del repositorio, 1.494,3 GB, refleja la acumulacion de multiples checkpoints por ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo-accion latente con codificadores congelados (SNAP multi-vista, V-JEPA, DINOv3, Wan); camaras frontal y de muñeca |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`final.pt`, `step_<n>.pt`), `config.json`, `log.jsonl`, `eval*/results.json` |

## Arquitectura y entrenamiento

El modelo es un modelo de mundo-accion latente que combina codificadores visuales congelados de cuatro familias (SNAP multi-vista, V-JEPA, DINOv3 y Wan) a partir de observaciones de dos camaras (frontal y de muñeca). Sobre esas representaciones se entrena la parte accionable del modelo en la tarea MimicGen Coffee D1. No se detalla en la informacion disponible el numero de parametros, la profundidad de la red ni el esquema exacto de fusion de las modalidades.

El entrenamiento del barrido actual utiliza tasa de aprendizaje constante tras 1.000 pasos de calentamiento, 50.000 pasos totales y checkpoints cada 5.000 pasos. Se evalua con 50 rollouts cada 10.000 pasos y 100 episodios para el checkpoint final. Las variaciones exploradas son tasa de aprendizaje (1e-4, 2e-4, 4e-4, 8e-4 y 1.6e-3), tamano de lote (64, 128 y 256) y numero de demostraciones (50, 100, 250, 500 y 1.000). Existe ademas una version anterior del barrido (carpetas `-hp-<tag>_phx` y cuatro lineas base `_seed0_phx`) con planificador coseno, 20.000 pasos y tasa de aprendizaje 3e-4.

## Capacidades

- Ejecucion de una politica de manipulacion robotica aprendida por imitacion en la tarea MimicGen Coffee D1.
- Procesamiento de observaciones visuales multi-vista (camara frontal y camara de muñeca).
- Aprendizaje y evaluacion en bucle cerrado con metrica de exito por episodio.
- Reproduccion de experimentos de barrido de hiperparametros con configuraciones y registros por ejecucion.
- Generacion de texto, codigo, matematicas, tool calling, agentes y capacidades multilingues: no disponibles; no se describe ninguna.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Reproduccion de experimentos de robotica: el repositorio permite reentrenar y reevaluar cada configuracion del barrido (tasa de aprendizaje, lote, demostraciones) sobre Coffee D1 para verificar los resultados publicados por el autor.
- Seleccion de hiperparametros: los `log.jsonl` y `eval*/results.json` permiten trazar curvas de exito frente a pasos y comparar que combinacion de tasa de aprendizaje y lote converge antes en esta tarea.
- Estudio de escalado en datos de demostracion: las ejecuciones con 50, 100, 250, 500 y 1.000 demostraciones permiten analizar la curva de rendimiento frente al volumen de datos de imitacion.
- Investigacion sobre codificadores visuales congelados: al fijar SNAP multi-vista, V-JEPA, DINOv3 y Wan, el barrido sirve para aislar el efecto de los hiperparametros de entrenamiento sin variar la representacion visual.
- Linea base para nuevos metodos de manipulacion: los checkpoints `final.pt` y `step_<n>.pt` con evaluacion estandarizada (100 episodios) pueden servir como referencia frente a propuestas alternativas.
- Analisis de sensibilidad y estabilidad: comparar la version con planificador coseno (`-hp-<tag>_phx`) frente a la de tasa constante (`-hpc-<tag>_phx`) permite estudiar el impacto del esquema de aprendizaje en la convergencia.
- Auditoria de evaluacion en bucle cerrado: los ficheros `results.json` por episodio facilitan recalcular metricas agregadas, intervalos de confianza o analizar fallos por rollout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona resultados de evaluacion en bucle cerrado (exito por episodio, 50 rollouts cada 10.000 pasos y 100 episodios para el checkpoint final) almacenados en `eval*/results.json`, pero no se incluyen cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el numero de parametros no se indica.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI u otras); el formato de pesos es PyTorch (`final.pt`, `step_<n>.pt`) y los entrenamientos se asocian a un entorno HPC segun los sufijos `_phx` de las carpetas.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 1.494,3 GB, por lo que se requiere espacio en disco considerable para descargar todos los checkpoints.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni cifras de rendimiento que permitan establecer una comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica segun la informacion disponible, ya que el modelo se describe como una politica de manipulacion y no como un modelo de lenguaje.
- Limitaciones de contexto o idioma: no disponibles; el modelo no declara soporte de idiomas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse ningun permiso de uso comercial hasta que el autor la explicite.
- Tamano del repositorio: 1.494,3 GB, lo que dificulta su descarga y almacenamiento completo.
- Estado del proyecto: las ejecuciones se anaden a medida que progresan, por lo que el contenido puede estar incompleto o cambiar con el tiempo.
- Ambiguedad de versiones: coexisten dos versiones del barrido (planificador coseno con `-hp-<tag>_phx` y tasa constante con `-hpc-<tag>_phx`), y comparar entre ellas sin separar correctamente las carpetas puede llevar a conclusiones erroneas.
- Ausencia de metadatos: no hay pipeline, licencia, idiomas ni parametros declarados en la ficha de Hugging Face, lo que limita la evaluacion rapida del modelo.
- Alcance acotado: la evaluacion se refiere exclusivamente a la tarea MimicGen Coffee D1; no se documenta generalizacion a otras tareas o entornos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sahilchat/coffee_d1_hyperparameter_sweep
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
