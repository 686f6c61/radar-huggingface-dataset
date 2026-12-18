# SectileLabs/qwen4_35b_a3b_nvfp4

## Resumen

Qwen4-35B-A3B NVFP4 de SectileLabs es un paquete de inferencia en formato GInfer que empaqueta el modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B) cuantizado a NVFP4 para GPUs NVIDIA Blackwell. El paquete incluye un drafter BF16 DFlash2 para decodificacion especulativa y un drafter MTP integrado para peticiones de imagen, todo en un unico fichero de 34,5 GB.

El modelo resuelve el problema de desplegar un MoE de 35B en GPUs consumer Blackwell (como la RTX 5090 de 32 GB) mediante cuantizacion NVFP4 de los pesos de expertos, con offloading automatico a memoria del sistema cuando el modelo no cabe integramente en VRAM. Es relevante porque demuestra la viabilidad de servir modelos MoE grandes en hardware de gama alta consumer con un motor de inferencia especializado, aunque queda restringido al ecosistema GInfer/GChat de Sectile Labs.

La informacion disponible procede unicamente de la model card del repositorio; no hay datos publicados de benchmarks, idiomas soportados ni detalles del entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun la nomenclatura A3B del modelo base |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos de expertos); drafter en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GInfer (fichero unico `.ginfer`); upstream en safetensors NVFP4 |
| Tamano del paquete | 34.502.459.392 bytes (34,5 GB) |
| Tensor-parallel size | 1 (una GPU) |
| Drafter incluido | DFlash2 en BF16 |
| SHA-256 | `f54b5df154567d3a36b38b958fe7c52b945f5550092e459854ae52e5e908696c` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. Los pesos de expertos provienen de RadixArk/Qwen4-35B-A3B-NVFP4, ya cuantizados en NVFP4, y el drafter BF16 proviene de RadixArk/Qwen4-35B-A3B-Dflash2. Sectile Labs convirtio estos pesos al formato propietario GInfer sin modificar los pesos NVFP4 originales.

La innovacion principal del paquete es la decodificacion especulativa mediante el drafter DFlash2 en BF16, que acelera la generacion autoregresiva, y un drafter MTP (multi-token prediction) integrado que se usa especificamente en peticiones de imagen. El motor GInfer realiza en tiempo de carga una comprobacion de memoria grafica y de sistema para decidir cuantos expertos mantiene en VRAM y cuantos en RAM del sistema. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en un MoE de 35B con 3B parametros activos por token.
- Razonamiento y generacion de codigo (capacidades propias de la familia Qwen4, no detalladas en la model card).
- Soporte de peticiones de imagen, gestionadas mediante el drafter MTP integrado; probado unicamente en RTX PRO 6000 Blackwell.
- Decodificacion especulativa con drafter DFlash2 en BF16 para acelerar la generacion de texto.
- Offloading automatico de expertos a memoria del sistema en GPUs con menos de 32 GB de VRAM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y soporte de agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en estacion de trabajo con RTX 5090 (32 GB): el modelo cabe integramente en VRAM gracias a la cuantizacion NVFP4 y al drafter DFlash2, permitiendo generar texto con latencia reducida sin depender de la nube.
- Servicio de generacion de texto en servidor con RTX PRO 6000 Blackwell (96 GB): el paquete completo de 34,5 GB deja margen amplio en VRAM para el contexto KV y peticiones concurrentes, adecuado para despliegues internos de alta carga.
- Procesamiento de peticiones multimodales de imagen en RTX PRO 6000 Blackwell: el drafter MTP integrado permite atender solicitudes con entrada de imagen, aunque el autor solo ha validado este flujo en esa GPU.
- Evaluacion y prototipado de modelos Qwen4 en formato NVFP4: el paquete permite probar la cuantizacion NVFP4 de un MoE de 35B con un unico fichero y verificacion de integridad mediante SHA-256.
- Despliegue en entornos con GPUs Blackwell de menos de 32 GB: el offloading automatico de expertos a RAM del sistema permite ejecutar el modelo aunque con mayor latencia, util para laboratorios con hardware limitado.
- Integracion en GChat: al ser un paquete disenado para GInfer y GChat, puede usarse como backend de un asistente conversacional interno sobre hardware NVIDIA Blackwell propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo se probo con texto en GeForce RTX 5090 (32 GB) y RTX PRO 6000 Blackwell (96 GB), y con imagen unicamente en RTX PRO 6000 Blackwell, sin cifras de latencia, throughput ni calidad.

## Requisitos de hardware

- VRAM estimada: 34,5 GB para el paquete completo en NVFP4; en GPUs con menos de 32 GB, GInfer mantiene parte de los expertos en RAM del sistema, lo que reduce el rendimiento.
- GPUs recomendadas: cualquier GPU NVIDIA Blackwell; probado en GeForce RTX 5090 (32 GB) y RTX PRO 6000 Blackwell (96 GB).
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) con offloading parcial; no cabe integramente en GPUs con menos de 32 GB.
- Opciones de despliegue: exclusivamente GInfer y GChat (motor propietario de Sectile Labs); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card advierte de que el offloading a RAM del sistema ralentiza las respuestas.
- Verificacion de integridad: ejecutar `sha256sum` sobre el fichero descargado y comparar con el hash de la tabla de especificaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SectileLabs/qwen4_35b_a3b_nvfp4 | 35B totales / 3B activos (MoE) | no disponible | GInfer (NVFP4) | Apache 2.0 | Solo GInfer/GChat |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | safetensors | Apache 2.0 | Hugging Face, ecosistema abierto |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (MoE) | no disponible | safetensors NVFP4 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter BF16 | no disponible | safetensors | Apache 2.0 | Hugging Face |

La diferencia clave frente a los modelos upstream es el formato: el paquete de SectileLabs solo funciona en GInfer/GChat, mientras que los originales de Qwen y RadixArk son utilizables en motores abiertos.

## Limitaciones y advertencias

- Restriccion de motor: el paquete solo se ejecuta en GInfer y GChat, el motor propietario de Sectile Labs para GPUs NVIDIA; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Restriccion de hardware: requiere GPUs NVIDIA Blackwell; no funciona en generaciones anteriores.
- Rendimiento degradado en GPUs de menos de 32 GB: el offloading de expertos a RAM del sistema ralentiza las respuestas.
- Soporte de imagen limitado: las peticiones de imagen solo se han probado en RTX PRO 6000 Blackwell, no en RTX 5090.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia: Apache 2.0 en el modelo base y en los componentes upstream, pero las licencias originales siguen aplicando a los pesos convertidos; el uso del formato GInfer puede estar sujeto a los terminos del motor de Sectile Labs.
- Sin benchmarks publicados: no hay datos de calidad, latencia ni throughput que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SectileLabs/qwen4_35b_a3b_nvfp4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Pesos NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4/tree/7d83fac3c8f038eebf69d6373e332853fb5001a7
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Licencia Apache 2.0 del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/blob/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8/LICENSE
