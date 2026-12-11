# SectileLabs/qwen36_35b_a3b_smol

## Resumen

Qwen3.6-35B-A3B GInfer SMOL 2-bit mix es un paquete de inferencia cuantizado del modelo Qwen/Qwen3.6-35B-A3B, desarrollado por Sectile Labs. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones de parametros activos por token, según la nomenclatura A3B. Esta distribucion concreta convierte los pesos BF16 oficiales a un formato propietario de 2 bits mixto, empaquetado en un unico fichero de 14,4 GB para el motor de inferencia GInfer.

La relevancia de este paquete es que permite ejecutar un modelo MoE de 35B en CPU, sin tarjeta grafica NVIDIA, gracias a una cuantizacion agresiva que reduce el peso del modelo de forma sustancial. El formato SMOL 2-bit mix combina matrices de 2 bits calibradas con AutoRound, matrices de 4 bits y matrices de 8 bits en funcion del tipo de tensor, lo que busca preservar la calidad del modelo base con un coste de memoria muy reducido.

Es importante senalar que este repositorio no contiene pesos en safetensors ni GGUF: es un paquete exclusivo para GInfer y GChat, y otros runtimes no pueden cargarlo. Ademas, aunque el paquete incluye los pesos de la torre de vision del modelo base, GInfer todavia no ejecuta vision sobre este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35 mil millones (modelo base) |
| Parametros activos | 3 mil millones (modelo base, nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SMOL 2-bit mix: matrices gate y up de expertos enrutados en 2 bits (calibradas con AutoRound); matrices down de expertos enrutados en 4 bits, excepto capas 0, 4 y 6 en 2 bits; resto de matrices en enteros de 8 bits con agrupacion (groupwise) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ginfer` (paquete de un solo fichero para el motor GInfer; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es una arquitectura de mezcla de expertos con 35 mil millones de parametros totales y 3 mil millones activos por token. No se dispone de informacion detallada en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO) del modelo base.

La innovacion tecnica de este paquete reside en la cuantizacion. Sectile Labs convirtio los pesos BF16 oficiales de la revision `995ad96eacd98c81ed38be0c5b274b04031597b0` a un esquema SMOL 2-bit mix: las matrices gate y up de los expertos enrutados se cuantizaron a 2 bits mediante una implementacion propia del metodo AutoRound, calibrada sobre una mezcla de texto web general, libros y codigo fuente. Las matrices down de los expertos enrutados se mantienen en 4 bits, salvo en las capas 0, 4 y 6, que bajan a 2 bits. El resto de matrices (atencion, embeddings, etc.) se cuantizan a enteros de 8 bits con agrupacion. No se emplearon pesos cuantizados de terceros. El resultado se empaqueto en un fichero `.ginfer` de 14.446.362.368 bytes con SHA-256 `a7af668a8b8f63f37a0951efd944f38777fb30992c65b09abd9da321557be8a9`.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.6-35B-A3B, aunque la cuantizacion a 2 bits en parte de las matrices puede degradar la calidad respecto al BF16 original.
- Codigo y matematicas: el modelo base esta orientado a tareas de codigo y razonamiento; la calibracion de AutoRound incluyo codigo fuente, lo que busca preservar el rendimiento en ese dominio.
- Ejecucion en CPU: el paquete esta disenado para equipos sin GPU NVIDIA; GInfer lo ejecuta sobre el procesador.
- Vision: el paquete incluye los pesos de la torre de vision del modelo base, pero GInfer no ejecuta vision sobre este modelo todavia.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo sin GPU: equipos con CPU y suficiente RAM pueden ejecutar un MoE de 35B mediante GInfer, algo inviable con los pesos BF16 originales en la mayoria de configuraciones consumer.
- Prototipado y evaluacion de modelos grandes en local: permite probar el comportamiento de Qwen3.6-35B-A3B en un portatil o servidor sin tarjeta grafica antes de invertir en hardware de inferencia.
- Procesamiento por lotes en servidores CPU: para tareas de generacion de texto no interactivas donde el throughput no es critico y se prefiere evitar el coste de GPU.
- Entornos con restricciones de hardware: despliegues en los que no se dispone de NVIDIA o donde el aprovisionamiento de GPU no esta permitido por politica.
- Integracion con GChat: el paquete es compatible con GChat, la aplicacion construida sobre GInfer, lo que facilita montar una interfaz de chat local sobre CPU.
- Experimentacion con cuantizacion extrema: util como referencia para estudiar el impacto de un esquema 2-bit mixto en la calidad de un MoE de 35B frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el paquete esta disenado para ejecutarse en CPU. El fichero ocupa 14,4 GB, por lo que se necesita RAM suficiente para cargarlo, ademas de memoria de trabajo para el estado de inferencia (no cuantificada en la informacion disponible).
- GPU recomendadas: ninguna; el paquete esta pensado para equipos sin tarjeta grafica NVIDIA.
- Compatibilidad con GPU consumer: no aplica, ya que el motor GInfer ejecuta el modelo en el procesador.
- Opciones de despliegue: exclusivamente GInfer y GChat. No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque el formato `.ginfer` no es safetensors ni GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en CPU |
|---|---|---|---|---|---|
| SectileLabs/qwen36_35b_a3b_smol | 35B totales / 3B activos | no disponible | `.ginfer` (2-bit mix) | Apache 2.0 | Si, via GInfer |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Posible pero con requisitos de RAM muy superiores |
| Otros paquetes cuantizados de Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | GGUF, etc. | Apache 2.0 | Depende del runtime (llama.cpp, etc.) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: el paquete solo funciona con GInfer y GChat; no se puede cargar en safetensors, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Cuantizacion agresiva: las matrices gate y up de los expertos enrutados estan en 2 bits, y las capas 0, 4 y 6 tienen las matrices down tambien en 2 bits, lo que puede degradar la calidad respecto al BF16 original. No se han publicado evaluaciones que cuantifiquen esa perdida.
- Vision no operativa: aunque los pesos de la torre de vision estan incluidos, GInfer no ejecuta vision sobre este modelo todavia.
- Sin datos de benchmarks: no hay resultados publicados que permitan comparar la calidad con el modelo base ni con otras cuantizaciones.
- Idiomas no documentados: la model card no especifica los idiomas soportados.
- Sesgos y alucinacion: no hay informacion especifica en la documentacion proporcionada; se heredan los riesgos del modelo base, no evaluados en esta cuantizacion.
- Licencia: Apache 2.0, que permite uso comercial, pero la licencia del paquete no modifica la del modelo base; conviene revisar el fichero `LICENSE` incluido.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SectileLabs/qwen36_35b_a3b_smol
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Revision del modelo base: `995ad96eacd98c81ed38be0c5b274b04031597b0`
- Paper de AutoRound: no disponible en la informacion proporcionada
- Documentacion de GInfer: no disponible en la informacion proporcionada
