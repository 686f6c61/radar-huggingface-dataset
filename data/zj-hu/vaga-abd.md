# zj-hu/VAGA-ABD

## Resumen

VAGA-ABD es un detector de fronteras de accion (action-boundary detector) preentrenado y multivista para videos de robots, publicado por el autor zj-hu en Hugging Face. Acompana al trabajo *VAGA: Towards Scalable Subtask Supervision for Robot Foundation Models* y resuelve un problema concreto en el pipeline de datos de robotica: segmentar automaticamente episodios largos de video en subtareas o intervalos de accion, de modo que esos segmentos puedan usarse como supervision escalable para entrenar modelos fundacionales de robot.

El modelo no es un LLM ni un modelo generativo de texto: es un detector discriminativo que predice, para cada fotograma de la vista principal, una probabilidad de que ese fotograma sea una frontera de accion. Las crestas locales de esa probabilidad por encima de un umbral de 0,2 definen los limites de los intervalos. Acepta una camara principal y, opcionalmente, camaras de muneca izquierda y derecha, fusionando las caracteristicas de las vistas presentes y poniendo a cero las ausentes.

Tecnicamente es un modelo pequeno (34,66 millones de parametros, repo de 0,1 GB) construido sobre un encoder visual ResNet-50 compartido y un encoder temporal con contexto de 17 fotogramas. Su relevancia actual radica en que automatiza el etiquetado temporal de datos de robot, una tarea tradicionalmente manual y costosa, y lo hace con un modelo ligero desplegable en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN visual (ResNet-50, primeras dos etapas residuales) + encoder temporal (contexto de 17 fotogramas) con fusion ordenada multivista |
| Parametros totales | 34.662.349 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 17 fotogramas por ventana temporal; chunks de 100 fotogramas con halo de 10 a cada lado |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles; el modelo no procesa lenguaje, la etiqueta se refiere al idioma de la documentacion) |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos) + config.json (arquitectura, orden de vistas, tamano de imagen, normalizacion y umbral) |

## Arquitectura y entrenamiento

VAGA-ABD emplea un encoder visual ResNet-50 compartido, utilizado hasta su segunda etapa residual, sobre imagenes redimensionadas a 224x224 con normalizacion media/desviacion tipica de ImageNet. Las caracteristicas de cada vista se proyectan a 512 dimensiones y se procesan con un encoder temporal compartido que opera sobre un contexto de 17 fotogramas. La fusion de vistas es ordenada (principal, muneca izquierda, muneca derecha) y las vistas ausentes se rellenan con ceros, lo que permite usar el modelo con una, dos o tres camaras sin cambiar los pesos.

El procesamiento se organiza en chunks nucleo de 100 fotogramas con un halo de 10 fotogramas a cada lado, y la salida es una probabilidad de frontera por fotograma de la vista principal. El codigo incorpora componentes de EfficientGEBD. La model card no detalla el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo discriminativo de este tipo); esa informacion figura como no disponible.

## Capacidades

- Deteccion de fronteras de accion en videos de robot: predice una probabilidad de frontera por fotograma de la vista principal.
- Segmentacion en intervalos de accion: las crestas locales de probabilidad por encima del umbral 0,2 definen los limites de los eventos.
- Entrada multivista: acepta camara principal y, opcionalmente, camaras de muneca izquierda y derecha, con relleno a cero de las vistas ausentes.
- Procesamiento por chunks: maneja secuencias largas mediante chunks de 100 fotogramas con halo de 10.
- Ejecucion en GPU (CUDA) mediante la CLI `vaga-abd` del paquete de GitHub.
- No soporta tool calling, function calling, agentes, generacion de texto, codigo, matematicas, vision general ni audio: es un detector especializado, no un modelo generativo.

## Casos de uso

- Etiquetado automatico de subtareas en datasets de robot: dado un episodio grabado con camara principal y munecas, el modelo genera las fronteras de accion que permiten dividir el episodio en subtareas para supervision. Es adecuado porque sustituye el etiquetado manual, que es el cuello de botella en la construccion de datasets de robotica.
- Construccion de pipelines de datos para modelos fundacionales de robot: las fronteras detectadas alimentan el entrenamiento de modelos de politica o de representacion, tal como plantea el trabajo VAGA.
- Analisis de teleoperacion y demostraciones: segmentar demostraciones humanas en pasos discretos para imitar o evaluar politicas.
- Anotacion asistida con revision humana: usar las crestas de probabilidad como propuesta inicial y revisar solo los casos dudosos, reduciendo el coste de anotacion.
- Control de calidad de grabaciones: detectar automaticamente cambios de fase en un episodio (por ejemplo, aproximacion, agarre, transporte, liberacion) para validar que la grabacion contiene las fases esperadas.
- Investigacion en segmentacion temporal de video egocentrico: el modelo sirve como baseline ligero y reproducible para comparar metodos de deteccion de fronteras en video de robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 34,66 millones de parametros, los pesos en precision completa ocupan aproximadamente 0,14 GB; la VRAM total depende del tamano de lote y de los buffers de video, pero es previsible que quede muy por debajo de 4 GB en FP32 y menos aun en FP16.
- GPU recomendadas: cualquier GPU con CUDA; el modelo es lo bastante pequeno para ejecutarse en GPUs de consumo. La CLI acepta `--device cuda:0`.
- Cabe en GPU de consumo: si, por el tamano del modelo; no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: CLI `vaga-abd` del paquete de GitHub con el extra `abd`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VAGA-ABD | 34,66 M | 17 fotogramas, chunks de 100 con halo de 10 | Principal + munecas opcionales | no disponible | Hugging Face |
| EfficientGEBD | no disponible | no disponible | Video | no disponible | GitHub (componentes reutilizados) |
| Otros detectores GEBD | no disponible | no disponible | Video | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre VAGA-ABD y alternativas; la comparacion se limita a la disponibilidad y a la arquitectura descrita.

## Limitaciones y advertencias

- Es un modelo discriminativo especializado en deteccion de fronteras; no genera texto ni responde a instrucciones.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- El umbral de 0,2 y el contexto de 17 fotogramas son valores fijos de la configuracion; cambios en la velocidad de grabacion o en el estilo de ejecucion pueden degradar la deteccion.
- Depende de la disponibilidad de la vista principal; las vistas de muneca son opcionales pero su ausencia puede reducir la precision.
- Riesgo de falsos positivos y negativos en crestas de probabilidad cercanas al umbral; no se documentan metricas de error.
- No se detallan sesgos del dataset de entrenamiento ni su composicion, lo que impide evaluar su generalizacion a dominios distintos de los videos de robot usados en el entrenamiento.
- El idioma declarado es ingles; la documentacion y la CLI estan en ingles, aunque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/zj-hu/VAGA-ABD
- Codigo: https://github.com/hu-zijing/VAGA
- Pagina del proyecto VAGA: https://hu-zijing.github.io/VAGA/
- EfficientGEBD (componentes): https://github.com/Ziwei-Zheng/EfficientGEBD
