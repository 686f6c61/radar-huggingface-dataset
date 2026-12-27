# niketh-keshavan/pion-2

## Resumen

Pion-2 (pronunciado "py-on") es un derivado de `thinkingmachines/Inkling-2-Mini` especializado en Python 3.11+ y en entornos cientificos y Jupyter, desarrollado por el usuario de Hugging Face `niketh-keshavan`. Se trata de un modelo de solo texto, con la torre de vision eliminada, podado a nivel de mezcla de expertos (MoE) y cuantizado en formato GGUF para ejecutarse en 10 GB de memoria o menos mediante `llama.cpp` estandar en Apple Silicon y GPU de consumo.

El modelo parte de una arquitectura de transformer con bucles: 24 capas fisicas en las que las capas 6 a 17 se ejecutan tres veces, lo que da 48 capas logicas. Sobre esa base, el autor elimina 48 de los 128 expertos enrutados (un 37,5 % de reduccion), reduciendo el total de parametros de 26,4 B a 17,2 B manteniendo 3,4 B activos. La poda se guia por el perfilado de la masa de enrutamiento en los tres pasos del bucle sobre 151 000 tokens de codigo Python cientifico y moderno.

Es relevante porque demuestra un flujo completo de compresion orientada a dominio (perfilado de router, poda de expertos, curacion con destilacion KL y perdida de entropia cruzada, cuantizacion con `imatrix` sensible al bucle y decodificacion especulativa nativa con DSpark) que permite pasar de unos 20 GB en NVFP4/MXFP8 a menos de 9,5 GB con una precision efectiva de 3,9-4,0 bpw, apto para portatiles y equipos de escritorio con GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (`inkling2_loop`): 24 capas fisicas, capas 6-17 repetidas 3 veces (48 capas logicas) |
| Parametros totales | ~17,2 B (base sin podar: 26,4 B) |
| Parametros activos | 3,4 B (top-8 de 80 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con `imatrix` sensible al bucle y sonda ΔKL (`--dkl-probe`); precision efectiva ~3,9-4,0 bpw; borrador DSpark en Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible en la model card; orientado a Python cientifico en ingles, con degradacion esperada en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`pion-2.gguf`, `pion-2-dspark-Q8_0.gguf`) mas `pion-2-python.imatrix` para recuantizacion |

## Arquitectura y entrenamiento

Pion-2 hereda de Inkling-2-Mini una arquitectura MoE con capas en bucle: 24 capas fisicas, de las cuales las capas 6 a 17 se ejecutan tres veces, lo que da 48 capas logicas y un nucleo de razonamiento iterativo. El modelo original tenia 128 expertos enrutados con top-8 activo y un total de 26,4 B de parametros; Pion-2 mantiene 80 expertos enrutados con top-8 activo (3,4 B activos) y elimina la torre de vision (`visual.*`) para liberar presupuesto de memoria hacia contexto de codigo y mayor precision de cuantizacion.

La poda se guio perfilando la masa de activacion del router a traves de los tres pasos del bucle en las 12 capas intermedias (6-17) sobre 151 000 tokens de Python cientifico/Jupyter y Python 3.11+ moderno. Conservar los 80 expertos principales preservo el 91,48 % de la masa de enrutamiento global en Python/Jupyter (92,51 % en el nucleo con bucle 3x) con solo +0,043 de perplejidad en evaluacion zero-shot antes de la curacion. La recuperacion de capacidad se hizo con LoRA por experto, LoRA de atencion y calibracion del router, entrenados con un 70 % de destilacion KL top-32 desde el profesor de 128 expertos y un 30 % de entropia cruzada sobre respuestas verificadas de Python/Jupyter. Los datos de calibracion y curacion provienen de splits publicos disjuntos, ponderados al 60 % en Python cientifico/Jupyter y al 40 % en Python 3.11+ moderno, incluyendo `bigcode/self-oss-instruct-sc2-exec-filter-50k` y `m-a-p/CodeFeedback-Filtered-Instruction`.

La cuantizacion emplea `llama.cpp` con una matriz de importancia (`imatrix`) calibrada sobre un corpus de 7,5 MiB de Python/Jupyter y una sonda de sensibilidad ΔKL que degrada una proyeccion cada vez, asignando automaticamente mas bits a las capas con bucle 3x y a las proyecciones sensibles. Ademas, se publica un borrador de decodificacion especulativa DSpark (`pion-2-dspark-Q8_0.gguf`, 386 MB) compatible con `llama-server`.

## Capacidades

- Generacion de texto y codigo especializada en Python 3.11+ con tipado moderno (`dataclasses`, `typing`) y librerias cientificas: `numpy`, `scipy`, `matplotlib`, `pandas`, `sympy`, `pytest`, `h5py`.
- Generacion de cuadernos y flujos Jupyter para computo cientifico interactivo.
- Razonamiento iterativo dentro del bucle de capas, orientado a tareas de depuracion y refactorizacion multiturno (el corpus de curacion incluye datos de depuracion).
- Decodificacion especulativa nativa con el borrador DSpark, pensada para acelerar la generacion estructurada de Python/Jupyter en `llama-server`.
- Ejecucion en inferencia local con `llama.cpp` en menos de 10 GB de memoria objetivo.
- Capacidades multilingues: no garantizadas; la model card advierte de degradacion fuera del ingles.
- Vision: eliminada deliberadamente (entrada solo texto).
- Tool calling / function calling y soporte de agentes: no documentados en la informacion disponible.

## Casos de uso

- Asistente en cuadernos Jupyter: autocompletado y generacion de celdas para analisis de datos con `pandas`, `numpy`, `scipy` y `matplotlib`, aprovechando la curacion especifica en Python cientifico y la ejecucion local en menos de 10 GB.
- Refactorizacion y depuracion de codigo Python 3.11+: reescritura de funciones con tipado moderno y correccion de errores en conversaciones multiturno, con un costo de memoria compatible con portatiles Apple Silicon.
- Generacion de pruebas unitarias con `pytest`: creacion de casos de prueba a partir de funciones existentes dentro de un flujo de integracion continua local, con la decodificacion especulativa DSpark reduciendo la latencia en salidas estructuradas.
- Computo simbolico y prototipado matematico: generacion de scripts con `sympy` para derivacion simbolica, resolucion de ecuaciones o conversion de expresiones en un entorno de notebook.
- Aplicaciones educativas de programacion cientifica: asistente offline en el aula o laboratorio que explica codigo de analisis de datos y propone ejemplos ejecutables sin depender de servicios en la nube.
- Experimentos reproducibles en investigacion: generacion de scripts y notebooks con lectura de ficheros HDF5 (`h5py`) y resultados reproducibles ejecutados en un equipo con una GPU RTX 4090 o superior.
- Herramientas de linea de comandos locales: integracion mediante `llama-server` en utilidades de desarrollo que sugieren parches o funciones para proyectos de Python cientifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas internas del proceso de poda: 91,48 % de masa de enrutamiento preservada en Python/Jupyter (92,51 % en el nucleo de 3x bucle) y un incremento de perplejidad zero-shot de +0,043 antes de la curacion. No hay datos de MMLU, HumanEval, GSM8K ni de perplejidad final tras la curacion.

## Requisitos de hardware

- VRAM estimada: 10 GB o menos en total; el GGUF principal ocupa como maximo 9,5 GB y el borrador DSpark Q8_0 anade 386 MB (216 MB en Q4_K_M).
- GPU recomendadas: no especificadas por el autor; por presupuesto de memoria serian adecuadas tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A10) y Apple Silicon con memoria unificada de 16 GB o mas.
- Memoria de GPU de consumo: disenado explicitamente para "consumer GPUs" y Apple Silicon con Metal; no requiere GPU de centro de datos.
- Integracion con Apple Metal: la cuantizacion busca una descompresion mas rapida en Metal al pasar de 2,3 bpw a 3,9-4,0 bpw dentro del mismo presupuesto de 9,5 GB.
- Opciones de despliegue: `llama.cpp` y `llama-server` (soporte nativo del modelo y del borrador DSpark). No se documentan despliegues con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; el autor solo indica que la decodificacion especulativa DSpark "acelera" la generacion estructurada, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Estado en la informacion |
|---|---|---|---|---|---|
| Pion-2 | ~17,2 B totales / 3,4 B activos (MoE, 80 expertos) | no disponible | Python 3.11+ y Jupyter cientifico, sin vision | Apache 2.0 | GGUF <= 9,5 GB con borrador DSpark |
| Inkling-2-Mini (base) | 26,4 B totales / 3,4 B activos (MoE, 128 expertos) | no disponible | Texto + vision, proposito general | Apache 2.0 | NVFP4/MXFP8 (~20 GB) y borrador `mtp.safetensors` (607 MB) |
| Inkling-2-Mini podado sin curacion | ~17,2 B | no disponible | Igual que el base | Apache 2.0 | No publicado como artefacto independiente |

La unica alternativa directamente documentada es el modelo base `thinkingmachines/Inkling-2-Mini`: Pion-2 reduce un 34,8 % de parametros totales, elimina la modalidad de vision y sacrifica cobertura multilingue y de escritura creativa a cambio de un presupuesto de cuantizacion casi duplicado (de 2,3 bpw a 3,9-4,0 bpw) a igualdad de memoria. Para modelos comparables de otros autores (CodeLlama, DeepSeek-Coder, Qwen2.5-Coder) no hay datos disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion de dominio: la eliminacion de 48 de 128 expertos optimiza para Python cientifico/Jupyter en ingles y codigo general; lenguajes no ingleses, escritura creativa y conocimiento general sufren degradacion mayor que el modelo base.
- Solo texto: no admite entradas de imagen; la torre de vision fue eliminada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o benchmarks de alucinacion; el uso en produccion de codigo deberia verificar los resultados con ejecucion y pruebas unitarias.
- Idioma: la model card no aclara los idiomas soportados y advierte explicitamente de la degradacion en idiomas distintos del ingles.
- Calibracion de cuantizacion dependiente de dominio: el `imatrix` se calibro con un corpus de 7,5 MiB de Python/Jupyter; recuantizar con otros datos puede alterar el equilibrio de precision entre capas.
- Uso comercial: permitido bajo Apache 2.0, con atribucion a Thinking Machines Lab, Inc. como autor del modelo base.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validacion independiente.
- Longitud de contexto y soporte de tool calling no documentados, lo que impide usarlo con garantias en flujos de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niketh-keshavan/pion-2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de curacion: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset de curacion: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
