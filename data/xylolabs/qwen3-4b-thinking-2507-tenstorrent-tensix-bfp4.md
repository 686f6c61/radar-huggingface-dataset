# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent. El modelo base es un transformer denso de 4.411.424.256 parametros orientado a razonamiento (modo thinking), y esta version aplica cuantizacion en bloque de punto flotante (block floating point, BFP) sobre las capas de atencion y MLP, manteniendo el resto en bfloat16.

El problema que resuelve es la falta de pesos optimizados para el hardware de Tenstorrent: los formatos bfloat4_b y bfloat8_b son nativos de las unidades Tensix y no se corresponden con las cuantizaciones habituales (GPTQ, AWQ, GGUF) pensadas para GPU. Esta ficha publica los pesos ya empaquetados en tiles Tensix, listos para cargarse con tt-metal/ttnn o con el runner del autor, lo que permite desplegar un modelo de razonamiento de 4B en aceleradores Tensix con una perdida de calidad medida y documentada.

La relevancia es doble: por un lado demuestra el flujo de cuantizacion BFP con GPTQ para hardware no-GPU; por otro, ofrece dos compromisos calidad/tamano explicitos (BFP4 con KL medio de 0,04599 frente a BF16, y BFP8 con KL de 0,00087), lo que permite elegir el formato segun la tolerancia a la degradacion. El repositorio incluye tanto los pesos en formato de rejilla como copias empaquetadas en tiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), base Qwen3-4B-Thinking-2507 |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16); versiones empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (rejilla y tiles Tensix empaquetados), con metadatos quant4.json y model.safetensors.index.json |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3 en su variante Thinking-2507, disenada para razonamiento extendido mediante etiquetas think. Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento con el flujo tensix-bfp-gptq v0.1.0 de Xylolabs, que combina GPTQ con formatos de punto flotante en bloque propios de Tensix. Las capas de atencion y MLP se almacenan en bfloat4_b o bfloat8_b segun la carpeta, mientras que el resto de tensores permanece en bfloat16.

La innovacion tecnica principal es el empaquetado nativo: las carpetas bfp4-packed y bfp8-packed guardan los mismos valores que las carpetas de rejilla pero como bytes de tiles Tensix, cargables con tensix-runner (commit 1cd8d64 o posterior). El autor verifica que los valores empaquetados son identicos tensor a tensor a los de la rejilla salvo el signo del cero (-0.0 se carga como +0.0), por lo que las metricas de precision de la carpeta de rejilla se aplican igualmente a las empaquetadas. La evaluacion de divergencia (KL) se calcula sobre 16.256 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo thinking, heredado de Qwen3-4B-Thinking-2507.
- Razonamiento matematico y codificacion, capacidades propias del modelo base Qwen3.
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Inferencia en hardware Tensix mediante ttnn/tt-metal con los formatos bfloat4_b y bfloat8_b.
- Carga directa en transformers con dtype bfloat16 para validacion o comparacion en GPU/CPU.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: no detalladas; la evaluacion documentada solo cubre ingles y coreano.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta bfp4-packed o bfp8-packed con tensix-runner para ejecutar el modelo directamente sobre NPU Tensix, evitando la conversion manual de pesos a formatos nativos.
- Razonamiento en el borde con presupuesto de memoria reducido: la variante BFP4 ocupa 2,822 GB empaquetada, lo que permite alojar un modelo de razonamiento de 4B en aceleradores con DRAM limitada.
- Prototipado de cadenas de razonamiento: usar el modo thinking del modelo base para generar trazas de razonamiento en tareas de matematicas o logica, validando primero en transformers y luego en Tensix.
- Investigacion en cuantizacion: comparar la degradacion de BFP4 (KL 0,04599) frente a BFP8 (KL 0,00087) sobre el mismo modelo base para estudiar el compromiso precision/espacio en formatos de punto flotante en bloque.
- Evaluacion de toolchains de hardware emergente: emplear el repositorio como banco de pruebas del flujo tensix-bfp-gptq (pack_tensix.py, verify_grid.py) en pipelines de validacion de cuantizacion.
- Generacion de codigo asistida en entornos con GPU no disponible: si el equipo dispone de hardware Tenstorrent, usar la variante BFP8, con divergencia casi nula frente a BF16, para tareas de autocompletado o explicacion de codigo.
- Servicio de chat interno de bajo coste: desplegar la variante BFP4 en un nodo Tensix para asistentes conversacionales donde una divergencia de KL de 0,046 sea aceptable.

## Benchmarks y rendimiento

| Carpeta | Formato | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|---|
| bfp4 | Atencion y MLP bfloat4_b; resto bf16 | 2,822 | 0,04599 |
| bfp4-packed | Igual que bfp4, en tiles Tensix | 3,612 | 0,04599 |
| bfp8 | Atencion y MLP bfloat8_b; resto bf16 | 4,639 | 0,00087 |
| bfp8-packed | Igual que bfp8, en tiles Tensix | 5,428 | 0,00087 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La metrica KL se calculo sobre 16.256 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent; los formatos bfloat4_b y bfloat8_b son nativos de tt-metal/ttnn.
- Memoria: la carpeta BFP4 empaquetada ocupa 3,612 GB en disco y la BFP8 empaquetada 5,428 GB; la DRAM necesaria en el dispositivo debe cubrir los pesos mas las activaciones y el KV cache, no cuantificados en la informacion disponible.
- GPU consumer: no es el objetivo; la carga en transformers con dtype bfloat16 requiere aproximadamente 9 GB solo para pesos, por lo que cabe en GPUs de 16 GB o mas, pero sin las ventajas de los formatos Tensix.
- Despliegue: tensix-runner (commit 1cd8d64 o posterior) para las carpetas empaquetadas; ttnn/tt-metal para el empaquetado manual; transformers para validacion en GPU/CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 | 4,41B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4,41B | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| Cuantizaciones GPTQ/AWQ/GGUF de Qwen3-4B | 4,41B | no disponible | 4/8 bits para GPU/CPU | Apache 2.0 | Hugging Face |

La comparativa de rendimiento frente a alternativas no esta disponible: el autor solo publica la divergencia KL respecto a BF16, no resultados de tareas que permitan comparar con otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL medio 0,04599); puede degradar tareas sensibles a la precision como matematicas o generacion de codigo.
- Los formatos bfloat4_b y bfloat8_b solo son utiles en hardware Tensix; en GPU o CPU hay que usar la carpeta de rejilla con transformers en bfloat16, perdiendo el ahorro de memoria.
- La evaluacion de calidad se limita a ingles y coreano; el comportamiento en castellano no esta medido.
- Riesgo de alucinacion y sesgos del modelo base Qwen3-4B-Thinking-2507: no documentados en la informacion proporcionada.
- Las carpetas empaquetadas requieren tensix-runner 1cd8d64 o posterior; versiones anteriores no cargaran los tiles.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de LICENSE y NOTICE del repositorio.
- El modelo base es de 4B parametros; su capacidad de razonamiento es limitada frente a modelos mayores, lo que conviene tener en cuenta en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
- Paper de referencia: arxiv:2505.09388
