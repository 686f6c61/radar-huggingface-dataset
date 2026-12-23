# yassinsolim/Qwen3.6-35B-A3B-Caldera

## Resumen

Qwen3.6-35B-A3B-Caldera es un paquete de pesos cuantizados en formato `.basalt` del modelo Qwen/Qwen3.6-35B-A3B, preparado por el usuario yassinsolim para su uso con Caldera, el port a AMD ROCm/HIP de la herramienta Basalt. El paquete agrupa en un unico archivo los pesos del modelo, el tokenizador, la plantilla de chat, la torre de vision y el drafter MTP, con el objetivo de simplificar el despliegue en GPUs AMD de las familias RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 bajo ROCm 7.x o superior.

El modelo base es un MoE de 35.000 millones de parametros totales con 3.000 millones activos (segun la nomenclatura A3B del nombre), y en esta variante los expertos enrutados se almacenan en formato NVFP4 (256 expertos, top 8), mientras que la atencion, las capas GDN y los expertos compartidos usan Q8_0. El repositorio ocupa 22,6 GB y requiere un minimo de 24 GB de VRAM, aunque con offload de expertos a RAM del sistema puede ejecutarse en GPUs de 16 GB.

Su relevancia radica en que habilita la inferencia de un modelo MoE grande en hardware AMD consumer y profesional mediante un runtime nativo HIP, con endpoint compatible con la API de OpenAI y decodificacion especulativa integrada via MTP drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen3.6; incluye capas GDN y torre de vision |
| Parametros totales | 35B (segun el nombre del modelo base Qwen3.6-35B-A3B) |
| Parametros activos | 3B (segun la nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de configuracion usa `max-context: 8192`) |
| Tipos de cuantizacion | NVFP4 para expertos enrutados (256 expertos, top 8); Q8_0 para atencion, GDN y expertos compartidos; KV cache int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo unico autocontenido con pesos, tokenizador, plantilla de chat, torre de vision y MTP drafter) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es una arquitectura de mezcla de expertos con 256 expertos enrutados y top-8 activacion, segun se detalla en la model card del paquete Caldera. La variante cuantizada conserva las capas de atencion y las capas GDN (probablemente Gated DeltaNet, aunque la model card no lo desarrolla) en Q8_0, mientras que los expertos enrutados se comprimen a NVFP4, lo que reduce el tamano del repo a 22,6 GB. El paquete incluye ademas una torre de vision y un drafter MTP (multi-token prediction) para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la innovacion tecnica concreta del modelo base mas alla de la propia arquitectura MoE y la inclusion del drafter MTP en el paquete. El runtime Caldera anade una capa de gestion de memoria que permite que los expertos que no caben en VRAM residan automaticamente en RAM del sistema, lo que constituye la principal innovacion de despliegue de este paquete.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Capacidades de vision, ya que el paquete incluye la torre de vision del modelo base.
- Decodificacion especulativa mediante el drafter MTP integrado en el archivo `.basalt`.
- Servidor con endpoint compatible con la API de OpenAI (`/v1/chat/completions`).
- Soporte de KV cache en int8 para reducir el consumo de memoria.
- Offload automatico de expertos MoE a RAM del sistema cuando la VRAM es insuficiente.
- Soporte de plantilla de chat incluida en el paquete.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking ni multilingues especificas.

## Casos de uso

- Inferencia local en GPUs AMD RDNA 2/3/3.5/4: el paquete esta disenado para ejecutarse con Caldera sobre ROCm 7.x+, lo que permite desplegar un MoE de 35B en tarjetas consumer AMD de 16 GB o 24 GB mediante offload de expertos a RAM.
- Servidor de chat compatible con OpenAI: el binario `basalt serve` expone `/v1/chat/completions`, por lo que puede integrarse como backend en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de codigo.
- Procesamiento de imagenes y texto: al incluir la torre de vision, el modelo puede usarse en tareas multimodales como descripcion de imagenes o preguntas visuales, siempre que el runtime exponga esa capacidad.
- Evaluacion comparativa de rendimiento en hardware AMD: el binario `basalt-bench` permite medir throughput y latencia del modelo en distintas GPUs RDNA para decidir configuraciones de despliegue.
- Prototipado de aplicaciones de razonamiento y codigo en entornos con GPU AMD: el modelo base Qwen3.6-35B-A3B esta orientado a tareas de razonamiento y generacion, y esta variante facilita su ejecucion en equipos AMD sin necesidad de GPUs NVIDIA.
- Despliegue con memoria limitada: en GPUs de 16 GB, el offload de expertos a RAM permite ejecutar el modelo a costa de mayor latencia, util para entornos de desarrollo o pruebas donde no se dispone de 24 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 24 GB o mas para el modelo completo; 16 GB con offload de expertos a RAM del sistema.
- GPUs compatibles: AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 bajo ROCm 7.x o superior.
- No se indica compatibilidad con GPUs NVIDIA ni con CUDA en la informacion proporcionada.
- Opciones de despliegue: runtime Caldera (port ROCm/HIP de Basalt), con servidor HTTP compatible con OpenAI y binario de benchmark (`basalt-bench`).
- El KV cache puede configurarse en int8; el ejemplo de configuracion usa `max-context: 8192`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Caldera | 35B totales, 3B activos | No disponible | Apache-2.0 | `.basalt` / Caldera (ROCm/HIP) | Cuantizacion NVFP4 + Q8_0, torre de vision, MTP drafter, offload a RAM |
| Qwen/Qwen3.6-35B-A3B | 35B totales, 3B activos | No disponible | Apache-2.0 | Pesos originales del modelo base | Modelo base sin cuantizar; runtime no especificado en la informacion |
| jesdga/Qwen3.6-35B-A3B-Basalt | 35B totales, 3B activos | No disponible | Apache-2.0 | `.basalt` / Basalt | Paquete original de Basalt para el que Caldera es el port a AMD |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (22 de diciembre de 2026), por lo que no hay evidencia publica de validacion por parte de la comunidad.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- No se especifica la longitud de contexto nativa del modelo base; el ejemplo de configuracion limita el contexto a 8192 tokens.
- El despliegue esta restringido a GPUs AMD con ROCm 7.x o superior; no se menciona soporte para NVIDIA/CUDA ni para CPU.
- El offload de expertos a RAM reduce los requisitos de VRAM pero incrementa la latencia; no se proporcionan cifras de rendimiento en ese modo.
- La licencia Apache-2.0 permite uso comercial, pero el paquete depende de un runtime (Caldera) cuya licencia no se detalla en la informacion disponible.
- Al ser una cuantizacion NVFP4/Q8_0, cabe esperar cierta perdida de calidad frente a los pesos originales, aunque no se cuantifica en la informacion proporcionada.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en produccion sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/yassinsolim/Qwen3.6-35B-A3B-Caldera
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio Caldera: https://github.com/yassinsolim/caldera
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Paquete Basalt original: https://huggingface.co/jesdga/Qwen3.6-35B-A3B-Basalt
