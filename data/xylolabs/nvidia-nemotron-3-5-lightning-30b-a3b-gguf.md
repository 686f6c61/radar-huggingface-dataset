# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por NVIDIA Corporation, publicado el 11 de agosto de 2026. Su arquitectura es hibrida: combina capas Mamba-2 (state space models) con bloques MoE y atencion clasica, lo que le permite manejar contextos muy largos con un coste computacional reducido. Con 30.000 millones de parametros totales y solo 3.000 millones activos por token, esta disenado para despliegue eficiente en una unica GPU de 80 GB.

La ficha que nos ocupa corresponde a la cuantizacion GGUF Q4_K_M publicada por Xylolabs, orientada a `llama.cpp` y a equipos con 24-32 GB de memoria. El modelo base soporta una longitud de contexto de hasta 1 millon de tokens en configuraciones de un H100 (256K validados en una sola GPU) y ofrece un modo de razonamiento configurable mediante la plantilla de chat.

Su relevancia actual radica en que combina una ventana de contexto extrema, un coste de inferencia de solo 3B parametros activos y una licencia abierta OpenMDW-1.1, lo que lo hace atractivo para despliegues en produccion con requisitos de contexto largo y para investigacion sobre arquitecturas hibridas SSM+MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Mamba-2 + MoE + Attention |
| Parametros totales | 30B (32.913.266.240 segun metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1M tokens (256K validados en 1x H100 80GB); 32K recomendados en la cuantizacion Q4_K_M |
| Tipos de cuantizacion | Q4_K_M (GGUF, 25.27 GB), BF16 (referencia upstream), NVFP4 (variante oficial de NVIDIA) |
| Idiomas soportados | Ingles (y lenguajes de programacion), espanol, frances, aleman, italiano, japones; metadatos del Hub: en, ko |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (llama.cpp), BF16 (safetensors en el modelo base), NVFP4 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina capas Mamba-2 (modelos de espacio de estados) con bloques de mezcla de expertos (MoE) y capas de atencion tradicional. Esta combinacion permite escalar la longitud de contexto de forma mas eficiente que un transformer puro, reduciendo el coste de memoria y computo asociado a la atencion cuadratica. El modelo tiene 30B parametros totales con 3B activos por token, lo que se traduce en un coste de inferencia equivalente al de un modelo denso de ~3B.

Los datos de preentrenamiento tienen fecha de corte en septiembre de 2025 y los de postentrenamiento en mayo de 2026. El desarrollo del modelo se realizo entre diciembre de 2025 y mayo de 2026. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni especifica si se aplicaron tecnicas de RLHF o DPO.

Una innovacion destacable es el soporte de decodificacion especulativa DSpark, orientada a despliegues de baja concurrencia en centros de datos. Ademas, el modelo permite activar o desactivar el modo de razonamiento mediante la variable `enable_thinking` en la plantilla de chat, lo que facilita alternar entre respuestas rapidas y razonamiento extendido segun la tarea.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat compatible con `llama.cpp --jinja`.
- Modo de razonamiento configurable (activado o desactivado) mediante la plantilla de chat.
- Capacidades multilingues: ingles, espanol, frances, aleman, italiano, japones y lenguajes de programacion.
- Ventana de contexto muy extendida (hasta 1M tokens en configuraciones de datacenter; 256K en una sola H100; 32K en la cuantizacion Q4_K_M).
- Adecuado para tareas de generacion de codigo y lenguajes de programacion (mencionado explicitamente en la model card).
- Soporte de cuantizacion NVFP4 oficial para despliegue optimizado en hardware NVIDIA.
- Compatible con endpoints (tag `endpoints_compatible` en el Hub).
- No se menciona soporte explicito de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 256K tokens en una sola GPU y a su modo de razonamiento desactivable para respuestas rapidas.
- Analisis de documentos extensos: con hasta 1M tokens de contexto en configuraciones de datacenter, es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo completas.
- Generacion de codigo en produccion: la model card indica soporte para lenguajes de programacion; puede integrarse en pipelines de generacion asistida de codigo con la cuantizacion Q4_K_M en GPUs de 24-32 GB.
- Despliegue en hardware consumer o de gama media: la cuantizacion Q4_K_M (25.27 GB) permite ejecutar el modelo en una GPU de 24 GB con offload o en una de 32 GB con contexto de 32K, lo que facilita prototipado y evaluacion local.
- Razonamiento multi-paso con coste controlado: al activar el modo de razonamiento y aprovechar que solo se activan 3B parametros por token, se obtiene razonamiento extendido con un coste de inferencia bajo.
- Investigacion y postentrenamiento: el modelo base BF16 esta pensado para SFT, RL, destilacion, adaptacion a dominio y creacion de variantes cuantizadas, segun la model card.
- Despliegue en centros de datos con baja concurrencia: la decodificacion especulativa DSpark esta orientada a este escenario, mejorando la latencia en configuraciones de un solo usuario o pocos usuarios concurrentes.

## Benchmarks y rendimiento

La model card de la cuantizacion GGUF publica metricas de fidelidad frente a los pesos BF16 de referencia (WikiText-2, via `llama.cpp`):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 25.266 GB | 0.006790 | 96.598% | 0.011575 | 95.618% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 25.27 GB para la cuantizacion Q4_K_M; BF16 completo requiere una GPU de 80 GB (H100 o A100) para despliegue en una sola tarjeta.
- GPU recomendadas: NVIDIA Blackwell (GB200, B200), Hopper (H100, H200) y Ampere (A100) para BF16; para la cuantizacion Q4_K_M basta una GPU de 32 GB (por ejemplo, RTX 5090 o A6000) o una de 24 GB con offload parcial.
- Cabe en GPU consumer: si, con la cuantizacion Q4_K_M en GPUs de 24 GB (con offload) o 32 GB, con contexto de 32K.
- Opciones de despliegue: `llama.cpp` (requiere build cd959ba o posterior, con `--jinja`), vLLM y SGLang para BF16, y la variante NVFP4 oficial de NVIDIA para inferencia optimizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card menciona decodificacion especulativa DSpark para mejorar latencia en baja concurrencia, pero sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas. Como referencia estructural, la model card menciona la variante oficial NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 como opcion optimizada para despliegue, y el propio modelo base BF16 como referencia de precision completa. No se han encontrado en la informacion disponible modelos comparables de la misma categoria (MoE hibrida Mamba-2 + atencion con 30B totales y 3B activos) con datos de rendimiento publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de sus fuentes, pero no hay documentacion al respecto.
- Riesgo de alucinacion: no se cuantifica en la model card; debe asumirse el riesgo habitual en modelos generativos, especialmente en modo de razonamiento desactivado.
- Limitaciones de contexto o idioma: aunque la model card lista varios idiomas (espanol, frances, aleman, italiano, japones), los metadatos del Hub solo declaran ingles y coreano; el rendimiento en idiomas distintos del ingles no esta cuantificado. La cuantizacion Q4_K_M esta validada para 32K de contexto, muy por debajo del maximo de 1M del modelo base.
- Restricciones de licencia: OpenMDW-1.1 es una licencia abierta, pero deben revisarse sus terminos concretos (incluido el archivo NOTICE de atribucion) antes de uso comercial.
- Caveats para produccion: la cuantizacion Q4_K_M introduce una divergencia medible frente a BF16 (KL de 0.006790 en WikiText-2, top-1 del 96.598%); para tareas sensibles a la precision conviene evaluar la variante NVFP4 o BF16. La decodificacion especulativa DSpark esta orientada a baja concurrencia, no a cargas de alta concurrencia. El modelo requiere una version concreta de `llama.cpp` (cd959ba o posterior) para funcionar correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Chat en build.nvidia.com: https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- `llama.cpp` (build cd959ba): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
