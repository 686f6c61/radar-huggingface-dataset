# Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed

## Resumen

Inkling-2-Mini-MTPLX-Optimized-Speed es un empaquetado optimizado del modelo Inkling-2-Mini de Thinking Machines Lab, distribuido por el usuario Youssofal en Hugging Face. Se trata de una cuantizacion en 8 bits disenada especificamente para ejecutarse en Apple Silicon mediante MTPLX, una aplicacion y CLI para modelos locales en macOS que implementa decodificacion especulativa con multi-token prediction (MTP). El modelo base es un transformer MoE de 26.400 millones de parametros totales con 3.400 millones activos por token y una ventana de contexto de hasta 1 millon de tokens, orientado a codigo, agentes e imagenes.

La relevancia de este pack radica en que permite ejecutar un modelo MoE de gran tamano en Macs con 32 GB o mas de memoria unificada, manteniendo la torre de vision completa y la cabeza de borrador para decodificacion especulativa. El pack ocupa 17,2 GB de descarga (33,8 GB de repositorio) y emplea cuantizacion de 8 bits en proyecciones de atencion, embedding y cabeza de salida en grupos de 128, con pesos MXFP8 en la capa de expertos 20 y NVFP4 en las otras 23 capas de expertos, junto con calibracion offline de activaciones y una base de Hadamard firmada plegada en las proyecciones de atencion relativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con multi-token prediction (MTP) y torre de vision |
| Parametros totales | 26.400 millones (segun model card del modelo base) |
| Parametros activos | 3.400 millones (segun model card del modelo base) |
| Longitud de contexto | Hasta 1.000.000 de tokens (segun model card del modelo base) |
| Tipos de cuantizacion | 8 bits (grupos de 128) en atencion, embedding y salida; MXFP8 en expertos de capa 20; NVFP4 en capas de expertos 0-19 y 21-23; calibracion offline de activaciones (activation-aware rounding); base de Hadamard firmada plegada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mtplx, orientado a Apple Silicon / MLX) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura transformer de mezcla de expertos (MoE) con 26.400 millones de parametros totales y 3.400 millones activos por token. Incluye una torre de vision completa que permite procesar capturas de pantalla, diagramas y fotografias, y una cabeza de borrador (draft head) para multi-token prediction que habilita decodificacion especulativa: MTPLX genera varios tokens por adelantado con la cabeza de borrador y los verifica en una sola pasada del modelo completo, preservando la distribucion original del modelo.

El pack Optimized Speed aplica cuantizacion de 8 bits en proyecciones de atencion, cabeza de salida y embedding en grupos de 128, mantiene los pesos MXFP8 originales en la capa de expertos 20 junto con NVFP4 en las otras 23 capas de expertos (capas 0-19 desde NVFP4 original; capas 21-23 recodificadas de MXFP8 a NVFP4), y aplica calibracion offline de activaciones (activation-aware rounding) a las proyecciones de atencion y la cabeza de salida, con una base de Hadamard firmada plegada offline en las proyecciones y tablas de atencion relativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Generacion de codigo: el pack supera 6 de 6 pruebas ejecutables de codigo (3 tareas, 2 semillas cada una, temperatura 1.0).
- Capacidades de vision: procesa capturas de pantalla, diagramas y fotografias mediante la torre de vision completa incluida en el pack; en una prueba leyo el nombre de un test fallido y ambos conteos de una captura.
- Soporte de tool calling / function calling: en una prueba de turno de llamada a herramienta, invoco la herramienta solicitada con la ciudad indicada por el usuario.
- Decodificacion especulativa mediante multi-token prediction (MTP) con cabeza de borrador propia del modelo.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Asistencia de programacion local en Mac: el modelo puede generar y revisar codigo en un entorno local sin conexion, aprovechando la decodificacion especulativa de MTPLX para alcanzar hasta 123,8 tok/s de pico en un MacBook Pro M5 Max con 128 GB, lo que lo hace adecuado para bucles de edicion y prueba en el terminal.
- Analisis de capturas de pantalla y diagramas: la torre de vision completa permite introducir capturas de tests fallidos, diagramas de arquitectura o fotografias y extraer informacion estructurada, como demuestra la prueba de lectura de nombre de test y conteos.
- Agentes con llamadas a herramientas: el soporte de tool calling y la ventana de contexto de hasta 1M tokens permiten construir agentes multi-paso que mantienen estado de conversacion prolongado y ejecutan funciones externas.
- Servidor local de inferencia en macOS: mediante `mtplx serve` se puede exponer el modelo como servidor local para integrarlo en flujos de trabajo de desarrollo, con prefill medido de 2.397 tok/s en un prompt de 4.142 tokens.
- Procesamiento de documentos largos: la ventana de contexto de hasta 1M tokens permite analizar repositorios completos, documentacion extensa o registros de conversacion sin truncar.
- Prototipado de pipelines multimodal: al combinar vision, codigo y tool calling en un unico modelo local, sirve para validar prototipos de agentes visuales antes de desplegarlos en infraestructura cloud.
- Evaluacion comparativa de motores de inferencia: el pack esta disenado para comparar rendimiento frente a mlx-serve y oMLX en las mismas condiciones de sampler y semillas.

## Benchmarks y rendimiento

Los datos medidos por el autor en MTPLX 2.13 (22 de noviembre de 2026) sobre un MacBook Pro M5 Max con 128 GB, con el sampler del modelo (temperatura 1.0, top-p 1.0, top-k desactivado), son los siguientes. Se registraron sobre los pesos iniciales del pack antes de la actualizacion de layout de almacenamiento, calibracion de activaciones y base de atencion relativa plegada.

| Prueba | Resultado |
|---|---|
| Velocidad de decodificacion, pico (166 tokens, presion termica nominal) | 123,8 tok/s |
| Primer token en prompt nuevo de 4.142 tokens (una ejecucion, build de release) | 1,73 s, prefill a 2.397 tok/s |
| Mismo token top que los pesos oficiales, 256 posiciones tras prompt de 4.142 tokens | 247 de 256 (96,5%), divergencia KL media 0,0195 |
| Perdida en 6.140 tokens de codigo y prosa reales frente a pesos oficiales | -0,0007 nats por token (error estandar 0,0031, dentro del ruido) |
| Pruebas ejecutables de codigo (3 tareas, 2 semillas cada una, temperatura 1.0) | 6 de 6 superadas |
| Captura de pantalla de un test fallido | leyo el nombre del test y ambos conteos |
| Turno de llamada a herramienta | invoco la herramienta solicitada con la ciudad indicada |
| Memoria pico sirviendo un prompt de 4.142 tokens | 19,5 GiB |

Comparativa de motores en los mismos pesos oficiales de Inkling-2-Mini (20,2 GB, equivalente al pack Optimized Quality en MTPLX), medido el 23 de noviembre de 2026 en un MacBook Pro M5 Max con 128 GB:

| Prueba | MTPLX 2.13.2 | mlx-serve 26.11.4 pre-release | oMLX 0.8.3 |
|---|---:|---:|---:|
| Prompt de codigo, 4.142 tokens: primera peticion tras carga | 96,2 | 79,0 | 62,9 |
| Prompt de codigo, 4.142 tokens: peticion repetida | 90,5 | 73,9 | 57,6 |
| Prompt corto, 558 tokens | 75,0 | 72,3 | 56,8 |
| Respuesta larga, 1.500 tokens | 78,1 | 70,1 | 53,0 |
| Media de las cuatro pruebas | 85,0 | 73,8 | 57,6 |

Cada motor con su propio pack rapido (MTPLX Optimized Speed 17,2 GB, pack 8-bit de mlx-serve 18,7 GB, pack oQ4e de oMLX 16,9 GB):

| Prueba | MTPLX 2.13.2 | mlx-serve 26.11.4 pre-release | oMLX 0.8.3 |
|---|---:|---:|---:|
| Prompt de codigo, 4.142 tokens: primera peticion tras carga | 97,7 | 83,2 | 66,3 |
| Prompt de codigo, 4.142 tokens: peticion repetida | 101,2 | 85,6 | 74,9 |
| Prompt corto, 558 tokens | 95,0 | 90,5 | 69,8 |
| Respuesta larga, 1.500 tokens | 94,6 | 83,5 | 64,7 |
| Media de las cuatro pruebas | 97,1 | 85,7 | 68,9 |

En tiempo al primer token, MTPLX queda por detras: en los pesos oficiales, un prompt nuevo de 4.142 tokens obtiene el primer token en 1,53 s en mlx-serve, 1,78 s en MTPLX y 2,54 s en oMLX; una peticion repetida en 0,19 s, 0,81 s y 0,21 s respectivamente.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el pack ocupa 17,2 GB de descarga y 33,8 GB de repositorio; la memoria pico sirviendo un prompt de 4.142 tokens es de 19,5 GiB.
- GPU recomendadas: Apple Silicon M3, M4 y M5 con 32 GB o mas de memoria unificada (desde MacBook Air hasta Mac Studio) para el pack Optimized Speed; los Macs M1 y M2 con 32 GB o mas utilizan la build FP16 de MTPLX.
- Cabe en consumer GPU: si, en Apple Silicon con 32 GB o mas de memoria unificada. No hay datos para GPUs NVIDIA en la informacion proporcionada.
- Opciones de despliegue: MTPLX (aplicacion y CLI para macOS con `mtplx serve`); el pack esta etiquetado con la libreria mtplx y formatos MLX, por lo que no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: decodificacion de pico de 123,8 tok/s; media de 97,1 tok/s con el pack propio frente a 85,7 y 68,9 de mlx-serve y oMLX; primer token en 1,73 s y prefill de 2.397 tok/s en un prompt de 4.142 tokens. En sesiones largas sobre un Mac caliente la velocidad es inferior al pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MTPLX-Optimized-Speed | 26,4B totales / 3,4B activos | Hasta 1M tokens | 97,1 tok/s de media en MTPLX (pack propio); 85,0 tok/s en pesos oficiales | Apache 2.0 | Hugging Face, libreria mtplx, Apple Silicon |
| Inkling-2-Mini (pesos oficiales) | 26,4B totales / 3,4B activos | Hasta 1M tokens | 85,0 tok/s en MTPLX, 73,8 en mlx-serve, 57,6 en oMLX | Apache 2.0 (segun el pack) | Hugging Face, thinkingmachines/Inkling-2-Mini |
| Pack 8-bit de mlx-serve | no disponible | no disponible | 85,7 tok/s de media con su pack rapido (18,7 GB) | no disponible | Distribuido por mlx-serve |
| Pack oQ4e de oMLX | no disponible | no disponible | 68,9 tok/s de media con su pack rapido (16,9 GB) | no disponible | Distribuido por oMLX |

## Limitaciones y advertencias

- Las cifras de rendimiento se midieron en un unico MacBook Pro M5 Max con 128 GB, con presion termica nominal y en una ejecucion; en sesiones largas sobre un Mac caliente la velocidad es inferior al pico.
- Las cifras del 22 de noviembre de 2026 se registraron sobre los pesos iniciales del pack, antes de la actualizacion de layout de almacenamiento, calibracion de activaciones y base de atencion relativa plegada.
- La divergencia KL media de 0,0195 y el 96,5% de coincidencia en el token top indican una pequena deriva respecto a los pesos oficiales; la perdida de -0,0007 nats por token esta dentro del ruido (error estandar 0,0031), pero la cuantizacion introduce diferencias no nulas.
- El pack esta orientado exclusivamente a Apple Silicon con MTPLX; no se indica soporte para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Los idiomas soportados no estan disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el pack es una cuantizacion de terceros (Youssofal) del modelo base de Thinking Machines Lab; conviene verificar la licencia y condiciones del modelo base antes de produccion.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El tiempo al primer token de MTPLX es peor que el de mlx-serve (1,78 s frente a 1,53 s en prompt nuevo; 0,81 s frente a 0,19 s en peticion repetida), lo que puede afectar a cargas interactivas con prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- MTPLX: https://mtplx.com
- Pagina del modelo en MTPLX: https://mtplx.com/models/inkling-2-mini/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
