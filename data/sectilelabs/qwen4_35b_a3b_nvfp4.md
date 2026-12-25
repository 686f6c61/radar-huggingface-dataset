# SectileLabs/qwen4_35b_a3b_nvfp4

## Resumen

Qwen4-35B-A3B NVFP4 es un paquete de pesos cuantizados en formato NVFP4 del modelo Qwen4-35B-A3B, distribuido por Sectile Labs en un unico fichero propietario con extension `.ginfer`. El modelo base, desarrollado por Qwen, emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun indica la nomenclatura A3B. Los pesos de expertos en NVFP4 proceden del repositorio RadixArk/Qwen4-35B-A3B-NVFP4 y el drafter BF16 DFlash2 (para decodificacion especulativa) de RadixArk/Qwen4-35B-A3B-Dflash2.

La relevancia de este paquete es practica: condensa el modelo en un unico fichero de 34,5 GB ejecutable exclusivamente en GInfer, el motor de inferencia de Sectile Labs para GPU NVIDIA, y GChat. El autor indica que funciona en cualquier GPU Blackwell y que en tarjetas con menos de 32 GB el motor mantiene parte de los expertos en memoria del sistema, lo que ralentiza las respuestas. Se ha probado con texto en RTX 5090 (32 GB) y RTX PRO 6000 Blackwell (96 GB), y con imagenes solo en la RTX PRO 6000.

La licencia declarada es Apache 2.0, heredada de los modelos upstream, aunque el formato de ejecucion es propietario y no es portable a otros motores como llama.cpp, vLLM u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun nomenclatura Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (segun nombre del modelo) |
| Parametros activos | 3.000 millones (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos de expertos) + drafter BF16 DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (upstream); formato GInfer propietario |
| Formato de pesos | `.ginfer` (unico fichero, 34.502.459.392 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Este paquete concreto sustituye los pesos de los expertos por una version cuantizada en NVFP4 (formato de 4 bits de NVIDIA para Blackwell) y anade un drafter BF16 DFlash2 para decodificacion especulativa, con tensor-parallel size 1 (una sola GPU).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales mas alla de la cuantizacion NVFP4 y la decodificacion especulativa con drafter. El autor indica que en GPUs con menos de 32 GB el motor mantiene algunos expertos en RAM del sistema, lo que afecta a la latencia.

## Capacidades

- Generacion de texto en el motor GInfer y en GChat (unico entorno de ejecucion soportado).
- Procesamiento de peticiones con imagenes: el autor indica que ha probado peticiones de imagen, aunque solo en la RTX PRO 6000 Blackwell (96 GB).
- Decodificacion especulativa mediante el drafter BF16 DFlash2 incluido en el paquete.
- Razonamiento, codigo y matematicas: no disponible como capacidad documentada explicitamente en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU Blackwell: el paquete se carga como un unico fichero en GInfer y se ejecuta en una sola GPU, lo que simplifica la puesta en marcha en entornos con RTX 5090 o RTX PRO 6000 sin configurar pipelines de conversion.
- Asistente conversacional dentro de GChat: el autor indica que el fichero esta pensado para ejecutarse en GChat, por lo que encaja en flujos de chat de Sectile Labs con el modelo ya empaquetado.
- Prototipado rapido de aplicaciones MoE cuantizadas: al incluir drafter de decodificacion especulativa, permite medir latencia real de un MoE de 35B en 4 bits en hardware Blackwell antes de invertir en infraestructura mayor.
- Evaluacion de cuantizacion NVFP4 en produccion: util para comparar calidad y velocidad de NVFP4 frente a BF16 sobre el mismo modelo base en tareas de texto.
- Procesamiento de peticiones con imagenes en entornos de alta VRAM: el autor ha validado peticiones de imagen en RTX PRO 6000 Blackwell, por lo que es adecuado para cargas multimodales en ese perfil de hardware.
- Banco de pruebas interno de Sectile Labs: al ser un paquete con hash SHA-256 publicado, sirve para verificar integridad y reproducibilidad de despliegues en el motor GInfer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 34.502.459.392 bytes (aproximadamente 32,1 GiB), por lo que en GPUs con menos de 32 GB el motor mantiene parte de los expertos en RAM del sistema y las respuestas se ralentizan.
- GPU recomendadas: cualquier GPU NVIDIA Blackwell; el autor ha probado texto en GeForce RTX 5090 (32 GB) y RTX PRO 6000 Blackwell (96 GB), e imagenes solo en la RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB (con posible offload a RAM del sistema en tarjetas inferiores a 32 GB).
- Opciones de despliegue: exclusivamente GInfer y GChat; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SectileLabs/qwen4_35b_a3b_nvfp4 | 35B totales / 3B activos | no disponible | NVFP4 + drafter BF16 | Apache 2.0 (upstream) | Solo GInfer / GChat |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 (upstream) | Apache 2.0 | Hugging Face, formato estandar |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | Hugging Face, formato estandar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter BF16 | no disponible | BF16 | Apache 2.0 | Hugging Face, formato estandar |

## Limitaciones y advertencias

- El paquete solo se ejecuta en GInfer y GChat; no es portable a otros motores de inferencia.
- Requiere GPU NVIDIA Blackwell; no hay soporte documentado para generaciones anteriores.
- En tarjetas con menos de 32 GB se produce offload de expertos a RAM del sistema, con la consiguiente penalizacion de latencia.
- Las peticiones con imagenes solo se han probado en RTX PRO 6000 Blackwell (96 GB); el comportamiento en RTX 5090 con imagenes no esta documentado.
- No se informan idiomas soportados, longitud de contexto, benchmarks ni datos de entrenamiento.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 heredada de los modelos upstream, pero el formato `.ginfer` y el motor GInfer son propietarios de Sectile Labs; conviene revisar los terminos de uso del motor antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/SectileLabs/qwen4_35b_a3b_nvfp4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Pesos NVFP4 upstream: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4/tree/7d83fac3c8f038eebf69d6373e332853fb5001a7
- Drafter DFlash2 upstream: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Licencia del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/blob/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8/LICENSE
