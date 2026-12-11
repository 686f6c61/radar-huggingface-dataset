# TheHouseOfTheDude/Mistral-Medium-3.5-128B-INT4-W4A16

## Resumen

Mistral-Medium-3.5-128B-INT4-W4A16 es una compilacion cuantizada del modelo denso de referencia de Mistral AI, Mistral-Medium-3.5-128B, publicada por el usuario independiente TheHouseOfTheDude. Se trata de una post-entrenamiento de cuantizacion (PTQ) en INT4 con solo pesos (W4A16) generada con Intel AutoRound, un metodo de redondeo con calibracion basado en gradiente de signo, y empaquetada en formato compressed-tensors para su despliegue con kernels Marlin en vLLM. El objetivo es reducir el peso del modelo desde los aproximadamente 128.000 millones de parametros del original hasta unos 75 GB en disco, de modo que pueda servirse en una sola GPU profesional de 96 GB.

El modelo base es un transformer denso de 88 capas con atencion GQA, ventana de contexto de 256K tokens y un tokenizador Tekken de 131.072 entradas. Esta build concreta descarta la torre de vision del modelo original (Pixtral) y se sirve como `Ministral3ForCausalLM`, es decir, unicamente texto. La cuantizacion aplica INT4 simetrico con tamano de grupo 32 a las 616 capas lineales del decoder, manteniendo `lm_head` en BF16 y las activaciones en 16 bits.

Su relevancia practica es la de hacer viable en hardware de estacion de trabajo un modelo de clase 128B con contexto muy largo, a costa de una perdida de fidelidad controlada mediante calibracion sobre un conjunto de 512 muestras orientado a agentes y codigo. Es un artefacto de despliegue, no un modelo nuevo: hereda capacidades y limitaciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Ministral3ForCausalLM), 88 capas, GQA |
| Parametros totales | 128B en el modelo base; 22.255.056.080 segun safetensors del repo cuantizado (pesos empaquetados INT4) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens en el modelo base (YaRN factor 64 sobre base de 4K) |
| Tipos de cuantizacion | INT4 W4A16, simetrico, group size 32, pack-quantized (compressed-tensors); variante mixta con promocion W8 en unidades seleccionadas |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | modified-mit (etiquetada como other en Hugging Face) |
| Formato de pesos | safetensors (28 shards) + index; compressed-tensors; sidecars tekken.json y params.json |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con 88 capas de decoder, dimension oculta 12.288 y dimension intermedia 28.672, con atencion GQA de 96 cabezas de query y 8 cabezas KV de dimension 128 (KV de 1024 por capa). El vocabulario es de 131.072 tokens con el tokenizador Tekken y `tie_word_embeddings: false`. Mistral lo publica en FP8 E4M3 por tensor en dos serializaciones (nombres HF y consolidados internos). La ventana de contexto alcanza 256K tokens mediante YaRN con factor 64.

La cuantizacion se realizo con Intel AutoRound: redondeo iterativo guiado por calibracion con gradiente de signo y optimizacion de escalas, bloque a bloque sobre los 88 bloques del decoder, con `iters=200`, `batch_size=1`, `gradient_accumulate_steps=8` y torch.compile activo. El conjunto de calibracion son 512 muestras con sesgo agentico y de codigo. Se aplica INT4 simetrico de rango completo con grupo 32 (384 grupos por fila en la dimension oculta de 12.288) y activaciones BF16, sin SmoothQuant. En la variante mixta, una seleccion tipo knapsack sobre la perdida de ajuste medida por bloque promueve familias enteras de `self_attn.qkv` y `mlp.gate_up` a W8 sin dividir unidades fusionadas. El autor no documenta en la informacion disponible detalles sobre RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en 24 idiomas.
- Razonamiento e instrucciones complejas, heredados del modelo base denso de 128B.
- Generacion de codigo, con calibracion especificamente orientada a cargas agenticas y de programacion.
- Ventana de contexto de 256K tokens, apta para documentos largos y conversaciones extensas.
- Soporte de tool calling y function calling segun el modelo base (no verificado de forma independiente en esta build).
- Capacidades de agente y razonamiento multi-paso segun el modelo base.
- Sin vision: la torre Pixtral y el proyector se eliminan en esta build.
- Sin audio ni otras modalidades.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial largo gracias a la ventana de 256K tokens, servidas en una sola GPU de 96 GB con vLLM.
- Generacion de codigo en produccion: el sesgo de calibracion hacia codigo y agentes hace que esta build sea adecuada para asistentes de programacion y pipelines de CI/CD con tool calling.
- Analisis de documentos extensos: resumen y extraccion sobre contratos, informes o bases de codigo que superan ampliamente el contexto de modelos de 32K o 128K.
- Agentes autonomos multi-paso: planificacion y ejecucion encadenada con llamadas a herramientas, aprovechando el contexto largo para mantener estado.
- Soporte multilingue: atencion y generacion en 24 idiomas, incluidos espanol, frances, aleman, portugues, chino, japones, arabe o hindi.
- Despliegue en estacion de trabajo: servir el modelo en una NVIDIA RTX PRO 6000 Blackwell de 96 GB para prototipado e investigacion sin cluster multi-GPU.
- RAG sobre corpus grandes: indexacion y respuesta con fragmentos muy extensos en el prompt, reduciendo la perdida de contexto de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 75 GB en disco para la build uniforme W4A16-GS32; el autor evalua presupuestos de 70, 72 y 74 GiB para la variante mixta sobre un suelo uniforme de 69-71 GiB. Conviene reservar VRAM adicional para cache KV en contextos largos.
- GPU objetivo: NVIDIA RTX PRO 6000 Blackwell Workstation (96 GB, SM120).
- GPUs compatibles con W4A16 Marlin: Ampere SM80/SM86, Ada y Hopper (A100, H100, L40S, RTX 4090, etc.), con margen de VRAM segun la tarjeta.
- No cabe en GPUs de consumo de 24 GB ni de 48 GB en esta configuracion; requiere al menos una tarjeta profesional de gran capacidad.
- Despliegue: exclusivamente vLLM (nightly igual o superior a la version con soporte de Mistral-3.5, minimo 0.18) con `mistral_common >= 1.11.1`, usando `--tokenizer-mode mistral --config-format mistral --load-format mistral`. No soporta `transformers.from_pretrained` directo por los pesos INT4 empaquetados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Mistral-Medium-3.5-128B-INT4-W4A16 (esta build) | 128B (base), 22,3B empaquetados | 256K | INT4 W4A16 GS32 | modified-mit | vLLM |
| mistralai/Mistral-Medium-3.5-128B (base) | 128B | 256K | FP8 E4M3 | no disponible en la informacion | vLLM, otros |
| Alternativas de clase 128B INT4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: la build INT4 introduce degradacion respecto al modelo base FP8; la variante mixta con promocion W8 busca mitigarla, pero no la elimina.
- Solo texto: se elimina la vision del modelo original, por lo que no puede procesar imagenes.
- Requiere vLLM con soporte especifico y `mistral_common` actualizado; no funciona con `transformers` estandar.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos del modelo base no documentados en la informacion proporcionada.
- Licencia modified-mit: conviene revisar los terminos exactos antes de uso comercial, ya que la etiqueta `other` en Hugging Face no garantiza los mismos permisos que MIT estandar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- Contexto de 256K: el consumo de cache KV puede agotar la VRAM de 96 GB en secuencias muy largas, por lo que hay que planificar el limite practico.
- Fecha de creacion del repositorio (2026-12-11) posterior a la ventana de conocimiento habitual; los datos proceden exclusivamente de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/TheHouseOfTheDude/Mistral-Medium-3.5-128B-INT4-W4A16
- Modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- Intel AutoRound: no disponible en la informacion proporcionada
- vLLM: no disponible en la informacion proporcionada
- Paper o blog de Mistral-Medium-3.5: no disponible en la informacion proporcionada
