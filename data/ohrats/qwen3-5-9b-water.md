# OhRats/Qwen3.5-9B-Water

## Resumen

OhRats/Qwen3.5-9B-Water es un conjunto de cuantizaciones del modelo base Qwen/Qwen3.5-9B publicadas por el usuario OhRats bajo el formato propietario Water (librería `water`). El repositorio no contiene un modelo nuevo entrenado desde cero, sino cinco packs de cuantización con distintos niveles de compresión (de 3.0b a 8.0b) que ocupan entre 4,92 GiB y 11,5 GiB, frente a los 54,9 GB totales del repositorio.

Cada pack se evalúa frente al modelo original midiendo la coincidencia de token siguiente (Top-1) y la divergencia KL entre distribuciones de predicción. El pack de mayor calidad (`8.0b`) alcanza un 98,2 % de Top-1 con KL 0,004, mientras que el más agresivo (`3.0b`) baja a 87,3 % de Top-1 con KL 0,077. Los packs `3.0b`, `4.0b` y `5.0b` además cuantizan los embeddings de tokens y la cabeza de salida y emplean realimentación de error a partir de las activaciones del propio modelo.

La relevancia de esta publicación es práctica: ofrece versiones reducidas de Qwen3.5-9B ejecutables en GPUs NVIDIA mediante el runtime Water, con métricas explícitas de fidelidad frente al original, lo que permite elegir el compromiso tamaño/calidad según el presupuesto de VRAM. La información pública disponible es muy limitada: no hay datos de licencia, idiomas, arquitectura del modelo base ni benchmarks de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (cuantizacion de Qwen/Qwen3.5-9B; la arquitectura del modelo base no se detalla en la informacion proporcionada) |
| Parametros totales | 9B segun el identificador del modelo base; el numero exacto de parametros no se detalla |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Packs Water `3.0b`, `4.0b`, `5.0b`, `6.0b` y `8.0b`, con tamanos de 4,92 GiB, 5,73 GiB, 6,53 GiB, 9,9 GiB y 11,5 GiB respectivamente |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Packs Water (libreria `water`); no se indica compatibilidad con safetensors ni GGUF |

## Arquitectura y entrenamiento

El objeto publicado es una cuantizacion del modelo base Qwen/Qwen3.5-9B, no un modelo entrenado de nuevo. La model card no describe la arquitectura del modelo base (tipo de transformer, atencion, capas, dimensiones) ni datos de entrenamiento, numero de tokens, composicion del dataset o uso de RLHF/DPO. Tampoco se especifica el metodo de cuantizacion interno de Water mas alla de los detalles siguientes.

La innovacion tecnica documentada es doble. Por un lado, los packs `3.0b`, `4.0b` y `5.0b` cuantizan tambien los embeddings de tokens y la cabeza de salida, lo que reduce el tamano total del pack. Por otro lado, esos tres packs utilizan realimentacion de error a partir de las activaciones del propio modelo. Las metricas de fidelidad se miden sobre 2.046 tokens de WikiText-2 en el caso de `3.0b`, `4.0b` y `5.0b`, y sobre 4.088 tokens en el caso de `6.0b` y `8.0b`, por lo que las cifras no son estrictamente comparables entre ambos grupos.

## Capacidades

Las capacidades heredadas de Qwen3.5-9B no se detallan en la informacion disponible. Lo unico documentado explicitamente es lo siguiente:

- Generacion de texto en inferencia sobre NVIDIA GPUs mediante el runtime Water.
- Coincidencia de prediccion con el modelo original medida como Top-1 por pack: 87,3 % (`3.0b`), 92,2 % (`4.0b`), 94,5 % (`5.0b`), 95,3 % (`6.0b`) y 98,2 % (`8.0b`).
- Divergencia KL frente al modelo original: 0,077, 0,028, 0,013, 0,011 y 0,004 para los packs `3.0b` a `8.0b` respectivamente.
- Soporte de tool calling, agentes, razonamiento multietapa, capacidades multilingues o modo de pensamiento: no disponible.

## Casos de uso

- Inferencia local en GPU de gama media: el pack `3.0b` (4,92 GiB) permite ejecutar Qwen3.5-9B cuantizado en GPUs con poca VRAM, sacrificando fidelidad (Top-1 87,3 %) a cambio de un huella reducida.
- Despliegue en servidores con presupuesto de memoria acotado: el pack `8.0b` (11,5 GiB) ofrece Top-1 del 98,2 % y KL 0,004, adecuado cuando se necesita un comportamiento casi identico al modelo original y hay VRAM suficiente.
- Pipelines de generacion con requisitos de fidelidad medibles: las metricas Top-1 y KL permiten seleccionar de antemano el nivel de cuantizacion que cumple un umbral de calidad para una tarea concreta, en lugar de decidir por tamano unicamente.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia para medir el coste de compresion de Qwen3.5-9B con el runtime Water frente a otros metodos (GPTQ, AWQ, GGUF), aunque requiere ejecutar la comparacion por separado.
- Entornos de desarrollo con GPUs NVIDIA y libreria Water: los packs se ejecutan con `water start qwen3.5-9b:3.0b` tras instalar el runtime, lo que simplifica pruebas rapidas en estaciones de trabajo.
- Experimentacion academica sobre cuantizacion con realimentacion de error: los packs `3.0b`, `4.0b` y `5.0b` cuantizan embeddings y cabeza de salida, un caso de estudio poco comun en herramientas de cuantizacion convencionales.

## Benchmarks y rendimiento

La unica tabla de resultados publicada compara fidelidad frente al modelo original:

| Quant | Tamano | Top-1 | KL | Tokens de evaluacion |
|---|---:|---:|---:|---:|
| `3.0b` | 4,92 GiB | 87,3 % | 0,077 | 2.046 (WikiText-2) |
| `4.0b` | 5,73 GiB | 92,2 % | 0,028 | 2.046 (WikiText-2) |
| `5.0b` | 6,53 GiB | 94,5 % | 0,013 | 2.046 (WikiText-2) |
| `6.0b` | 9,9 GiB | 95,3 % | 0,011 | 4.088 (WikiText-2) |
| `8.0b` | 11,5 GiB | 98,2 % | 0,004 | 4.088 (WikiText-2) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack `3.0b` ocupa 4,92 GiB en disco, `4.0b` 5,73 GiB, `5.0b` 6,53 GiB, `6.0b` 9,9 GiB y `8.0b` 11,5 GiB. No se documenta la VRAM adicional necesaria para cache KV, activaciones y overhead del runtime.
- GPU recomendadas: no disponible en la model card; solo se indica que el runtime Water funciona en GPUs NVIDIA.
- Cabe en GPU de consumo: los packs `3.0b` (4,92 GiB) y `4.0b` (5,73 GiB) entra en el perfil de GPU de consumo con 8 GiB de VRAM, y `5.0b` (6,53 GiB) segun el overhead real. Los packs `6.0b` y `8.0b` superan los 8 GiB y se acercan a los 12 GiB del pack `8.0b`, lo que requiere GPUs de 16 GiB o superiores. Los modelos concretos de GPU compatibles no se enumeran.
- Opciones de despliegue: runtime Water via script de instalacion (`curl -fsSL https://water.ohrats.party/install.sh | sh`) y arranque con `water start qwen3.5-9b:3.0b`. Debe ejecutarse `water update` si la instalacion es anterior al 26 de diciembre de 2026. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La tabla siguiente se limita a los propios packs del repositorio:

| Modelo | Parametros | Contexto | Top-1 vs original | Licencia | Formato |
|---|---|---|---|---|---|
| OhRats/Qwen3.5-9B-Water `3.0b` | 9B (base) | No disponible | 87,3 % | No disponible | Water |
| OhRats/Qwen3.5-9B-Water `4.0b` | 9B (base) | No disponible | 92,2 % | No disponible | Water |
| OhRats/Qwen3.5-9B-Water `5.0b` | 9B (base) | No disponible | 94,5 % | No disponible | Water |
| OhRats/Qwen3.5-9B-Water `6.0b` | 9B (base) | No disponible | 95,3 % | No disponible | Water |
| OhRats/Qwen3.5-9B-Water `8.0b` | 9B (base) | No disponible | 98,2 % | No disponible | Water |

Modelos comparables alternativos (otras cuantizaciones de Qwen3.5-9B, GPTQ, AWQ, GGUF): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no declara licencia, lo que impide determinar si se permite uso comercial o redistribucion.
- No se especifican los idiomas soportados ni la longitud de contexto del modelo base Cuantizado.
- Las metricas Top-1 y KL se han medido sobre subconjuntos de 2.046 y 4.088 tokens de WikiText-2; son muestras pequenas y el dominio de evaluacion (texto general en ingles) no representa codigo, matematicas, razonamiento ni otros idiomas.
- Los packs `3.0b`, `4.0b` y `5.0b` se evaluan sobre un numero de tokens distinto al de `6.0b` y `8.0b`, por lo que la comparacion directa entre ambos grupos es limitada.
- Los packs `3.0b`, `4.0b` y `5.0b` cuantizan embeddings y cabeza de salida, lo que puede introducir errores adicionales en vocabulario extenso o en tareas sensibles a la generacion de tokens concretos (codigo, identificadores, cifras).
- El formato Water es propietario y solo se distribuye para GPUs NVIDIA; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y la migracion a otros backends.
- Riesgo de alucinacion: no cuantificado; la fidelidad medida es frente al modelo original, no frente a la verdad de los datos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no ha sido validado por terceros; debe considerarse una publicacion reciente sin evaluacion independente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OhRats/Qwen3.5-9B-Water
- Runtime Water (repositorio GitHub): https://github.com/OhRats-Technologies/water
- Instalador de Water: https://water.ohrats.party/install.sh
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
