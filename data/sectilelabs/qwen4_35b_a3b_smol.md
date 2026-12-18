# SectileLabs/qwen4_35b_a3b_smol

## Resumen

Qwen4-35B-A3B, GInfer SMOL es un paquete de un solo fichero (`qwen4_35b_a3b_smol_mtp.ginfer`) que empaqueta una version cuantizada del modelo Qwen4-35B-A3B de Qwen (Alibaba) para ejecutarse exclusivamente sobre GInfer y GChat, el motor de inferencia de Sectile Labs para GPUs NVIDIA. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, segun indica la nomenclatura A3B del identificador.

El paquete incluye un drafter MTP (multi-token prediction) integrado para decodificacion especulativa, con un tamano de tensor-parallel igual a 1 (una sola GPU). El fichero ocupa 27.425.345.536 bytes (unos 25,5 GiB) y esta pensado para GPUs Blackwell; en tarjetas con menos de 32 GB, el motor mantiene parte de los expertos en RAM del sistema, lo que penaliza la latencia.

Su relevancia radica en que ofrece una via de despliegue compacta y de un solo fichero para un modelo MoE de 35B en hardware Blackwell de gama alta, con licencia Apache 2.0 heredada del modelo base. No obstante, la dependencia exclusiva de GInfer/GChat limita su portabilidad frente a formatos abiertos como GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun nomenclatura del modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits sin datos (data-free) para la mayoria de expertos enrutados; AutoRound 4 bits en expertos de ocho capas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ginfer` (fichero unico propietario de GInfer) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con capas MoE en las que se activan aproximadamente 3.000 millones de parametros de un total de 35.000 millones. El paquete GInfer SMOL no reentrena el modelo: aplica una conversion de pesos que combina cuantizacion de 2 bits sin datos (data-free) para la mayoria de los expertos enrutados y pesos de expertos en AutoRound de 4 bits retenidos en ocho capas. Esta mezcla busca reducir el tamano del fichero a unos 25,5 GiB manteniendo mayor precision en un subconjunto de capas.

El paquete incorpora un drafter MTP (multi-token prediction) que actua como modelo borrador para decodificacion especulativa, y que segun la model card se emplea tambien en peticiones de imagen. El motor GInfer comprueba en tiempo de carga cuanto cabe en memoria de grafico y de sistema, y en GPUs con menos de 32 GB descarga parte de los expertos a RAM del sistema. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en un modelo MoE de 35B con 3B activos.
- Procesamiento de peticiones de imagen: la model card indica que las peticiones de imagen usan el drafter MTP integrado, por lo que el paquete soporta entrada multimodal en el hardware probado (RTX PRO 6000 Blackwell).
- Decodificacion especulativa mediante drafter MTP para acelerar la generacion.
- Ejecucion en una sola GPU (tensor-parallel size 1).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en estacion de trabajo con RTX 5090 (32 GB): el paquete cabe integramente en la GPU y evita el volcado de expertos a RAM del sistema, lo que permite usar el modelo MoE de 35B en un equipo de sobremesa con una unica tarjeta Blackwell.
- Servicio de generacion de texto en servidor con RTX PRO 6000 Blackwell (96 GB): con 96 GB de VRAM hay margen para el fichero de 25,5 GiB, el drafter MTP y el contexto, y es el unico hardware en el que el autor ha probado peticiones de imagen.
- Peticiones multimodales (imagen) en entornos GInfer/GChat: el drafter MTP integrado gestiona las peticiones de imagen, por lo que el paquete sirve para flujos que combinan texto e imagen sobre la misma GPU.
- Despliegue de un MoE de 35B en GPUs de menos de 32 GB: GInfer descarga automaticamente parte de los expertos a RAM del sistema, lo que permite ejecutar el modelo aunque con mayor latencia; util para prototipado o entornos con VRAM limitada.
- Integracion en GChat: al ser un paquete disenado para GInfer y GChat, encaja en despliegues de chat sobre esa pila de Sectile Labs sin conversion adicional de pesos.
- Evaluacion comparativa de cuantizacion 2 bits/4 bits AutoRound: el paquete permite medir en produccion el impacto de la mezcla de cuantizacion sobre un MoE de 35B frente al modelo base en precision completa.
- Verificacion de integridad en pipelines de despliegue: el fichero incluye un SHA-256 publicado (`bb908073faac8732debd5a2d4225defbc1b5b72cdc15958dfa651b0578648939`) que se puede comprobar con `sha256sum` antes de cargar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 27.425.345.536 bytes (unos 25,5 GiB); a ello hay que sumar el drafter MTP, el contexto y las estructuras de ejecucion de GInfer.
- GPU recomendadas: cualquier GPU Blackwell. El autor ha probado texto en GeForce RTX 5090 (32 GB) y RTX PRO 6000 Blackwell (96 GB), e imagen solo en la RTX PRO 6000 Blackwell.
- En GPUs con menos de 32 GB, GInfer mantiene parte de los expertos en RAM del sistema, lo que ralentiza las respuestas.
- Opciones de despliegue: exclusivamente GInfer y GChat (motor propietario de Sectile Labs). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `.ginfer` no es compatible con ellos segun la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que el volcado de expertos a RAM del sistema en tarjetas de menos de 32 GB ralentiza las respuestas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B, GInfer SMOL (SectileLabs) | 35B / 3B | no disponible | Apache 2.0 | `.ginfer`, solo GInfer/GChat | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / 3B | no disponible | Apache 2.0 | pesos originales del modelo base | Hugging Face (revision `849378c8db0d4537b7c6731738147378729d8920`) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base Qwen4-35B-A3B, del que hereda arquitectura y licencia; la diferencia es la cuantizacion (2 bits data-free en la mayoria de expertos y AutoRound 4 bits en ocho capas) y el empaquetado en un unico fichero para GInfer.

## Limitaciones y advertencias

- Dependencia total de GInfer y GChat: el fichero `.ginfer` solo se ejecuta en el motor de Sectile Labs para GPUs NVIDIA, lo que impide usarlo con vLLM, llama.cpp, Ollama, TGI u otros motores.
- Requiere GPU Blackwell; no se menciona soporte para generaciones anteriores (Ampere, Hopper).
- En GPUs de menos de 32 GB se descargan expertos a RAM del sistema, con la consiguiente penalizacion de latencia.
- La cuantizacion de 2 bits en la mayoria de los expertos enrutados puede degradar la calidad respecto al modelo base; no se publican benchmarks que cuantifiquen esa perdida.
- Las peticiones de imagen solo se han probado en RTX PRO 6000 Blackwell (96 GB), no en RTX 5090.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 del modelo base se mantiene en los pesos convertidos, pero el formato y el motor de ejecucion son propietarios de Sectile Labs.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.
- Es imprescindible verificar el SHA-256 del fichero descargado con `sha256sum` antes de cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SectileLabs/qwen4_35b_a3b_smol
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
