# Zenseact/j3pa-large

## Resumen

J3PA-Large es un codificador de nubes de puntos LiDAR desarrollado por Zenseact, la empresa sueca de software para conduccion autonoma. Forma parte de la familia J3PA (J3PA-Tiny, J3PA-Small, J3PA-Large y J3PA-1B), un conjunto de modelos entrenados con aprendizaje autosupervisado para extraer caracteristicas generales punto a punto de escaneos LiDAR, orientadas a tareas posteriores como segmentacion semantica, segmentacion panoptica y deteccion de objetos 3D.

Con 134,6 millones de parametros, J3PA-Large se obtiene por destilacion del modelo mayor J3PA-1B (1,01B parametros) y hereda una caracteristica poco habitual: acepta el tamano de voxel como entrada, de modo que un unico conjunto de pesos sirve para voxeles entre 4 y 20 cm. Esta flexibilidad permite ajustar el compromiso entre rendimiento y velocidad de inferencia sin reentrenar ni cambiar de modelo.

El modelo se distribuye bajo licencia Apache 2.0 a traves de Hugging Face con la libreria transformers, emplea codigo personalizado (kernels de GPU propios) y esta pensado para usarse congelado o afinado. Su relevancia radica en ofrecer representaciones 3D de proposito general para el sector de la conduccion autonoma, un ambito donde los datos etiquetados son escasos y costosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de nubes de puntos LiDAR por voxelizacion jerarquica en cinco etapas (familia J3PA, aprendizaje autosupervisado) |
| Parametros totales | 134.623.453 (134,6M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa nubes de puntos de tamano variable, sin ventana de tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision 3D, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,5 GB |
| Modelo base | Zenseact/j3pa-1b (destilacion) |
| Entrada | Tensor float32 CUDA de forma (N, 5): age, x, y, z, intensity |
| Salida | Caracteristicas por punto (2112 canales por defecto) o por voxel |
| Tamano de voxel | Configurable entre 4 y 20 cm (0,05 m por defecto) |

## Arquitectura y entrenamiento

J3PA es un codificador que voxeliza la nube de puntos y la procesa en cinco etapas jerarquicas; los voxeles de la etapa s son 2^s veces el tamano de voxel base. La atencion se organiza mediante curvas de relleno del espacio (space-filling curves), un mecanismo descrito en el articulo asociado. La salida por defecto concatena las caracteristicas de las cinco etapas, de la mas profunda a la mas superficial, con 1024 + 512 + 256 + 192 + 128 = 2112 canales por punto, que es la configuracion empleada en la evaluacion con linear probing del paper.

El entrenamiento es autosupervisado, con un enfoque predictivo sobre nubes de puntos 3D segun el titulo del articulo (arXiv:2611.35165). J3PA-Large no se entrena desde cero: se destila a partir de J3PA-1B. La innovacion clave es la incorporacion del tamano de voxel como entrada, lo que permite que un mismo modelo sirva para resoluciones de 4 a 20 cm; los voxeles mas grandes aumentan el throughput con solo una perdida menor de rendimiento en tareas posteriores. En modo de entrenamiento, el modelo aleatoriza el orden de las curvas de relleno del espacio para formar los grupos de atencion, tal como en el preentrenamiento.

## Capacidades

- Extraccion de caracteristicas por punto de nubes de puntos LiDAR, en el orden de entrada original.
- Extraccion de caracteristicas por voxel, mas economica para tareas densas.
- Seleccion de etapas de salida mediante indices (por ejemplo, `point_features(0)` para la etapa mas fina de 128 canales).
- Procesamiento por lotes: acepta listas de nubes y permite separar las caracteristicas por nube.
- Tamano de voxel configurable por nube individual (escalar o tensor con un valor por nube).
- Uso congelado (linear probing) o con afinado completo como cualquier modulo de PyTorch.
- Soporte de multiples barridos temporales mediante el canal `age` (segundos desde el barrido mas reciente).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo puramente de representacion 3D.

## Casos de uso

- Segmentacion semantica de escenas LiDAR: congelar el codificador y entrenar una cabeza ligera sobre las caracteristicas por punto (2112 canales) para clasificar cada punto (vehiculo, peaton, via, vegetacion), aprovechando que el modelo ya aporta representaciones generales.
- Deteccion de objetos 3D en conduccion autonoma: usar `voxel_features` como entrada a un detector 3D, ya que las caracteristicas por voxel resultan mas economicas para tareas densas y conservan la geometria de la escena.
- Segmentacion panoptica: combinar las caracteristicas de varias etapas (`point_features([0, -1])`) para tareas que requieren tanto detalle fino como contexto global.
- Preetiquetado y anotacion asistida: generar caracteristicas o predicciones preliminares para acelerar el etiquetado manual de nuevos conjuntos de datos LiDAR, un cuello de botella habitual en el sector.
- Despliegue con restricciones de latencia: ajustar el tamano de voxel a 10 o 20 cm para aumentar el throughput en vehiculo o en servidores con GPU limitada, aceptando una perdida menor de precision.
- Fusion multi-barrido: apilar varios barridos con su `age` para mejorar la densidad de la nube y alimentar tareas de percepcion en condiciones de baja visibilidad.
- Investigacion en representaciones 3D: servir de baseline reproducible (licencia Apache 2.0) para comparar metodos autosupervisados sobre nuScenes y otros conjuntos LiDAR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo (arXiv:2611.35165) para los detalles de evaluacion, pero no incluye cifras numericas de MMLU, HumanEval, GSM8K ni de tareas de segmentacion o deteccion en esta ficha.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,5 GB en safetensors; con 134,6M parametros en fp32 la inferencia requiere aproximadamente 0,6 GB solo para pesos, mas memoria para activaciones que depende del numero de puntos por nube.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el modelo ejecuta kernels personalizados de GPU incluidos en el repositorio y requiere `trust_remote_code=True`.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores, dado el reducido tamano del modelo.
- Opciones de despliegue: al ser un modelo de vision 3D con codigo personalizado, no es compatible con llama.cpp, Ollama, vLLM ni TGI; el despliegue se realiza mediante transformers con PyTorch y CUDA.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card indica cualitativamente que los voxeles mayores (hasta 20 cm) aumentan el throughput con una perdida menor de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| J3PA-Large | 134,6M | Nubes LiDAR, voxel 4-20 cm | Apache 2.0 | Hugging Face |
| J3PA-1B | 1,01B | Nubes LiDAR, voxel configurable | Apache 2.0 | Hugging Face |
| J3PA-Small | 42,4M | Nubes LiDAR, voxel configurable | Apache 2.0 | Hugging Face |
| J3PA-Tiny | 9,8M | Nubes LiDAR, voxel configurable | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con codificadores LiDAR de otros autores (por ejemplo, arquitecturas tipo PointNet, PointPillars o VoxelNet), por lo que la comparativa se limita a la propia familia J3PA.

## Limitaciones y advertencias

- Modelo especifico de vision 3D: no genera texto ni mantiene conversaciones; no debe evaluarse con metricas de lenguaje.
- Requiere `trust_remote_code=True` y ejecucion en CUDA: los kernels personalizados del repositorio limitan el despliegue a entornos PyTorch con GPU NVIDIA.
- Dependencia del formato de entrada: espera columnas exactas (age, x, y, z, intensity) con intensidad en rango 0-255; un preprocesado incorrecto degrada las caracteristicas.
- Rendimiento dependiente del tamano de voxel: los voxeles mas grandes reducen la precision en tareas posteriores, por lo que conviene validar el compromiso en el dominio concreto.
- Riesgo de sesgo en los datos de entrenamiento: al ser un modelo entrenado para conduccion autonoma, las representaciones pueden estar sesgadas hacia las condiciones, sensores y geografias de los conjuntos empleados (por ejemplo, nuScenes).
- Sin datos publicados de benchmarks en esta ficha: la evaluacion cuantitativa debe consultarse en el articulo antes de adoptarlo en produccion.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar las condiciones de los conjuntos de datos de preentrenamiento si se redistribuye el modelo.
- Sin soporte declarado de cuantizacion: no hay informacion sobre pesos en GGUF u otros formatos de baja precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zenseact/j3pa-large
- Articulo (arXiv): https://arxiv.org/abs/2611.35165
- Codigo: https://github.com/PaulineNasslander/J3PA
- J3PA-Tiny: https://huggingface.co/Zenseact/j3pa-tiny
- J3PA-Small: https://huggingface.co/Zenseact/j3pa-small
- J3PA-1B: https://huggingface.co/Zenseact/j3pa-1b
