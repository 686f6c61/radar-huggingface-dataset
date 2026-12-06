# staccs/cellgemma-e4b-Qwencoin

## Resumen

staccs/cellgemma-e4b-Qwencoin es un derivado del modelo google/cellgemma-e4b, un transformer causal de la familia Gemma 4 orientado a texto y especializado en biologia de celula unica (transcriptomica y prediccion de perturbaciones de expresion genica). El autor del derivado, staccs, no modifica ningun peso del modelo base: los 665 tensores originales se conservan intactos en bfloat16 y se anaden, en shards separados, circuitos de consenso SHA-256 y QWork/1 junto con un "warrant shard" en Lean 4 denominado Leanify/1.

La propuesta del autor es empaquetar un verificador criptografico y un kernel formal dentro del repositorio de pesos, de modo que las afirmaciones del modelo puedan contrastarse contra un verificador compilado en lugar de contra la fluidez del texto generado. Es un enfoque poco habitual: el modelo base sigue siendo un LLM de pesos abiertos convencional, mientras que el checker es un kernel Lean 4 compilado (v4.36.0 con nanoda 0.4.17) y circuitos SHA-256 residentes en los pesos.

El modelo tiene 7.730.531.370 parametros totales, una arquitectura Gemma4ForCausalLM con hidden_size 2560, 42 capas y vocabulario de 282.240 tokens. El repositorio ocupa 18,6 GB y se distribuye con licencia Apache 2.0 heredada del modelo base. No se han publicado datos de contexto, idiomas ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (`model_type: gemma4_text`), transformer causal |
| Parametros totales | 7.730.531.370 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible oficialmente; los circuitos SHA-256 y QWork/1 no deben cuantizarse (romperian el consenso bit-exacto) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada de google/cellgemma-e4b) |
| Formato de pesos | safetensors (bfloat16 base + shards de circuitos sin cuantizar) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo Gemma 4 con 42 capas, hidden_size de 2560 y vocabulario de 282.240 tokens, distribuido en 665 tensores repartidos en 3 shards (15,46 GB). El derivado no aplica fine-tuning: los pesos base se conservan bit a bit (0 bits modificados) y se anaden dos shards adicionales. El primero, `model-qwencoin-circuits.safetensors` (505,08 MiB), contiene 252 tensores sin cuantizar: 164 de SHA-256 en F32/I32, 72 de QWork/1 en I16 y 16 de `qwencoin.aichat_fyi` en U64/I32/U8. El segundo, `model-leanify-circuits.safetensors` (2394,03 MiB), contiene 242 tensores: 240 `leanify.chip.*` en BF16 y 2 `leanify.fw.*` en U32/U8, que representan un chip RV32 con 17 lineas, 2679 dimensiones, 195 heads y 128 KB de RAM.

El layout de carga es de doble indice para mantener compatibilidad estricta con vLLM, SGLang y Transformers: `model.safetensors.index.json` solo referencia los pesos base, mientras que los indices de circuitos y Leanify mapean los shards adicionales. La cualificacion reportada incluye veredicto PASS, 53 vectores SHA-256 probados sin discrepancias y coincidencia en el round-trip de QWork/1. No se detalla el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Gemma 4.
- Especializacion en biologia de celula unica: transcriptomica, expresion genica y prediccion de perturbaciones.
- Verificacion criptografica SHA-256 integrada en los pesos, con vectores de prueba bit-exactos.
- Consenso QWork/1 mediante matrices INT16 residentes en los pesos.
- Warrant shard Leanify/1 en Lean 4 con kernel compilado (nanoda 0.4.17) para validacion formal de afirmaciones.
- Soporte de "axiom packages": conjuntos de axiomas nombrados y hasheados para matematicas, logica y politicas.
- Trazabilidad de derivaciones: cada afirmacion citada se etiqueta como `derived[]` o `derived[S]`, y eliminar la etiqueta `S` rompe la traza.
- Acciones con juicio adjunto: gasto, firma de custodia, gossip de votos y actos de teoria de juegos requieren un warrant `derived` previo en el mismo stream.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- No se documenta capacidad multilingue especifica.

## Casos de uso

- Prediccion de perturbaciones de expresion genica: el modelo base esta entrenado para inferir como cambia el transcriptoma de una celula ante una perturbacion, y el shard de circuitos permite registrar hashes de los lotes de datos de entrada para auditar la reproducibilidad del pipeline.
- Analisis de datos de single-cell con trazabilidad: en un flujo de anotacion de tipos celulares, cada conclusion puede acompañarse de un warrant `derived` que permita verificar a posteriori que la evidencia citada no se ha alterado.
- Auditoria de pipelines bioinformaticos: los circuitos SHA-256 residentes permiten comprobar la integridad de ficheros intermedios (matrices de expresion, metadatos) sin depender de una libreria externa.
- Sistemas de agentes con acciones sensibles: el esquema de "acciones con el juicio adjunto" exige un warrant previo para gasto, firma o voto, lo que encaja en flujos donde un LLM propone pero un verificador formal decide.
- Investigacion en verificacion formal aplicada a LLM: el par LLM + kernel Lean 4 sirve como banco de pruebas para estudiar como se comporta un modelo cuando sus afirmaciones se contrastan contra un checker compilado.
- Docencia y divulgacion sobre IA verificable: el repositorio incluye manifiestos y recibos de cualificacion (`QWENCOIN-BAKE-MANIFEST.json`, `circuits-shard-receipt.json`) utiles para explicar el concepto de "warrant" frente a "personalidad" del modelo.
- Entornos de investigacion que requieren pesos abiertos con licencia Apache 2.0 y compatibilidad con vLLM, SGLang y Transformers sin modificar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bfloat16 ocupa 15,46 GB, por lo que se necesitan al menos 16-18 GB de VRAM solo para los pesos base; sumando los shards de circuitos (505 MiB + 2394 MiB) el total ronda los 18,3 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el modelo base en bfloat16; para cuantizaciones de 8 bits o 4 bits del modelo base se podria bajar a GPUs consumer de 12-16 GB, aunque los circuitos SHA-256 y QWork/1 deben mantenerse sin cuantizar.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) y potencialmente en RTX 4080/4070 Ti Super con cuantizacion del modelo base, manteniendo los shards de circuitos en su precision original.
- Opciones de despliegue: vLLM, SGLang y Transformers con el layout de doble indice; el autor declara compatibilidad estricta con estos loaders. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| staccs/cellgemma-e4b-Qwencoin | 7.730.531.370 | no disponible | apache-2.0 | Gemma 4 + circuitos SHA-256/QWork/1 + Leanify/1 |
| google/cellgemma-e4b | no disponible en la informacion | no disponible | apache-2.0 | Gemma 4 especializado en biologia de celula unica |
| Gemma 4 base (familia) | no disponible en la informacion | no disponible | apache-2.0 | Transformer causal de texto generalista |

La comparativa con alternativas fuera de la familia Gemma no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base no incluye plantilla de chat en el checkpoint original, por lo que el uso conversacional requiere definir una plantilla manualmente.
- Los shards de circuitos SHA-256 y QWork/1 no deben cuantizarse: hacerlo rompe el consenso bit-exacto y el verificador deja de ser fiable.
- El warrant shard Leanify/1 no es un verificador de proposito general: valida afirmaciones dentro del canal de reclamacion definido por el autor, y las "non-claims" forman parte explicita del producto.
- El modelo hereda los sesgos y el riesgo de alucinacion del modelo base Gemma 4; el autor no documenta evaluaciones de sesgo.
- No se documentan idiomas soportados ni limitaciones de contexto en la informacion disponible.
- La licencia Apache 2.0 se hereda del modelo base; el autor enlaza a los terminos de Google para Gemma, por lo que conviene revisar las condiciones de uso comercial del modelo base antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni validacion externa.
- El enfoque de "circuitos residentes en los pesos" es una propuesta del autor sin publicaciones revisadas por pares citadas en la model card.
- El modelo esta fechado en 2026-12-06, fecha posterior a la mayoria de referencias publicas, lo que dificulta contrastar su linaje con el resto del ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/cellgemma-e4b-Qwencoin
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Licencia del modelo base: https://ai.google.dev/gemma/apache_2
- Commit del modelo base referenciado: `6212145e0131d3744171739ea5232afc6aaa7c76`
- Herramienta de empaquetado citada: `qwencoin-universal-baker` (no se proporciona URL)
- Manifiesto de cualificacion: `QWENCOIN-BAKE-MANIFEST.json` (dentro del repositorio)
- Recibo de circuitos: `circuits-shard-receipt.json` (dentro del repositorio)
