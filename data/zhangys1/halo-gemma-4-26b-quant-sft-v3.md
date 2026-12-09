# zhangys1/halo-gemma-4-26b-quant-sft-v3

## Resumen

Halo Gemma 4 26B Quant SFT v3 es un ajuste fino supervisado (SFT) del modelo multimodal google/gemma-4-26B-A4B-it, desarrollado por el usuario zhangys1 para la competicion White Circle Halo. El modelo esta especializado en una tarea muy concreta: generar programas Python autocontenidos para la calibracion de superficies de volatilidad implicita (SVI) y la valoracion de opciones americanas con dividendos discretos en efectivo. No es un modelo de proposito general, sino un checkpoint orientado a un benchmark de generacion de codigo numerico verificado.

El checkpoint se obtuvo mediante LoRA (rango 64, alpha 128) durante tres epocas sobre 2.394 filas, con el adaptador fusionado en los pesos BF16 del modelo base. La relevancia practica es limitada fuera de su dominio: su interes radica en demostrar como un ajuste fino pequeno y dirigido puede multiplicar la tasa de exito en tareas de codigo numerico, pasando de un 12,50% en el modelo base a un 71,67% en el split congelado de 200 casos.

El modelo hereda la arquitectura y el contexto del Gemma 4 26B-A4B, un modelo de mezcla de expertos con unos 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivado de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 (segun safetensors) |
| Parametros activos | aproximadamente 4.000 millones (nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer de mezcla de expertos con 25.805.936.206 parametros totales y unos 4.000 millones activos por token. El ajuste se realizo mediante LoRA de rango 64 y alpha 128, con perdida calculada solo sobre los tokens de completado (completion-only), durante tres epocas sobre 2.394 filas: 1.914 ejemplos originales mas 480 ejemplos verificados de la tarea B. El adaptador resultante (SHA-256 `69a50b0ef17fe8cea21f79e6a438bb99729114d8301b910c70c6c3e398b48080`) se fusiono en los pesos BF16, por lo que el repositorio contiene un checkpoint autonomo y no un directorio de adaptador.

La innovacion tecnica no esta en la arquitectura, sino en el pipeline de datos y evaluacion: los programas generados se ejecutan exclusivamente en un sandbox Landlock endurecido, y el entrenamiento se apoya en ejemplos verificados numericamente. El modelo base se fijo en la revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`. No se documentan tecnicas de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de codigo Python autocontenido para calibracion de superficies SVI y valoracion de opciones americanas con dividendos discretos.
- Razonamiento numerico orientado a programas verificables que se ejecutan en un sandbox aislado.
- Generacion de texto y conversacion, heredadas del modelo base instruct.
- Procesamiento de imagen y texto (pipeline image-text-to-text en el modelo base).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Calibracion de superficies de volatilidad implicita: el modelo genera un script Python completo que ajusta parametros SVI a datos de mercado; es adecuado porque fue entrenado especificamente sobre ejemplos verificados de esta tarea.
- Valoracion de opciones americanas con dividendos discretos: produce programas que implementan arboles o esquemas numericos para el pricing, con la ventaja de que la salida es ejecutable directamente en un sandbox.
- Generacion de codigo financiero reproducible en pipelines de investigacion: los programas autocontenidos pueden insertarse en un flujo de validacion automatizada con checks independientes antes de su uso.
- Prototipado rapido de metodos numericos: sirve para obtener borradores de implementaciones que un analista revisa y valida, reduciendo el tiempo inicial de escritura.
- Evaluacion comparativa de estrategias de pricing: permite generar multiples variantes de un mismo algoritmo para contrastar resultados en un entorno controlado.
- Docencia y experimentacion en finanzas cuantitativas: util para ilustrar implementaciones de calibracion y pricing en entornos academicos, siempre con verificacion manual.
- Generacion de codigo asistida en general: aunque su especializacion es estrecha, conserva la capacidad de codigo del modelo base para tareas auxiliares.

## Benchmarks y rendimiento

| Metrica | Halo Gemma 4 SFT v3 | Gemma base (sin ajuste) |
|---|---|---|
| Tasa de exito media en split congelado de 200 casos (3 semillas) | 71,67% (143/143/144) | 12,50% |
| Tarea A, mediana emparejada | ligero descenso frente a SFT v2 | no disponible |
| Tarea A, fuera de distribucion (OOD) | 11/15 (frente a 13/15 en SFT v2) | no disponible |
| Tarea B | mejora en ambas puertas frente a SFT v2 | no disponible |

Los resultados se limitan al benchmark descrito; no se han publicado cifras de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 52 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 80 GB.
- Cuantizacion a 8 bits: aproximadamente 26 GB de pesos, viable en una A100 de 40 GB o en dos RTX 4090.
- Cuantizacion a 4 bits: aproximadamente 13-15 GB de pesos, cabe en una RTX 4090 de 24 GB con margen limitado para contexto.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16 sin cuantizar; RTX 4090 o A6000 para cuantizacion 4-8 bits.
- Despliegue: transformers de forma nativa; vLLM y TGI para serving con cuantizacion; llama.cpp u Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Gemma 4 26B Quant SFT v3 | 25,8 B totales / ~4 B activos | no disponible | Codigo numerico financiero (SVI, opciones americanas) | Apache 2.0 | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it | 25,8 B totales / ~4 B activos | no disponible | Proposito general multimodal | Apache 2.0 | Hugging Face (modelo base) |
| SFT v2 del mismo autor | 25,8 B totales / ~4 B activos | no disponible | Misma tarea, version anterior | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion muy estrecha: fuera de la generacion de programas para SVI y pricing de opciones americanas, su rendimiento no esta validado.
- Los programas generados deben ejecutarse exclusivamente en el sandbox Landlock endurecido; no deben lanzarse en un proceso sin restricciones.
- No debe usarse para pricing en produccion sin verificaciones independientes, segun advierte el propio autor.
- Riesgo de alucinacion en formulas y supuestos numericos: la tasa de exito del 71,67% implica que casi un tercio de los programas fallan el benchmark.
- La tarea A muestra un descenso frente a SFT v2, tanto en la mediana emparejada como en OOD (de 13/15 a 11/15), lo que sugiere regresion parcial en esa subtarea.
- Idiomas soportados no documentados; la evaluacion se limita al benchmark en el que fue entrenado.
- Licencia Apache 2.0 heredada de Gemma 4: es necesario conservar la licencia y los avisos del modelo base en cualquier redistribucion.
- Modelo con 0 descargas y 0 likes: no hay validacion de la comunidad ni reportes independientes de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhangys1/halo-gemma-4-26b-quant-sft-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/zhangys1/halo-quant-sft-v3-data
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio Halo: https://github.com/whitecircle/halo
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
