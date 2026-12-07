# TheDrainFlorist/Qwen3.8-Flash-Next-VQ-3.2bpw

## Resumen

Qwen3.8-Flash-Next-VQ-3.2bpw es una compilacion cuantizada mediante vector quantization (VQ) del modelo Qwen3.8-Flash-Next de Qwen, publicada por el usuario independiente TheDrainFlorist. El modelo base es un Mixture of Experts (MoE) de 180.000 millones de parametros totales con 10 de 512 expertos activos, 51.200 millones de parametros en una tabla de embeddings n-gram por capa (PLE) y capacidad de vision. Esta version reduce el peso en disco a 68,7 GiB, lo que permite ejecutar un modelo de esa escala en maquinas Apple Silicon de 96 GB de memoria unificada.

El artefacto esta empaquetado para la libreria MLX de Apple y esta pensado exclusivamente para inferencia en Apple Silicon. La cuantizacion es data-free: los codebooks se ajustan con k-means sin datos de calibracion, y la asignacion de anchos por capa se eligio mediante divergencia KL frente al profesor en bf16, no mediante heuristicas de sensibilidad. El runtime VQ viaja dentro del checkpoint como `model.py`, por lo que no requiere parches sobre `mlx-lm`, aunque la arquitectura base `qwen4_exp` si necesita una version de `mlx-lm` que aun no esta publicada en el momento de redactar esta ficha.

La relevancia actual del modelo es doble: por un lado demuestra que la cuantizacion vectorial por capas puede llevar arquitecturas MoE de frontera a hardware de consumo profesional; por otro, expone las dependencias fragiles del ecosistema (arquitectura no fusionada en `mlx-lm`, requisito de Knurlogic 0.1.3 o superior, hash de tokens sensible a la semilla). Es un artefacto de investigacion y experimentacion, no una compilacion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion estandar y PLE (per-layer n-gram embeddings); arquitectura `qwen4_exp` |
| Parametros totales | 43.119.285.395 (segun safetensors del repo); el autor declara 180B totales para el modelo base |
| Parametros activos | 10 de 512 expertos (modelo base); no disponible el conteo activo exacto de esta compilacion |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vector quantization (VQ) a 3,2 bits por peso; expertos MoE y PLE a d=4/K=2048; seis capas (0, 1, 5, 31, 39, 47) a d=2/K=256; tag de 8 bits |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors + `model.py` empaquetado; libreria MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con capas de mezcla de expertos: 512 expertos por capa con 10 activos por token, lo que da una relacion de activacion muy baja y un coste de computo por token muy inferior al de un modelo denso de 180B. Incorpora ademas una tabla de embeddings n-gram por capa (PLE) de 51.200 millones de parametros, que se consulta mediante hashing de tokens con multiplicadores almacenados en el checkpoint, y soporte de vision. Esta compilacion no reentrena ni ajusta el modelo: es una conversion cuantizada del checkpoint original.

La cuantizacion es vector quantization data-free. Los codebooks se obtienen con ajustes k-means sin corpus de calibracion. La asignacion de anchos por capa se decidio mediante leave-one-out sobre las promociones publicadas y un barrido add-one de 42 capas, con cada brazo evaluado por KL emparejada frente al profesor bf16 en tres corpus internos de 12288 tokens. La version v2 de los codebooks (2026-09-17) movio L35 y L36 de d2-K256 a d4-K2048 y promovio L5 y L47 al reves, con un incremento de 27 MB y una mejora de KL de entre el 1,6 % y el 3,2 % segun corpus. El runtime empaquetado incluye un kernel de codebook en dispositivo para geometrias de codebook grande (hasta 1,46x en prefill), una relajacion de subvectores irregulares (hasta 1,34x), un brazo d8 fusionado y una memoizacion de routing (aproximadamente 2 %). El autor declara que estos cambios son identicos a nivel de bit o equivalentes a 1 ULP, con checksum de logits verificado.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline `text-generation` y tag `conversational`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-Flash-Next, aunque degradados por la cuantizacion a 3,2 bits.
- Capacidad de vision declarada en la model card del modelo base (tag `vision` en la descripcion del artefacto).
- Decodificacion especulativa mediante cabecera MTP (`mtp-head-q6.safetensors`) cuando el repositorio la incluye; presupuesto aproximado de 2,2 GiB extra residentes.
- Ejecucion distribuida en dos o mas Macs a traves de Knurlogic, con el mismo modelo instalado en cada maquina.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del repositorio.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con modelos de frontera en Apple Silicon: un Mac Studio de 96 GB puede cargar un MoE de 180B cuantizado a 3,2 bits y ejecutar inferencia local sin GPU dedicada, lo que sirve para estudiar el comportamiento de arquitecturas MoE de gran escala en hardware de sobremesa.
- Investigacion sobre cuantizacion vectorial: el repositorio documenta la metodologia de asignacion de anchos por capa mediante KL emparejada, de modo que sirve como referencia reproducible para comparar VQ frente a cuantizacion afin en modelos MoE con PLE.
- Evaluacion de calidad post-cuantizacion: los datos de KL y perplejidad por corpus (prosa, codigo, literario) permiten medir la degradacion frente al profesor bf16 y decidir si la compilacion es aceptable para una tarea concreta.
- Procesamiento de codigo en local: el corpus de codigo muestra la menor divergencia KL (33,0 millinats por token en v2), lo que sugiere que la compilacion conserva relativamente bien la generacion de codigo y puede usarse en asistentes de programacion sin conexion.
- Despliegue distribuido en un cluster de Macs: con Knurlogic se puede repartir el modelo entre dos o mas equipos y servir una API de generacion de texto en una red local, util para laboratorios con varios Mac Studio o Mac Pro.
- Prototipado de asistentes conversacionales en ingles: la ventana de contexto no esta documentada, pero el modelo base soporta conversacion multi-turno; conviene validar la longitud efectiva antes de usarlo en produccion.
- Pruebas de decodificacion especulativa: la cabecera MTP permite medir tasas de aceptacion y throughput en distintas configuraciones de hardware, con datos de referencia de 23,7 a 25,5 tok/s y aceptacion de 0,82 a 0,88 en la version de 2,1 bpw servida mediante exo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de divergencia respecto al profesor bf16, no de capacidad absoluta:

| Metrica | v1 | v2 | Cambio | t |
|---|---|---|---|---|
| KL prosa (millinats/token) | 154,9 | 150,1 | -3,1 % | -3,7 |
| KL codigo (millinats/token) | 34,1 | 33,0 | -3,2 % | -2,6 |
| KL literario (millinats/token) | 115,7 | 113,9 | -1,6 % | -2,6 |
| Perplejidad prosa | 5,0297 | 5,0721 | +0,8 % | no disponible |
| Perplejidad codigo | 1,6407 | 1,6354 | -0,3 % | no disponible |
| Perplejidad literario | 6,6612 | 6,6798 | +0,3 % | no disponible |

Datos medidos en el runtime anterior a Knurlogic 0.1.3 y no comparables con las mediciones posteriores. El autor advierte que la perplejidad no se usa como criterio de seleccion porque discrepa en signo con KL en prosa para esta familia de modelos. En cuanto a rendimiento de ejecucion, la unica cifra publicada es la del nivel de 2,1 bpw servido mediante exo: 23,7 a 25,5 tok/s con aceptacion de 0,82 a 0,88 al usar la cabecera MTP.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 68,7 GiB de pesos; el autor indica que cabe en maquinas de 96 GB de memoria unificada. Con decodificacion especulativa activa, anadir aproximadamente 2,2 GiB residentes.
- GPU recomendadas: Apple Silicon con 96 GB o mas de memoria unificada (Mac Studio M2 Ultra, M3 Ultra o superiores). No esta pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: solo en configuraciones Apple Silicon de gama alta con memoria unificada suficiente; no cabe en RTX 4090 (24 GB) ni en GPUs de consumo convencionales.
- Opciones de despliegue: `mlx-lm` con la rama del PR #1788 para la arquitectura `qwen4_exp`, o Knurlogic 0.1.3 o superior, que registra la arquitectura y permite ejecucion distribuida en varias Macs. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 23,7 a 25,5 tok/s en el nivel de 2,1 bpw servido mediante exo; no hay cifras publicadas para el nivel de 3,2 bpw.
- Almacenamiento: el repositorio ocupa 101,4 GB, aunque el conjunto de pesos util es de 68,7 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-VQ-3.2bpw | 43,1B segun safetensors; 180B declarados en el base | no disponible | VQ 3,2 bpw | qwen-community-1.0 | MLX, Apple Silicon |
| Qwen3.8-Flash-Next (bf16) | 180B totales, 10/512 activos | no disponible | bf16 | qwen-community-1.0 | Requiere hardware de gran memoria |
| Compilaciones afines del mismo autor | no disponible | no disponible | Cuantizacion afin | qwen-community-1.0 | MLX, Apple Silicon |
| Compilacion de 2,1 bpw del mismo modelo | no disponible | no disponible | VQ 2,1 bpw | qwen-community-1.0 | MLX, Apple Silicon |

El autor menciona comparaciones contra sus propias conversiones afines, hechas con las mismas herramientas y evaluadas con el mismo instrumento, pero no publica la tabla de resultados en la informacion disponible. No se dispone de comparaciones con modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- Requiere Knurlogic 0.1.3 o superior. Versiones anteriores y compilaciones de `mlx-lm` que reconstruyan los multiplicadores de hash del PLE desde la semilla por defecto leen filas de embedding incorrectas en cada token; el modelo carga y genera, pero la salida esta degradada.
- La arquitectura `qwen4_exp` no esta en ninguna version publicada de `mlx-lm`; es necesario instalar la rama del PR #1788 o usar Knurlogic. Con un `pip install mlx-lm` estandar se obtiene `ModuleNotFoundError: No module named 'mlx_lm.models.qwen4_exp'`.
- Cuantizacion a 3,2 bits por peso: la degradacion frente al profesor bf16 es medible (KL de 33 a 150 millinats por token segun corpus) y probablemente mayor en tareas de razonamiento complejo y matematicas, no evaluadas en la informacion disponible.
- Solo ingles declarado; no hay evidencia de calidad en castellano ni en otros idiomas.
- Ventana de contexto no documentada; no debe asumirse la del modelo base sin verificacion.
- Riesgo de alucinacion inherente a un modelo generativo de esta escala, agravado por la cuantizacion agresiva.
- Licencia qwen-community-1.0: es necesario revisar los terminos del archivo LICENSE del repositorio antes de cualquier uso comercial; la etiqueta `other` en Hugging Face no aclara por si sola las restricciones.
- Artefacto de autor independiente, no oficial de Qwen: sin garantias de mantenimiento, con 70 descargas y 1 like en el momento de la consulta.
- El repositorio ocupa 101,4 GB, muy por encima de los 68,7 GiB de pesos utiles, lo que exige planificar el almacenamiento.
- La decodificacion especulativa anade consumo de memoria y solo esta disponible si el repositorio incluye `mtp-head-q6.safetensors`.
- El soporte distribuido multi-Mac depende de Knurlogic y de que todas las maquinas ejecuten la misma version.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.8-Flash-Next-VQ-3.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Herramienta de cuantizacion VQLab: https://github.com/noahzelezny/VQLab
- Runtime Knurlogic: https://github.com/noahzelezny/Knurlogic
- PR de `mlx-lm` con la arquitectura `qwen4_exp`: https://github.com/ml-explore/mlx-lm/pull/1788
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
