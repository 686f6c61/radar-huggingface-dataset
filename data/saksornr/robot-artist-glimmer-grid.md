# saksornr/robot-artist-glimmer-grid

## Resumen

Robot Artist · Glimmer grid baseline es un adaptador LoRA de rango 8 publicado por el usuario saksornr sobre el modelo base meta-models/Muse-Glimmer-30B. Su funcion es transformar descripciones textuales, imagenes de referencia o ambas en una representacion JSON de una pintura cuadrada: hasta 24 mezclas de los colores rojo, amarillo, azul, blanco y negro, seguidas de una rejilla de 48 × 48 indices de paleta que un renderizador externo convierte en pixeles. No genera trazos, tiempos de pincel ni coordenadas de robot; es un componente de planificacion visual dentro de un pipeline mayor.

El adaptador se enmarca en la competicion White Circle Halo y se entrena con el dataset saksornr/robot-artist-ur5e-v1, compuesto por 6.000 filas (1.200 de solo texto, 2.400 de solo imagen y 2.400 combinadas). El modelo base aporta la mayor parte de la capacidad; el LoRA especializa la salida hacia el formato de rejilla y paleta restringida. El repositorio pesa 0,6 GB e incluye seis adaptadores guardados, codigo de evaluacion, resultados y configuracion de entrenamiento.

Es relevante ahora porque ejemplifica el patron de adaptadores pequenos y verificables sobre modelos fundacionales grandes para tareas de robotica creativa, con artefactos de evaluacion reproducibles y licencia del modelo base independiente de la del adaptador. Aun asi, los resultados publicados muestran que la generacion directa de rejillas a partir de fotografias es fragil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder de 52 capas (Muse Glimmer 30B) |
| Parametros totales | no disponible (adaptador de rango 8; base de 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia de referencia en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 con alpha 16 sobre las proyecciones Q, K, V y de salida de atencion, asi como sobre las proyecciones gate, up y down del MLP, en las 52 capas del modelo base Muse Glimmer 30B. El entrenamiento se realizo con Halo sobre una unica GPU H100 de 80 GB en BF16, con 6 nucleos de CPU y 96 GiB de memoria host, durante 3.000 actualizaciones, tamano de lote uno y dos micro-lotes por actualizacion, semilla 417, secuencias de 4.096 tokens, tasa de aprendizaje maxima de 0,0001, 150 pasos de calentamiento y decaimiento coseno.

El conjunto de entrenamiento contiene 6.000 filas con mascaras de finalizacion verificadas en 96 shards. La salida se estructura como JSON con mezclas de paleta y rejilla de 48 × 48. No se documenta uso de RLHF ni DPO; es un ajuste supervisado clasico. La seleccion de checkpoint se hizo por minima perdida media sobre 36 episodios de validacion, doce por modo (texto, imagen y combinado).

## Capacidades

- Generacion de especificaciones de pintura en JSON a partir de texto, imagen o ambos.
- Produccion de hasta 24 mezclas de color con los cinco pigmentos base y una rejilla de 48 × 48 indices de paleta.
- Procesamiento multimodal de entrada (texto e imagen de referencia).
- Capacidad de devolver conjuntos de parametros validos para programas de escena preescritos (3/3 en el experimento documentado).
- No incluye control fisico directo de robot, tiempos de trazo ni articulaciones.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de bocetos digitales controlados: el adaptador produce una rejilla de paleta restringida que un renderizador convierte en una imagen cuadrada, util para prototipado rapido de composiciones con cinco pigmentos.
- Estudio de color y composicion: artistas o disenadores pueden introducir una descripcion textual y obtener variaciones de mezcla y distribucion espacial para explorar paletas.
- Pintura robotica simulada: el JSON de salida alimenta un planificador que traduce indices de paleta a trayectorias de un brazo UR5e en simulacion, sin control fisico directo.
- Evaluacion de adaptadores PEFT: el repositorio incluye kit de evaluacion, validacion y muestras, lo que lo convierte en referencia para medir perdida y precision de token en tareas estructuradas.
- Investigacion en generacion estructurada: sirve para estudiar el cumplimiento de formatos JSON estrictos (dimensiones, filas, indices) en modelos grandes con adaptadores pequenos.
- Docencia y reproducibilidad: la configuracion fijada (commits, dataset, semilla) permite reproducir el entrenamiento en una sola GPU H100 y comparar checkpoints intermedios.

## Benchmarks y rendimiento

Resultados de seleccion sobre 36 episodios de validacion (doce por modo), con perdida de verosimilitud negativa en nats y precision de token:

| Modelo | NLL (nats) ↓ | Precision de token ↑ |
|---|---:|---:|
| Base congelado | 1,45865 | 67,89% |
| Paso 500 | 1,09906 | 72,61% |
| Paso 1.500 | 0,98048 | 74,70% |
| Paso 3.000 | 0,91146 | 75,91% |

En nueve episodios de validacion adicionales, 7 de 9 rejillas generadas pasaron comprobaciones basicas de formato e imagen en blanco: texto 3/3, imagen 3/3 y entrada combinada 1/3. En tres estudios fotograficos adicionales, 0 de 3 rejillas directas fueron utilizables, aunque el modelo devolvio 3/3 conjuntos validos de parametros para programas de escena preescritos. Estas metricas miden prediccion de token con teacher forcing y validez de formato, no calidad artistica.

## Requisitos de hardware

- Entrenamiento de referencia: una GPU H100 de 80 GB en BF16, 6 nucleos de CPU y 96 GiB de RAM host.
- Descarga del modelo base: aproximadamente 60 GB adicionales al adaptador de 0,6 GB.
- Espacio en disco recomendado: 200 GB para entorno, datos, caches y salidas de entrenamiento.
- Inferencia: no se documenta VRAM minima; con el base de 30B en BF16 se requiere hardware de clase数据中心 (A100/H100) o cuantizacion no especificada.
- Despliegue: scripts propios del repositorio (evaluation-kit/paint.py, painting_validation.py, painting_samples.py) sobre PyTorch, Transformers con soporte Muse Glimmer, PEFT, Accelerate, Pillow, NumPy, PyArrow, PyYAML y Datasets.
- Entorno de contenedor: public.ecr.aws/whitecircle/halo:hopper-1.3.1.
- Latencia y throughput: no disponibles.
- Compatibilidad con GPU de consumo: no documentada; el base de 30B en BF16 no cabe en GPUs consumer tipicas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Robot Artist · Glimmer grid baseline | LoRA rango 8 sobre base de 30B | no disponible | no disponible | Pintura en rejilla 48×48 con paleta de 5 colores |
| Base Muse Glimmer 30B | 30B | no disponible | no disponible | Modelo fundacional multimodal |
| Alternativas de robotica creativa | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo puede emitir dimensiones invalidas, repetir filas o ignorar la peticion visual; las metricas de validez son bajas en entrada combinada (1/3) y nulas en estudios fotograficos directos (0/3).
- Los numeros publicados miden prediccion de token con teacher forcing, no calidad artistica ni utilidad real de la pintura.
- No existe interfaz de control fisico de robot; la rejilla carece de tiempos de trazo y articulaciones.
- Solo soporta ingles.
- La licencia no esta disponible, lo que impide confirmar condiciones de uso comercial; la licencia del modelo base es independiente y debe verificarse por separado.
- Riesgo de alucinacion en la descripcion de escenas y en la coherencia entre texto e imagen de referencia.
- Sesgos no documentados; al entrenarse con un dataset pequeno y especifico, la generalizacion a estilos o dominios fuera de distribucion es limitada.
- El adaptador depende de una version concreta del base y del template de chat de Halo; cambios en el base pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saksornr/robot-artist-glimmer-grid
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Dataset de entrenamiento: https://huggingface.co/datasets/saksornr/robot-artist-ur5e-v1
- Dataset de evaluacion: https://huggingface.co/datasets/saksornr/robot-artist-eval-v1
- Coleccion del proyecto: https://huggingface.co/collections/saksornr/robot-artist-with-meta-muse-glimmer-6b1d4e5e09012bdd9f175c15
- Codigo fuente Halo: https://github.com/whitecircle/halo/tree/f46dfdbb0bd1217101ed308fd449485d0602d01e
- Muestras de resultados: https://huggingface.co/saksornr/robot-artist-glimmer-grid/tree/main/results/samples
