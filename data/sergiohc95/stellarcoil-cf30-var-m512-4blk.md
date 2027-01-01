# SergioHC95/stellarcoil-cf30-var-m512-4blk

## Resumen

StellarCoil-CF30-Var-M512-4blk es un modelo generador de bobinas (coilsets) para reactores de fusion de tipo stellarator, publicado por SergioHC95 en Hugging Face bajo licencia Apache 2.0. Se distribuye como un unico fichero `model.onnx` de 16,57 MiB en FP32 puro, sin operaciones de cuantizacion INT8 ni nodos Constant, con 4.342.194 parametros. No es un modelo de lenguaje: es un generador especifico de dominio fisico que produce configuraciones de bobinas a partir de dos pistas de entrada (`fixed_shape` y `variable_shape`).

El modelo resuelve el problema de la generacion automatica de coilsets para stellarators, una tarea de diseno inverso magnetico computacionalmente costosa que tradicionalmente requiere optimizacion iterativa. El autor lo evalua frente a la linea base `UP:coillean-l@a102aebf` sobre el conjunto OOD `constellaration` (n=1.000), donde obtiene una puntuacion media de 0,7368 con una viabilidad estricta del 58,60 %, y sobre `100%-HF` (n=1.000), con 0,9855 de media y 91,80 % de viabilidad estricta.

La relevancia actual radica en su eficiencia: segun la model card, el tiempo de inferencia proyectado en HF es de aproximadamente 0,308 ms por muestra (2T = 0,905x frente a la linea base), lo que permite explorar grandes espacios de diseno a coste muy bajo. El entrenamiento se realizo exclusivamente sobre el split `train` de `proxima-fusion/coilstellaration`, sin exposicion al conjunto `eval` oficial (higiene `no_eval_training`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 bloques (4blk), dimension d=512, dos pistas (`fixed_shape`, `variable_shape`), generador single-pass |
| Parametros totales | 4.342.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 sin cuantizacion (0 operaciones INT8, 0 nodos Cast, 0 nodos Constant) |
| Idiomas soportados | no disponible (modelo de dominio fisico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 16,57 MiB, prefijo SHA-256 `a738c0c5`) |
| Tracks de entrada | `fixed_shape`, `variable_shape` |
| Dataset de entrenamiento | `proxima-fusion/coilstellaration` (split `train`, 100 %) |
| Splits excluidos | `eval` (0 % de exposicion) |
| Pipeline HF | no disponible |

## Arquitectura y entrenamiento

La model card describe una arquitectura "4-block `d=512` two-track (`fixed_shape, variable_shape`) single-pass generator" con 4.342.194 parametros, equivalente en numero entre el recuento oficial y el recursivo ("official == recursive"). No se especifica el tipo de bloque (transformer, MLP residual, etc.), ni la funcion de perdida, ni si se emplearon tecnicas como RLHF o DPO; esto ultimo es propio de modelos de lenguaje y no aparece en la informacion disponible. El grafo ONNX no contiene operaciones `Cast` ni nodos `Constant`, lo que implica pesos embebidos como inicializadores y un grafico sin cuantizacion entera.

El entrenamiento se realizo sobre el 100 % del split `train` del dataset `proxima-fusion/coilstellaration`, con `no_eval_training = True` (cero exposicion al split `eval` oficial). El dataset y el benchmark asociado provienen del trabajo de Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation* (arXiv:2611.12689). No se indican en la informacion disponible el numero de tokens o muestras de entrenamiento, la composicion exacta del dataset, el regimen o hiperparametros de entrenamiento, ni la existencia de aumentos de datos.

## Capacidades

- Generacion de configuraciones de bobinas magneticas para stellarators en una sola pasada (`single-pass`), sin optimizacion iterativa.
- Soporte de dos pistas de entrada: `fixed_shape` (geometria fija) y `variable_shape` (geometria variable).
- Evaluacion oficial con `metrics_utils_v2` de la competicion DESC, con medidas de viabilidad estricta y puntuacion media.
- Inferencia nativa en `x86_64` mediante ONNX Runtime.
- Adecuado para generacion en lote de gran volumen por su bajo coste por muestra (proyectado ~0,308 ms en HF).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues, por ser un modelo de dominio fisico.

## Casos de uso

- Generacion masiva de coilsets candidatos para stellarators: el modelo produce configuraciones en una sola pasada a ~0,308 ms por muestra, por lo que puede generar decenas de miles de candidatos para un screening inicial antes de refinar con optimizacion magnetica clasica.
- Busqueda de diseno en geometria variable (`variable_shape`): util para explorar familias de stellarators donde la forma de la superficie plasma no esta prefijada, evaluando viabilidad estricta y puntuacion media sobre el conjunto de metricas oficiales.
- Inicializacion de optimizadores de diseno inverso: las salidas del modelo sirven como punto de partida (warm start) para posedores de optimizacion que de otro modo parten de configuraciones aleatorias, reduciendo iteraciones.
- Screening de viabilidad de ingenieria: con el 91,80 % de viabilidad estricta en `100%-HF` (n=1.000), el modelo filtra rapidamente candidatos que cumplen restricciones de viabilidad estricta de la metrica oficial antes de pasar a simulacion fisica costosa.
- Integracion en pipelines de investigacion en fusion por confinamiento magnetico: al distribuirse como un unico fichero ONNX de 16,57 MiB en FP32, se puede desplegar en nodos `x86_64` sin GPU y con dependencias minimas.
- Generacion de conjuntos de datos sinteticos etiquetados: las salidas del modelo, junto con las metricas oficiales `metrics_utils_v2`, se pueden usar para construir datasets de entrenamiento para modelos mas grandes o para entrenar predictores de rendimiento.
- Evaluacion comparativa de diseno de stellarators: como linea base reproducible, permite comparar metodologias de generacion frente a `UP:coillean-l@a102aebf` bajo las mismas metricas (`constellaration` OOD y `100%-HF`).

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion oficial DESC `metrics_utils_v2`, nativo `x86_64`):

| Split / Track | Viabilidad estricta | Puntuacion media | Tiempo nativo `x86_64` / proyectado HF |
|---|---:|---:|---|
| `variable_shape` (OOD `constellaration`, n=1.000) | 0,5860 | 0,7368 | ~0,308 ms proyectado HF; 2T = 0,905x frente a `UP:coillean-l` |
| `variable_shape` (`100%-HF`, n=1.000) | 0,9180 | 0,9855 | +0,40 / +0,38 pp frente a `UP:coillean-l` |

En el conjunto OOD `constellaration`, el modelo supera a `UP:coillean-l@a102aebf` en +0,33 pp en la media; en `100%-HF`, la mejora es de +0,40 pp y +0,38 pp (dos metricas). La comparacion de velocidad indica 2T = 0,905x respecto a la linea base. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo que es coherente con el dominio del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero ONNX pesa 16,57 MiB en FP32, por lo que el peso de los parametros (~4,34 M) es del orden de decenas de MB de memoria, despreciable frente a modelos de lenguaje. El consumo real dependera del framework (ONNX Runtime) y del tamano de lote.
- GPU recomendadas: no se especifica ninguna; la model card reporta evaluacion "Native `x86_64`", lo que sugiere ejecucion en CPU como modo principal. Cualquier GPU moderna (por ejemplo, RTX 4090, A100, H100) seria suficiente en terminos de memoria si se emplea ONNX Runtime con proveedor CUDA, pero no hay datos publicados de latencia en GPU.
- Cabe en GPU de consumo: si, dado el tamano del fichero (16,57 MiB) y el numero de parametros (4,34 M); no obstante, la informacion disponible no lo confirma con mediciones.
- Opciones de despliegue: ONNX Runtime es la via natural dado el formato; no se han publicado instrucciones para vLLM, llama.cpp, Ollama ni TGI, y estos ultimos estan orientados a modelos de lenguaje y no aplican a un generador de coilsets.
- Latencia y throughput estimados: ~0,308 ms por muestra proyectado en HF, 2T = 0,905x frente a `UP:coillean-l@a102aebf`; no se publica throughput agregado ni latencias por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Resultado OOD `variable_shape` (media / viabilidad) | Resultado `100%-HF` (media / viabilidad) |
|---|---:|---|---|---:|---:|
| StellarCoil-CF30-Var-M512-4blk | 4,34 M | no disponible | Apache 2.0 | 0,7368 / 0,5860 | 0,9855 / 0,9180 |
| `UP:coillean-l@a102aebf` | no disponible | no disponible | no disponible | inferior en +0,33 pp de media | inferior en +0,40 / +0,38 pp |
| Otras variantes de la familia StellarCoil | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card cita como unica referencia comparativa `UP:coillean-l@a102aebf`. No se dispone de datos de otros modelos de generacion de coilsets en la informacion proporcionada.

## Limitaciones y advertencias

- Desequilibrio entre entornos: la viabilidad estricta cae del 91,80 % en `100%-HF` al 58,60 % en OOD `constellaration` (n=1.000); el rendimiento fuera de la distribucion de entrenamiento es notablemente inferior.
- Glosario de metricas no explicito: la model card cita "+0,40 / +0,38 pp" sin detallar a que dos metricas corresponde cada cifra.
- No hay datos de benchmarks fuera de `metrics_utils_v2` (DESC), ni evaluaciones independientes.
- Sin informacion sobre sesgos: al tratarse de un generador fisico, no aplican sesgos sociales habituales, pero no se documenta el sesgo de distribucion del dataset `proxima-fusion/coilstellaration`.
- Riesgo de salidas fisicamente invalidas: al ser un generador single-pass sin optimizacion, una fraccion no despreciable de salidas no cumple los criterios de viabilidad estricta (41,40 % en OOD).
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de licencia y atribucion; el dataset de origen podria tener sus propias condiciones que no se detallan en la informacion disponible.
- Entrenamiento con `no_eval_training = True`: el modelo no vio el split `eval`, lo que es una garantia de higiene, pero implica que no se ha ajustado contra el conjunto de evaluacion oficial; las cifras reportadas son honestas pero no optimizadas para esa metrica.
- Ausencia de informacion sobre el pipeline HF, numero de descargas (0) y likes (0): el modelo es muy reciente (creado y actualizado el 2027-01-01), por lo que no hay validacion de la comunidad.
- Uso en produccion: requiere verificar la version de ONNX Runtime y el soporte de las operaciones del grafo; no se documenta el esquema de entrada/salida (tense nombres, formas y rangos) en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-cf30-var-m512-4blk
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Paper citado: Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation*, arXiv:2611.12689 (https://arxiv.org/abs/2611.12689)
- Repositorio de codigo, demos y blog del modelo: no disponibles en la informacion proporcionada.
