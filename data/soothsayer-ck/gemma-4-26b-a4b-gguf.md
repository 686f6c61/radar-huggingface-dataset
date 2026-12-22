# Soothsayer-CK/Gemma-4-26B-A4B-GGUF

## Resumen

Gemma-4-26B-A4B-GGUF es una redistribución en formato GGUF del modelo google/gemma-4-26B-A4B-it de Google, publicada por el usuario Soothsayer-CK como espejo para su proyecto Soothsayer Saga. El repositorio no contiene una conversión propia: aloja un único archivo GGUF generado por Unsloth (cuantización UD-Q2_K_XL, aproximadamente 2 bits) sin modificar, junto a un archivo de sumas de verificación SHA256.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 25.233.142.046 parámetros totales (unos 26B) y aproximadamente 4B activos por token, según indica el sufijo A4B del nombre. Está orientado a generación de texto conversacional (pipeline text-generation) y su caso de uso declarado en la model card es la generación de resúmenes de reuniones en local.

Su relevancia práctica radica en que permite ejecutar un MoE de 26B con solo ~4B activos en hardware de consumo gracias a la cuantización de ~2 bits, aunque a costa de una pérdida de calidad significativa frente a cuantizaciones de mayor precisión. La información pública del repositorio es muy escasa: no se detallan idiomas, benchmarks ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el sufijo A4B del nombre; detalles de capas y configuracion no disponibles |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF UD-Q2_K_XL (~2 bits), generada por Unsloth; otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo gemma-4-26B-A4B-it-UD-Q2_K_XL.gguf, 10,55 GB) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un transformer de arquitectura MoE con 26B parámetros totales y ~4B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamaño equivalente. No se dispone de información sobre número de capas, dimensión del modelo, número de expertos, función de activación ni mecanismo de atención.

Tampoco hay datos sobre el entrenamiento: ni volumen de tokens, ni composición del dataset, ni si se aplicó RLHF, DPO u otro método de alineación. La model card del repositorio redistribuidor no aporta información técnica adicional; únicamente indica que el GGUF es el de Unsloth sin cambios, cuantizado con el método UD-Q2_K_XL (dynamic quantization de Unsloth, ~2 bits). El tag `imatrix` sugiere que la cuantización emplea matrices de importancia para minimizar la pérdida de calidad, pero no se detalla el proceso.

## Capacidades

- Generación de texto conversacional (pipeline declarado: text-generation; tag `conversational`).
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible, aunque es esperable en la familia Gemma; no disponible como dato verificado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Caso de uso declarado por el autor: generación de resúmenes de reuniones en local.

## Casos de uso

- Resumen de reuniones en local: el caso de uso declarado en la model card. El modelo se ejecutaría con llama.cpp u Ollama sobre una máquina de escritorio, procesando transcripciones y generando resúmenes sin enviar datos a la nube, lo que encaja con el objetivo del proyecto Soothsayer Saga.
- Asistentes conversacionales offline: al ser un GGUF de ~10,5 GB, puede desplegarse en un portátil con GPU de consumo o incluso en CPU, permitiendo chatbots privados sin conexión.
- Procesamiento de documentos confidenciales: la ejecución local evita exponer datos sensibles a APIs externas; adecuado para entornos con requisitos de privacidad.
- Prototipado rápido de aplicaciones de texto: la cuantización de ~2 bits reduce el requisito de VRAM a unos 10-12 GB, permitiendo probar un MoE de 26B en GPUs de gama media como la RTX 3060 de 12 GB o la RTX 4070.
- Integración en pipelines con endpoints compatibles: el tag `endpoints_compatible` indica que el repositorio puede servirse mediante infraestructura compatible con la API de Hugging Face Endpoints.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la degradación de calidad de un MoE a ~2 bits frente a cuantizaciones Q4/Q5 del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 10,55 GB; con overhead de contexto y caché KV, se estiman unos 11-13 GB de VRAM para el modelo completo en GPU, o menos si se descargan capas a CPU.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080/4090 16-24 GB, A100/H100 para despliegue en servidor.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más de VRAM; en GPUs de 8 GB requeriría offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa (requerirían conversión a safetensors).
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~4B activos, el throughput debería ser sustancialmente mayor que el de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-GGUF (este repo) | 26B totales / ~4B activos | No disponible | Apache-2.0 | GGUF Q2_K_XL | Hub (repo redistribuidor) |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | No disponible | Apache-2.0 | Safetensors (presumible) | Hub oficial de Google |
| unsloth/gemma-4-26B-A4B-it-GGUF | 26B totales / ~4B activos | No disponible | Apache-2.0 | GGUF (varias cuantizaciones) | Hub (fuente del GGUF) |

La diferencia principal entre este repositorio y los dos anteriores es que aquí solo se ofrece una cuantización UD-Q2_K_XL (~2 bits) sin cambios, mientras que Unsloth ofrece el rango completo de cuantizaciones y Google el modelo original en precisión completa. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- La cuantización de ~2 bits (UD-Q2_K_XL) implica una degradación notable de la calidad frente al modelo en precisión completa o cuantizaciones Q4/Q5; no se recomienda para tareas que exijan alta fidelidad.
- El repositorio es una redistribución no oficial: Google no respalda esta copia, según indica la propia model card.
- No hay información sobre sesgos, idiomas soportados ni comportamiento en contextos largos.
- Riesgo de alucinación: no cuantificado; en un modelo a 2 bits es esperable que aumente respecto al original.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original de Google.
- El repositorio tiene 0 descargas y 1 like, y fue creado y actualizado el mismo día (22 de diciembre de 2026): es un espejo reciente sin validación comunitaria.
- No se ofrecen otras cuantizaciones en este repo; para Q4/Q5/Q8 hay que acudir a unsloth/gemma-4-26B-A4B-it-GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soothsayer-CK/Gemma-4-26B-A4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- GGUF original de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
