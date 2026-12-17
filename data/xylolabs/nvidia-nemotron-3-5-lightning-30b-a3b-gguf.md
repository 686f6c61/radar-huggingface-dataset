# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA Corporation, con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Emplea una arquitectura hibrida que combina capas Mamba-2, capas de atencion y bloques MoE, lo que le permite gestionar contextos muy largos con un coste computacional reducido en comparacion con un transformer denso equivalente.

La version aqui documentada es una cuantizacion GGUF Q4_K_M (25,3 GB) publicada por Xylolabs para su uso con `llama.cpp`, manteniendo el tokenizer y la plantilla de chat originales. El modelo base en BF16 esta orientado a personalizacion (SFT, RL, destilacion) y evaluacion a precision completa, mientras que esta variante cuantizada facilita el despliegue en equipos con 24-32 GB de memoria.

Su relevancia actual radica en la combinacion de eficiencia MoE, contexto declarado de hasta 1 millon de tokens (256K en una unica H100), modo de razonamiento configurable mediante plantilla de chat y decodificacion especulativa DSpark para despliegues de baja concurrencia en centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Mamba-2 + MoE + Attention |
| Parametros totales | 30B (32.913.266.240 segun metadatos del Hub) |
| Parametros activos | 3B (aproximadamente) |
| Longitud de contexto | Hasta 1M tokens en BF16 sobre GB200/B200 o 8x H100; 256K en una unica H100 80GB; 32K con la cuantizacion Q4_K_M en 32 GB de memoria |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base se distribuye en BF16 y existe una variante NVFP4 de NVIDIA |
| Idiomas soportados | Ingles (y lenguajes de programacion), espanol, frances, aleman, italiano, japones segun la model card upstream; la ficha del Hub de la cuantizacion declara en y ko |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (cuantizacion); BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida MoE que integra capas Mamba-2 (modelo de espacio de estados), capas de atencion y bloques de mezcla de expertos. Con 30B parametros totales y aproximadamente 3B activos, el coste de inferencia por token se aproxima al de un modelo denso de 3B, lo que explica la designacion "Lightning". La combinacion de Mamba-2 con atencion permite escalar la longitud de contexto a 1M tokens en configuraciones multi-GPU o Blackwell, y a 256K en una unica H100 80GB, donde el limite es de memoria.

Los datos de preentrenamiento tienen fecha de corte en septiembre de 2025 y los de postentrenamiento en mayo de 2026. La model card upstream menciona procesos de postentrenamiento (SFT, RL, destilacion) como casos de uso recomendados, aunque no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. Entre las innovaciones tecnicas destacadas figuran el modo de razonamiento configurable mediante la plantilla de chat (`enable_thinking=True/False`) y la decodificacion especulativa DSpark, orientada a despliegues de baja concurrencia en centro de datos.

## Capacidades

- Generacion de texto conversacional y de proposito general, con plantilla de chat integrada.
- Modo de razonamiento activable o desactivable mediante plantilla de chat (etiquetas think).
- Capacidad de codigo y lenguajes de programacion, segun la model card upstream.
- Capacidades multilingues: ingles, espanol, frances, aleman, italiano y japones en el modelo base; la cuantizacion declara en y ko en el Hub.
- Soporte de contextos muy largos: hasta 1M tokens en configuraciones de alta gama y 256K en una unica H100 80GB; 32K con la cuantizacion Q4_K_M.
- Decodificacion especulativa DSpark para acelerar la inferencia en despliegues de baja concurrencia.
- Orientado a personalizacion: SFT, RL, destilacion y adaptacion a dominio sobre el modelo base.
- No se menciona soporte explicito de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: la ventana de contexto de 32K en la cuantizacion (y hasta 256K en BF16) permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta sin truncar.
- Analisis de documentos largos en local: con 32K de contexto y 25,3 GB de pesos, un equipo con 32 GB de memoria puede procesar informes, contratos o expedientes completos sin enviar datos a la nube.
- Generacion de codigo asistida: la model card upstream indica soporte de lenguajes de programacion; el modelo puede integrarse en editores o pipelines de revision mediante `llama.cpp` con plantilla de chat Jinja.
- Razonamiento configurable en produccion: activar o desactivar el modo de razonamiento segun la tarea permite reducir latencia en consultas simples y aumentar precision en tareas complejas.
- Despliegue en estaciones de trabajo con GPU consumer: la cuantizacion Q4_K_M cabe en 24-32 GB, habilitando inferencia local en RTX 4090 o GPUs de 24 GB con offload parcial.
- Adaptacion a dominio: el modelo base BF16 esta pensado para SFT, RL y destilacion, de modo que equipos de investigacion pueden ajustarlo a dominios verticales (legal, sanitario, financiero) antes de cuantizar.
- Evaluacion y benchmarking de arquitecturas hibridas: investigadores pueden comparar el rendimiento de Mamba-2 + MoE + Attention frente a transformers densos en tareas de contexto largo.

## Benchmarks y rendimiento

La cuantizacion Q4_K_M publica metricas de fidelidad frente a los pesos BF16 del modelo base, medidas con WikiText-2 en `llama.cpp`:

| Metrica | Valor |
|---|---|
| Tamano del fichero | 25,266 GB |
| WikiText-2 KL | 0,006790 |
| WikiText-2 top-1 | 96,598% |
| Held-out KL | 0,011575 |
| Held-out top-1 | 95,618% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 25,3 GB para el fichero Q4_K_M completo; con offload parcial puede ejecutarse en 24 GB de memoria.
- GPU recomendadas para el modelo base BF16: 1x H100 80GB o 1x A100 80GB para despliegue en una sola GPU; GB200 y B200 para contexto de 1M; 8x H100 con TP8 + EP para 1M en Hopper.
- GPU consumer: la cuantizacion Q4_K_M cabe en GPUs de 24 GB (por ejemplo RTX 4090) con offload, y de forma completa en 32 GB.
- Opciones de despliegue: `llama.cpp` (commit cd959ba o posterior) con `llama-cli -m ... --jinja -c 8192 -ngl 99`; vLLM y SGLang para el modelo base BF16 segun la matriz de hardware de NVIDIA.
- Ficheros auxiliares: `imatrix.gguf` de 55,326 MB para calibracion de cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B (Q4_K_M, esta ficha) | 30B totales / 3B activos | 32K en Q4_K_M; hasta 1M en BF16 | OpenMDW-1.1 | GGUF en Hugging Face; BF16 y NVFP4 de NVIDIA |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 | 30B totales / 3B activos | Hasta 1M en hardware Blackwell segun model card | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | Hasta 1M en GB200/B200 y 8x H100; 256K en 1x H100 | OpenMDW-1.1 | Hugging Face (NVIDIA) |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como todo LLM entrenado con datos web, puede reflejar sesgos de sus datos de preentrenamiento.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en la informacion disponible.
- Limitaciones de contexto: la cuantizacion Q4_K_M reduce el contexto operativo a 32K segun la tabla de hardware de la model card, frente a 256K-1M del modelo base BF16.
- Idiomas: la model card upstream lista ingles, espanol, frances, aleman, italiano y japones, pero la ficha del Hub de la cuantizacion solo declara en y ko; conviene validar el rendimiento en espanol antes de usarlo en produccion.
- Restricciones de licencia: OpenMDW-1.1; es necesario revisar los terminos completos y el fichero NOTICE para atribucion antes de uso comercial.
- Caveat de produccion: la cuantizacion Q4_K_M introduce una divergencia KL de 0,006790 en WikiText-2 respecto a BF16; para tareas sensibles a precision puede ser preferible el modelo base o la variante NVFP4.
- Requiere `llama.cpp` en commit cd959ba o posterior para soportar la arquitectura Mamba-2 hibrida y la plantilla Jinja.

## Enlaces

- Cuantizacion GGUF: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Chat en build.nvidia.com: https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio `llama.cpp` (commit cd959ba): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
