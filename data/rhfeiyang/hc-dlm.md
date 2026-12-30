# rhfeiyang/HC-DLM

## Resumen

HC-DLM (Hierarchical Continuous Diffusion Language Models) es una familia de modelos de lenguaje basados en difusion continua con guiado discreto de tokens, propuesta por Hui Ren, Zihan Li, Chang Liu, Huidong Liu y Alexander Schwing. El modelo combina un difusion latente continuo con una lectura de tokens en cada paso de muestreo: un latente compartido planifica conjuntamente todos los tokens y, en cada paso de denoising, los tokens se extraen del latente y condicionan su siguiente actualizacion. Esta formulacion se aleja de las familias de difusion discreta pura (donde los tokens tienen cadena de transicion propia) y de la difusion continua clasica (donde los tokens solo se decodifican en t = 0).

El repositorio publica cuatro checkpoints especializados: `lm1b` (modelado de lenguaje incondicional sobre LM1B con 128 tokens y tokenizador Qwen3, 110M parametros en tiempo de muestreo), `owt` (OpenWebText incondicional con 1024 tokens y tokenizador GPT-2, 125M parametros), `sudoku` (6M parametros) y `cd5` (Countdown con 5 numeros, 6M parametros). La relevancia actual reside en que explorar alternativas a la generacion autorregresiva token a token es una linea activa de investigacion para reducir la latencia de decodificacion y habilitar planificacion global de la secuencia.

El repositorio ocupa 1,7 GB e incluye los pesos en formato safetensors (con pesos EMA), datos de entrenamiento y de evaluacion, y scripts de muestreo. La distribucion se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion continua latente con guiado discreto de tokens (modelo de difusion, no autorregresivo) |
| Parametros totales | 110M (`lm1b`), 125M (`owt`), 6M (`sudoku`), 6M (`cd5`), segun el checkpoint |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 128 tokens (`lm1b`); 1.024 tokens (`owt`); no disponible para `sudoku` y `cd5` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos EMA), en `checkpoints/<task>/model.safetensors` |

## Arquitectura y entrenamiento

HC-DLM auna un difusion latente continuo con una lectura discreta de tokens en cada paso de muestreo. Un latente compartido planifica todos los tokens de forma conjunta; en cada paso, los tokens se leen del latente ruidoso `x_t` y condicionan la actualizacion `p_phi(x_{t-1} | x_t, k_t)`. A diferencia de la difusion discreta pura y de la difusion discreta aumentada (CADD, CCDD), los tokens no mantienen una cadena de transicion propia: se extraen del latente en cada paso. El ejemplo incluido en la model card muestra una generacion simulada de la frase "Fly to Los York" en los pasos iniciales que converge a "Fly to New York" tras sucesivos pasos de denoising.

Los datos de entrenamiento declarados son `dvruette/lm1b` (LM1B) y `Skylion007/openwebtext` (OpenWebText). Para Sudoku se dispone de 1,8M de puzles de entrenamiento y dos conjuntos de test (easy y hard, 99.999 puzles cada uno); los puzles dificiles provienen del dataset de Radcliffe y no estan en entrenamiento ni en el test facil. Para Countdown con 5 numeros se utiliza un test de 1.000 problemas procedente de `HKUNLP/diffusion-vs-ar`. No consta informacion sobre numero total de tokens de entrenamiento, composicion del dataset, ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto incondicional mediante difusion latente (LM1B a 128 tokens y OpenWebText a 1024 tokens).
- Resolucion de Sudoku con un checkpoint especializado de 6M parametros.
- Resolucion de Countdown con 5 numeros (operaciones aritmeticas para alcanzar un objetivo) con un checkpoint de 6M parametros.
- Guiado de tokens en cada paso de muestreo, con lectura del latente ruidoso y condicionamiento de la siguiente actualizacion.
- Planificacion global de la secuencia por parte de un latente compartido.
- Evaluacion integrada (`--eval`) en `sample.py` para los checkpoints `lm1b` y `sudoku`.
- No consta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.

## Casos de uso

- Investigacion en modelos de difusion para lenguaje: el repositorio ofrece checkpoints reproducibles (`lm1b`, `owt`) y scripts de muestreo y evaluacion para comparar HC-DLM frente a difusion discreta (D3PM, CADD, CCDD) y modelos autorregresivos en tareas controladas.
- Prototipado de decodificacion no autorregresiva de secuencias largas: el checkpoint `owt` con 1.024 tokens permite experimentar con generacion por denoising en lugar de decodificacion token a token.
- Verificacion de planificacion global de secuencia: el latente compartido planifica todos los tokens, lo que permite estudiar si mejora la coherencia en tareas de continuacion o completado de frases.
- Resolucion de Sudoku: el checkpoint `sudoku` (6M parametros) sirve como tarea de razonamiento estructurado y de validacion de la formulacion de difusion sobre problemas de restricciones.
- Razonamiento aritmetico con Countdown: el checkpoint `cd5` (6M parametros) se puede evaluar frente a soluciones autorregresivas usando el conjunto de test de 1.000 problemas de `HKUNLP/diffusion-vs-ar`.
- Linea base para nuevas tecnicas de difusion latente: los checkpoints EMA y el codigo de entrenamiento sirven como punto de partida para extensiones como guiado clasificador, condicionamiento por prompts o escalado del latente.
- Analisis de mecanismos de lectura de tokens: el ejemplo de generacion simulada sobre "Fly to Los York" -> "Fly to New York" sirve para estudiar como el latente resuelve inconsistencias en pasos intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints son pequenos (110M y 125M parametros en los modelos de lenguaje; 6M en Sudoku y Countdown), por lo que deberian caber comodamente en GPUs de consumo. No se adjuntan cifras de VRAM medidas; con los tamanos indicados, un checkpoint de 125M en precision completa ocupa aproximadamente 500 MB de pesos, por lo que la mayor parte de la memoria se dedicara a los pasos de muestreo y a los estados del latente. No disponible con cifras exactas.
- GPU recomendadas: no disponible. Por tamano, los checkpoints son ejecutables en GPUs de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: si, por el tamano de los checkpoints (6M a 125M parametros), aunque los requisitos de memoria del muestreo por difusion no se detallan.
- Opciones de despliegue: inferencia mediante el script `sample.py` del repositorio (requiere clonar el repositorio e instalar `requirements.txt`). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han publicado comparaciones cuantitativas en la informacion proporcionada. Como familias relacionadas citadas en la model card se mencionan la difusion discreta pura y la difusion discreta aumentada (CADD, CCDD), pero no se aportan cifras comparativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Los datos de entrenamiento son LM1B y OpenWebText, por lo que cabe esperar los sesgos habituales de corpus web en ingles, aunque no se documentan explicitamente.
- Riesgo de alucinacion: no disponible de forma especifica. Los modelos de generacion de lenguaje tienen riesgo de alucinacion; no se documenta para HC-DLM.
- Limitaciones de contexto o idioma: los modelos de lenguaje estan limitados a 128 tokens (`lm1b`) y 1.024 tokens (`owt`) y no se especifican idiomas soportados; los checkpoints `sudoku` y `cd5` son especificos de sus tareas y no son modelos de lenguaje generales.
- Restricciones de licencia: Apache 2.0, sin restricciones de uso comercial documentadas. Debe conservarse el aviso de licencia y atribucion.
- Caveats para produccion: el registro corresponde a un proyecto de investigacion con 0 descargas y creado recientemente; no hay evidencia de despliegue en produccion ni de soporte de motores de inferencia estandar. La inferencia depende del codigo del propio repositorio. Los checkpoints `sudoku` y `cd5` son modelos de 6M parametros orientados a tareas especificas, no a generacion de texto general. Las instrucciones de muestreo requieren clonar el repositorio y descargar el checkpoint correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/rhfeiyang/HC-DLM
- Paper (arXiv): https://arxiv.org/abs/2610.02193
- Project page: https://hc-dlm.github.io/
- Codigo: https://github.com/rhfeiyang/HC-DLM
- Dataset Sudoku (Radcliffe): https://www.kaggle.com/datasets/radcliffe/3-million-sudoku-puzzles-with-ratings
- Repositorio de Countdown: https://github.com/HKUNLP/diffusion-vs-ar
- Datasets declarados: https://huggingface.co/datasets/dvruette/lm1b y https://huggingface.co/datasets/Skylion007/openwebtext
