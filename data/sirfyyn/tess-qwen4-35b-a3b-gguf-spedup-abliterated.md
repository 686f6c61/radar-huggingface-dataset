# sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated

## Resumen

Tess v2 (Qwen4-35B-A3B) es una cuantizacion GGUF de un modelo derivado de Qwen4-35B-A3B, publicado por el usuario sirfyyn bajo licencia Apache-2.0. Se trata de una variante "abliterated" (direccion de rechazo eliminada de los pesos) y ajustada mediante LoRA sobre el modelo base ukisai/Swift-Qwen4-35B-A3B, orientada a cargas de trabajo de agentes y tool calling en una unica GPU de consumo de 32, 24 o 16 GB. El modelo conserva la arquitectura MoE del original (35.896.231.808 parametros totales, con aproximadamente 3B activos segun la nomenclatura A3B) y soporta entrada de imagen y texto (pipeline image-text-to-text).

Su relevancia actual reside en el enfoque de despliegue: incluye recetas y archivos cuantizados especificos por tamano de VRAM, decodificacion especulativa mediante una cabeza draft MTP v3 y un motor propio (FLE 2.2.0) que reporta hasta 393 tok/s en una tarjeta de 32 GB y 403 tok/s en 24 GB en tareas de agente con el modo thinking desactivado. Ademas, el autor documenta mediciones de divergencia KL y de tasa de rechazo antes y despues del proceso de abliteration, lo que permite evaluar el coste de la modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) con atencion lineal y cabeza MTP para decodificacion especulativa |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, no confirmado en la informacion) |
| Longitud de contexto | 64k en la receta de 16 GB (unico valor documentado) |
| Tipos de cuantizacion | GGUF: `g23-hc16` (32 GB), `iq4xs-r6-hc16` (24 GB), archivo partido en 2 shards para 16 GB; con learned rounding en 32 y 24 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / FLE) |
| Tamano del repo | 60.6 GB |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B |
| Pipeline | image-text-to-text (vision) |

## Arquitectura y entrenamiento

El modelo parte de Swift-Qwen4-35B-A3B (ukisai, Apache-2.0), un Qwen4-35B-A3B post-entrenado que difiere del original en los pesos de atencion y que razona aproximadamente la mitad de tiempo. Sobre esa base, el autor aplico un LoRA sobre atencion, atencion lineal y el experto compartido, entrenado con trayectorias de agente y herramientas puntuadas con 4 o 5 sobre 5 por un juez, conversaciones en aleman y respuestas de DeepSeek-V4.1-Flash (MIT). El LoRA se fusiono en los pesos. Posteriormente se hizo un merge 50/50 con Tess v1 para recuperar el razonamiento con el modo thinking desactivado.

Tras el merge se aplico abliteration con una direccion de rechazo medida sobre el propio modelo fusionado (capa 24, fuerza 0.65, capas 6-39), lo que redujo la tasa de rechazo ante peticiones daninas en ingles del 54 % al 3 %. La cuantizacion se realizo por tamano de tarjeta, con tipos de tensor elegidos a partir de mediciones de divergencia KL (0.0363 para la receta de calidad en 16 GB frente a 0.0961 para la receta por defecto) y redondeo aprendido para 32 y 24 GB. La decodificacion especulativa usa una cabeza draft MTP v3 introducida en FLE 2.1.0, con mayor tasa de aceptacion de borradores.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking activable y desactivable.
- Capacidades de vision: el pipeline declarado es image-text-to-text; en la receta de 24 GB la vision se ejecuta en CPU.
- Tool calling y function calling, con entrenamiento especifico en trayectorias de agente y herramientas.
- Razonamiento multi-paso orientado a agentes.
- Decodificacion especulativa mediante cabeza MTP v3 para acelerar la generacion.
- Conversacion multi-turno (tag conversational).
- Capacidades multilingues: no disponibles en la informacion; se mencionan conversaciones en aleman en el dataset de entrenamiento.
- Modelo abliterated: no rechaza peticiones que el original rechazaba por motivos de seguridad.

## Casos de uso

- Agentes autonomos con tool calling: el modelo fue entrenado con trayectorias de agente puntuadas por un juez y soporta function calling, por lo que encaja en bucles de planificacion-accion-observacion con contexto de hasta 64k tokens.
- Asistentes de codigo en local: con 35.896 millones de parametros totales y ~3B activos, puede ejecutarse en una RTX 4090 o RTX 5090 y usarse en tareas de generacion y revision de codigo sin depender de la nube.
- Analisis de imagenes y documentos: al soportar image-text-to-text, permite extraer informacion de capturas, diagramas o documentos escaneados; en la receta de 24 GB la vision corre en CPU.
- Automatizacion de atencion al cliente multi-turno: la ventana de 64k y el modo thinking desactivable reducen la latencia en conversaciones largas con contexto acumulado.
- Pipelines de CI/CD con agentes: la decodificacion especulativa (MTP v3) y el motor FLE permiten throughput alto (hasta 393-403 tok/s) en una sola GPU, adecuado para tareas repetitivas de agente.
- Investigacion sobre alineacion y seguridad: al estar abliterated y documentar tasas de rechazo antes y despues (54 % a 3 %), sirve como caso de estudio controlado de los efectos de eliminar la direccion de rechazo.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: las recetas de 16 GB (por defecto y calidad) permiten ejecutar el modelo con parte de los expertos en RAM del sistema, con 32 GB o 48 GB de RAM respectivamente.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos de rendimiento disponibles son mediciones de velocidad y de divergencia KL:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de decodificacion | 393 tok/s | 1 GPU de 32 GB, tareas de agente, thinking off, FLE 2.2.0 |
| Velocidad de decodificacion | 403 tok/s | 1 GPU de 24 GB, mismas condiciones |
| Velocidad de decodificacion | 363 tok/s | 1 GPU limitada a 16 GB |
| Lectura de prompt (16 GB, receta calidad) | 6,581 tok/s | frente a 8,454 tok/s en la receta por defecto |
| Divergencia KL (16 GB, receta calidad) | 0.0363 | frente a 0.0961 en la receta por defecto |
| Reduccion de tokens de thinking | -50 % | frente a Tess v1 en tareas de agente |
| Reduccion de tiempo por respuesta | -29 % | frente a Tess v1 en tareas de agente |
| Tasa de rechazo (peticiones daninas en ingles) | 54 % antes, 3 % despues | tras abliteration |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, LiveCodeBench) en la informacion disponible; la model card menciona LiveCodeBench pero sin cifras.

## Requisitos de hardware

- VRAM: 32 GB para el archivo `32GB.gguf` (22.95 GiB); 24 GB para el archivo `24GB.gguf` (19.06 GiB); 16 GB para el archivo partido en 2 shards (14.47 GiB el primer shard), con parte de los expertos en RAM del sistema.
- GPU recomendadas: RTX 5090 y RTX PRO 4500 Blackwell (32 GB); RTX 4090 y RTX 3090 (24 GB); cualquier GPU NVIDIA de 16 GB para la receta de 16 GB.
- RAM del sistema: 32 GB para las recetas de 32 GB y 16 GB por defecto; 24 GB para la de 24 GB; 48 GB o mas para la receta de calidad en 16 GB.
- Almacenamiento: NVMe rapido recomendado para la tabla de n-gramas.
- Aceleracion: la ruta Basalt (kernels de prompt, decode y draft dentro de FLE) requiere GPU NVIDIA Blackwell (sm_120) bajo Linux; en otras GPU y en Windows FLE calcula por su cuenta con los mismos archivos.
- Opciones de despliegue: FLE 2.2.0 (Linux y Windows) con `flelink` o `llama-server --recipe`; la model card menciona comparativas con llama.cpp y Basalt en el repositorio SpedUp.
- Latencia y throughput: 393 tok/s (32 GB), 403 tok/s (24 GB) y 363 tok/s (16 GB) en decodificacion con thinking off; lectura de prompt de 8,454 tok/s (16 GB por defecto) y 6,581 tok/s (16 GB calidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tess v2 Qwen4-35B-A3B (este) | 35.896M totales (MoE A3B) | 64k (receta 16 GB) | Apache-2.0 | GGUF en HF | Abliterated, LoRA de agente, MTP v3, FLE |
| Tess v1 Qwen4-35B-A3B | ~35B (MoE A3B) | no disponible | Apache-2.0 | GGUF en HF | Version anterior; +50 % tokens de thinking y +29 % tiempo por respuesta frente a v2 |
| Swift-Qwen4-35B-A3B (base) | ~35B (MoE A3B) | no disponible | Apache-2.0 | HF | Modelo base sin abliteration ni LoRA de agente |
| Tess v2 SpedUp | ~35B (MoE A3B) | no disponible | Apache-2.0 | GGUF en HF | Misma velocidad, sin el ajuste de agente descrito |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion con perdida de un modelo fine-tuned y abliterated: no equivale a Qwen4 ni a Swift en BF16.
- La abliteration elimina la direccion de rechazo: el modelo no rechaza peticiones que el original rechazaba por seguridad; la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; el dataset de entrenamiento incluye aleman e ingles, pero no se confirma cobertura multilingue.
- La ruta Basalt solo funciona en GPU NVIDIA Blackwell bajo Linux; en otras configuraciones el rendimiento puede diferir de las cifras publicadas.
- La receta de calidad en 16 GB requiere 48 GB o mas de RAM y penaliza la lectura de prompts largos (6,581 frente a 8,454 tok/s).
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento (DeepSeek-V4.1-Flash, MIT) imponen sus propias condiciones.
- El proceso de abliteration y el merge 50/50 con Tess v1 son intervenciones del autor sin evaluacion independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Tess v2 SpedUp: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp
- Tess v1: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- FLE 2.2.0 (releases): https://github.com/sirfyyn/FastLocalExperts/releases/tag/v2.2.0
- Instalador FLE: https://flelink.run/install.sh
