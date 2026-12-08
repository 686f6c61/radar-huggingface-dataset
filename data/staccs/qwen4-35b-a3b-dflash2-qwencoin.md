# staccs/Qwen4-35B-A3B-Dflash2-Qwencoin

## Resumen

Qwen4-35B-A3B-Dflash2-Qwencoin es un artefacto derivado publicado por el usuario staccs sobre el modelo base RadixArk/Qwen4-35B-A3B-Dflash2. No se trata de un modelo de lenguaje nuevo: el repositorio conserva los pesos del modelo base sin modificar (0 bits alterados) y añade, en shards safetensors separados, circuitos de consenso Qwencoin (SHA-256 y QWork/1) y un shard de garantías Leanify/1 basado en Lean 4. El pipeline declarado es text-generation y la librería de referencia es SGLang.

El modelo base es un borrador de decodificación especulativa (DFlash2DraftModel) con model_type qwen3, 5 capas, hidden_size 2048 y vocabulario de 248.320 tokens, distribuido en bfloat16. Los pesos del borrador suman 81 tensores en un único shard de 790,32 MB; el recuento total de parámetros reportado en safetensors es de 395.158.784, aunque el repositorio completo ocupa 3,8 GB por la inclusión de los shards de circuitos.

La relevancia del artefacto es de nicho: propone un esquema de empaquetado con índices duales que permite cargar el borrador en vLLM, SGLang y Transformers sin errores de claves inesperadas, mientras los circuitos criptográficos y de verificación quedan accesibles de forma independiente. No hay métricas de calidad de generación ni benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 en rol de borrador de decodificación especulativa (DFlash2DraftModel); 5 capas, hidden_size 2048 |
| Parametros totales | 395.158.784 (recuento safetensors del repositorio) |
| Parametros activos | no disponible (el modelo base se denomina A3B, pero la información proporcionada no detalla el reparto MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos base se distribuyen en bfloat16 y los circuitos se mantienen sin cuantizar (F32/I32/I16/U64/U32/U8/BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (índices duales: model.safetensors.index.json, qwencoin-circuits.safetensors.index.json, leanify-circuits.safetensors.index.json, model.merged.safetensors.index.json) |

## Arquitectura y entrenamiento

El componente neuronal es un borrador de decodificación especulativa de 5 capas y hidden_size 2048 sobre vocabulario Qwen3 de 248.320 tokens, en bfloat16, empaquetado como DFlash2DraftModel. El repositorio no documenta el proceso de entrenamiento del borrador: no se indican tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO. Tampoco se especifica la ventana de contexto del modelo base.

La innovación del artefacto es de empaquetado, no de aprendizaje. Se mantienen los 81 tensores del borrador bit a bit idénticos y se añaden dos shards: model-qwencoin-circuits.safetensors (505,08 MiB, 252 tensores sin cuantizar: 164 sha256.*, 72 qwork.v1.* y 16 qwencoin.aichat_fyi.*) y model-leanify-circuits.safetensors (2.394,03 MiB, 242 tensores: 240 leanify.chip.* en BF16 y 2 leanify.fw.*). El shard Leanify incorpora firmware RV32 y un binario lk_dyn.elf con Lean 611c117bfaf7 y nanoda 0.4.17. El diseño de índices duales evita que los cargadores estándar (vLLM, SGLang, Transformers) fallen por claves inesperadas, y la carga se declara como dual-index-strict-safe. El autor indica que cuantizar los circuitos SHA-256 o las matrices QWork/1 a baja precisión rompería el consenso bit-exacto, de ahí que se mantengan sin cuantizar.

## Capacidades

- Generación de texto como borrador de decodificación especulativa: acelera la inferencia del modelo objetivo al proponer tokens que luego se verifican.
- Integración con SGLang y vLLM mediante safetensors e índices compatibles con cargadores estrictos.
- Circuitos de consenso Qwencoin: verificación SHA-256 (53 vectores probados, 0 discrepancias) y QWork/1 con round-trip validado.
- Shard Leanify/1 con canales de garantía para matemáticas, lógica, reglas y filosofía, con tokens de veredicto de kernel (derived[] o derived[S]) y conjuntos de axiomas adjuntos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad del modelo; el artefacto aporta verificación, no razonamiento autónomo.
- Capacidades multilingües: no disponible.
- Capacidades especiales: decodificación especulativa, circuitos criptográficos residentes en pesos y verificación formal con Lean 4.

## Casos de uso

- Aceleración de inferencia en producción: el borrador DFlash2 puede desplegarse junto a un modelo objetivo Qwen para decodificación especulativa, reduciendo el coste por token en servicios de generación de texto con SGLang o vLLM.
- Auditoría de integridad de pesos: los circuitos SHA-256 permiten comprobar que los tensores del modelo base no han sido alterados, útil en pipelines de suministro de modelos y en entornos regulados.
- Verificación de reglas y lógica en asistentes técnicos: el shard Leanify/1 puede emplearse para validar pasos derivados con conjuntos de axiomas explícitos antes de aceptar una conclusión.
- Reproducibilidad en investigación: los índices duales y los recibos QWENCOIN-BAKE-MANIFEST.json y circuits-shard-receipt.json facilitan replicar la carga y verificar el empaquetado en experimentos con decodificación especulativa.
- Despliegue local con una sola orden: el autor documenta uvx qwencoin run y un script de arranque que dimensiona RAM/VRAM automáticamente y expone una API compatible con OpenAI /v1, adecuado para prototipos en estación de trabajo.
- Evaluación de esquemas de empaquetado seguro para cargadores: sirve como referencia para equipos que necesiten añadir artefactos auxiliares a un checkpoint sin romper la compatibilidad con Transformers, vLLM o SGLang.
- Demostraciones de retractación controlada: el ejemplo del autor muestra un modelo retirando un paso que habría mantenido, útil para estudiar flujos de verificación de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el borrador: los pesos base en bfloat16 ocupan 790,32 MB; con overhead de ejecución, el borrador cabe holgadamente en GPUs de consumo.
- Shards auxiliares: el shard Qwencoin ocupa 505,08 MiB y el shard Leanify 2.394,03 MiB; si se cargan ambos, el requisito conjunto ronda los 3,8 GB, alineado con el tamaño del repositorio.
- GPUs recomendadas: no disponible de forma explícita; por tamaño, cualquier GPU con al menos 8 GB de VRAM puede alojar el borrador y los circuitos, aunque el rendimiento depende del modelo objetivo con el que se empareje.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 o RTX 4090, siempre que el modelo objetivo que acompaña al borrador quepa en el mismo dispositivo.
- Opciones de despliegue: SGLang (librería declarada), vLLM (vllm serve), Transformers, y el lanzador uvx qwencoin run o el script curl -fsSL https://aichat.fyi/run.sh.
- Latencia y throughput: no disponibles; no se publican mediciones de speedup de la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-Dflash2-Qwencoin | 395.158.784 (borrador) | no disponible | Borrador especulativo con circuitos de verificación | apache-2.0 | Hugging Face, 0 descargas |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Borrador especulativo base | no disponible en la información | Hugging Face (modelo base) |
| Borradores especulativos estándar de Qwen (EAGLE, Medusa) | no disponible | no disponible | Aceleración de decodificación | habitualmente permisiva | no disponible en la información |

La comparación cuantitativa con alternativas no puede completarse: no se dispone de benchmarks ni de especificaciones del modelo base más allá de lo indicado.

## Limitaciones y advertencias

- No es un modelo de chat: el checkpoint base se distribuye sin plantilla de chat, por lo que no debe usarse directamente como asistente conversacional.
- El valor del artefacto depende del modelo objetivo: como borrador especulativo, su utilidad es acelerar otro modelo, no generar respuestas de forma autónoma.
- Sin datos de evaluación: no hay benchmarks, métricas de aceptación de tokens ni comparativas de velocidad publicadas.
- Los circuitos no deben cuantizarse: el autor advierte que reducir la precisión de los tensores SHA-256 o QWork/1 rompe el consenso bit-exacto.
- Riesgo de interpretación excesiva de Leanify/1: el propio autor enumera no-claims; no encuentra pruebas que el modelo no pudiera ya proponer, no verifica lenguaje natural y no es un procedimiento de decisión filosófico.
- Idiomas y sesgos: no disponibles; al no documentarse el entrenamiento del borrador, no pueden evaluarse sesgos ni cobertura lingüística.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que valide el empaquetado.
- Licencia apache-2.0 para el repositorio, pero conviene verificar la licencia del modelo base y de los binarios de firmware incluidos en el shard Leanify antes de uso comercial.
- El ecosistema de herramientas asociado (qwencoin, aichat.fyi) es externo y no está auditado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Dflash2-Qwencoin
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Chat en navegador: https://aichat.fyi/?model=staccs/Qwen4-35B-A3B-Dflash2-Qwencoin
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Qwen4-35B-A3B-Dflash2-Qwencoin
- Script de arranque: https://aichat.fyi/run.sh
- Commit del modelo base referenciado: 162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
