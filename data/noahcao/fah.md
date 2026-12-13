# noahcao/FAH

## Resumen

FAH (Fast and Accurate Hand Estimation in Pixels, Interaction and World Space) es un conjunto de pesos para la estimacion de manos en 3D, desarrollado por Jinkun Cao (noahcao). El modelo resuelve la reconstruccion de la pose de la mano en tres espacios complementarios: espacio de pixeles (deteccion y encuadre en imagen), espacio de interaccion (contacto mano-objeto y mano-mano) y espacio de mundo (pose global con respecto a la camara). Es relevante porque unifica en un solo pipeline tareas que habitualmente requieren modelos separados: deteccion, ajuste de malla parametrica, estimacion de contacto y refinamiento temporal en video.

La familia incluye cuatro variantes de red de pose (FAH-S, FAH-B, FAH-L y FAH-H), un detector de manos compartido, ajustadores de malla MANO y MHR-Hand, un refinador de video causal y un modelo de movimiento de camara. La reconstruccion se apoya en el cuerpo parametrico MANO y en MHR-Hand, y el backbone deriva de DINOv3 y SAM 3D Body. El repositorio de pesos ocupa 9,9 GB e incluye checkpoints, configuraciones y listas de control de calidad de etiquetas.

El modelo esta orientado a investigacion en vision por computador, concretamente a reconstruccion de manos en primera persona (egocentric) y a la captura de interacciones mano-objeto. Su licencia es exclusivamente de investigacion y uso no comercial, y hereda las condiciones de SAM y DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de pose basada en DINOv3 y SAM 3D Body, con cabezas de contacto y ajustadores de malla parametrica (MANO, MHR-Hand) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | fah-weights-license (solo investigacion y uso no comercial; hereda SAM License y DINOv3 License) |
| Formato de pesos | checkpoints PyTorch (`model.pt`, `contact.pt`, `contact_video.pt`, `detector.pt`, `mesh_fitter.pt`, `mhr_fitter.pt`, `video_refiner.pt`, `camera_motion.pt`) |

## Arquitectura y entrenamiento

FAH se compone de varios modulos especializados que se encadenan en un pipeline. El nucleo es una red de pose disponible en cuatro tamanos (FAH-S, FAH-B, FAH-L y FAH-H) que predice parametros de mano; a ella se anaden un detector de manos que devuelve cajas, lateralidad e instancias de mascara, ajustadores de malla para MANO y MHR-Hand, una cabeza de contacto estatica (`contact.pt`), un modelo de contacto en video (`contact_video.pt`), un refinador de video causal y un modelo de movimiento de camara que permite estimar la pose en espacio de mundo. El backbone se construye sobre DINOv3 y componentes de SAM 3D Body, segun la propia model card.

La model card documenta la procedencia del entrenamiento de forma parcial: el repositorio de GitHub incluye una guia de entrenamiento reproducible con los puntos de entrada y sus limites. La inicializacion historica del profesor de la etapa 1 y la exclusion de episodios de diagnostico de camara de EgoDex no estan verificadas a partir de los ficheros de esta release. El codigo corregido admite carga explicita de un profesor afinado y reserva el conjunto de candidatos de diagnostico de EgoDex tanto en la construccion de cache como en el entrenamiento. Estos controles no modifican los checkpoints subidos ni garantizan equivalencia con una nueva ejecucion de entrenamiento. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Estimacion de pose de mano en 3D a partir de imagenes, con salida en espacio de pixeles.
- Reconstruccion de malla parametrica de mano mediante ajustadores MANO y MHR-Hand.
- Deteccion de manos con cajas delimitadoras, lateralidad (izquierda/derecha) y mascaras de instancia.
- Estimacion de contacto mano-objeto y mano-mano mediante cabezas de contacto especificas.
- Refinamiento temporal en video gracias a un refinador causal que explota la coherencia entre fotogramas.
- Estimacion de pose en espacio de mundo mediante un modelo de movimiento de camara.
- Escenarios en primera persona (egocentric), adecuado para datos de wearables y gafas de realidad aumentada.
- Cuatro variantes de red de pose para ajustar el equilibrio entre precision y coste computacional.

## Casos de uso

- Captura de movimiento de manos para animacion: el modelo reconstruye la malla MANO cuadro a cuadro y el refinador de video suaviza la secuencia temporal, lo que permite generar animaciones de manos a partir de video sin marcadores.
- Interaccion en realidad aumentada y virtual: la estimacion en espacio de mundo y la deteccion de contacto permiten colocar objetos virtuales que se agarran o manipulan con la mano real, usando la pose global respecto a la camara.
- Analisis de destreza manual en investigacion: la cabeza de contacto y el ajuste de malla permiten estudiar como se agarran objetos en videos egocentricos, util en estudios de motricidad o ergonomia.
- Robótica de imitacion: a partir de video egocentrico, las poses de mano en espacio de mundo y las etiquetas de contacto sirven para entrenar politicas de agarre o para teleoperar una mano robotica.
- Datasets y anotacion automatica: el detector y el pipeline de reconstruccion permiten preanotar grandes volumenes de video con poses de mano, reduciendo el coste de etiquetado manual en proyectos de vision.
- Evaluacion de interfaces y usabilidad: el modelo puede analizar grabaciones de uso de dispositivos para medir la interaccion mano-objeto y detectar patrones de agarre o gestos.
- Video egocentrico en wearables: el refinador causal y el modelo de movimiento de camara estan pensados para secuencias de camara en primera persona, lo que encaja con gafas inteligentes y camaras corporales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de pesos ocupa 9,9 GB en total, pero incluye todas las variantes y modulos auxiliares, por lo que la huella de una sola variante en memoria no se puede derivar de ese dato.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano de la variante elegida (FAH-S frente a FAH-H) y del uso del refinador de video.
- Opciones de despliegue: el pipeline se ejecuta mediante el codigo del repositorio de GitHub (`github.com/noahcao/FAH`), que lee los pesos de `~/.cache/fah/weights`, de la variable `$FAH_WEIGHTS` o del argumento `--weights DIR`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.
- Dependencias externas: MANO y la configuracion de SAM 3D Body no se incluyen en el repositorio y deben obtenerse por separado segun el README del repositorio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FAH | Reconstruccion de mano 3D, contacto y video | no disponible | no aplica | Solo investigacion, no comercial | Pesos en Hugging Face y codigo en GitHub |
| Modelos basados en MANO (familia generica) | Ajuste de malla parametrica | no disponible | no aplica | Variable segun implementacion | Multiples repositorios |
| Detectores de mano genericos | Deteccion 2D | no disponible | no aplica | Variable | Multiples repositorios |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos comparables concretos que permitan una comparacion cuantitativa rigurosa. La comparativa se limita a la categoria funcional.

## Limitaciones y advertencias

- Licencia restringida: solo investigacion y uso no comercial. Cualquier uso comercial requiere autorizacion expresa segun la licencia `fah-weights-license`.
- Herencia de licencias: los modelos de pose, ajustadores, video y contacto derivan de SAM 3D Body y DINOv3, y arrastran la SAM License y la DINOv3 License. El detector tiene condiciones propias recogidas en la Parte 4 de la licencia.
- No incluye el modelo MANO ni imagenes de datasets; es necesario obtener MANO por separado y respetar su licencia.
- La procedencia del entrenamiento no esta completamente verificada: la inicializacion del profesor de la etapa 1 y la exclusion de episodios de diagnostico de EgoDex no se pueden confirmar a partir de los ficheros de esta release.
- Los controles de entrenamiento corregidos no garantizan que una nueva ejecucion reproduzca los checkpoints subidos.
- No se documentan sesgos especificos, tasas de alucinacion (no aplica a un modelo de vision) ni limites de contexto o idioma, al no ser un modelo de lenguaje.
- El rendimiento en escenarios no egocentricos, con oclusiones severas o con manos muy pequenas en la imagen, no se detalla en la informacion disponible.
- El repositorio incluye listas de control de calidad (`qc/`) que no son necesarias para inferencia; la descarga recomendada las excluye.

## Enlaces

- Hugging Face: https://huggingface.co/noahcao/FAH
- Repositorio de codigo: https://github.com/noahcao/FAH
- Pagina del proyecto: https://www.jinkuncao.com/FAH/
- Paper (arXiv): https://arxiv.org/abs/2611.07711
