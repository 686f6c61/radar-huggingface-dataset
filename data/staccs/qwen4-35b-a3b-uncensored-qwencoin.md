# staccs/Qwen4-35B-A3B-Uncensored-Qwencoin

## Resumen

Qwen4-35B-A3B-Uncensored-Qwencoin es un modelo derivado del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, publicado por el usuario staccs en Hugging Face. Se trata de una variante "abliterated" y sin censura de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (model_type `qwen4_moe`, clase `Qwen4MoeForConditionalGeneration`). El nombre comercial sugiere 35B de parámetros con 3B activos, aunque los pesos reales en safetensors suman 56.823.261.843 parámetros totales, dato que no coincide con la nomenclatura del repositorio.

La particularidad del modelo no es su fine-tuning, sino el empaquetado: junto a los pesos base (que según el autor permanecen intactos, "0 bits modified") se distribuyen dos shards adicionales que contienen circuitos de consenso criptográfico SHA-256 y QWork/1, más un shard denominado Leanify/1 con firmware de un chip RV32 y un kernel de verificación en Lean 4. El autor presenta esto como un mecanismo de "garantía" (warrant) donde las afirmaciones del modelo deben ir acompañadas de una verificación formal, en lugar de confiar en la prosa generada.

Es relevante ahora por dos motivos: por un lado, ejemplifica una tendencia de empaquetar artefactos no neuronales (verificadores, circuitos, firmware) dentro de repositorios de modelos; por otro, el propio diseño genera dudas técnicas serias sobre si esos tensores adicionales se ejecutan realmente durante el forward pass o son meros adjuntos. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado el 6 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), `model_type: qwen4_moe`, clase `Qwen4MoeForConditionalGeneration` |
| Parámetros totales | 56.823.261.843 (según safetensors); el nombre indica 35B-A3B, discrepancia no aclarada |
| Parámetros activos | no disponible (el nombre sugiere 3B, sin confirmación en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el autor advierte que cuantizar los circuitos SHA-256/QWork rompe la verificación bit-exacta; no se documentan formatos GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (base: 1466 tensores en 33 shards, 113,65 GB; shard de circuitos: 505,08 MiB, 252 tensores; shard Leanify: 2394,03 MiB, 242 tensores) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer MoE multimodal (procesa imagen y texto, pipeline `image-text-to-text`) del que la model card no detalla número de capas, hidden size ni vocabulario: los campos `hidden_size`, `layers` y `vocab_size` aparecen explícitamente como `n/a`. El autor declara que los pesos base provienen del commit `0b86787a3396095bc19ab2746ac58040ee53cc01` de OpenUncensored/Qwen4-35B-A3B-Uncensored y que no se ha modificado ningún bit de los mismos ("zero fine-tuning"). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO para el modelo base ni para el derivado.

La innovación declarada es el empaquetado: se añaden dos shards de tensores no neuronales. El primero contiene 164 tensores `sha256.*` en F32/I32, 72 tensores `qwork.v1.*` en I16 y 16 tensores `qwencoin.aichat_fyi.*` en U64/I32/U8. El segundo contiene 240 tensores `leanify.chip.*` en BF16 y 2 tensores `leanify.fw.*` en U32/U8, descritos como un chip RV32 de 17 capas, 2679 dimensiones, 195 cabeceras y 128 KB de RAM, junto con firmware `lk_dyn.elf` y un verificador Lean 4 (versión 4.36.0) con nanoda 0.4.17. El autor afirma que estos circuitos se ejecutan "dentro del forward pass", pero la model card no explica el mecanismo de integración con la clase `Qwen4MoeForConditionalGeneration` ni cómo se invocan desde Transformers, vLLM o SGLang. El layout usa índices duales para que los loaders estándar ignoren los shards extra y carguen solo los pesos base.

## Capacidades

- Generación de texto y conversación multimodal (imagen + texto) heredada del modelo base Qwen4 MoE.
- Razonamiento y matemáticas: el autor menciona "axiom packages" para matemáticas, lógica y teoría filosófica, con conjuntos de axiomas nombrados y hasheados.
- Verificación formal declarada: cada afirmación del asistente debería ir acompañada de un veredicto del kernel Lean 4 (`derived[]` o `derived[S]`), según el diseño del autor.
- Consenso criptográfico declarado: circuitos SHA-256 y QWork/1 embebidos como tensores, con vectores de prueba reportados como superados (53 vectores, 0 fallos).
- Tool calling / function calling: no documentado explícitamente en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el diseño de "warrants" sugiere acciones con verificación previa, pero sin especificación técnica.
- Capacidades multilingües: solo inglés declarado (`language: en`).
- Modo "uncensored/abliterated": el modelo base está modificado para reducir rechazos, según los tags.
- No se documenta soporte de audio ni modo thinking explícito.

## Casos de uso

- Investigación sobre verificación formal en LLM: el modelo sirve como banco de pruebas para estudiar si un shard de circuitos Lean 4 adjunto a un transformer puede usarse para validar afirmaciones matemáticas o lógicas, comparando la salida del modelo con el veredicto del kernel.
- Auditoría de integridad de pesos: el shard SHA-256 con 53 vectores de prueba y el manifiesto `QWENCOIN-BAKE-MANIFEST.json` permiten comprobar que los pesos base no han sido alterados, útil en pipelines de supply-chain de modelos.
- Experimentos de "warrant shard" en agentes: para prototipar agentes donde una acción (firma, gasto, voto) requiera un veredicto previo registrado en el stream, aunque la implementación real del enforcement no está documentada.
- Estudio de empaquetado dual-index: útil para desarrolladores que quieran aprender a añadir tensores extra a un checkpoint sin romper la carga en vLLM, SGLang o Transformers mediante índices separados.
- Generación multimodal sin censura en entornos controlados: para investigación sobre sesgos y rechazos, aprovechando la variante abliterated, siempre con revisión humana.
- Análisis de discrepancias de nomenclatura: caso de estudio sobre modelos cuyo nombre (35B-A3B) no coincide con el recuento real de parámetros (56,8B), relevante para quien evalúe checkpoints por metadatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta resultados de cualificación de los circuitos: veredicto `PASS`, 53 vectores SHA-256 sin discrepancias, y `qwork_roundtrip_match=True` con hash `sha256:8f53884f7727e80b86f3ddf288d3c3f0f998f1c63b8cd4f0bdad182ddd3f2c03`. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia por tamaño, los pesos base ocupan 113,65 GB en el formato original, lo que exige al menos dos GPU de 80 GB (A100/H100) en BF16/FP16, o cuantización agresiva para reducir huella.
- Shards adicionales: 505,08 MiB (circuitos) y 2394,03 MiB (Leanify), que se suman al total del repositorio de 116,7 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño, A100 80GB, H100 80GB o clústeres multi-GPU. No cabe en GPU de consumo (RTX 4090 24GB) sin cuantización extrema, y el autor advierte que cuantizar los circuitos rompe la verificación bit-exacta.
- Opciones de despliegue: el autor declara compatibilidad con vLLM, SGLang y Transformers mediante el layout dual-index; los shards de circuitos y Leanify no se cargan con esos loaders estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-Uncensored-Qwencoin | 56,8B (recuento real) | no disponible | apache-2.0 | Añade shards de circuitos SHA-256/QWork y Leanify; 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Modelo base del que deriva; sin shards adicionales |
| Qwen4-35B-A3B (familia Qwen) | 35B totales / 3B activos (según nombre) | no disponible | no disponible | Referencia nominal de la arquitectura MoE; no se dispone de ficha verificada en la información |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación se limita a parámetros, licencia y empaquetado.

## Limitaciones y advertencias

- Discrepancia entre nombre y pesos: el identificador indica 35B-A3B, pero safetensors reporta 56.823.261.843 parámetros totales; conviene verificar antes de planificar hardware.
- Falta de especificación técnica: la model card no documenta contexto, capas, hidden size, vocabulario, datos de entrenamiento ni proceso de alineación.
- Verificación no demostrada: el autor afirma que los circuitos se ejecutan "dentro del forward pass", pero no explica cómo se invocan desde Transformers, vLLM o SGLang; los loaders estándar cargan solo los pesos base según el propio diseño dual-index.
- Modelo "uncensored/abliterated": mayor riesgo de generar contenido dañino, sesgado o inexacto; requiere filtros y revisión humana en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el diseño de "warrants" no sustituye a una evaluación empírica.
- Idioma: solo inglés declarado; el rendimiento en castellano no está documentado.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y los shards adicionales pueden tener condiciones propias no aclaradas; revisar `LICENSE` (hash `sha256:bbedc3fda330...`).
- Repositorio sin tracción: 0 descargas y 0 likes; sin comunidad que valide el funcionamiento.
- Fecha de creación futura (2026-12-06) y tags poco convencionales (`qwencoin`, `warrant-shard`, `weight-resident-circuits`): tratar con escepticismo y validar cada componente de forma independiente.
- Sin plantilla de chat en el checkpoint base (`Chat Template: None`), lo que complica el uso conversacional directo.
- Advertencia del autor: cuantizar los circuitos SHA-256/QWork rompe la verificación bit-exacta, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Uncensored-Qwencoin
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Commit del modelo base referenciado: `0b86787a3396095bc19ab2746ac58040ee53cc01`
- Manifiesto de bake: `QWENCOIN-BAKE-MANIFEST.json` (incluido en el repositorio)
- Recibo de circuitos: `circuits-shard-receipt.json` (incluido en el repositorio)
- Licencia: `LICENSE` en el repositorio (sha256 `bbedc3fda330...`)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
