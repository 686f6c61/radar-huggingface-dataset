# SectileLabs/qwen36_35b_a3b_int

## Resumen

Sectile Labs publica `qwen36_35b_a3b_int`, un paquete de un solo archivo que empaqueta el modelo Qwen3.6-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos por token) en el formato propietario GInfer para su ejecucion en CPU y en GPU NVIDIA. El autor aplica cuantizacion round-to-nearest sobre los pesos originales en BF16: los expertos enrutados usan enteros de 4 bits y el resto de matrices de texto usan enteros de 8 bits, reduciendo el peso del paquete a aproximadamente 20,0 GB.

La relevancia practica de la publicacion es la distribucion en dos variantes: una de inferencia pura en CPU (`qwen36_35b_a3b_int_rtn.ginfer`) de 20,016,414,464 bytes y otra con soporte DFlash2 para una sola GPU NVIDIA (`qwen36_35b_a3b_int_df2.ginfer`) de 20,296,231,680 bytes, que incorpora un drafter Q4 y un perfil de enrutamiento para decidir que expertos residen en VRAM al arranque. Ambos paquetes incluyen la torre de vision del modelo base.

El publicador es Sectile Labs, y los pesos derivan de Qwen/Qwen3.6-35B-A3B y de incoai/Qwen3.6-35B-A3B-DFlash2, ambos bajo licencia Apache 2.0. El repositorio no registra descargas ni valoraciones en el momento de la consulta y la model card no documenta la longitud de contexto del modelo ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base Qwen3.6-35B-A3B; cuantizacion round-to-nearest sobre BF16 |
| Parametros totales | 35B (segun el nombre del modelo base, Qwen3.6-35B-A3B) |
| Parametros activos | 3B (según el sufijo A3B del nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 para expertos enrutados y INT8 para el resto de matrices de texto; drafter Q4 en la variante DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ginfer` (formato propietario de GInfer/GChat), archivo unico |
| Drafter incluido | Ninguno en la variante RTN; Q4 DFlash2 en la variante DF2 |
| Tamano en tensor-parallel | 1 |
| Tamano del paquete (RTN) | 20,016,414,464 bytes (~20,0 GB) |
| Tamano del paquete (DF2) | 20,296,231,680 bytes (~20,3 GB) |
| Torre de vision | Incluida en ambos paquetes |
| Libreria | ginfer |
| Tamano del repositorio | 40,3 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3.6-35B-A3B, una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que situa el coste computacional de la inferencia en el orden de un modelo denso de 3B aunque mantenga la cabeza de conocimiento de un modelo de 35B. La model card no describe la profundidad, el numero de expertos, el ratio de enrutamiento ni las innovaciones de atencion del modelo base.

Sectile Labs no reentrena los pesos: aplica cuantizacion round-to-nearest sobre los BF16 originales, con enteros de 4 bits para los expertos enrutados y enteros de 8 bits para las matrices de texto restantes, e incluye la torre de vision. La variante DF2 añade el drafter Q4 procedente de incoai/Qwen3.6-35B-A3B-DFlash2, convertido desde los pesos originales, junto con un perfil de enrutamiento que permite a GInfer seleccionar que expertos mantener en memoria de GPU en el arranque. Se trata de decodificacion especulativa asistida por drafter, no de un cambio en el modelo base. No se documentan datos de entrenamiento, composicion del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con la ventana de contexto del modelo Qwen3.6-35B-A3B (longitud no documentada en la model card).
- Procesamiento de imagenes, ya que ambos paquetes incluyen la torre de vision.
- Razonamiento y resolucion de tareas de codigo y matematicas propias de la familia Qwen3, en la medida en que las conserve el modelo base; la model card no las detalla.
- Inferencia en CPU mediante la variante RTN, sin necesidad de GPU.
- Inferencia en una unica GPU NVIDIA mediante la variante DF2, con decodificacion especulativa Q4 y gestion de expertos en VRAM por perfil de enrutamiento.
- Ejecucion desde un solo archivo, con verificacion de integridad via SHA-256.
- Soporte de tool calling, agentes, modo "thinking" y multilingueismo: no documentado en la model card del paquete; debe consultarse la ficha del modelo base Qwen3.6-35B-A3B.

## Casos de uso

- Despliegue en servidores sin GPU: la variante RTN de 20,0 GB permite ejecutar un modelo de 35B de parametros totales en maquinas de CPU con ~20 GB de RAM, lo que resulta util para entornos corporativos con CPU dedicada y sin acelerador.
- Estaciones de trabajo con una sola GPU: la variante DF2 esta dimensionada para un solo dispositivo NVIDIA con tensor-parallel 1 y un drafter Q4 que reduce la latencia por token en generacion autoregresiva.
- Procesamiento de documentos con imagenes: al incluir la torre de vision, el paquete sirve para tareas de extraccion de informacion, OCR semantico o descripcion de imagenes en entornos donde no se quiere un modelo multimodal adicional.
- Integracion en GChat: el aviso de la model card indica que los archivos estan pensados para GInfer y GChat, por lo que el caso natural es un asistente conversacional integrado en ese cliente.
- Distribucion reproducible en equipos internos: cada archivo va acompañado de su hash SHA-256, lo que facilita el control de integridad en despliegues automatizados y auditorias de procedencia.
- Prototipado rapido por un solo archivo: al estar todo el modelo en un unico `.ginfer`, se elimina la gestion de shards y configuraciones de tensor-parallel, reduciendo el tiempo de puesta en marcha en laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria RAM para la variante RTN: ~20,0 GB de peso en disco, mas memoria de trabajo para el runtime; se recomienda un sistema con al menos 24-32 GB de RAM.
- VRAM para la variante DF2: el paquete pesa 20,3 GB e incluye un drafter Q4 adicional; el perfil de enrutamiento indica que no todos los expertos residen en VRAM, por lo que conviene un dispositivo con 24 GB o mas (por ejemplo, RTX 4090, RTX A6000, L40S).
- GPU de gama profesional: el modelo cabe en tarjetas consumer de 24 GB en la variante DF2; no se documenta comportamiento en GPUs de 16 GB o inferiores.
- Ejecucion en CPU: posible con la variante RTN, segun la model card.
- Opciones de despliegue: exclusivamente GInfer y GChat, con libreria `ginfer`; no se anuncia soporte para vLLM, llama.cpp, Ollama ni TGI, ni exportacion a GGUF o safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SectileLabs/qwen36_35b_a3b_int (RTN/DF2) | 35B totales, 3B activos (MoE) | no disponible | no disponible | Apache 2.0 | GInfer / GChat, archivo unico `.ginfer` |
| Qwen/Qwen3.6-35B-A3B | 35B totales, 3B activos (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos originales |
| incoai/Qwen3.6-35B-A3B-DFlash2 | 35B totales, 3B activos (MoE) con drafter | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos originales |

Los tres modelos comparten base y licencia; la diferencia del paquete de Sectile Labs es la cuantizacion y el empaquetado en un solo archivo para su runtime. No se conocen datos de rendimiento de ninguno de ellos en la informacion disponible.

## Limitaciones y advertencias

- Dependencia total del runtime GInfer/GChat: los paquetes `.ginfer` no son pesos estandar (safetensors, GGUF) y no pueden cargarse en frameworks como transformers, vLLM o llama.cpp sin una conversion no documentada.
- Ausencia de benchmarks: no hay datos publicados del impacto de la cuantizacion INT4/INT8 en calidad frente a los BF16 originales.
- Contexto e idiomas no documentados: la model card no declara la longitud de contexto ni los idiomas soportados, lo que impide verificar su adecuacion a tareas de contexto largo o multilinguas.
- Riesgo de alucinacion inherente a un modelo de 35B totales con 3B activos: no hay evaluacion disponible que lo cuantifique.
- 4 bits en expertos enrutados: la cuantizacion round-to-nearest sin calibracion publicada puede degradar tareas de codigo o matematicas de forma no medida.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; el mantenimiento y la compatibilidad futura con el runtime no estan garantizados.
- Requisito de memoria: ~20 GB para cualquiera de los dos paquetes; no cabe en portatiles consumer de 16 GB.
- Licencia Apache 2.0, permisiva para uso comercial, siempre sujeta al cumplimiento de las condiciones del runtime GInfer/GChat, no descritas en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SectileLabs/qwen36_35b_a3b_int
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/995ad96eacd98c81ed38be0c5b274b04031597b0
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2/tree/51ef7b6923ad6c14cb1bb41c37a9041446496ab6
