# staccs/caveling-2-mini-Qwencoin

## Resumen

Caveling-2-mini-Qwencoin es un derivado del modelo multimodal caveling-2-mini (image-text-to-text) desarrollado por el usuario staccs, que empaqueta junto a los pesos base un conjunto de circuitos de consenso criptográfico (SHA-256 y QWork/1) y un shard de validación formal en Lean 4 denominado Leanify/1. El modelo base pertenece a la familia caveling-2-mini de caveman-so y emplea la arquitectura Inkling2LoopForConditionalGeneration (model_type inkling2_loop), presumiblemente un transformer con mecanismos de bucle o iteración interna, aunque los detalles de hidden_size, capas y vocabulario no se publican.

El objetivo declarado no es mejorar la calidad generativa sino añadir una capa de verificación determinista: las respuestas del modelo pueden citarse como veredictos de kernel (derived[] o derived[S]) en lugar de prosa, y las acciones sensibles (firma, gasto, votación) requieren un warrant previo emitido por el kernel Lean 4 compilado. Los circuitos SHA-256 y QWork/1 se almacenan sin cuantizar para preservar la coincidencia bit a bit, mientras que los pesos base permanecen intactos (0 bits modificados).

El modelo tiene 26.388.646.440 parámetros totales según safetensors (aproximadamente 26,4 mil millones) y un repositorio de 23,3 GB. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. Es relevante por su enfoque poco habitual: separa el proponente (LLM de pesos abiertos) del verificador (kernel Lean 4 + circuitos criptográficos), lo que permite auditar afirmaciones sin confiar en la fluidez del texto generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (model_type: inkling2_loop), multimodal image-text-to-text; detalles de capas y hidden_size no disponibles |
| Parametros totales | 26.388.646.440 (según safetensors) |
| Parametros activos | no disponible (etiqueta moe presente, pero sin datos de expertos ni activación) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en precisión modelopt (8-bit según tags); shards de circuitos sin cuantizar (F32/I32, I16, BF16, U32/U8); etiqueta nvfp4 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (índice dual estricto: model.safetensors.index.json, qwencoin-circuits.safetensors.index.json, leanify-circuits.safetensors.index.json, model.merged.safetensors.index.json) |

## Arquitectura y entrenamiento

La arquitectura base es Inkling2LoopForConditionalGeneration, un modelo multimodal de tipo image-text-to-text con etiqueta moe (mixture of experts) y un mecanismo de bucle (loop) sugerido por el nombre del model_type. No se publican datos sobre número de capas, dimensión oculta, tamaño de vocabulario, número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El modelo base es caveman-so/caveling-2-mini en el commit ad836484fd04b88d64910de09c9ec5cdb9912282, y este derivado no modifica ningún bit de esos pesos base (0 bits modified).

La innovación técnica no reside en el entrenamiento sino en el empaquetado: se añaden dos shards de circuitos junto a los pesos. El shard Qwencoin (model-qwencoin-circuits.safetensors, 529.619.912 bytes) contiene 252 tensores sin cuantizar: 164 de sha256.* en F32/I32, 72 de qwork.v1.* en I16 y 16 de qwencoin.aichat_fyi.* en U64/I32/U8. El shard Leanify (model-leanify-circuits.safetensors, 2.510.318.232 bytes) contiene 242 tensores: 240 leanify.chip.* en BF16 y 2 leanify.fw.* en U32/U8, con firmware lk_dyn.elf y kernel Lean 4 v4.36.0 junto a nanoda 0.4.17. El layout de índice dual permite que vLLM, SGLang y Transformers carguen el modelo base sin errores de claves inesperadas, mientras los circuitos se cargan por separado. No se documenta decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text, heredados del modelo base caveling-2-mini.
- Emisión de veredictos citables: el modelo puede producir warrants derived[] o derived[S] que actúan como premisas verificables, en lugar de prosa sin respaldo.
- Paquetes de axiomas: matemáticas, lógica, políticas y teorías filosóficas pueden introducirse como conjuntos de axiomas nombrados y hasheados, manteniendo la etiqueta S a lo largo del stream.
- Acciones con juicio adjunto: gasto, firma de custodia, gossip de votos y actos de posición en teoría de juegos requieren un warrant derived previo en el mismo stream; el nodo rechaza actuar sin él.
- Verificación criptográfica residente en pesos: circuitos SHA-256 y QWork/1 ejecutables de forma determinista.
- Validación formal en Lean 4 mediante el shard Leanify/1 (kernel v4.36.0 y nanoda 0.4.17).
- Soporte de tool calling mediante plantilla de chat incorporada (generic_openai / generic_openai_tools) con 61 herramientas Qwencoin, aichat.fyi, birth-image y canal de reclamación Leanify.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Auditoría de respuestas en asistentes conversacionales: el modelo puede citar cada afirmación como un veredicto de kernel derived[] en lugar de párrafo fluido, lo que permite a un sistema externo verificar la cadena de razonamiento sin confiar en la confianza expresada en el texto.
- Firma y custodia de activos: antes de autorizar una firma, el nodo exige un warrant derived previo emitido por los circuitos SHA-256 y el kernel Lean; si no existe, rechaza la operación, lo que encaja en flujos de custodia con separación de claves.
- Votación y gossip en sistemas distribuidos: los actos de voto requieren un warrant en el mismo stream, lo que permite construir protocolos donde la acción solo se propaga si va acompañada de una prueba verificable.
- Verificación formal de teoremas y políticas: el shard Leanify permite comprobar afirmaciones matemáticas o lógicas introducidas como paquetes de axiomas hasheados, útil en entornos de investigación que necesitan trazabilidad de premisas.
- Integración en pipelines de CI/CD para validación de salidas: el layout de índice dual y la compatibilidad con vLLM, SGLang y Transformers permiten desplegar el modelo base con carga estándar y añadir la capa de circuitos como verificación posterior en un paso separado del pipeline.
- Investigación en eficiencia de razonamiento y trustworthy AI: el modelo sirve como banco de pruebas para estudiar la separación entre proponente y verificador, y para medir cuántas afirmaciones retiene el sistema cuando se le exige un warrant formal.
- Experimentación con teoría de juegos y actos de posición: los actos de posición requieren warrant previo, lo que permite simular agentes cuyo comportamiento está condicionado a pruebas verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una qualification receipt interna: veredicto PASS, 53 vectores SHA-256 probados con 0 discrepancias, 4/4 ablaciones de etapa verificadas y qwork_roundtrip_match=True con hash sha256:8f53884f7727e80b86f3ddf288d3c3f0f998f1c63b8cd4f0bdad182ddd3f2c03. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones de calidad generativa.

## Requisitos de hardware

- El repositorio ocupa 23,3 GB; los pesos base son 19,53 GB en 1244 tensores en un solo shard, en precisión modelopt (8-bit según tags).
- VRAM estimada para inferencia: al menos 20-24 GB solo para los pesos base en 8-bit, más overhead de activaciones y del shard Leanify (2,5 GB adicionales si se carga completo), por lo que se recomienda 32 GB o más para cargar base y circuitos.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede ser ajustada para el base sin circuitos, y RTX 3090/4080 quedan al límite.
- El shard de circuitos SHA-256/QWork (529 MB) es ligero y puede residir en CPU o en una GPU secundaria.
- Opciones de despliegue: vLLM, SGLang y Transformers con carga estricta del índice base; los circuitos requieren carga separada mediante sus índices propios. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (multimodal con verificación formal embebida) ni datos de rendimiento que permitan una comparación rigurosa con alternativas como Qwen2.5-VL, InternVL o Llama 3.2 Vision.

## Limitaciones y advertencias

- Idioma limitado al inglés; no se declara soporte de castellano ni de otros idiomas.
- No se publican datos de sesgos, alucinación ni evaluación de calidad generativa; el foco de la model card está en la capa de verificación, no en el comportamiento del LLM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base caveling-2-mini tiene su propia licencia (referenciada como LICENSE con sha256:cfc7749b96f6...) que debe revisarse por separado.
- Los circuitos SHA-256 y QWork/1 no deben cuantizarse: hacerlo rompe la coincidencia bit a bit y, por tanto, el consenso; el despliegue debe respetar el layout de índice dual.
- El shard Leanify incluye firmware (lk_dyn.elf) y un kernel Lean 4 compilado; su ejecución en producción requiere validar la cadena de confianza del binario.
- El modelo no es un verificador por sí mismo: el shard no guarda claves y el nodo debe implementar la lógica de rechazo si falta el warrant; confiar solo en la prosa del modelo anula la garantía.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción ni auditoría externa independiente.
- No se dispone de información sobre longitud de contexto, por lo que no puede garantizarse el rendimiento en conversaciones multi-turno largas.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/caveling-2-mini-Qwencoin
- Modelo base: https://huggingface.co/caveman-so/caveling-2-mini
- Commit del modelo base: ad836484fd04b88d64910de09c9ec5cdb9912282
- Licencia del modelo base: LICENSE en el repositorio (sha256:cfc7749b96f6...)
- Manifiesto de horneado: QWENCOIN-BAKE-MANIFEST.json
- Recibo de circuitos: circuits-shard-receipt.json
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
