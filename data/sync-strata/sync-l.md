# sync-strata/Sync-L

## Resumen

Sync-L es un pack de expertos re-cuantizado del modelo Qwen3.8-Flash-Next, desarrollado por el autor sync-strata y publicado en Hugging Face. Forma parte de una familia de cuatro variantes (Sync-XS, Sync-S, Sync-M y Sync-L), siendo esta la de mayor tamano. No se trata de un modelo entrenado desde cero, sino de una re-cuantizacion de los pesos del modelo base de Qwen, con el objetivo de reducir el espacio en disco y permitir su ejecucion en una unica GPU de consumo.

El modelo emplea una arquitectura MoE (Mixture of Experts) heredada del modelo base, con los expertos enrutados re-cuantizados a un formato trellis de la familia Gyro/QTIP, con mas bits por experto que la variante Sync-M. El repo ocupa 47,59 GB (44,32 GiB) y requiere ademas las partes compartidas (hiru2005/Sync-shared, unos 33,5 GB), por lo que el conjunto completo supera los 80 GB en disco.

Su relevancia radica en que permite ejecutar un modelo de gran tamano en hardware de consumo, siempre que se disponga de al menos 64 GB de RAM y una GPU NVIDIA RTX 30/40 (o RTX 50 en Linux). La contrapartida es que solo funciona con el motor propietario Sync-Strata 0.2.0 o superior (un fork de Strata), no es compatible con llama.cpp ni con el Strata original, y no es un formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de Qwen3.8-Flash-Next |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato trellis (familia Gyro/QTIP) con re-cuantizacion de expertos; pesos densos en el pack |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other") |
| Formato de pesos | Pack propietario Sync-Strata (`.bin`, `.txt`, `.json`); no es GGUF |

## Arquitectura y entrenamiento

Sync-L no es un modelo entrenado, sino una re-cuantizacion del modelo base Qwen3.8-Flash-Next. La arquitectura subyacente es MoE, con expertos enrutados que han sido re-cuantizados al formato trellis de la familia Gyro/QTIP, con mas bits por experto que Sync-M. El pack incluye ademas los pesos densos que el motor lee directamente del pack (`dense.bin`, `dense_nq.bin`), mientras que los pesos restantes (embeddings, tabla n-gram/PLE, etc.) residen en el repositorio compartido `hiru2005/Sync-shared`.

La calibracion de la cuantizacion se realizo sobre texto publico (codigo, documentacion, articulos de enciclopedia, varios idiomas y trazas de agentes) y sobre algunos textos generados a partir de los registros de chat del propio autor. El texto de calibracion no se distribuye. No hay informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y decodificacion en ingles, japones, codigo y JSON (segun los tests de velocidad jbench del autor).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.8-Flash-Next.
- Soporte multilingue (la calibracion incluye varios idiomas, aunque no se detallan cuales).
- Capacidad de copia de texto y tareas de contexto largo (prefill medido a 4k y 32k tokens).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.
- No se documenta soporte de vision ni audio (aunque las partes compartidas mencionan un `mmproj` opcional).

## Casos de uso

- Ejecucion local en PC de gama alta: un usuario con 64 GB de RAM o mas y una RTX 3080/4090 puede ejecutar el modelo en local mediante la app Sync-Strata, seleccionando Sync-L en la lista de modelos o dejando que "auto" lo elija.
- Generacion de codigo en local: el modelo muestra buen rendimiento en tareas de codigo (incluido en jbench) y puede usarse como asistente de programacion sin depender de la nube, siempre que se acepte el motor propietario.
- Procesamiento de documentos largos: el prefill medido a 32k tokens (1.955 tok/s en RTX 3080, 8.498 tok/s en RTX 5090) lo hace adecuado para resumir o analizar documentos extensos en local.
- Prototipado e investigacion: al ser un modelo experimental, es util para estudiar el impacto de la re-cuantizacion trellis en la calidad (KL de 0,1025 frente al original) y comparar con otras variantes Sync.
- Despliegue en estaciones de trabajo con una sola GPU: el pack esta disenado para una unica GPU de consumo, lo que simplifica el despliegue frente a configuraciones multi-GPU.
- Tareas de agente y trazas: la calibracion incluye trazas de agentes, por lo que el modelo puede emplearse en flujos de agente simples, aunque no se documenta soporte formal de tool calling.
- Generacion multilingue (ingles/japones): util para aplicaciones que requieran ambos idiomas en local.

## Benchmarks y rendimiento

Calidad (eval_v4, 8 dominios, 1.400 ventanas; profesor = GGUF Q8_0 del modelo original):

| Metrica | Sync-L |
|---|---|
| KL respecto al modelo original (menor es mejor) | 0,1025 |

Velocidad (Sync-Strata 0.2.0, R10, tail skip 0; tok/s):

| PC | decode | prefill 4k | prefill 32k |
|---|---:|---:|---:|
| RTX 3080 12 GB, 32 GB RAM, Linux (mediana de 3 ejecuciones) | 37,4 | 974 | 1.955 |
| RTX 5090 32 GB, 123 GB RAM, Linux (mediana de 3 ejecuciones) | 256,1 | no disponible | 8.498 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM: 64 GB o mas (recomendado por el autor). Con menos RAM, parte del modelo se lee del SSD y la velocidad cae drasticamente.
- Disco: el pack (47,59 GB) mas las partes compartidas (unos 33,5 GB); se recomienda SSD NVMe.
- GPU: NVIDIA RTX 30/40 series con driver R580 o superior; RTX 50 confirmada en RTX 5090 bajo Linux (no verificada en Windows). Otras GPU segun la tabla del repositorio Sync-Strata.
- CPU: AVX2 requerido. Sistema: Windows 10/11 o Linux de 64 bits.
- VRAM estimada para inferencia: no disponible (el modelo reparte carga entre RAM y GPU).
- Cabe en GPU de consumo: si, en RTX 3080 12 GB y RTX 5090 32 GB (con 64 GB+ de RAM).
- Despliegue: exclusivamente mediante la app Sync-Strata 0.2.0 o superior. No compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia/throughput: ver tabla de velocidad (37,4 tok/s decode en RTX 3080; 256,1 tok/s en RTX 5090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sync-L | no disponible (MoE) | no disponible | 0,1025 | Qwen Community 1.0 | Hugging Face (sync-strata/Sync-L) |
| Sync-M | no disponible (MoE) | no disponible | no disponible (menos bits por experto) | Qwen Community 1.0 | Hugging Face (familia Sync) |
| Sync-S / Sync-XS | no disponible (MoE) | no disponible | no disponible | Qwen Community 1.0 | Hugging Face (familia Sync) |
| Qwen3.8-Flash-Next (original) | no disponible | no disponible | referencia (Q8_0) | Qwen Community 1.0 | Hugging Face (Qwen/Qwen3.8-Flash-Next) |

Los datos de parametros, contexto y calidad de las variantes Sync-M, Sync-S y Sync-XS no estan disponibles en la informacion proporcionada; el autor remite a las notas de la version 0.2.0 de Sync-Strata para comparaciones completas.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como "experimental"; no hay garantias de estabilidad ni de calidad en produccion.
- Compatibilidad restringida: solo funciona con Sync-Strata 0.2.0 o superior; no carga en llama.cpp ni en el Strata original.
- Requiere las partes compartidas (`hiru2005/Sync-shared`) ademas del pack; sin ellas el modelo no funciona.
- Requiere 64 GB de RAM o mas; con menos, el rendimiento se degrada por lectura desde SSD.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de alucinacion en la informacion disponible.
- Idiomas: no se detalla la lista completa de idiomas soportados; la calibracion incluye "varios idiomas" sin especificar.
- Licencia: Qwen Community License 1.0. Los productos comerciales con mas de 100 millones de usuarios activos mensuales o 20 millones de USD de ingresos mensuales deben mostrar el nombre del modelo; un negocio de Model-as-a-Service o asistente de trabajo con IA requiere una licencia separada de Qwen para uso comercial.
- El texto de calibracion incluye registros de chat del autor (no distribuidos), lo que puede introducir sesgos dificiles de auditar.
- No se documenta soporte formal de tool calling ni de modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/sync-strata/Sync-L
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Partes compartidas: https://huggingface.co/hiru2005/Sync-shared
- Repositorio Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Tabla de GPU soportadas: https://github.com/hiruhiru2005/sync-strata#supported-gpus
- Notas de la version 0.2.0: https://github.com/hiruhiru2005/sync-strata/releases/tag/v0.2.0
- Strata (original): https://github.com/Niko1221/Strata
- Gyro-S GGUF (agentionai): https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- llama.cpp / ggml: https://github.com/ggml-org/llama.cpp
- Donaciones (Ko-fi): https://ko-fi.com/hiruhiru2005
