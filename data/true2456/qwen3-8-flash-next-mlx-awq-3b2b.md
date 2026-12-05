# True2456/Qwen3.8-Flash-Next-MLX-AWQ-3b2b

## Resumen

Qwen3.8-Flash-Next MLX AWQ 3b2b es una cuantizacion comunitaria del modelo Qwen/Qwen3.8-Flash-Next (familia interna `qwen4_exp`) de Alibaba Qwen, publicada por el usuario True2456. Se trata de una build en formato MLX pensada para Apple Silicon que aplica cuantizacion AWQ mixta sobre los expertos de una arquitectura de mezcla de expertos (MoE) multimodal: proyecciones gate y up a 3 bits y proyecciones down a 2 bits, con capas densas mayoritariamente a 8 bits. El objetivo declarado es reducir el consumo de memoria, no acelerar la inferencia.

La relevancia de esta publicacion es practica: permite ejecutar un modelo MoE multimodal de gran tamano en equipos Apple Silicon con memoria unificada, a costa de una perdida de calidad medida y acotada (entre un 1,2 % y un 1,7 % de perplejidad adicional frente a la build de 4 bits). Los pesos en memoria bajan de 70,3 GB a 51,4 GB, es decir, unos 19 GB menos.

Es importante senalar que no es un reemplazo directo para `mlx-lm` estandar: requiere que el motor de inferencia soporte la arquitectura `qwen4_exp`, y las mediciones publicadas se han realizado con el motor Rindi sobre un Mac con Apple Silicon. La licencia es la Qwen Community License 1.0, con condiciones especificas para productos comerciales de serving y asistentes de trabajo con IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer con torre de vision; soporte de decodificacion especulativa (MTP) e indexador QSA |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la denominacion "3b2b" hace referencia a los bits de cuantizacion de los expertos, no al numero de parametros) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ mixta: expertos gate/up a 3 bits, expertos down a 2 bits, capas densas a 8 bits, torre de vision en bf16, grupo de tamano 64; existe build alternativa de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (identificador `qwen-community-1.0`, campo `license: other`) |
| Formato de pesos | safetensors en formato MLX (`model.safetensors`, `model-indexer.safetensors`, subcarpetas `mtp/`, `vision/`, `ngram/`, `awq-export/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es una arquitectura de mezcla de expertos con capacidad multimodal (pipeline `image-text-to-text`), que incluye una torre de vision, un indexador QSA (`model-indexer.safetensors`) y un drafter MTP de 4 bits para decodificacion especulativa. Tambien incorpora una tabla de embeddings n-gram PLE (`ngram/`, `ngram_index.json`) sin modificar respecto a la release oficial. Esta build concreta no ha sido reentrenada: es una cuantizacion del modelo base, por lo que los datos de entrenamiento, el numero de tokens y el proceso de alineacion (RLHF/DPO) corresponden al modelo original y no se detallan en la informacion disponible.

La innovacion tecnica de esta publicacion es la receta de cuantizacion AWQ calibrada con 192 prompts de 1024 tokens, aplicada de forma asimetrica segun el rol de cada proyeccion: las proyecciones gate y up de los expertos se mantienen a 3 bits mientras que las down bajan a 2 bits, y las capas densas se conservan a 8 bits para limitar la degradacion. La torre de vision se mantiene en bf16 y el drafter MTP y el indexador QSA se heredan de la build de 4 bits. El resultado es una reduccion de aproximadamente el 27 % del peso en memoria (de 70,3 GB a 51,4 GB) con un incremento de perplejidad de en torno al 1-2 %.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen3.8-Flash-Next, con la calidad degradada de forma marginal por la cuantizacion.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), gracias a la torre de vision en bf16 incluida en la build.
- Decodificacion especulativa mediante el drafter MTP de 4 bits incluido en `mtp/`, que acelera la generacion respecto a la decodificacion autoregresiva estandar.
- Embeddings n-gram PLE a traves de la tabla `ngram/` heredada de la release oficial.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta build.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible para esta build.
- Capacidades multilingues: no disponibles; la model card no detalla el conjunto de idiomas.
- Modo de razonamiento explicito (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el caso principal de esta build, ya que reduce el peso en memoria a 51,4 GB, lo que permite cargar el modelo en equipos con memoria unificada alta (por ejemplo, configuraciones de 64 GB o superiores) donde la build de 4 bits de 70,3 GB no cabria.
- Prototipado de aplicaciones multimodales en local: la torre de vision en bf16 permite experimentar con tareas de imagen-texto sin depender de servicios en la nube, con un coste de calidad controlado y medido.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto real de AWQ 3b2b frente a 4 bits en sus propios conjuntos de datos, usando como referencia las perplejidades publicadas (2,119 en codigo y 4,440 en prosa).
- Generacion de codigo en local con perplejidad baja: la perplejidad de 2,119 en codigo sugiere un comportamiento razonable en tareas de programacion, adecuado para asistentes de desarrollo en estaciones de trabajo Apple.
- Despliegue con decodificacion especulativa: el drafter MTP incluido permite integrar el modelo en pipelines que aprovechen la generacion especulativa para reducir latencia en entornos con memoria limitada.
- Experimentacion con arquitecturas MoE multimodales: sirve como banco de pruebas para estudiar el comportamiento de expertos cuantizados a 2 y 3 bits en tareas de imagen-texto, sin necesidad de hardware de centro de datos.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de perplejidad y velocidad comparando esta build con la de 4 bits, realizadas en el motor Rindi sobre un Mac con Apple Silicon:

| Metrica | AWQ 3b2b | 4 bits | Diferencia |
|---|---|---|---|
| Pesos en memoria | 51,4 GB | 70,3 GB | -18,9 GB |
| Perplejidad en codigo | 2,119 | 2,085 | +1,7 % |
| Perplejidad en prosa | 4,440 | 4,387 | +1,2 % |
| Velocidad de decodificacion | 3-8 % mas lenta | linea base | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 51,4 GB solo para los pesos en memoria; hay que anadir el espacio para el contexto, el indexador QSA, la torre de vision y el drafter MTP, por lo que se recomienda un equipo con al menos 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (series M Ultra); no esta pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en configuraciones de Apple Silicon con 64 GB o mas de memoria unificada; no cabe en GPUs de consumo convencionales de 24 GB o 48 GB.
- Opciones de despliegue: requiere un motor con soporte de `qwen4_exp`; las mediciones se han hecho con el motor Rindi. No es compatible con `mlx-lm` estandar hasta que este incorpore dicha arquitectura.
- Latencia y throughput: la decodificacion es un 3-8 % mas lenta que la build de 4 bits; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en memoria | Perplejidad (codigo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next MLX AWQ 3b2b (esta build) | no disponible | no disponible | 51,4 GB | 2,119 | Qwen Community 1.0 | Hugging Face, formato MLX |
| Qwen3.8-Flash-Next MLX 4bit | no disponible | no disponible | 70,3 GB | 2,085 | Qwen Community 1.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.8-Flash-Next (original) | no disponible | no disponible | no disponible | no disponible | Qwen Community 1.0 | Hugging Face |

No se dispone de datos de otras familias de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: la perplejidad aumenta un 1,7 % en codigo y un 1,2 % en prosa respecto a la build de 4 bits, y previsiblemente mas frente al modelo original en bf16.
- Velocidad reducida: la decodificacion es un 3-8 % mas lenta que la build de 4 bits; esta build prioriza memoria, no rendimiento.
- Compatibilidad restringida: no funciona con `mlx-lm` estandar hasta que dicho paquete soporte la arquitectura `qwen4_exp`; requiere motores alternativos como Rindi.
- Estructura de ficheros delicada: los ficheros de `awq-export/` deben mantenerse fuera de la carpeta de nivel superior, ya que el cargador de Rindi interpreta cualquier `.safetensors` de primer nivel como pesos del modelo de lenguaje.
- Licencia restrictiva para uso comercial: la Qwen Community License 1.0 exige una licencia separada de Qwen para productos comerciales de serving de modelos y de asistente de trabajo con IA.
- Idiomas soportados no documentados: la model card no especifica la cobertura linguistica, lo que dificulta evaluar su idoneidad en castellano u otros idiomas.
- Riesgo de alucinacion: inherente al modelo base y no cuantificado en la informacion disponible; la cuantizacion agresiva de los expertos (2 bits en las proyecciones down) puede incrementarlo.
- Sesgos: no documentados en la informacion disponible.
- Publicacion sin traccion: cero descargas y cero likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Longitud de contexto no disponible: no se puede confirmar la ventana maxima soportada por esta build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/True2456/Qwen3.8-Flash-Next-MLX-AWQ-3b2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Build de 4 bits del mismo autor: https://huggingface.co/True2456/Qwen3.8-Flash-Next-MLX-4bit
- Licencia: fichero `LICENSE` incluido en el repositorio del modelo
