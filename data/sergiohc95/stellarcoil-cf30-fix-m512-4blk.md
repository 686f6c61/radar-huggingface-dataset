# SergioHC95/stellarcoil-cf30-fix-m512-4blk

## Resumen

StellarCoil-CF30-Fix-M512-4blk (`fixed_shape`) es un modelo generador de bobinas para stellarators de fusion, entrenado sobre el conjunto de datos proxima-fusion/coilstellaration (arXiv:2611.12689) y publicado por SergioHC95 bajo licencia Apache 2.0. Su funcion es realizar una generacion de una sola pasada (single-pass) de configuraciones de bobinas en la pista `fixed_shape`, una de las tareas de ingenieria definidas en el benchmark CoilStellaration, orientada a producir geometrias de bobinas fisicamente plausibles y dentro de las restricciones de viabilidad del problema.

Se trata de un modelo pequeno y ligero: una red de 4 bloques con dimension interna `d=512` y 4.342.194 parametros, sin operaciones de cuantizacion ni nodos constantes, exportada en ONNX en precision FP32 pura. El modelo se entreno con destilacion de un profesor exacto de Newton en GPU, usando el 100% del split `train` y un 0% del split `eval`, y se valida sobre el conjunto de evaluacion OOD `constellaration`.

Su relevancia radica en que sustituye un proceso de optimizacion numerica iterativa (resolucion del problema de campo magnético de equilibrio mediante Newton) por una inferencia neuronal de una sola pasada de aproximadamente 0,310 ms en proyeccion, con un rendimiento reportado de 0,7091 de puntuacion media y 0,5580 de factibilidad estricta en el split OOD de 1.000 muestras, superando a la referencia `UP:coillean-l` en +0,46 pp de media y +2,41 pp en Tight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 bloques (`4-block`, `d=512`), salida single-pass; tipo exacto de capa no disponible |
| Parametros totales | 4.342.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (0 Cast, 0 Const, 0 operaciones INT8) |
| Idiomas soportados | no disponibles (modelo de dominio fisico, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 16,57 MiB) |

## Arquitectura y entrenamiento

StellarCoil-CF30-Fix-M512-4blk es una red neuronal de 4 bloques con dimension interna `d=512` y 4.342.194 parametros, disenada para generar de forma directa (single-pass) la pista `fixed_shape` del benchmark CoilStellaration. La arquitectura opera como un generador determinista en una sola pasada, sin bucle iterativo de optimizacion, y el artefacto se distribuye en formato ONNX en FP32 puro, sin operaciones de casting, nodos constantes ni cuantizacion INT8.

El entrenamiento se realizo mediante destilacion desde un profesor exacto de Newton ejecutado en GPU. El procedimiento sigue una higiene estricta de evaluacion (`no_eval_training = True`): se uso el 100% del split `train` del dataset proxima-fusion/coilstellaration y un 0% del split `eval`. El modelo reporta mejoras sobre la referencia `UP:coillean-l@a102aebf` en el split OOD `constellaration` (+0,46 pp en la media y +2,41 pp en Tight), con un tiempo de aproximadamente 0,310 ms en proyeccion (factor 2T = 0,880x frente a esa referencia).

## Capacidades

- Generacion single-pass de configuraciones de bobinas para stellarators en la pista `fixed_shape`.
- Produccion de soluciones con criterios de factibilidad estricta y puntuaciones de viavilidad y optimalidad segun `metrics_utils_v2` oficial de DESC.
- Inferencia determinista sin proceso iterativo de optimizacion, con un tiempo reportado de aproximadamente 0,310 ms por muestra en proyeccion.
- Ejecucion en precision FP32 pura, compatible con formatos ONNX.
- Capacidad de generalizacion OOD sobre el conjunto `constellaration` reportada con n=1.000 muestras.
- No dispone de capacidades de lenguaje natural, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Generacion rapida de candidatos de bobinas en pipelines de optimizacion de stellarators: el modelo produce una configuracion completa en una sola pasada (aproximadamente 0,310 ms), lo que permite explorar miles de candidatos por segundo como inicializacion para un refinamiento numerico posterior.
- Filtrado previo a la resolucion completa de Newton: se usa como generador de semillas y se seleccionan las muestras con mayor puntuacion de factibilidad estricta antes de ejecutar el solver exacto, reduciendo el coste computacional del pipeline.
- Sustituto neuronal (surrogate) en estudios comparativos de diseno de bobinas: permite estimar rapidamente la calidad de una configuracion `fixed_shape` sin resolver el equilibrio magnetico en cada iteracion.
- Generacion de conjuntos sinteticos de bobinas para aumento de datos: al ser un generador entrenado sobre el dataset `coilstellaration`, se puede usar para ampliar la cobertura del espacio de diseno en tareas de entrenamiento de otros modelos.
- Integracion en entornos de ejecucion ONNX en produccion de investigacion: el modelo se exporta en ONNX FP32 sin operaciones de cuantizacion, lo que facilita el despliegue en runtimes ONNX Runtime en CPU o GPU con un comportamiento reproducible.
- Validacion de metodologias de destilacion de profesores numericos: sirve como referencia para comparar enfoques de destilacion de solvers exactos (Newton en GPU) a modelos pequenos de 4,34M de parametros en tareas de fisica aplicada.
- Pruebas de factibilidad de diseno en entornos donde el solver exacto no esta disponible: dado su reducido tamano (16,57 MiB), puede ejecutarse en dispositivos con recursos muy limitados.

## Benchmarks y rendimiento

| Split / pista | Factibilidad estricta | Puntuacion media | Tiempo/proyeccion |
| --- | ---: | ---: | --- |
| `fixed_shape` (OOD `constellaration`, n=1.000) | 0,5580 | 0,7091 | ~0,310 ms proy. HF (`2T 0,880x` vs `UP:coillean-l`) |
| `fixed_shape` (100%-HF, n=1.000) | 0,9650 | 0,9971 | +5,00 pp overall / +11,38 pp Tight vs `UP:coillean-l` |

Los datos proceden de la verificacion pre-evaluacion del autor usando `metrics_utils_v2` oficial de DESC en plataforma nativa x86_64. No hay mas resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) disponibles en la informacion proporcionada, al no ser aplicables a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `model.onnx` ocupa 16,57 MiB en FP32, por lo que el modelo cabe en cualquier GPU consumer, incluidas integradas; el consumo de memoria sera inferior a 1 GB incluso con buffers de ejecucion.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime, desde NVIDIA RTX 4090, A100 o H100 hasta GPUs de gama baja; el rendimiento reportado de aproximadamente 0,310 ms corresponde a proyeccion en hardware tipo HF y no se especifica modelo concreto.
- Compatibilidad con GPU consumer: si cabe en cualquier GPU consumer actual y en CPUs x86_64 con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), servidores de inferencia compatibles con ONNX; no se reportan soportes para vLLM, llama.cpp, Ollama o TGI al no ser un modelo de lenguaje.
- Latencia y throughput estimados: aproximadamente 0,310 ms por inferencia en proyeccion segun el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (OOD `constellaration`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StellarCoil-CF30-Fix-M512-4blk (`fixed_shape`) | 4.342.194 | no disponible | Media 0,7091; Factibilidad 0,5580; 2T 0,880x | Apache 2.0 | ONNX en Hugging Face |
| `UP:coillean-l@a102aebf` | no disponible | no disponible | Referencia superada en -0,46 pp media y -2,41 pp Tight | no disponible | no disponible en la informacion |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse exclusivamente con el split `train` del dataset `coilstellaration`, puede verse afectado por los sesgos de distribucion de ese conjunto, incluida la cobertura limitada de la pista `fixed_shape`.
- Riesgo de alucinacion o de salida fisicamente invalida: al ser un generador neuronal que sustituye a un solver exacto, puede producir configuraciones que no cumplan las restricciones fisicas; la factibilidad estricta reportada es de 0,5580 en OOD, es decir, cerca del 44% de las muestras no son estrictamente factibles.
- Limitaciones de contexto o idioma: no aplica como modelo de lenguaje; no se reportan capacidades multilingues ni de contexto textual.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, con obligacion de mantener avisos de licencia y de patente; el dataset de entrenamiento `proxima-fusion/coilstellaration` puede tener condiciones propias que no se detallan en la informacion disponible.
- Caveat de entrenamiento: el modelo declara `no_eval_training = True`, por lo que el rendimiento en el split `eval` oficial no se ha medido con exposicion controlada; las cifras 100%-HF (0,9971) reflejan entrenamiento sobre el conjunto completo y no deben interpretarse como rendimiento fuera de distribucion.
- Numero de descargas y likes cero en el momento de la consulta; no existe validacion externa independiente del autor.
- No se especifica la arquitectura exacta (tipo de capas), la funcion de perdida implementada en el estudiante ni el coste del refinamiento posterior, por lo que la integracion en produccion requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-cf30-fix-m512-4blk
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Paper de referencia: Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation* (arXiv:2611.12689), https://arxiv.org/abs/2611.12689
