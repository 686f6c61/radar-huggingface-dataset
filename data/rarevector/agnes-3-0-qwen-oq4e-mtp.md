# rarevector/Agnes-3.0-Qwen-oQ4e-mtp

## Resumen

Agnes-3.0-Qwen-oQ4e-mtp es una cuantizacion comunitaria en formato MLX del modelo Agnes-3.0-Qwen, desarrollada por el usuario rarevector y publicada el 12 de noviembre de 2026. Agnes-3.0-Qwen es a su vez un derivado post-entrenado de Qwen3.8-Flash-Next, orientado a tareas multimodales de imagen-texto y conversacion. Este repositorio no contiene un modelo nuevo ni una destilacion: es un checkpoint cuantizado del modelo original, pensado para ejecutarse de forma nativa en oMLX sobre Apple Silicon.

El checkpoint conserva los pesos MTP (multi-token prediction) y de vision originales, junto con el tokenizer y la plantilla de chat. La cuantizacion es de tipo mixto oQ4e con tamano de grupo solicitado de 64, y los pesos ocupan 107,67 GB en 21 shards y 3.748 tensores. El modelo declara 179.999.981.459 parametros totales y un contexto publicitado de 1.048.576 tokens con factor YaRN 4.

Su relevancia es practica: permite ejecutar en hardware Apple de gama alta (probado en un M5 Ultra con 256 GiB de memoria unificada) un modelo multimodal de gran tamano que de otro modo requeriria infraestructura GPU convencional. La licencia es qwen-community-1.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con pesos MTP y vision; derivado de Qwen3.8-Flash-Next |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens publicitados (factor YaRN 4); pruebas locales limitadas a 262.144 tokens |
| Tipos de cuantizacion | oQ4e mixta, grupo 64 solicitado; tensores individuales con distintos anchos de bit; tres tensores en 8-bit affine grupo 64 |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (MLX), 21 shards, 3.748 tensores |

## Arquitectura y entrenamiento

El modelo base Agnes-3.0-Qwen es un derivado post-entrenado de Qwen3.8-Flash-Next, con arquitectura transformer multimodal que procesa entradas de imagen y texto. El checkpoint incluye 76 tensores MTP (multi-token prediction) y 333 tensores de vision, lo que confirma que conserva tanto la cabeza de prediccion multi-token como el codificador visual del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO) empleadas en el modelo base.

La cuantizacion se realizo con oMLX 0.7.4.dev1 (build 3628) a partir de la revision `42cff3b81955e68c5e6c308b1fb8a59b6229f416` del modelo original en BF16. La calibracion uso el conjunto integrado `oqe_code_multilingual` con 1.024 muestras de 512 tokens, aplicada a 888 tensores calibrados. Tres entradas sin calibracion (`language_model.lm_head` y los pesos `input_mix_weight_down` / `input_mix_weight_up` del mixer de hiperconexion) recibieron cuantizacion affine de 8 bits con grupo 64. El informe de cobertura registra 24 entradas experto/modulo no observadas de 75.264. No hubo desajustes de forma. La calidad de vision no fue probada por el autor de la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con pesos de vision conservados.
- Prediccion multi-token (MTP) habilitada, lo que puede acelerar la decodificacion; el autor advierte que una gramatica JSON estricta puede saltarse el MTP.
- Soporte de razonamiento con esfuerzo configurable (perfil "medium" sugerido) y presupuesto de pensamiento acotado (3.072 tokens de pensamiento, 4.096 de salida total).
- Soporte de tool calling y function calling: las pruebas locales incluyen 8 comprobaciones simuladas de eleccion de herramienta y argumentos, con recuperacion de errores y limites de solo lectura, todas superadas.
- Generacion de salida estructurada con esquemas JSON (7/8 casos validos en las pruebas).
- Capacidades multilingues limitadas a ingles y chino segun la model card.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: el modelo puede integrarse en oMLX como helper acotado para tareas de generacion y revision de codigo, aprovechando el soporte de tool calling y la ventana de contexto extendida, con la advertencia de que las propuestas de herramientas deben validarse en la aplicacion.
- Procesamiento de documentos con imagenes: al conservar los pesos de vision, puede extraer y razonar sobre contenido de capturas, diagramas o formularios, aunque la calidad visual no fue validada por el autor de la cuantizacion.
- Generacion de salida estructurada para pipelines: los 7/8 casos validos en modo schema lo hacen util para extraccion de datos con validacion JSON en aplicaciones que toleren fallos ocasionales y reintentos.
- Atencion al cliente bilingue (en/zh): conversaciones multi-turno con contexto largo, limitado a los dos idiomas soportados.
- Automatizacion de agentes con herramientas simuladas: las 8/8 pruebas de tool choice y argumentos sugieren viabilidad para orquestacion de llamadas a APIs, siempre con validacion externa.
- Prototipado e investigacion en hardware Apple: permite experimentar con un modelo de 180.000 millones de parametros en un M5 Ultra con 256 GiB, sin GPU dedicada, para evaluar tecnicas de cuantizacion mixta y MTP.
- Tareas de razonamiento acotado con presupuesto de tokens: el perfil de helper limitado (3.072 de pensamiento) encaja en flujos donde se prioriza latencia y coste de tokens sobre maxima precision.

## Benchmarks y rendimiento

Los datos disponibles son pruebas locales del autor de la cuantizacion (12 de noviembre de 2026), no benchmarks estandarizados como MMLU o HumanEval.

| Modo | Aciertos Agnes | Aciertos Flash | Tokens Agnes / Flash | Segundos en caliente Agnes / Flash |
|---|---:|---:|---|---|
| plain | 22/24 | 24/24 | 11.481 / 12.573 | 83,27 / 99,66 |
| schema | 7/8 | 7/8 | 5.611 / 7.955 | 62,26 / 87,06 |
| tools | 8/8 | 8/8 | 388 / 362 | 4,91 / 4,77 |

Agnes uso un 8,7 % menos de tokens de finalizacion y un 16,4 % menos de tiempo en caliente en los 24 casos plain, pero fallo dos casos que Flash supero (una carrera de idempotencia asincrona y manejo de revision/tombstone). La carga en frio tardo entre 17,21 y 21,69 segundos por lote de Agnes, con una asignacion de modelo de aproximadamente 108,1 GB reportada por el servidor. La descarga nativa alcanzo cero asignacion de modelo en 3,03-13,29 segundos. No se truncaron respuestas puntuadas. No se han publicado resultados de benchmarks estandarizados en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 107,67 GB (100,28 GiB); se necesita espacio adicional para caches y buffers de runtime. El autor probo en un Apple M5 Ultra con 256 GiB de memoria unificada.
- GPU: no aplica en el sentido convencional; el modelo esta empaquetado para MLX y Apple Silicon. No se dispone de datos de ejecucion en A100, H100 o RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo convencionales por el tamano de los pesos; requiere memoria unificada de gama alta en Apple Silicon.
- Despliegue: oMLX nativo (version 0.7.4.dev1 o superior). La ruta GGUF/Splash no fue utilizada porque la comprobacion de familia de Splash rechazo la configuracion de contexto extendido de Agnes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: carga en frio de 17,21-21,69 segundos por lote; tiempos en caliente de 4,91 a 83,27 segundos segun el modo de prueba.
- Configuracion recomendada: temperatura 1,0, top-p 0,95, top-k 20, penalizacion de repeticion 1,05, presencia 0, min-p 0, esfuerzo de razonamiento medium, MTP activado, DFlash desactivado, parser de razonamiento `qwen_3_5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.0-Qwen-oQ4e-mtp | 180.000 M | 1.048.576 (publicitado) | qwen-community-1.0 | safetensors MLX | Hugging Face |
| Agnes-3.0-Qwen (base) | no disponible | 1.048.576 (publicitado) | qwen-community-1.0 | BF16 | Hugging Face |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La unica comparacion con datos medidos es frente a "Flash" (presumiblemente Qwen3.8-Flash-Next) en las pruebas locales del autor, donde Flash obtuvo mejor precision en el modo plain (24/24 frente a 22/24) con mas tokens y mas tiempo. No se dispone de comparaciones con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; al ser un derivado de Qwen, hereda los del modelo base, no detallados.
- Alucinacion: no se han publicado evaluaciones de tasa de alucinacion; el fallo en dos casos de correccion (idempotencia y revision/tombstone) sugiere riesgo en tareas de precision estricta.
- Contexto: el contexto publicitado de 1.048.576 tokens no fue validado; las pruebas se limitaron a 262.144 tokens con entradas cortas. El propio autor advierte que YaRN estatico puede afectar al rendimiento en contexto corto.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano.
- Vision: los pesos visuales se conservan, pero la calidad de imagen y video no fue probada.
- Licencia: qwen-community-1.0 condiciona el uso comercial; debe revisarse el archivo LICENSE antes de produccion.
- Calibracion: 24 entradas experto/modulo de 75.264 no fueron observadas, y tres tensores usaron cuantizacion 8-bit sin calibracion, lo que puede degradar la calidad en esos modulos.
- Tool calling: las propuestas de herramientas deben validarse en la aplicacion que controla las herramientas reales; las pruebas simuladas no ejecutan codigo ni llamadas reales.
- Despliegue: limitado a oMLX nativo; la ruta GGUF/Splash no es compatible con la configuracion de contexto extendido.
- Rendimiento: el perfil sugerido es para tareas de helper acotadas, no una recomendacion universal; el piloto favorece a Flash en correccion basica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rarevector/Agnes-3.0-Qwen-oQ4e-mtp
- Modelo base Agnes-3.0-Qwen: https://huggingface.co/Agnes-AI/Agnes-3.0-Qwen
- Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oMLX: https://github.com/jundot/omlx
- Auditoria de conversion: conversion-audit.json (en el repositorio)
- Informe de cobertura de calibracion: oq_imatrix_report.json (en el repositorio)
- Resultados completos: benchmarks/results/summary.json (en el repositorio)
- Protocolo congelado: benchmarks/PROTOCOL.md (en el repositorio)
- Script de benchmark: benchmarks/benchmark_omlx.py (en el repositorio)
