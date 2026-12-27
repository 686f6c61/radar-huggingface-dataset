# peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF

## Resumen
DeepSeek-V4.1-Flash-1214-Maya-GGUF es una coleccion de cuantizaciones GGUF del modelo DeepSeek-V4.1-Flash-1214 (DeepSeek), publicadas por el usuario peasantsmith en Hugging Face para su uso con Project Maya. El modelo base es un transformer de mezcla de expertos con 748.494.643.824 parametros y capacidad conversacional/text-generation, orientado a cargas de trabajo de lenguaje, razonamiento, matematicas y codigo.

El repositorio ofrece tres variantes cuantizadas (Maya-XS, Maya-S y Maya-M) generadas con quantizacion IQ1_S, IQ2_XXS e IQ3_XXS respectivamente, manteniendo todos los expertos del modelo original. La propuesta clave es ejecutar el modelo completo en equipos con 128 GB de memoria o mas, delegando las tablas n-grama (Engram) al SSD y manteniendo en memoria el resto de pesos, el drafter DSpark y la torre de vision (5,3 GB adicionales).

Es relevante ahora porque demuestra que modelos MoE de casi 750.000 millones de parametros pueden correr en hardware de escritorio con memoria unificada o grandes configuraciones de RAM/VRAM, con perdidas controladas (96,4-99,0 % de la puntuacion del modelo completo en cinco benchmarks) y con una licencia MIT permisiva. El repositorio acumula 455.640 descargas y 165 likes, con actualizacion el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con tablas n-grama (Engram), drafter DSpark y torre de vision |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S (Maya-XS), IQ2_XXS (Maya-S), IQ3_XXS (Maya-M); con imatrix |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repo) |

## Arquitectura y entrenamiento
El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura de mezcla de expertos. Las cuantizaciones Maya se han elaborado con imatrix y conservan todos los expertos del modelo original, a diferencia de aproximaciones que podrian podar expertos. Ademas, el autor anade artefactos auxiliares: un drafter DSpark para decodificacion especulativa, una torre de vision (5,3 GB en comun para las tres variantes) y tablas n-grama Engram de 161,3 GB que se leen por filas desde SSD.

No se dispone de datos sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada. Las cuantizaciones se evaluaron con precision frente al modelo original: la divergencia KL medida sobre 50 textos de retencion de 2.048 tokens es 0,086 para Maya-M, 0,112 para Maya-S y 0,200 para Maya-XS. Se incluye tambien un fichero de direccion de rechazo (refusal direction) opcional, que reduce las peticiones rechazadas del 98 % al 2 % en Maya-XS y al 1 % en Maya-S cuando se activa mediante el parametro "ablate": true.

## Capacidades
- Generacion de texto conversacional en un pipeline de text-generation, con etiquetas think del autor original para razonamiento.
- Razonamiento matematico y resolucion de problemas (GSM8K).
- Generacion de codigo (HumanEval) y soporte de tool calling/function calling no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso no documentado en la informacion disponible.
- Capacidades de vision: el paquete incluye una torre de vision de 5,3 GB, lo que sugiere soporte multimodal, aunque los detalles no estan disponibles.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa mediante el drafter DSpark incluido.
- Modo de razonamiento controlable ("thinking off" en las evaluaciones).

## Casos de uso
- Inferencia local de un modelo frontera en estacion de trabajo: con Maya-XS (116,8 GB en memoria) se puede ejecutar el modelo completo en un PC de 128 GB, adecuado para desarrolladores que necesitan privacidad total de datos.
- Generacion y revision de codigo en pipelines internos: HumanEval de 96,3-97,6 puntos en las variantes cuantizadas permite automatizar revisiones y generacion de tests sobre repositorios privados.
- Razonamiento matematico y financiero asistido: GSM8K entre 96,5 y 97,1 puntos, util para hojas de calculo, validacion de formulas y tutorizacion de problemas.
- Servidor compatible OpenAI y Anthropic para equipos pequenos: Project Maya expone una API compatible con esos clientes, lo que permite integrar el modelo como backend de herramientas existentes sin adaptaciones.
- Evaluacion de seguridad y red-teaming: el fichero de refusal direction opcional permite medir y comparar el comportamiento de rechazo del modelo, con un cambio del 98 % al 1-2 % de rechazos al activarse.
- Investigacion en cuantizacion de MoE: el repositorio documenta metricas de fidelidad (KL, porcentaje conservado por test) que sirven para estudiar el impacto de IQ1_S, IQ2_XXS e IQ3_XXS en modelos de 748.000 millones de parametros.
- Procesamiento multimodal experimental: la torre de vision incluida permite explorar tareas de imagen-texto sobre el modelo, aunque faltan detalles sobre el formato de entrada.

## Benchmarks y rendimiento

| Modelo | Memoria | MMLU | MMLU-Pro | ARC-Challenge | GSM8K | HumanEval | Media | Conservado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Precision completa | no aplica | 89,1 | 72,0 | 96,6 | 96,7 | 96,7 | 90,2 | 100 % |
| Maya-M (IQ3_XXS) | 172,0 GB | 87,6 | 69,2 | 96,5 | 96,9 | 96,3 | 89,3 | 99,0 % (98,3-99,7) |
| Maya-S (IQ2_XXS) | 149,3 GB | 86,4 | 68,0 | 96,0 | 97,1 | 97,0 | 88,9 | 98,5 % (97,8-99,3) |
| Maya-XS (IQ1_S) | 116,8 GB | 84,1 | 61,1 | 95,4 | 96,5 | 97,6 | 86,9 | 96,4 % (95,5-97,2) |

Evaluacion sobre 4.655 preguntas (MMLU 1.000, MMLU-Pro 1.000, ARC-Challenge 1.172, GSM8K 1.319, HumanEval 164) con los mismos prompts, thinking desactivado y decodificacion greedy. La precision completa corresponde a la API de DeepSeek (media de tres ejecuciones); las cuantizaciones se ejecutaron en Project Maya. Las pequenas ventajas en GSM8K y HumanEval (hasta 100,2-100,8 %) estan dentro del margen de error y no deben interpretarse como mejora real. La divergencia KL es 0,086 (Maya-M), 0,112 (Maya-S) y 0,200 (Maya-XS).

## Requisitos de hardware
- Maya-XS: 116,8 GB de memoria total (VRAM + RAM sumadas); descarga de 283,3 GB; requiere un PC con 128 GB de memoria unificada o RAM abundante.
- Maya-S: 149,3 GB en memoria; descarga de 315,8 GB; recomendado para sistemas con unos 160 GB o mas.
- Maya-M: 172,0 GB en memoria; descarga de 338,4 GB; recomendado para sistemas con unos 192 GB o mas.
- A cualquiera de las tres variantes hay que sumar 5,3 GB para el drafter DSpark y la torre de vision.
- Las tablas n-grama Engram (161,3 GB) permanecen en SSD y se leen por filas en cada token; si hay memoria suficiente, cargarlas en RAM elimina esas lecturas.
- No cabe en GPUs de consumo tipicas (RTX 4090 con 24 GB); requiere configuraciones de workstation con memoria unificada tipo Apple Silicon de gran capacidad o servidores multi-GPU con gran VRAM/RAM.
- Opcion de despliegue documentada: Project Maya, que expone un servidor compatible con las APIs de OpenAI y Anthropic y una pagina de chat; en Windows mediante START-MAYA.bat. No se documenta vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria de inferencia | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (precision completa) | 748,5 B | no disponible via API | no disponible | MIT | API de DeepSeek y repo base en Hugging Face |
| DeepSeek-V4.1-Flash-1214-Maya-M | 748,5 B (todos los expertos) | 172,0 GB | no disponible | MIT | GGUF multishard en este repo |
| DeepSeek-V4.1-Flash-1214-Maya-S | 748,5 B (todos los expertos) | 149,3 GB | no disponible | MIT | GGUF multishard en este repo |
| DeepSeek-V4.1-Flash-1214-Maya-XS | 748,5 B (todos los expertos) | 116,8 GB | no disponible | MIT | GGUF multishard en este repo |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Las cuantizaciones introducen perdida: la mayor caida se observa en MMLU-Pro (de 72,0 a 61,1 en Maya-XS, un 84,9 % del original) y en MMLU (de 89,1 a 84,1), por lo que las tareas de razonamiento de alto nivel se degradan mas que GSM8K o HumanEval.
- Las tablas Engram de 161,3 GB deben residir en SSD y se leen por filas en cada token, lo que introduce latencia dependiente de la velocidad del almacenamiento.
- El modelo base es un MoE con 748.000 millones de parametros; no es viable en GPUs de consumo convencionales y exige hardware de workstation o servidor.
- La torre de vision y el drafter DSpark suman 5,3 GB adicionales que deben contabilizarse.
- La direccion de rechazo (refusal direction) esta desactivada por defecto; activarla con "ablate": true reduce los rechazos del 98 % al 1-2 %, lo que altera el comportamiento de seguridad y puede no ser adecuado en produccion sin revision.
- No hay informacion sobre idiomas soportados, sesgos conocidos, riesgo de alucinacion ni longitud de contexto; deben validarse en la evaluacion del modelo base.
- El licenciamiento es MIT, permisivo y apto para uso comercial, aunque el autor no ofrece garantias sobre el comportamiento del modelo.
- La inferencia documentada depende de Project Maya; no se confirma compatibilidad con vLLM, llama.cpp u otras herramientas GGUF estandar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Project Maya (GitHub): https://github.com/mw00/project-maya
- Imagen de porcentaje conservado: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF/resolve/main/images/ds1214-kept-vs-size.png
- Imagen de puntuacion por test: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF/resolve/main/images/ds1214-per-test.png
- Fichero de refusal direction: refusal-directions/DeepSeek-V4.1-Flash-1214-refusal-direction.bin (en el repositorio)
