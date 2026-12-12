# YNSScarSaiyan/bulmax-asm-baseline

## Resumen

BulmaX-ASM Baseline es un transformer decoder-only de 2.067.130.880 parametros desarrollado por el usuario YNSScarSaiyan, cuyo rasgo diferencial no es su arquitectura (deliberadamente convencional) sino su implementacion: todo el forward pass, el backward pass y el paso del optimizador se ejecutan sobre kernels escritos a mano en ensamblador x86-64 (NASM, con AVX2 y FMA), gobernados por un runtime en C puro sin Python en el bucle de entrenamiento. El modelo se publica como control limpio de referencia frente al entrenamiento multimodal principal de la familia BulmaX, compartiendo el mismo tokenizador (`bulma_sp.model`) para garantizar comparabilidad de los datos.

La arquitectura es un transformer denso sin innovaciones estructurales: sin MoE, sin grafos de coherencia, sin redes liquidas, sin atencion compleja o cuantica y sin factorizacion de bajo rango. Con 24 capas, dimension 2560, 20 cabezas de atencion (head_dim 128), SwiGLU de 6912 unidades ocultas, vocabulario de 32000 tokens, embeddings no atados y una longitud maxima de secuencia de 1024 tokens, el interes del artefacto reside en la ingenieria del runtime y en el formato de checkpoint propio (binario `BULMAXCP` v1), no en el rendimiento del modelo como tal.

Es relevante ahora como referencia tecnica para quien investigue inferencia y entrenamiento de bajo nivel sobre CPU, formatos de pesos alternativos a safetensors y eliminacion de dependencias de Python en pipelines de entrenamiento. No obstante, el repositorio no incluye model card con resultados, no declara idiomas soportados y su licencia figura como "other" sin texto visible, lo que limita cualquier evaluacion de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (sin MoE ni atencion lineal) |
| Parametros totales | 2.067.130.880 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (max seq len) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en float32) |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia publicado) |
| Formato de pesos | Binario propietario `BULMAXCP` v1 (no safetensors, no pickle) |

Detalles adicionales de configuracion:

| Parametro | Valor |
|---|---|
| Dimension del modelo (dim) | 2560 |
| Numero de capas | 24 |
| Cabezas de atencion | 20 (head_dim 128) |
| Hidden de SwiGLU | 6912 |
| Vocabulario | 32000 tokens (tokenizador `bulma_sp.model`) |
| Embeddings | no atados (untied) |
| Tamano del repositorio | 24,8 GB |
| Runtime de entrenamiento | C puro + kernels NASM (AVX2 + FMA) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de transformer decoder-only con normalizacion y bloque SwiGLU, 24 capas y 2560 dimensiones ocultas. La eleccion de 20 cabezas con head_dim 128 da una dimension proyectada de 2560, coherente con el modelo. Los embeddings de entrada y salida estan desacoplados, lo que anade parametros respecto a una configuracion atada. El vocabulario de 32000 tokens y la ventana de 1024 posiciones sitúan al modelo en la gama de transformers pequenos de primera generacion, sin extensiones de contexto.

La innovacion no esta en la topologia sino en la pila de ejecucion: forward, backward y actualizacion AdamW corren sobre kernels NASM escritos a mano con AVX2 y FMA, orquestados por un runtime en C sin intervencion de Python. El checkpoint se serializa en un formato binario propio, `BULMAXCP` v1, con cabecera fija de 64 bytes, entradas de directorio de 64 bytes y blobs float32 alineados a 64 bytes, de modo que un cargador en C o ensamblador puede mapear el fichero en memoria y recorrer el directorio sin parser JSON ni dependencia de Python. Los ficheros incluyen pesos, ambos momentos de AdamW y el contador absoluto de pasos.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan tecnicas de decodificacion especulativa ni optimizaciones de atencion mas alla de la implementacion base.

## Capacidades

- Generacion de texto autoregresiva con un transformer decoder-only estandar, limitada a secuencias de 1024 tokens.
- Modelo base de control: su proposito declarado es servir de referencia limpia frente al entrenamiento multimodal BulmaX, no un asistente afinado.
- Comparabilidad de datos: comparte tokenizador (`bulma_sp.model`) con el run principal de BulmaX, lo que permite contrastar curvas de entrenamiento sobre la misma tokenizacion.
- Ejecucion en CPU sin Python: inferencia y entrenamiento posibles desde un runtime en C con kernels NASM, sin dependencias del ecosistema Python.
- Carga eficiente de pesos mediante mmap sobre el formato `BULMAXCP` v1, apta para entornos embebidos o de bajos recursos.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Referencia de control en experimentos de arquitectura: util para comparar el impacto de innovaciones (MoE, atencion lineal, redes liquidas) del run principal de BulmaX contra una linea base densa y convencional con el mismo tokenizador.
- Investigacion en entrenamiento sin Python: permite estudiar pipelines completos de forward, backward y AdamW orquestados desde C y ensamblador, midiendo el coste real de eliminar el overhead del ecosistema Python.
- Desarrollo de cargadores de pesos de bajo nivel: el formato `BULMAXCP` v1, con cabecera de 64 bytes y blobs alineados, sirve como caso practico para implementar lectores en C o ensamblador con mmap y recorrido de directorio sin parser JSON.
- Benchmarking de kernels AVX2/FMA: el modelo ofrece una carga de trabajo realista (24 capas, dim 2560) para medir el rendimiento de rutinas SIMD escritas a mano en comparacion con bibliotecas genericas.
- Inferencia en entornos sin stack Python: despliegue en sistemas donde no se puede instalar PyTorch o transformers, apoyandose en el runtime en C y en el checkpoint binario.
- Estudio de formatos de serializacion alternativos a safetensors: analisis de ventajas e inconvenientes de un formato binario alineado frente a los contenedores estandar del ecosistema Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio en float32: con 2.067.130.880 parametros, los pesos en float32 ocupan aproximadamente 8,27 GB; el repositorio de 24,8 GB sugiere que el checkpoint incluye pesos mas ambos momentos de AdamW y metadatos.
- Inferencia en GPU: no es el objetivo del artefacto; el runtime es CPU-only con kernels x86-64 NASM (AVX2 + FMA). No se documenta soporte CUDA.
- CPU recomendada: procesador x86-64 con AVX2 y FMA (Intel Haswell o posterior, AMD Excavator/Zen o posterior); la memoria necesaria para pesos en float32 ronda los 8,3 GB, por lo que se recomienda al menos 16 GB de RAM.
- GPU consumer: no aplica en la implementacion publicada; no se ha validado el modelo en tarjetas como RTX 4090 ni similares.
- Opciones de despliegue: runtime en C propio con kernels NASM; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y el formato `BULMAXCP` no es compatible con safetensors ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato de pesos | Enfoque |
|---|---|---|---|---|---|
| BulmaX-ASM Baseline | 2,07 B | 1024 | other | `BULMAXCP` v1 | Transformer denso con runtime C + NASM en CPU |
| TinyLlama 1.1B | 1,1 B | 2048 | Apache 2.0 | safetensors, GGUF | Transformer denso, ecosistema estandar |
| Qwen2.5-1.5B | 1,5 B | 32768 | Apache 2.0 | safetensors, GGUF | Transformer denso con contexto largo y tool calling |
| SmolLM2-1.7B | 1,7 B | 8192 | Apache 2.0 | safetensors, GGUF | Transformer denso orientado a despliegue ligero |

La comparacion es estructural: los tres modelos de referencia ofrecen contextos entre 2 y 32 veces mayores, licencias permisivas explicitas, cuantizaciones GGUF y soporte en frameworks estandar, mientras que BulmaX-ASM Baseline prioriza la implementacion de bajo nivel sobre estas caracteristicas. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1024 tokens), insuficiente para la mayoria de tareas de documentacion larga o conversaciones multi-turno extensas.
- Ausencia total de datos de evaluacion: no hay benchmarks, ni resultados de validacion, ni curvas de perdida publicadas.
- Licencia "other" sin texto visible: no se puede determinar si el uso comercial esta permitido, lo que desaconseja su adopcion en produccion sin aclaracion del autor.
- Modelo base sin ajuste por instrucciones ni RLHF declarado: no cabe esperar comportamiento de asistente ni seguimiento fiable de instrucciones.
- Idiomas soportados no declarados; con vocabulario de 32000 tokens y sin documentacion, el rendimiento fuera del ingles es incierto.
- Formato de pesos propietario no compatible con safetensors, GGUF, vLLM, llama.cpp, Ollama ni TGI: requiere el runtime del autor o un cargador propio.
- Implementacion CPU-only: sin soporte CUDA documentado, el throughput sera muy inferior al de una GPU para el mismo tamano de modelo.
- Riesgo de alucinacion inherente a un modelo de 2 B sin ajuste, agravado por la falta de evaluacion.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento.
- Repositorio de 24,8 GB para 2 B de parametros: implica almacenamiento de estados del optimizador, con coste de descarga y almacenamiento considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YNSScarSaiyan/bulmax-asm-baseline
- Perfil del autor: https://huggingface.co/YNSScarSaiyan
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
