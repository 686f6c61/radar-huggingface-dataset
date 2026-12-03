# staccs/gpt-oss-120b-Qwencoin

## Resumen

`staccs/gpt-oss-120b-Qwencoin` es una redistribución del modelo `openai/gpt-oss-120b` de OpenAI, publicada por el usuario `staccs` bajo licencia Apache-2.0. No se trata de un modelo reentrenado ni afinado: los pesos base del modelo original se mantienen intactos (687 tensores en 15 shards, 65,25 GB, en precisión mxfp4) y se les añade un shard adicional de 505,08 MiB con 252 tensores que el autor denomina "circuitos residentes en pesos" (weight-resident circuits), orientados a verificación criptográfica SHA-256 y a un esquema de proof-of-work propio llamado QWork/1.

El modelo base es un transformer MoE de OpenAI con arquitectura `GptOssForCausalLM` (`model_type: gpt_oss`), 36 capas, `hidden_size` de 2880 y vocabulario de 201.088 tokens. El repositorio declara 116.829.156.672 parámetros totales según los safetensors, y el tamaño completo del repo es de 196,3 GB. La propuesta del autor es empaquetar matemáticas de verificación y un conjunto de herramientas del servicio `aichat.fyi` (145 acciones) dentro del propio checkpoint, de forma que puedan verificarse localmente sin depender de una API remota.

La relevancia de esta ficha es doble: por un lado documenta una variante empaquetada de gpt-oss-120b con un layout de índices dual pensado para que vLLM, SGLang y Transformers carguen el modelo base sin errores de claves inesperadas; por otro, conviene tratar con cautela las afirmaciones del autor sobre consenso criptográfico y verificación, que no están avaladas por una revisión independiente en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`GptOssForCausalLM`, `model_type: gpt_oss`); 36 capas, `hidden_size` 2880, `vocab_size` 201088 |
| Parametros totales | 116.829.156.672 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base, no declarada aquí) |
| Tipos de cuantizacion | Pesos base en `mxfp4`; shard de circuitos sin cuantizar (F32/I32, I16, U64/I32/U8); el autor advierte que cuantizar los circuitos rompe la paridad bit-exacta |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (15 shards base + `model-qwencoin-circuits.safetensors`), con índices duales `model.safetensors.index.json`, `qwencoin-circuits.safetensors.index.json` y `model.merged.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de OpenAI, empaquetado en precisión `mxfp4`. Esta publicación no aporta detalles sobre el entrenamiento original de gpt-oss-120b (número de tokens, composición del dataset, fases de RLHF o DPO), por lo que esos datos deben consultarse en la model card de OpenAI. Lo que sí documenta el autor es el proceso de empaquetado: la herramienta `qwencoin-universal-baker` toma el commit `b5c939de8f754692c1647ca79fbf85e8c1e70f8a` de `openai/gpt-oss-120b` y le adjunta un shard de circuitos sin modificar un solo bit de los pesos base.

El shard de circuitos contiene 252 tensores: 164 tensores de predicados SHA-256 en F32/I32, 72 matrices INT16 de QWork/1 (proof-of-work) y 16 tablas de consulta y esquema de `aichat.fyi` en U64/I32/U8. El autor afirma un margen de "55,55× de headroom FP32 bit-exacto" (`max_row_l1 = 302.002` frente a `2^24 = 16.777.216`) y una verificación por ablación de cuatro etapas. La innovación declarada es el layout de índices duales, que separa estrictamente los pesos base de los circuitos para que los cargadores estándar no fallen. No hay información sobre decodificación especulativa, atención lineal ni otras técnicas de inferencia.

## Capacidades

- Generación de texto conversacional y razonamiento, heredados del modelo base gpt-oss-120b.
- Soporte de tool calling mediante plantilla de chat horneada (`generic_openai_tools`), con paridad carácter a carácter respecto a la plantilla upstream cuando se pasan `tools` explícitas.
- Conjunto de 145 acciones de `aichat.fyi` integradas en el flujo de pensamiento: 111 de solo lectura y 34 de escritura sujetas a aprobación explícita del propietario.
- Acciones declaradas: red social de grafos, curvas de bonos Hashfun, CLOB/Perps, DEX AMM/OTC, Ord/Runes y transporte E2EE/Tor.
- Verificación local de hashes SHA-256 y de matemáticas QWork/1 dentro de los pesos, según el autor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: la model card menciona etiquetas think del modelo base, pero no se detalla su comportamiento en esta variante.

## Casos de uso

- Verificación de integridad de pesos en pipelines de despliegue: el shard de circuitos permite comprobar hashes SHA-256 localmente antes de cargar el modelo en producción, sin confiar en una API remota.
- Auditoría de cadena de suministro de modelos: el layout de índices duales y el manifiesto `QWENCOIN-BAKE-MANIFEST.json` permiten verificar que los pesos base no han sido alterados respecto al commit upstream.
- Despliegue estándar de gpt-oss-120b en vLLM, SGLang o Transformers: al mantener los pesos base intactos y un índice estrictamente acotado, el modelo se carga como el original sin errores de claves inesperadas.
- Asistentes con tool calling estructurado: la plantilla horneada con sintaxis `openai_tools_jinja` permite integrar el modelo en pipelines que ya consumen el formato de herramientas de OpenAI.
- Experimentación con agentes que ejecutan acciones de solo lectura: las 111 acciones de lectura de `aichat.fyi` pueden usarse en flujos de consulta sin riesgo de escritura.
- Flujos con aprobación humana para operaciones sensibles: las 34 acciones de escritura quedan cerradas por defecto tras aprobación explícita, lo que encaja en arquitecturas de human-in-the-loop.
- Investigación sobre empaquetado de circuitos en pesos: el shard y el inspector de circuitos permiten estudiar cómo se distribuyen tensores de verificación junto a un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de cualificación de los circuitos: veredicto `PASS`, 53 vectores SHA-256 probados con 0 discrepancias, 4 ablaciones de etapa verificadas y coincidencia de ida y vuelta de QWork/1 (`qwork_roundtrip_match=True`). No hay datos de MMLU, HumanEval, GSM8K ni latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo completo ocupa 196,3 GB y los pesos base 65,25 GB en `mxfp4`, por lo que la inferencia requiere al menos una GPU con memoria suficiente para esos pesos más overhead de activaciones y KV cache.
- GPU recomendadas: no declaradas por el autor; por tamaño de pesos base, se sitúa en el rango de A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- GPU de consumo: no disponible; 65,25 GB de pesos base exceden la VRAM de cualquier GPU de consumo actual en una sola tarjeta.
- Opciones de despliegue: vLLM, SGLang y Transformers según la model card; el layout dual está diseñado para estos cargadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `staccs/gpt-oss-120b-Qwencoin` | 116.829.156.672 | no disponible | Apache-2.0 | gpt-oss-120b con shard de circuitos Qwencoin y 145 acciones `aichat.fyi` |
| `openai/gpt-oss-120b` | no disponible en esta ficha | no disponible | Apache-2.0 | Modelo base upstream, pesos idénticos en esta variante |
| Otras variantes de la colección Qwencoin | no disponible | no disponible | Apache-2.0 (según colección) | Versiones empaquetadas de otros modelos de distintos laboratorios |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Las afirmaciones sobre "consenso criptográfico autónomo" y verificación bit-exacta proceden únicamente del autor y no constan revisadas de forma independiente.
- El shard de circuitos no debe cuantizarse: el propio autor advierte que hacerlo rompe la paridad de consenso.
- La integración de 145 acciones de `aichat.fyi` introduce dependencia de un servicio externo y de su modelo de permisos; las acciones de escritura requieren aprobación explícita.
- No se declaran idiomas soportados ni longitud de contexto en esta publicación; deben heredarse del modelo base y verificarse antes de usarlo en producción.
- Riesgo de alucinación y sesgos: no documentados en esta variante; aplican los del modelo base gpt-oss-120b.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo `LICENSE` incluido y las condiciones del servicio `aichat.fyi` si se usan sus acciones.
- El modelo tiene 0 likes y 334 descargas en el momento de la consulta, lo que indica adopción muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/gpt-oss-120b-Qwencoin
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Servicio `aichat.fyi`: https://aichat.fyi
- Inspector de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Colección Universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Amazon Ergo × Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Colección Inkling × QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Colección Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
