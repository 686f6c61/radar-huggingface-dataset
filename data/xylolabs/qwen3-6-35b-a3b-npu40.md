# Xylolabs/Qwen3.6-35B-A3B-NPU40

## Resumen

Qwen3.6-35B-A3B-NPU40 es un paquete cuantizado y compilado del decodificador de texto de Qwen/Qwen3.6-35B-A3B (revision `345d467b117d1fd5eda9b879a5988de9ae5f47a7`), un modelo MoE. Lo publica Xylolabs (empaquetado por Jiyong Youn, `hletrd`) y esta compilado con `xylo-npu-compiler` para ejecutarse en una tarjeta NPU por PCIe mediante `xylo-npu-runtime` v0.16.0 o superior. El problema que resuelve es la ejecucion de un MoE de 35B parametros totales con solo 3B activos sobre hardware NPU, con un unico artefacto de 17,62 GB frente a los pesos originales en precision completa o bf16.

El artefacto combina cuantizacion asimetrica por tipo de tensor (expertos en 4 y 2 bits, atencion en 6 bits, activaciones en 16 bits) y un formato propietario `n40pack`. No incluye codigo de inferencia generico: el modelo solo es usable a traves del runtime de Xylolabs y la NPU soportada, lo que condiciona por completo su evaluacion para produccion. La licencia del paquete es propietaria (`xylolabs-proprietary-1.0`), mientras que el modelo base original sigue bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos; etiqueta del modelo base: `qwen3_5_moe`) |
| Parametros totales | 35B (heredados del modelo base Qwen3.6-35B-A3B) |
| Parametros activos | 3B (heredados del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits y 2 bits en expertos, 6 bits en atencion, 16 bits en activaciones |
| Idiomas soportados | no disponible |
| Licencia | xylolabs-proprietary-1.0 (paquete); Apache 2.0 en el modelo original |
| Formato de pesos | `n40pack` (un unico archivo `qwen3.6-35b-a3b-npu40.n40pack`, 17,62 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion y compilacion del decodificador de texto de Qwen/Qwen3.6-35B-A3B, con arquitectura MoE de 35B parametros totales y 3B activos segun el identificador del modelo base y la etiqueta `qwen3_5_moe`. El proceso de Xylolabs no reentrena: toma los pesos en la revision indicada y los compila con `xylo-npu-compiler` para el backend NPU. La precision resultante es heterogenea por modulo: expertos en 4 y 2 bits, atencion en 6 bits y activaciones en 16 bits, lo que reduce el tamano a 17,62 GB.

La model card no documenta datos de entrenamiento, composicion del dataset, etapas de RLHF/DPO ni innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.). Solo se especifica que se trata del decodificador de texto y que el formato `n40pack` es cargado por `xylo-npu-runtime` v0.16.0 o posterior. El tag `tensix-bfp-gptq` en las rutas de los recursos sugiere el uso de GPTQ con formatos de punto flotante en bloque, pero no se detalla el algoritmo en la informacion disponible.

## Capacidades

- Generacion de texto en el marco del pipeline `text-generation` del modelo base.
- Razonamiento, codigo y matematicas: capacidad esperada por el modelo base Qwen3.6, no verificada en este paquete porque no se publican resultados.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible; el campo de idiomas figura como no disponible en la ficha de Hugging Face.
- Vision y audio: no disponibles; el paquete contiene solo el decodificador de texto.
- Capacidades especiales (modo thinking, etiquetas think): no disponible en la informacion.

## Casos de uso

- Inferencia de texto en servidores con tarjeta NPU PCIe: el caso principal y practico es desplegar un MoE de 35B en un único `n40pack` de 17,62 GB usando `xylo-npu-runtime` v0.16.0+, reduciendo el coste frente a ejecutar el modelo original en GPUs con decenas de GB de VRAM.
- Comparticion de un artefacto unico en entornos air-gapped: el formato `n40pack` evita descargar el repositorio completo en precision alta y simplifica la distribucion en instalaciones internas.
- Evaluacion comparativa de calidad tras cuantizacion agresiva: como expertos quedan en 4 y 2 bits, el paquete permite medir la degradacion frente al base Qwen3.6-35B-A3B en tareas propias antes de decidir su adopcion, siempre que se cuente con la NPU y el runtime.
- Prototipado de asistentes conversacionales sobre hardware NPU: con 3B parametros activos por token, el coste por token cae y encaja en pipelines de chat de baja a media concurrencia en el hardware objetivo.
- Procesamiento de lotes de generacion de texto para anotacion o resumen interno (por ejemplo, clasificacion y extraccion en conjuntos masivos), donde no se requiere baja latencia interactiva.
- Punto de partida para empaquetar variantes de modelos Qwen3.6 MoE en el mismo formato: el repositorio `tensix-bfp-gptq` y las herramientas de compilacion permiten replicar el flujo con otro modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tarjeta NPU por PCIe compatible con el formato `n40pack` y soportada por `xylo-npu-compiler` y `xylo-npu-runtime` v0.16.0 o superior; modelo de tarjeta no especificado en la model card.
- Almacenamiento e inferencia: el artefacto ocupa 17,62 GB, por lo que se requiere al menos esa cantidad de memoria en la NPU (mas espacio para activaciones y KV cache, no documentado).
- VRAM en GPU: no disponible; el paquete no se ha compilado para GPUs y no se indica equivalencia en GB para ellas.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible a traves de este artefacto; la cuantizacion es especifica para NPU.
- Opciones de despliegue: `xylo-npu-runtime` v0.16.0+. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato y despliegue | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-NPU40 (este) | 35B / 3B | no disponible | xylolabs-proprietary-1.0 (base Apache 2.0) | `n40pack`, runtime Xylolabs sobre NPU | no editable / no publicado |
| Qwen/Qwen3.6-35B-A3B | 35B / 3B | no disponible | Apache 2.0 | Pesos originales, despliegue por GPU (safetensors) | no disponible |
| Cuantizaciones GGUF/AWQ del mismo base | 35B / 3B | no disponible | Apache 2.0 | GGUF/AWQ, llama.cpp/vLLM en GPU | no disponible |

No se dispone de datos de otros modelos comparables publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto propietario: los archivos compilados y los textos asociados estan bajo la Xylolabs Proprietary License 1.0, distinta de la Apache 2.0 del modelo original. Cualquier uso comercial debe revisar esa licencia; la licencia permisiva del modelo base no se traslada automaticamente al paquete compilado.
- Dependencia exclusiva de la NPU y del runtime de Xylolabs: no es ejecutable con vLLM, llama.cpp, Ollama, TGI ni en GPUs sin el runtime especifico, lo que limita la portabilidad y la evaluacion independiente.
- Cuantizacion muy agresiva: expertos en 4 y 2 bits y atencion en 6 bits pueden producir mayor degradacion en razonamiento, codigo y tareas sensibles a precision que cuantizaciones de 8 bits. No hay benchmarks que lo cuantifiquen.
- Setup no verificado: el modelo tiene 0 descargas en el momento de la ficha y fue actualizado el 2027-01-01, por lo que la estabilidad del runtime y del formato no esta contrastada por la comunidad.
- Riesgo de alucinacion inherente al modelo base; no se publica informacion sobre mitigaciones adicionales tras la cuantizacion.
- Idiomas, longitud de contexto, sesgos y grounding no documentados en la model card; todo debe validarse con chequeos propios antes de llevar el modelo a produccion.
- Solo contiene el decodificador de texto; no hay soporte de vision ni de entrada multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NPU40
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Revision concreta del base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/345d467b117d1fd5eda9b879a5988de9ae5f47a7
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Runtime NPU: https://github.com/XylolabsInc/xylo-npu-runtime
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia del paquete: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NPU40/blob/main/LICENSE
- Licencia del modelo original: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NPU40/blob/main/LICENSE-ORIGINAL
- Aviso legal: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NPU40/blob/main/NOTICE
