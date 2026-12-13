# zachttang/pi05-fold-cloth-75pct

## Resumen

pi05-fold-cloth-75pct es un conjunto de checkpoints de inferencia derivados de un ajuste fino completo del modelo base pi05 de OpenPI, orientado a la tarea robotica de doblar un mantel por la mitad. Lo publica el usuario zachttang en Hugging Face y procede de la ejecucion `fold_cloth_75pct_s42_bs128_e15_71891`, con configuracion `pi05_fold_cloth_real`. No es un modelo de lenguaje general, sino una politica visomotora para control de robot manipulador.

El repositorio conserva checkpoints intermedios y finales (pasos 4000, 8000, 12000, 16000, 20000 y 20639) en formato Orbax, con solo los subdirectorios `params/` y `assets/` necesarios para inferencia; se excluyen el optimizador y el estado de entrenamiento. La instruccion de tarea es "Fold the tablecloth in half" y la adaptacion se hace sobre el checkpoint base `gs://openpi-assets/checkpoints/pi05_base/params`.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un pipeline de ajuste fino en OpenPI con JAX, con semilla, tamano de lote y presupuesto de entrenamiento documentados, y con estadisticas de normalizacion incluidas en los assets. No se han publicado resultados de evaluacion ni se ha especificado licencia, lo que limita su uso en produccion sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica visomotora pi05 de OpenPI; detalles no incluidos en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (instrucciones en ingles) |
| Licencia | no disponible (el autor no la ha especificado) |
| Formato de pesos | Orbax (checkpoints JAX); solo `params/` y `assets/` para inferencia |

## Arquitectura y entrenamiento

El modelo es el resultado de un ajuste fino completo del checkpoint base pi05 de OpenPI, ejecutado con la configuracion `pi05_fold_cloth_real`. La adaptacion emplea el esquema ALOHA para articulaciones y pinza, con acciones de tipo delta joint y tres camaras de entrada: `cam_high`, `cam_wrist_left` y `cam_wrist_right`. La instruccion de tarea es fija ("Fold the tablecloth in half") y los assets incluyen estadisticas de normalizacion e identificadores de episodios seleccionados.

Los hiperparametros documentados son semilla 42, tamano de lote 128 y 15 epocas, con un total de 20639 pasos de entrenamiento. Se conservan checkpoints intermedios cada 4000 pasos aproximadamente. No se detalla en la informacion disponible la composicion del dataset, el numero de tokens o muestras, ni si hubo etapas de RLHF o DPO; tampoco se describen innovaciones tecnicas especificas mas alla del propio pipeline de OpenPI.

## Capacidades

- Control visomotor para manipulacion robotica: genera acciones de articulaciones y pinza a partir de observaciones de tres camaras.
- Ejecucion de una tarea concreta de doblado de tela a partir de una instruccion en lenguaje natural en ingles.
- Adaptacion ALOHA con acciones delta joint, adecuada para plataformas bimanuales compatibles.
- Carga mediante codigo y configuracion personalizados de OpenPI sobre checkpoints Orbax.
- No se documentan capacidades de generacion de texto general, razonamiento simbolico, codigo, matematicas, vision general, tool calling, agentes multi-paso ni modo thinking.

## Casos de uso

- Reproduccion de experimentos de ajuste fino en OpenPI: los checkpoints intermedios permiten comparar la evolucion del aprendizaje entre los pasos 4000 y 20639 con la misma semilla y configuracion.
- Investigacion en manipulacion de tejidos: sirve como punto de partida para estudiar doblado de tela con politicas visomotoras y tres vistas de camara.
- Evaluacion de robustez por punto de control: al conservar varios pasos, se puede medir si el rendimiento se estabiliza o degrada en las etapas finales del entrenamiento.
- Base para ajuste adicional en tareas similares: al derivar de pi05 base, puede reutilizarse como inicializacion para otras tareas de doblado con el mismo esquema ALOHA.
- Validacion de pipelines de inferencia Orbax: util para verificar la carga correcta de `params/` y `assets/` con el codigo OpenPI correspondiente antes de desplegar en robot real.
- Docencia y divulgacion tecnica: ejemplo completo de una ejecucion con semilla, lote y epocas documentados, apropiado para explicar flujos de entrenamiento en robotica con JAX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de evaluacion aun no se han reportado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano de pi05, que no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible; el stack es JAX/Orbax, por lo que se espera compatibilidad con aceleradores soportados por JAX, pero no se confirman modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante codigo y configuracion personalizados de OpenPI; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 74,6 GB, lo que condiciona el espacio en disco necesario para descargar todos los checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-fold-cloth-75pct | no disponible | no disponible | sin evaluacion publicada | no disponible | Hugging Face (zachttang) |
| pi05 base (OpenPI) | no disponible | no disponible | no disponible | no disponible | checkpoint `gs://openpi-assets/checkpoints/pi05_base/params` |
| Alternativas de politica robotica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados, por lo que se desconoce su tasa de exito real en la tarea de doblado.
- La licencia no esta especificada por el autor; no debe asumirse uso comercial permitido.
- El modelo esta especializado en una unica tarea ("Fold the tablecloth in half") y en una configuracion de robot concreta (ALOHA, tres camaras, acciones delta joint).
- Las instrucciones estan en ingles; no se documenta soporte multilingue.
- Los checkpoints solo incluyen `params/` y `assets/`; no permiten reanudar el entrenamiento sin el estado del optimizador.
- Requiere el codigo y la configuracion personalizados de OpenPI para cargar los checkpoints Orbax; no es un artefacto autonomo.
- Riesgo de sobreajuste al conjunto de episodios seleccionados, cuyos identificadores se incluyen en los assets pero no se detallan.
- El gran tamano del repositorio (74,6 GB) complica su distribucion y almacenamiento.
- No se documentan sesgos especificos, pero al ser una politica entrenada con datos limitados de una tarea fisica, su generalizacion fuera de ese entorno es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zachttang/pi05-fold-cloth-75pct
- Configuracion de entrenamiento (referenciada en la model card): training/README.md dentro del repositorio
- Checkpoint base pi05: gs://openpi-assets/checkpoints/pi05_base/params (ruta de Google Cloud Storage, no URL web)
- No se han proporcionado otros enlaces a papers, blogs, repositorios o demos en la informacion disponible.
