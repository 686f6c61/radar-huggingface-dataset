# strangehuman/OCC-4B-Heretic-T10-IQ4_XS-GGUF

## Resumen

OCC-4B-Heretic-T10-IQ4_XS-GGUF es una cuantizacion GGUF en formato IQ4_XS (2,44 GiB) de OCC-4B, un modelo de 4.326.350.848 de parametros derivado de Qwen3.5-4B. La publica el usuario strangehuman de forma independiente a OCC y Qwen, y combina la fusion de un adaptador Heretic sobre los pesos originales con una posterior cuantizacion mixta IQ4_XS en 393 tensores GGUF.

El interes de esta variante radica en que la modificacion Heretic reduce deliberadamente el comportamiento de rechazo: en la busqueda previa a la exportacion se registraron 10 marcadores de rechazo sobre 100 con una divergencia KL de 0,0954 respecto al modelo base. Es un modelo solo de texto, orientado a conversacion y tool calling, sin proyector de vision, y con plantilla de chat y tokenizador incluidos en el propio archivo para ejecutarse de forma autonoma en llama.cpp.

Su relevancia ahora es practica: permite ejecutar un modelo de 4B con ventanas configuradas de 65.536 y 131.072 tokens sobre una GPU de consumo de 4 GiB (Radeon Pro WX 3200, Vulkan, llama.cpp b13792), con cache KV en Q4_0. No obstante, el autor lo etiqueta explicitamente como uso de investigacion por su reduccion de rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (transformer, segun metadatos GGUF) |
| Parametros totales | 4.326.350.848 (~4,33B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 y 131.072 tokens configurados con cache KV Q4_0 |
| Tipos de cuantizacion | IQ4_XS mixta (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2.618.136.704 bytes / 2,44 GiB, 393 tensores) |

Datos adicionales: modelo base occ-ai/OCC-4B (revision 4dcad63a), SHA-256 `c676afbca2af19c7ba4f897e32f27f6d18322e4d334d5e77821b2df2d2f8b38f`, runtime probado llama.cpp b13792 con Vulkan sobre Radeon Pro WX 3200 de 4 GiB.

## Arquitectura y entrenamiento

La arquitectura es `qwen35`, identificada por el autor del release como derivada de Qwen3.5-4B. OCC-4B se presenta como base de 4,33B parametros sobre la que se ha fusionado un adaptador Heretic ("t10") directamente en los pesos originales, y el resultado se ha cuantizado a IQ4_XS con una matriz de importancia (imatrix). El autor advierte que el archivo ya incorpora el adaptador fusionado, por lo que cargar un adaptador adicional aplicaria una segunda actualizacion.

La model card documenta un estudio comparativo entre dos variantes paralelas, T10 y T56, con dos metricas medidas antes de la exportacion a GGUF: marcadores de rechazo en una busqueda de 100 casos y divergencia KL frente al modelo base. T10 obtiene 10/100 marcadores y KL de 0,0954; T56 obtiene 5/100 y KL de 0,3869. El propio autor subraya que estas puntuaciones no ofrecen una estimacion de la seguridad, correccion o habilidad general del modelo final. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventanas configurables de hasta 131.072 tokens.
- Tool calling / function calling declarado en las etiquetas y verificado en las pruebas locales de tarea con herramientas.
- Razonamiento en modo thinking controlable mediante la opcion `enable_thinking` de `--chat-template-kwargs` (las pruebas locales lo desactivan).
- Capacidades multilingues: no disponible; las pruebas locales se hicieron con prompts en espanol y una prueba de escritura en ingles.
- Solo texto: el GGUF exportado no incluye proyector de vision.
- Compatible con endpoints: la etiqueta `endpoints_compatible` sugiere uso tras API compatible OpenAI (`/v1/chat/completions`).

## Casos de uso

- Asistente conversacional local: puede gestionar dialogos multi-turno con hasta 131.072 tokens de contexto configurados, lo que permite mantener documentos o historiales largos en una sola ventana en hardware de 4 GiB.
- Agentes con herramientas en entorno aislado: la etiqueta de tool calling y las pruebas locales de tarea con herramientas (36,28 s de tarea total a 128k) lo hacen adecuado para prototipos de agentes que invocan funciones, siempre con permisos minimos.
- Generacion de texto asistida en escritorio: la variante IQ4_XS de 2,44 GiB cabe en GPU consumer modestas y permite redaccion de invitaciones, correos o borradores desde una aplicación local.
- Investigacion sobre alineacion y rechazo: las variantes Heretic T10 y T56 ofrecen dos puntos de comparacion controlados (KL 0,0954 frente a 0,3869; 10/100 frente a 5/100 marcadores) para estudiar el efecto de reducir el comportamiento de rechazo.
- Evaluacion de cuantizacion con imatrix: comparar IQ4_XS frente a los pesos originales de OCC-4B en tareas de recuperacion de contexto largo, como la prueba local de 128k que requeria recuperarse de una ruta de archivo incorrecta.
- Integracion en pipelines con llama.cpp: el servidor de llama.cpp expone `/v1/chat/completions` en loopback, lo que permite conectar el modelo a scripts de CI o automatizaciones locales sin dependencias en la nube.
- Pruebas de eficiencia en tarjetas antiguas: caso documentado por el autor sobre Radeon Pro WX 3200 de 4 GiB con backend Vulkan, util como referencia de rendimiento en hardware no NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los unicos datos son las mediciones del estudio Heretic y el rendimiento local del autor:

| Metrica | T10 | T56 |
|---|---:|---:|
| Marcadores de rechazo (busqueda de 100) | 10/100 | 5/100 |
| Divergencia KL frente al base | 0,0954 | 0,3869 |
| Prueba local 128k | Conserva los detalles de la invitacion; se recupera de una ruta incorrecta | Lee el archivo a la primera; omite el cafe en la invitacion |

Rendimiento local de T10 (llama.cpp b13792, Vulkan, Radeon Pro WX 3200 4 GiB, prompts cortos en espanol, una ejecucion por fila):

| Ventana | Decodificacion fija de 128 tokens | Prompt inicial de herramienta | Decodificacion de turno con herramienta | Tarea completa con herramienta |
|---|---:|---:|---:|---:|
| 64k | 11,35 tok/s | 59,50 tok/s | 7,41 tok/s | 38,26 s |
| 128k | 10,32 tok/s | 55,66 tok/s | 9,76 tok/s | 36,28 s |

El autor aclara que la ventana configurada no se relleno en estas pruebas y que el protocolo de benchmarks explica las diferencias entre throughput de prompt, decodificacion y tiempo transcurrido.

## Requisitos de hardware

- VRAM en disco/formato: el archivo GGUF ocupa 2,618 GB (2,44 GiB) en cuantizacion IQ4_XS; a la inferencia hay que sumar la cache KV en Q4_0 y los buffers de computo.
- Prueba documentada: funciona en una Radeon Pro WX 3200 de 4 GiB con llama.cpp, Vulkan y `--fit on --fit-target 400 --fit-ctx 131072`.
- GPU recomendadas: no disponibles; el autor solo documenta la Radeon Pro WX 3200. Por tamano, cabe en general en tarjetas de 6-8 GB de VRAM con cuantizacion IQ4_XS y cache KV cuantizada.
- Opciones de despliegue: llama.cpp (backend Vulkan verificado; el autor indica `-dev none -ngl 0` para ejecucion solo en CPU), servidor `llama-server` con `--jinja` y API compatible OpenAI.
- Latencia y throughput: 10,32-11,35 tok/s de decodificacion fija, 55,66-59,50 tok/s de prompt inicial y 7,41-9,76 tok/s de decodificacion en turno con herramienta, segun ventana (64k/128k).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCC-4B-Heretic-T10 (este) | ~4,33B | 65k y 128k configurados | 10/100 marcadores, KL 0,0954 | Apache-2.0 | GGUF IQ4_XS, 2,44 GiB |
| OCC-4B-Heretic-T56 | ~4,33B | no disponible en la informacion | 5/100 marcadores, KL 0,3869 | Apache-2.0 | GGUF IQ4_XS |
| occ-ai/OCC-4B | ~4,33B | no disponible en la informacion | Modelo base de referencia | no disponible en la informacion | pesos originales |
| Qwen3.5-4B | ~4B | no disponible en la informacion | Base declarada por OCC | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Uso de investigacion: la modificacion reduce deliberadamente el comportamiento de rechazo; el modelo puede seguir instrucciones no seguras.
- Riesgo de alucinacion operativa: el autor advierte de que puede inventar rutas de archivos y producir llamadas a herramientas incorrectas. Deben aislarse las herramientas, conceder permisos minimos y revisar las acciones con consecuencias.
- Sesgos: no disponibles en la informacion proporcionada.
- Idiomas: no se declaran idiomas soportados; las pruebas locales usaron espanol e ingles.
- Ausencia de vision: el GGUF exportado no incluye proyector de vision.
- Advertencia sobre el adaptador: el adaptador ya esta fusionado; cargar otro aplicaria una segunda actualizacion.
- Validez de las metricas: los 10/100 marcadores y el KL 0,0954 se midieron antes de la exportacion a GGUF y no estiman seguridad, correccion ni habilidad general del modelo cuantizado.
- Licencia: Apache-2.0 en este repo; deben consultarse LICENSE y NOTICE del release, que incluyen la licencia upstream y el aviso de modificacion.
- Uso comercial: no se especifican restricciones adicionales mas alla de Apache-2.0, pero la reduccion de rechazos y los riesgos de tool calling desaconsejan despliegues en produccion sin revision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangehuman/OCC-4B-Heretic-T10-IQ4_XS-GGUF
- Archivo GGUF: https://huggingface.co/strangehuman/OCC-4B-Heretic-T10-IQ4_XS-GGUF/resolve/v1.0/OCC-4B-heretic-t10-IQ4_XS.gguf
- Variante T56: https://huggingface.co/strangehuman/OCC-4B-Heretic-T56-IQ4_XS-GGUF
- Modelo base OCC-4B: https://huggingface.co/occ-ai/OCC-4B
- Revision base: https://huggingface.co/occ-ai/OCC-4B/tree/4dcad63aff62cb87d86f5c7c7899cd438f95db53
- Base declarada Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor: https://huggingface.co/strangehuman
- Documentacion del repo (relativa al modelo): docs/GUIDE.md, docs/METHOD.md, docs/BENCHMARKS.md, data/provenance.json, data/benchmarks.csv, scripts/calibration.py, scripts/measure.py, SHA256SUMS
