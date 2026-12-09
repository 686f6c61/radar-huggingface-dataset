# shenbax/learn-from-color

## Resumen

Learn from Color, Deploy without it es un modelo de segmentacion de nubes de puntos LiDAR con vocabulario abierto (open-vocabulary) desarrollado por shenbax (K. Shenbagaraj). El modelo resuelve el problema de segmentar escenas LiDAR a partir de consultas de texto arbitrarias, sin depender de categorias cerradas predefinidas. La innovacion central es su estrategia de destilacion: durante el entrenamiento se aprovecha la informacion de color de las camaras calibradas, pero en inferencia el modelo solo necesita el escaneo LiDAR (rango calibrado y reflectividad), de ahi el lema "learn from color, deploy without it".

El modelo es un estudiante congelado (frozen student) que incorpora pesos de Meta DINOv3 y utiliza embeddings de texto de Google SigLIP2 giant-opt patch16-384 para las consultas de lenguaje. Predice mascaras independientes sobre una rejilla angular de 128 x 1.024, permitiendo que las consultas de lenguaje se solapen. Se distribuye como un unico fichero TorchScript (`learn-from-color.pt`) que contiene la red, los parametros y los embeddings de prompt integrados.

Es relevante para el ambito de robotica y conduccion autonoma porque demuestra que es posible obtener segmentacion semantica abierta en LiDAR sin necesidad de sensores de color en el despliegue, reduciendo coste y complejidad del hardware en produccion. El repositorio ocupa 1,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estudiante destilado con backbone DINOv3 y embeddings de texto SigLIP2; prediccion de mascaras sobre rejilla angular 128 x 1.024 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa un unico escaneo calibrado por inferencia) |
| Tipos de cuantizacion | no disponible; ejecucion en BF16 sobre CUDA |
| Idiomas soportados | no disponible (las consultas de texto dependen de SigLIP2) |
| Licencia | other (licencia dinov3, con fichero LICENSE.md) |
| Formato de pesos | TorchScript (`learn-from-color.pt`) |

## Arquitectura y entrenamiento

El modelo es un estudiante congelado que combina un backbone basado en Meta DINOv3 con un modulo de alineamiento texto-imagen derivado de Google SigLIP2 giant-opt patch16-384 (revision `a713301b217d38485fb2204c808367d10bc3cc40`). La entrada es un unico escaneo LiDAR calibrado con informacion de rango y reflectividad, proyectado sobre una rejilla angular de 128 x 1.024. El estudiante produce mascaras independientes por consulta de texto, lo que permite consultas solapadas y segmentacion de multiples objetos simultaneamente.

El entrenamiento sigue un esquema de destilacion desde color: se aprovecha la informacion de camaras calibradas durante la fase de entrenamiento para supervisar al estudiante, que en despliegue solo recibe LiDAR. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El cliente de inferencia descarga los ficheros de SigLIP2 por separado, por lo que el fichero TorchScript no es completamente autonomo en cuanto a dependencias de texto.

## Capacidades

- Segmentacion de nubes de puntos LiDAR con vocabulario abierto: acepta consultas de texto arbitrarias en lugar de un conjunto fijo de clases.
- Prediccion de mascaras independientes y solapables sobre una rejilla angular de 128 x 1.024.
- Uso de rango calibrado y reflectividad como entradas, sin requerir color en inferencia.
- Integracion de embeddings de texto de SigLIP2 para alinear consultas de lenguaje con regiones de la escena.
- Ejecucion en BF16 sobre CUDA mediante TorchScript.
- Capacidad de transferencia entre sensores y formatos de grabacion (evaluada en PandaSet, GOOSE y SemanticPOSS).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling ni agentes.

## Casos de uso

- Segmentacion semantica en conduccion autonoma: el modelo permite consultar objetos concretos ("peaton", "vehiculo", "senal de trafico") sobre escaneos LiDAR en tiempo de ejecucion, sin necesidad de camaras calibradas en el vehiculo desplegado.
- Robotica movil en interiores y exteriores: un robot equipado solo con LiDAR puede segmentar el entorno mediante consultas de texto, lo que simplifica el hardware y reduce costes frente a soluciones que requieren fusion con camaras.
- Anotacion automatica de datasets LiDAR: el modelo puede pre-etiquetar nubes de puntos con vocabulario abierto, acelerando la creacion de datasets de entrenamiento para otros modelos supervisados.
- Transferencia entre sensores: gracias a su evaluacion en PandaSet, GOOSE y SemanticPOSS, es adecuado para desplegar un mismo modelo en flotas con distintos sensores LiDAR, aunque con perdida de rendimiento en layouts no familiares.
- Percepcion en logistica y almacenes: segmentacion de palets, carretillas y personas en escaneos LiDAR para sistemas de seguridad y navegacion.
- Investigacion en open-vocabulary perception: sirve como referencia reproducible para estudiar destilacion desde color a LiDAR y evaluacion de segmentacion abierta en cinco clases compartidas.
- Sistemas de vigilancia perimetral con LiDAR: consultas de texto para detectar intrusiones o vehiculos en escaneos de largo alcance, sin dependencia de iluminacion.

## Benchmarks y rendimiento

Resultados de mIoU bajo el protocolo de evaluacion de cinco clases compartidas del paper:

| Dataset | mIoU (5 clases) |
|---|---|
| PandaSet | 71,30% |
| GOOSE | 55,13% |
| SemanticPOSS | 59,09% |

Pruebas de humo de exportacion (tres formatos de grabacion, tres consultas cada uno):

| Metrica | Valor |
|---|---|
| Diferencia maxima en score sigmoide vs. implementacion de investigacion | 0,0063 |
| Decisiones de umbral modificadas a 0,5 por fotograma | hasta 4 de 393.216 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 1,8 GB, lo que sugiere que el modelo cabe holgadamente en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no especificadas; requiere CUDA y ejecucion en BF16.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio (1,8 GB), aunque no se confirma en la documentacion.
- Opciones de despliegue: TorchScript con CUDA en BF16; el cliente de inferencia descarga los ficheros de SigLIP2 por separado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye comparativas con otras propuestas de segmentacion LiDAR open-vocabulary, por lo que no es posible establecer una tabla comparativa rigurosa sin inventar datos.

## Limitaciones y advertencias

- Los resultados de mIoU (71,30%, 55,13%, 59,09%) corresponden a la evaluacion de cinco clases compartidas y no miden la precision ante consultas arbitrarias.
- Objetos finos, retornos dispersos y layouts de sensor no familiares pueden degradar la calidad de las mascaras.
- El modelo depende de la calibracion del escaneo LiDAR; escaneos mal calibrados o de sensores no vistos en entrenamiento pueden producir errores.
- La licencia es "other" con nombre "dinov3" y fichero LICENSE.md; es imprescindible revisar las condiciones de uso comercial, ya que incorpora pesos de Meta DINOv3 y embeddings de Google SigLIP2 con sus propias licencias.
- El fichero TorchScript no incluye los ficheros de SigLIP2, que el cliente descarga por separado, lo que introduce una dependencia externa y un posible punto de fallo en produccion.
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre datasets de conduccion (PandaSet, GOOSE, SemanticPOSS) es probable que tenga sesgo hacia escenas urbanas y sensores concretos.
- Riesgo de alucinacion: en segmentacion, el equivalente es la generacion de mascaras espurias ante consultas no representadas en el entrenamiento; la model card advierte que las cifras no miden precision arbitraria de prompts.
- No se especifican idiomas soportados para las consultas de texto; la cobertura linguistica dependera de SigLIP2.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shenbax/learn-from-color
- Proyecto y paper: https://k-shenbagaraj.github.io/learn-from-color/
- Grabaciones Ouster: https://k-shenbagaraj.github.io/learn-from-color/data/
- Fichero de licencia: LICENSE.md (referenciado en el repositorio)
