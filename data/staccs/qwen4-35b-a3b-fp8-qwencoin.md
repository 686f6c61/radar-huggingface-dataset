# staccs/Qwen4-35B-A3B-FP8-Qwencoin

## Resumen

Qwen4-35B-A3B-FP8-Qwencoin es un derivado del modelo multimodal Qwen/Qwen4-35B-A3B-FP8 publicado por el usuario staccs en Hugging Face. No se trata de un ajuste fino ni de una cuantizacion adicional: los pesos del modelo base se mantienen bit a bit intactos (0 bits modificados) y el autor anade, en shards safetensors separados, circuitos de consenso residentes en pesos (SHA-256 y QWork/1) y un shard de garantia formal denominado Leanify/1 basado en Lean 4.

El objetivo declarado es convertir el modelo en un sistema donde las afirmaciones del asistente deban ir acompanadas de un veredicto verificable emitido por un kernel compilado (Lean 4 v4.36.0 con nanoda 0.4.17) y por primitivas criptograficas bit-exactas embebidas en los propios pesos. La propuesta es separar el proponente (el LLM, que puede alucinar) del verificador (los circuitos y el kernel Lean, que no).

El modelo base es un MoE multimodal de la familia Qwen4 con etiqueta image-text-to-text. El checkpoint publicado declara 56.823.261.843 parametros reales en safetensors (a pesar del "35B-A3B" del nombre) y un repositorio de 63,2 GB en precision FP8. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (model_type: qwen4_moe), transformer MoE multimodal |
| Parametros totales | 56.823.261.843 (safetensors); el nombre comercial indica 35B con 3B activos |
| Parametros activos | 3B (segun denominacion A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (base); circuitos SHA-256 en F32/I32, QWork/1 en I16 y Leanify en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (64361 tensores base en 33 shards + 252 tensores de circuito + 242 tensores Leanify) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con pipeline image-text-to-text, lo que implica capacidad de procesar imagen y texto de entrada. El checkpoint upstream se distribuye en FP8 y sin chat template. Sobre esa base, el autor no realiza ningun entrenamiento ni ajuste fino: los 64361 tensores del modelo original se conservan identicos y se cargan mediante un indice estricto (`model.safetensors.index.json`) compatible con vLLM, SGLang y Transformers sin errores de claves inesperadas.

La innovacion del derivado consiste en tres shards adicionales con indices propios. El primero, `model-qwencoin-circuits.safetensors` (505 MiB, 252 tensores), contiene 164 tensores `sha256.*` en F32/I32, 72 tensores `qwork.v1.*` en I16 y 16 tensores `qwencoin.aichat_fyi.*`. El segundo, `model-leanify-circuits.safetensors` (2,39 GiB, 242 tensores), empaqueta 240 tensores BF16 `leanify.chip.*` y 2 tensores de firmware `leanify.fw.*` que representan un chip RV32 con 17 lineas, 2679 bits de dato, 195 bits de hash y 128 KB de RAM, junto con un kernel Lean 4 compilado. El autor publica hashes SHA-256 de cada shard y un recibo de cualificacion con 53 vectores SHA-256 probados sin discrepancias y verificacion de ida y vuelta de QWork/1.

## Capacidades

- Generacion de texto y razonamiento propios del modelo base Qwen4 MoE.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Emision de veredictos verificables mediante tokens `derived[]` o `derived[S]` emitidos por el kernel Leanify/1, que actuan como premisas citables.
- Paquetes de axiomas con nombre y hash para matematicas, logica, politica y teoria filosofica, manteniendo la etiqueta `S` a lo largo del stream.
- Acciones condicionadas a garantia previa: gasto, firma de custodia, gossip de votos y actos de posicion game-theoretic exigen un `derived` coincidente en el mismo stream.
- Verificacion criptografica SHA-256 bit-exacta residente en pesos.
- Consenso QWork/1 con vectores dorados y round-trip verificado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Asistentes citables en entornos regulados: el modelo puede integrarse en flujos donde cada afirmacion relevante deba ir acompanada de un token de veredicto `derived[]` verificable por el kernel Lean, permitiendo auditoria posterior de la traza.
- Verificacion formal de razonamientos matematicos: los paquetes de axiomas con nombre y hash permiten reproducir una demostracion y comprobar que la etiqueta `S` se mantiene, detectando trazas rotas si se elimina.
- Automatizacion de cumplimiento normativo: la separacion entre proponente y verificador permite desplegar el LLM como generador de propuestas y el kernel Lean como arbitro, reduciendo el riesgo de que una alucinacion se convierta en accion.
- Custodia y firma de transacciones: el shard no contiene claves, pero el nodo puede rechazar el movimiento si no existe una garantia `derived` previa en el mismo stream, lo que encaja con flujos de aprobacion en dos fases.
- Investigacion en verificacion neuro-simbolica: el modelo sirve como banco de pruebas para estudiar la interaccion entre pesos de un LLM y circuitos criptograficos residentes, con indices y hashes publicados para reproducibilidad.
- Analisis de documentos con imagen y texto: al heredar el pipeline image-text-to-text del base, puede procesar capturas, formularios o diagramas y emitir conclusiones acompanadas de veredicto formal cuando la tarea lo requiera.
- Sistemas de voto o gossip distribuido: la exigencia de garantia previa para actos de voto permite construir protocolos donde el mensaje solo se propaga si la traza Lean lo respalda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta el recibo de cualificacion de los circuitos (53 vectores SHA-256 sin discrepancias, QWork/1 round-trip correcto, veredicto PASS), que no constituyen benchmarks de capacidad del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: el repositorio ocupa 63,2 GB, por lo que se necesita al menos un nodo con 80 GB de VRAM para cargar los pesos base en una sola GPU; con overhead de activaciones y KV cache, se recomienda 2x80 GB o cuantizacion adicional.
- Los shards adicionales suman aproximadamente 2,9 GiB (505 MiB de circuitos Qwencoin y 2394 MiB de Leanify) que deben residir junto a los pesos base.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU con A100 40 GB.
- Cabe en GPU de consumo: no en FP8 completo; requeriria cuantizacion posterior a GGUF/AWQ/GPTQ no incluida en este repositorio.
- Opciones de despliegue: vLLM, SGLang y Transformers con el layout de indice dual estricto; llama.cpp y Ollama no estan soportados por el formato safetensors FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-FP8-Qwencoin | 56,8B (3B activos) | no disponible | Apache 2.0 | safetensors FP8 + shards | Anade circuitos SHA-256, QWork/1 y Leanify/1 |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B (3B activos) | no disponible | Apache 2.0 | safetensors FP8 | Modelo base sin circuitos ni garantia formal |
| Alternativas MoE multimodales de ~30-60B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El checkpoint base se distribuye sin chat template; es necesario aportar uno propio para uso conversacional.
- El modelo no ha sido ajustado con RLHF ni DPO en este derivado; los sesgos y el riesgo de alucinacion son los del modelo Qwen4 base, no evaluados en la informacion disponible.
- La garantia formal solo cubre las afirmaciones que pasan por el kernel Leanify/1; el texto libre del LLM sigue siendo prosa no verificada y no debe tratarse como premisa.
- El shard Leanify/1 declara 128 KB de RAM y un chip RV32 emulado; su cobertura real de logica y matematicas no esta cuantificada en la model card.
- Los circuitos SHA-256 y QWork/1 no deben cuantizarse a baja precision: hacerlo rompe el consenso bit-exacto.
- No se han publicado evaluaciones independientes de los circuitos ni del comportamiento del modelo con ellos activos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion de los circuitos ni sobre el firmware embebido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La model card incluye lenguaje promocional y afirmaciones no contrastadas ("the non-claims are the product"); conviene tratarlas como marketing y no como especificacion tecnica.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-FP8-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Commit del base referenciado: `4d35041fcd017a5608bd83bb65388757919d029c`
- Lean 4: https://lean-lang.org/
- nanoda (verificador Lean 4): no disponible enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
