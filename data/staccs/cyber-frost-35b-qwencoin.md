# staccs/Cyber-Frost-35B-Qwencoin

## Resumen

Cyber-Frost-35B-Qwencoin es un derivado del modelo base Blackfrost-AI/Cyber-Frost-35B, publicado por el usuario staccs en Hugging Face. Se presenta como un modelo multimodal de tipo image-text-to-text construido sobre una arquitectura denominada `Qwen4MoeForConditionalGeneration` (MoE de la familia Qwen4), con pesos en bf16 y una ventana de contexto declarada de 1M de tokens. Su particularidad no reside en el ajuste fino del modelo lingüístico, sino en la incorporación de "shards" de circuitos residentes en pesos: un módulo de consenso con implementaciones de SHA-256 y QWork/1, y un módulo Leanify/1 que empaqueta un kernel Lean 4 para verificación de aserciones.

El objetivo declarado del autor es convertir el modelo en un proponente cuyas afirmaciones puedan verificarse criptográficamente y, en su caso, validarse con un kernel Lean 4 compilado, de modo que las respuestas citables se apoyen en un "veredicto" del kernel y no en texto fluido. Los pesos del modelo base se mantienen intactos (0 bits modificados) y los circuitos se distribuyen en safetensors separados con índices propios, de forma que cargadores estrictos como vLLM, SGLang o Transformers puedan cargar el modelo base sin errores de claves inesperadas.

El repositorio tiene un tamaño de 117,5 GB y, según el recuento de safetensors, 56.823.261.843 parámetros totales, cifra que no coincide con el "35B" del nombre ni con los 113,65 GB del checkpoint base citado en la model card. La licencia declarada es Apache 2.0. Es relevante ahora por su enfoque poco habitual de "verificación en el forward pass", pero debe tratarse con cautela: la model card contiene afirmaciones técnicas no contrastadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration` (`model_type: qwen4_moe`), multimodal image-text-to-text; detalles de capas y hidden size no disponibles |
| Parametros totales | 56.823.261.843 (recuento de safetensors); el nombre del modelo indica 35B y la model card cita 113,65 GB para el checkpoint base |
| Parametros activos | no disponible |
| Longitud de contexto | 1M de tokens (según tag `1m-context` de la model card) |
| Tipos de cuantizacion | pesos base en bf16; los shards de circuitos se distribuyen sin cuantizar (F32/I32/I16/U64/U32/U8/BF16) para preservar el consenso bit-exacto; no se documentan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (índices duales: `model.safetensors.index.json`, `qwencoin-circuits.safetensors.index.json`, `leanify-circuits.safetensors.index.json`, `model.merged.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer MoE multimodal de la familia Qwen4 (`qwen4_moe`), preparado para entrada image-text-to-text. La model card no detalla el número de capas, la dimensión oculta, el vocabulario ni el número de expertos, y remite a "n/a" en esos campos. El checkpoint base consta de 1466 tensores distribuidos en 33 shards (113,65 GB) y, según el autor, se conserva sin modificar bit a bit.

Sobre ese base se añaden dos shards de circuitos. El primero, `model-qwencoin-circuits.safetensors` (505,08 MiB, 252 tensores), contiene 164 tensores `sha256.*` en F32/I32, 72 tensores `qwork.v1.*` en I16 y 16 tensores `qwencoin.aichat_fyi.*` en U64/I32/U8. El segundo, `model-leanify-circuits.safetensors` (2394,03 MiB, 242 tensores), contiene 240 tensores `leanify.chip.*` en BF16 y 2 tensores `leanify.fw.*` en U32/U8, descritos como un chip RV32 con firmware y un kernel Lean 4 (versión 4.36.0, nanoda 0.4.17). El autor afirma que no hubo ajuste fino ni pesos de verificador aprendidos, y que los circuitos se generaron con una herramienta llamada `qwencoin-universal-baker`. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text, según el pipeline declarado.
- Ventana de contexto declarada de 1M de tokens, adecuada para documentos y conversaciones muy largas.
- Modo de razonamiento etiquetado como `xhigh` en los tags de la model card.
- Orientación a ciberseguridad: los tags incluyen `cybersecurity`, `red-team` y `purple-team`.
- Circuitos de consenso residentes en pesos: SHA-256 y QWork/1 para verificación bit-exacta y "warrants" citables.
- Shard Leanify/1 con kernel Lean 4 para validar aserciones matemáticas o lógicas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, más allá de la noción de "warrants" encadenados.
- Capacidades multilingües: no disponible.

## Casos de uso

- Auditoría de respuestas en ciberseguridad: el modelo puede emplearse para generar hipótesis de red-team y, con los circuitos SHA-256, producir trazas verificables de los pasos seguidos, lo que facilita la revisión por parte de un analista.
- Verificación de aserciones matemáticas: el shard Leanify/1 permite comprobar formalmente teoremas o pasos lógicos con un kernel Lean 4, útil en entornos docentes o de investigación donde se exige una prueba comprobable.
- Documentación de decisiones con "warrants": en flujos de cumplimiento normativo, cada acción sensible (por ejemplo, firma de custodia o gasto) puede exigir un warrant previo en el mismo stream, lo que deja una traza auditable.
- Análisis de documentos extensos: con 1M de tokens de contexto, el modelo puede procesar informes, contratos o bases de código completas en una sola pasada, aunque la calidad efectiva a esa longitud no está documentada.
- Investigación en verificación neuro-simbólica: sirve como banco de pruebas para estudiar la integración de kernels formales dentro de un LLM sin reentrenar los pesos base.
- Prototipado de asistentes citables: el enfoque de "quoted assistants" permite construir interfaces donde cada afirmación enlaza a un veredicto del kernel en lugar de a texto generado, reduciendo el riesgo de alucinación en dominios sensibles.
- Evaluación de seguridad de modelos: los tags de red-team y purple-team sugieren su uso en ejercicios de detección de vulnerabilidades y simulación de adversarios, siempre con las cautelas de licencia y sesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye un "qualification receipt" interno: veredicto `PASS`, 53 vectores SHA-256 probados con 0 discrepancias y coincidencia de ida y vuelta en QWork/1 (`qwork_roundtrip_match=True`). No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56.823 millones de parámetros en bf16, se requieren aproximadamente 114 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits bajaría a unos 57 GB y en 4 bits a unos 29 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: para bf16 sin cuantizar, múltiples A100 80 GB o H100 80 GB; una sola GPU de 80 GB no es suficiente para el checkpoint completo en bf16.
- ¿Cabe en GPU de consumo? No en bf16. Con cuantización agresiva (4 bits) podría aproximarse a una RTX 4090 de 24 GB, pero quedaría al límite y sin soporte documentado.
- Opciones de despliegue: vLLM, SGLang y Transformers, según el autor, gracias al diseño de índices duales "strict-loader-safe". No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cyber-Frost-35B-Qwencoin | 56,8B (recuento safetensors) | 1M | Apache 2.0 | Multimodal MoE con circuitos de consenso y shard Lean 4 |
| Blackfrost-AI/Cyber-Frost-35B | no disponible | no disponible | no disponible | Modelo base del que deriva; sin circuitos adicionales |
| Alternativas MoE de gran contexto | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias

- La model card contiene afirmaciones técnicas no verificadas de forma independiente (circuitos SHA-256 "bit-exactos", kernel Lean 4 embebido, veredicto `PASS`); deben tratarse como declaraciones del autor.
- El recuento de parámetros (56,8B) no coincide con el nombre del modelo (35B) ni con el tamaño del checkpoint base citado (113,65 GB); conviene verificar antes de planificar despliegues.
- No hay datos publicados de benchmarks, sesgos, idiomas soportados ni evaluación de alucinación.
- El checkpoint base no incluye plantilla de chat, lo que complica su uso directo en conversación sin configuración adicional.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los shards de circuitos podrían tener condiciones adicionales no reflejadas en la información disponible.
- El uso en ciberseguridad (red-team/purple-team) exige controles de acceso y revisión humana; el modelo no sustituye a un analista.
- Los shards de circuitos no deben cuantizarse si se pretende preservar el consenso bit-exacto, lo que limita las opciones de despliegue en hardware modesto.
- No se documentan limitaciones de contexto o idioma más allá de la ventana declarada de 1M de tokens.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Cyber-Frost-35B-Qwencoin
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
