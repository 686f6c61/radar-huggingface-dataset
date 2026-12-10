# Zenseact/j3pa-small

## Resumen

J3PA-Small es un codificador auto-supervisado de nubes de puntos LiDAR desarrollado por Zenseact, orientado a conduccion autonoma. Forma parte de una familia de cuatro modelos (Tiny, Small, Large y 1B) y se obtiene por destilacion del modelo J3PA-1B, del que hereda el comportamiento aprendido con 1.010 millones de parametros. El modelo genera caracteristicas densas por punto que sirven como entrada a tareas posteriores como segmentacion semantica, segmentacion panoptica o deteccion 3D de objetos, y puede usarse congelado o con ajuste fino.

Con 42,38 millones de parametros y un repositorio de 0,2 GB, J3PA-Small esta pensado para despliegues donde el coste computacional importa. Una innovacion destacable es que acepta el tamano de voxel como argumento de entrada, de modo que un unico modelo cubre tamanos de voxel de 4 a 20 cm; los voxeles mas grandes aumentan el rendimiento con una perdida menor en las tareas posteriores. La salida por defecto concatena caracteristicas de cinco etapas del codificador y produce 1.664 canales por punto, lo que facilita la evaluacion mediante linear probing.

La relevancia actual del modelo reside en su enfoque auto-supervisado para representaciones 3D: evita depender de anotaciones manuales, que son especialmente costosas en LiDAR, y ofrece una alternativa ligera frente a codificadores de mayor tamano. Se distribuye con licencia Apache 2.0 y el codigo, incluidos kernels de GPU personalizados, viaja dentro del propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de nubes de puntos LiDAR con voxelizacion en cinco etapas y atencion agrupada por curvas de llenado de espacio (space-filling curves); destilado de J3PA-1B |
| Parametros totales | 42.380.739 (42,4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa nubes de puntos de tamano variable) |
| Tipos de cuantizacion | no disponible; inferencia en bfloat16 en GPU y float32 en CPU |
| Idiomas soportados | no disponible (modelo de representacion 3D, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con codigo personalizado en el repositorio (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

J3PA-Small es un codificador que voxeliza la nube de puntos y la procesa en cinco etapas, donde los voxeles de la etapa s tienen 2^s veces el tamano de voxel base. La salida por defecto concatena las caracteristicas de las cinco etapas, de la mas profunda a la mas superficial: 704 + 512 + 256 + 128 + 64 = 1.664 canales por punto. Tambien permite seleccionar etapas concretas mediante `point_features(stages)`, por ejemplo solo la etapa mas fina (64 canales) o una lista arbitraria. El modelo acepta ademas el tamano de voxel como parametro (0,05 m por defecto, entrenado entre 4 y 20 cm), lo que permite un unico modelo para distintos compromisos entre rendimiento y precision.

El entrenamiento es auto-supervisado y se describe en el paper asociado (arXiv:2611.35165), titulado como un enfoque predictivo para el aprendizaje de representaciones 3D en nubes de puntos. J3PA-Small se obtiene por destilacion del modelo J3PA-1B, de ahi que comparta el esquema de entrada con edad, coordenadas e intensidad. En modo de entrenamiento, el modelo aleatoriza el orden de las curvas de llenado de espacio que definen los grupos de atencion, igual que durante el preentrenamiento, lo que permite ajuste fino como cualquier modulo de PyTorch. No se detallan en la informacion disponible el numero exacto de tokens o puntos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO (no aplicable en un modelo de representacion).

## Capacidades

- Extraccion de caracteristicas densas por punto LiDAR: una representacion de 1.664 canales por punto de entrada, en el mismo orden que la entrada.
- Extraccion de caracteristicas por voxel de la primera etapa, mas economica para tareas densas.
- Soporte de multiples etapas con seleccion configurable (`point_features(stages)` y `voxel_features(stages)`).
- Procesamiento por lotes: acepta una lista de nubes de puntos y devuelve las caracteristicas separadas por nube.
- Tamano de voxel configurable por nube, como flotante unico o como tensor con un valor por nube.
- Entrada multimodal a nivel de sensor: edad del barrido, coordenadas x, y, z e intensidad (0 a 255).
- Uso congelado (linear probing) o con ajuste fino.
- Ejecucion en GPU con bfloat16 y kernels Triton, o en CPU en float32 sin Triton.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Segmentacion semantica de escenas LiDAR: las caracteristicas por punto se pueden congelar y alimentar un cabezal lineal o un decodificador ligero para clasificar cada punto (vehiculo, peaton, via, vegetacion), aprovechando la representacion auto-supervisada sin anotaciones masivas.
- Deteccion 3D de objetos: usar las caracteristicas por voxel de la primera etapa como entrada de un detector 3D, con un coste menor que las caracteristicas por punto y adecuado para pipelines en tiempo real.
- Segmentacion panoptica: combinar caracteristicas de varias etapas para separar instancias y clases semanticas en una sola pasada, gracias a la concatenacion de cinco escalas.
- Preentrenamiento y ajuste fino en dominios propios: partir del codificador y ajustarlo con datos de un sensor o vehiculo concreto, usando el modo de entrenamiento con aleatorizacion de curvas de llenado de espacio.
- Etiquetado asistido y mineria de datos: extraer caracteristicas de grandes volumenes de barridos para agrupar escenas similares, detectar casos raros o preanotar datos antes de la revision humana.
- Despliegue en vehiculo o en el borde: con 42,4M de parametros y soporte de CPU (un barrido de nuScenes en unos 1,5 s con 8 nucleos de Intel Xeon Platinum 8268), es viable en entornos con recursos limitados o sin GPU.
- Evaluacion rapida de representaciones: usar linear probing sobre las caracteristicas por defecto (1.664 canales) para comparar variantes de sensores, voxelizaciones o preprocesados sin reentrenar el codificador.
- Procesamiento por lotes de flotas: agrupar varias nubes en una sola llamada y repartir las caracteristicas por nube, util para el procesamiento offline de datos de flota.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de segmentacion o deteccion comparativas; solo menciona que la evaluacion se realizo mediante linear probing con las caracteristicas de las cinco etapas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 42,4M de parametros en bfloat16 el peso del modelo ronda los 85 MB, por lo que la VRAM necesaria es minima y el cuello de botella es la nube de puntos de entrada y las activaciones.
- GPU recomendadas: el modelo se ha probado en una NVIDIA A100, donde un barrido de nuScenes tarda unos 35 ms. Cualquier GPU NVIDIA con soporte de Triton y bfloat16 deberia funcionar; no se detallan requisitos minimos.
- GPU de consumo: por tamano, cabe holgadamente en tarjetas de consumo como RTX 4090 o RTX 3090, aunque no se confirma en la informacion disponible.
- CPU: soportado en float32 y sin Triton; un barrido de nuScenes tarda unos 1,5 s con 8 nucleos de Intel Xeon Platinum 8268, con resultados equivalentes a la GPU hasta precision bfloat16.
- Opciones de despliegue: carga mediante `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 35 ms por barrido en A100 y 1,5 s en CPU de 8 nucleos; los voxeles mas grandes aumentan el throughput con una perdida menor de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| J3PA-Tiny | 9,8M | Nubes de puntos LiDAR, voxel 4-20 cm | Apache 2.0 | Hugging Face (Zenseact) |
| J3PA-Small | 42,4M | Nubes de puntos LiDAR, voxel 4-20 cm | Apache 2.0 | Hugging Face (Zenseact) |
| J3PA-Large | 134,6M | Nubes de puntos LiDAR, voxel 4-20 cm | Apache 2.0 | Hugging Face (Zenseact) |
| J3PA-1B | 1,01B | Nubes de puntos LiDAR, voxel 4-20 cm | Apache 2.0 | Hugging Face (Zenseact) |

La comparativa con codificadores LiDAR de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de representacion, no generativo: no produce texto, codigo ni respuestas; no admite tool calling ni razonamiento multi-paso.
- Requiere `trust_remote_code=True`: el repositorio incluye codigo y kernels personalizados, lo que implica ejecutar codigo del autor y revisarlo antes de usarlo en produccion.
- Dependencia de GPU NVIDIA y Triton para el maximo rendimiento; en CPU la latencia es de ordenes de magnitud mayor (1,5 s frente a 35 ms por barrido).
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con datos de conduccion, puede heredar sesgos de los sensores, geografias y condiciones climaticas del dataset de preentrenamiento.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las caracteristicas pueden ser poco fiables en dominios alejados de los datos de entrenamiento (sensores distintos, intensidades fuera de 0-255, geometrias atipicas).
- Limitaciones de idioma: no aplica; el modelo no procesa lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE y las dependencias de codigo personalizado.
- Caveats para produccion: la entrada debe respetar el formato exacto (N, 5) con edad, x, y, z e intensidad; las intensidades de sensores en 0-1 deben multiplicarse por 255; la edad es 0 para un unico barrido y debe calcularse correctamente al apilar barridos.
- No se han publicado benchmarks en la informacion disponible, por lo que la idoneidad para una tarea concreta debe validarse con linear probing o ajuste fino sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zenseact/j3pa-small
- Paper: https://arxiv.org/abs/2611.35165
- Codigo: https://github.com/PaulineNasslander/J3PA
- Modelo base: https://huggingface.co/Zenseact/j3pa-1b
- J3PA-Tiny: https://huggingface.co/Zenseact/j3pa-tiny
- J3PA-Large: https://huggingface.co/Zenseact/j3pa-large
