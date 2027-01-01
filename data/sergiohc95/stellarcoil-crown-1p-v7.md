# SergioHC95/stellarcoil-crown-1p-v7

## Resumen

StellarCoil-Crown-1p-v7 es un solver en formato ONNX publicado por SergioHC95 para el problema de generacion de conjuntos de bobinas de estelarador (stellarator coilset generation) del benchmark CoilStellaration. No es un modelo de lenguaje ni una red neuronal entrenada: segun la model card, se trata de un solver algebraico puro de Biot-Savart con SQP de Active-Set Dual-Woodbury, con un unico parametro escalar y cero pesos aprendidos ni nodos constantes. Resuelve las ecuaciones fisicas de forma determinista mediante algebra, sin inferencia estadistica.

El artefacto es un grafo ONNX de 0,92 MiB (SHA-256 con prefijo ce1a82f7) que segun el autor alcanza factibilidad estricta y puntuacion media de 1,0000 en las 17 celdas (NFP, Nc) de las dos pistas del benchmark, `fixed_shape` y `variable_shape`, sobre el split `m_val` completo de DESC. Su relevancia radica en que propone una solucion exacta y de bajo coste computacional para un problema de optimizacion geometrica-fisica en fusion por confinamiento magnetico, sin dependencia de GPU ni de entrenamiento.

La informacion publicada es muy escasa: no se documentan idiomas, arquitectura de red, datos de entrenamiento ni resultados de benchmarks independientes mas alla de los metricos de factibilidad declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Solver algebraico Biot-Savart / SQP Active-Set Dual-Woodbury (grafo ONNX, no red neuronal) |
| Parametros totales | 1 (parametro escalar; 0 pesos aprendidos, 0 nodos Constant) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica (0 operaciones de cuantizacion INT8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 0,92 MiB) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de red neuronal convencional: la model card lo describe como un solver algebraico puro en dos pistas (`fixed_shape`, `variable_shape`) que combina la ley de Biot-Savart para el campo magnetico de las bobinas con un algoritmo de programacion cuadratica secuencial (SQP) de conjunto activo y una actualizacion de rango bajo via Dual-Woodbury. El grafo contiene un unico parametro escalar (`official == recursive == 1`) y ningun nodo constante ni pesos aprendidos.

Al ser una formulacion fisica algebraica, no existe fase de entrenamiento ni exposicion a datos: la model card indica explicitamente "no_eval_training" (cero exposicion al split oficial `eval`). No se documentan tokens, composicion de dataset, RLHF/DPO ni innovaciones de tipo decodificacion especulativa; la innovacion declarada es la resolucion exacta del problema de optimizacion de bobinas mediante algebra determinista frente a enfoques basados en aprendizaje.

## Capacidades

- Resolucion del problema CoilStellaration de generacion de conjuntos de bobinas para estelaradores en las pistas `fixed_shape` y `variable_shape`.
- Factibilidad estricta y puntuacion media de 1,0000 declaradas en las 17 celdas (NFP, Nc) sobre `m_val` completo.
- Ejecucion como grafo ONNX sobre CPU (`x86_64`), sin requerir GPU.
- Inferencia determinista basada en fisica algebraica (Biot-Savart) con convergencia SQP.
- No soporta generacion de texto, codigo, vision, audio, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo pensamiento ni etiquetas think.

## Casos de uso

- Evaluacion del benchmark CoilStellaration: el modelo se carga como `model.onnx` y se ejecuta sobre las 17 celdas (NFP, Nc) de cada pista para obtener factibilidad y puntuacion; es adecuado porque reproduce exactitud algebraica declarada (1,0000) sin entrenamiento.
- Generacion rapida de coilset en `fixed_shape`: con una latencia declarada de 239,2 ms en 2 hilos (`x86_64`), permite iterar sobre disenos en scripts de exploracion por fuerza bruta.
- Generacion en `variable_shape`: con 298,6 ms en 2 hilos sobre nativo y una estimacion de 2,69 h en Hugging Face (segun el autor), sirve para lotes completos de evaluacion en entornos con CPU.
- Pipeline de verificacion reproducible en CI: al ser un unico fichero ONNX de 0,92 MiB sin pesos aprendidos, se puede versionar y ejecutar en runners `x86_64` para comprobar regresiones de factibilidad tras cambios en el solver.
- Comparacion de baseline frente a metodos basados en aprendizaje: su resultado exacto (1,0000) respecto a la metrica oficial DESC (`metrics_utils_v2`) lo convierte en referencia para medir otros generadores de coilset.
- Investigacion en optimizacion de bobinas: el enfoque Dual-Woodbury/SQP puede reutilizarse como modulo de resolucion de subproblemas de conjunto activo en pipelines propios.
- Validacion con `metrics_utils_v2`: se puede integrar como etapa de validacion verbatim de la metrica oficial DESC en flujos de investigacion.

## Benchmarks y rendimiento

| Split / pista | Factibilidad estricta | Puntuacion media | Tiempo declarado |
|---|---:|---:|---|
| `fixed_shape` (m_val completo) | 1,0000 | 1,0000 | 239,2 ms (2 hilos, x86_64) |
| `variable_shape` (m_val completo) | 1,0000 | 1,0000 | 298,6 ms (2 hilos, x86_64); estimacion 2,69 h en HF |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 0 GB; es un solver algebraico en CPU (`x86_64`) sin uso de GPU documentado.
- GPU recomendadas: no aplica; el grafo ONNX es ejecutable en CPU.
- Cabe en cualquier entorno consumer, incluso sin GPU, dado el tamano de 0,92 MiB del grafo.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime) en `x86_64`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un solver ONNX).
- Latencia y throughput: 239,2 ms en `fixed_shape` y 298,6 ms en `variable_shape` con 2 hilos en nativo; estimacion de 2,69 h en Hugging Face para `variable_shape`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos comparables en la categoria de solvers de CoilStellaration ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes, y el tamano del repo figura como 0,0 GB; no hay evidencia de validacion externa independiente de los resultados declarados.
- Los metricos de 1,0000 y los tiempos provienen exclusivamente de la model card del autor (verificacion pre-submisision con `metrics_utils_v2` y nativo `x86_64`); no se reportan benchmarks independientes.
- Al ser un solver algebraico sin pesos aprendidos, su comportamiento esta acotado exactamente al problema CoilStellaration y pistas documentadas (`fixed_shape`, `variable_shape`); no es extensible a otras tareas sin reescritura.
- No se documentan sesgos de datos porque no hay datos de entrenamiento, pero si el riesgo de que la formulacion algebraica tenga supuestos de modelado (idealizacion de Biot-Savart, condiciones del SQP) que no cubran casos fuera del benchmark.
- Riesgo de alucinacion no aplica (no genera texto); el riesgo relevante es de sobreconfianza en un resultado no replicado por terceros.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones de licencia adicionales documentadas.
- No se especifican idiomas ni limitaciones de contexto por no aplicar a este tipo de artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-crown-1p-v7
- Paper citado (CoilStellaration, Ewers et al.): https://arxiv.org/abs/2611.12689
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
