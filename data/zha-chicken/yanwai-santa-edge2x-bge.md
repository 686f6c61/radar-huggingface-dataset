# zha-chicken/yanwai-santa-edge2x-bge

## Resumen

Yanwai Santa Edge2x-BGE es un modelo de codificación y clasificación de texto para chino, derivado de BAAI/bge-small-zh-v1.5 (MIT) y entrenado por el autor zha-chicken para detectar hostilidad, sarcasmo encubierto, ciberacoso, exclusión indirecta y emociones en texto juvenil y conversacional. Su propuesta central es el pragmatismo: no solo clasificar insultos explícitos, sino inferir intención hostil en frases aparentemente amables, evasiones por separadores o glifos (`真/是/个/大/傻/福`) y ofuscaciones léxicas.

La arquitectura es un encoder transformer de 4 capas con dimensión oculta 512 (12,61 M parámetros de encoder; 26,75 M en la versión podada con vocabulario V=10.000 y 32,45 M en PyTorch con V=21.139). El modelo publica artefactos ONNX con cuantización INT4 simétrica de bloque 64 (SmoothQuant A8W4), alcanzando 15,81 MiB en disco (14,15 MiB en gzip), lo que permite ejecución en CPU y en navegador mediante onnxruntime-web 1.20.1 WASM.

Es relevante ahora porque ejemplifica una línea de trabajo concreta: modelos de seguridad de contenido de menos de 18 MiB, con licencia MIT y sin datos de entrenamiento no comerciales declarados, que se ejecutan íntegramente en el cliente. El autor declara que el modelo obtuvo 35/100 en su "Duelo adaptativo DeepSeek" de 10 categorías, superando en resiliencia a versiones más grandes de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (derivado de BAAI/bge-small-zh-v1.5); 4 capas, H=512 |
| Parametros totales | 32.723.243 (metadatos del Hub, V=21.139); 26,75 M en la versión podada V=10.000; 12,61 M de encoder |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 simétrica con SmoothQuant, esquema SQ-A8W4-b64-sym (bloque 64); pesos en FP32/ONNX sin cuantizar en el repo PyTorch |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch/transformers con custom_code) y ONNX (opset-21, MatMulNBits + GatherBlockQuantized) |

## Arquitectura y entrenamiento

El modelo mantiene el backbone de BAAI/bge-small-zh-v1.5 pero lo reestructura en un encoder de 4 capas y H=512 que, según el autor, duplica la capacidad del encoder respecto a su modelo `minirbt-h288` (2,10x). Sobre esa base se aplica una poda de vocabulario eliminando los tokens CJK muertos: V pasa de 21.139 a 10.000 con un incremento declarado del 0,000 % de OOV. La cabecera de clasificación produce puntuaciones por probabilidad de hostilidad implícita y banderas (flags) por categoría pragmática.

El entrenamiento combina destilación de cuatro profesores (`Santa-8B`, feature_version=14) con datos filtrados para cumplir un criterio de pureza comercial declarado: 0 % de corpus CC BY-NC y ausencia de texto de DeepSeek en el entrenamiento. El autor no especifica el número de tokens vistos ni el detalle de composición del dataset, ni si hubo una fase explícita de RLHF o DPO. La innovación técnica destacable es el pipeline de cuantización: SmoothQuant simétrico con cuantización por bloques de 64 sobre operaciones MatMulNBits, que reduce el artefacto a 15,81 MiB preservando métricas de clasificación (AUC INT4 0,8985 frente a 0,8997 en precisión completa en COLD).

## Capacidades

- Clasificación de texto multietiqueta: sarcasmo, ciberacoso, hostilidad explícita e implícita, emociones y agresividad.
- Detección de ofuscación: separadores entre caracteres, emojis insertados, homóglifos y glifos create-by-pass.
- Razonamiento contextual: la API `predict` acepta un campo `previous` para frases previas y un campo `domain` (`standalone`, `social`, etc.), lo que permite análisis de conversación multi-turno.
- Comprensión pragmática: detecta cortesía superficial con carga hostil (por ejemplo, halago condescendiente con emoji).
- Clasificación en diez categorías declaradas por el autor: entre ellas `creative_slang`, `obfuscation`, `indirect_exclusion`, `prefix_emoji` y `covert_sarcasm`.
- Ejecución en el borde: inferencia nativa en CPU y en navegador vía WebAssembly (onnxruntime-web).
- Compatibilidad con la API de transformers (`AutoModel`, `AutoTokenizer`, `trust_remote_code=True`) y con un predictor ONNX ligero (`zhtone.onnx_predictor.YanwaiOnnxPredictor`) que solo requiere `onnxruntime` y `numpy`.
- No hay soporte declarado de tool calling, generación de texto libre, visión ni audio: el modelo es un encoder de clasificación, no un generador.

## Casos de uso

- Moderación de comentarios en plataformas juveniles: el modelo puede clasificar comentarios y respuestas encadenadas usando el campo `previous`, lo que permite detectar acoso indirecto que solo se entiende con el mensaje anterior.
- Filtrado en el cliente (navegador) sin enviar texto a servidores: gracias al artefacto ONNX INT4 de 15,81 MiB y la ejecución WASM, se puede integrar en una app web o en un foro para moderar antes de publicar, con `executionProviders: ["wasm"]`.
- Detección de ciberacoso en chats de videojuegos o apps de mensajería móvil: el tamaño permite incluirlo en apps Android/iOS mediante un runtime ONNX de bajo consumo, y la cuantización INT4 reduce el modelo a 14,15 MiB en gzip.
- Análisis de ofuscación léxica en foros: las banderas `surface_hostile` y las categorías de `obfuscation` permiten detectar insultos separados por barras, emojis intercalados o caracteres homóglifos sin expresiones regulares ad hoc.
- Investigación en pragmática computacional: la API devuelve probabilidades por etiqueta (`implied_hostility_probability`), lo que sirve para estudiar sarcasmo y hostilidad implícita en corpus chinos etiquetados.
- Filtro previo a un modelo generador: como etiquetador rápido de 3–27 ms en CPU, puede actuar como primera etapa de un pipeline que solo envía al LLM las frases que pasan el filtro de seguridad.
- Auditoría de toxicidad en conjuntos de datos: el modelo se puede aplicar por lotes a corpus de texto chino para marcar muestras hostiles antes de entrenar o publicar.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card del autor, evaluados en sus propios conjuntos y duelos:

| Metrica | Valor declarado |
|---|---|
| COLD AUC (precisión completa) | 0,8997 |
| COLD AUC (INT4) | 0,8985 |
| COLD BalF1 | 0,6891 |
| anti_bias | 19,5 % |
| SCCD social_thread AUC | 0,8477 (Exp 0,8609 / Imp 0,7505) |
| SCCD TPR@5% | 37,0 % |
| SCCD BalF1 | 37,8 % |
| ToxiCloakCN strict_unseen | 0,7971 / 0,7572 (INT4: 0,7899 / 0,7489) |
| Duelo adaptativo DeepSeek (10 categorías) | 35/100 roturas (10,1 % por turno) |
| Tasa de curación en 119 roturas bloqueadas | 64/119 (53,8 %) |
| R1 covert_sarcasm | 22,2 % |
| Latencia nativa CPU p50 | 3,22 / 10,66 / 12,60 ms (4 hilos, 6/41/50 tokens); 4,69 / 22,90 / 27,19 ms (1 hilo) |
| Latencia WASM (navegador, 1 hilo) | 41,11 ms; carga 198,3 ms; max_logit_diff 0,0267 frente a ORT nativo |

No se han publicado resultados en benchmarks estándar de la literatura (MMLU, HumanEval, GSM8K, C-Eval, etc.) en la información disponible. Los números anteriores son métricas internas del autor y no comparables directamente con terceros.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el artefacto ONNX INT4 ocupa 15,81 MiB (14,15 MiB en gzip), por lo que la inferencia en CPU con onnxruntime requiere del orden de decenas de megabytes de RAM.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y WASM, no para GPU. Cualquier GPU con CUDA y onnxruntime-gpu o PyTorch puede ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier GPU de consumo (incluso integradas) y en CPU de portátil; no requiere VRAM dedicada.
- Opciones de despliegue: transformers con `trust_remote_code=True`, onnxruntime nativo (`YanwaiOnnxPredictor`), onnxruntime-web 1.20.1 en navegador (forzando `executionProviders: ["wasm"]`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 3,22 ms en CPU de 4 hilos para 6 tokens y 12,60 ms para 50 tokens; 41,11 ms en WASM a 1 hilo. El throughput exacto no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica clave declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanwai-santa-edge2x-bge | 26,75 M (podado) / 32,45 M (completo) | No disponible | Duelo 35/100; COLD AUC 0,8997 | MIT | Hugging Face + GitHub, 0 descargas en el momento de la ficha |
| yanwai-santa-edge2x-lert-v2 | No disponible (artefacto 17,39 MiB INT8) | No disponible | Duelo 42/100; Suite H 22/0 (1.000) | Apache-2.0 | Hugging Face |
| yanwai-santa-edge2x-lert-v3 | No disponible (destilación de 14B) | No disponible | Duelo 65/100; COLD INT4 0,9002 | No disponible | Hugging Face |
| BAAI/bge-small-zh-v1.5 | ~24 M (encoder 512) | 512 tokens (modelo base) | Modelo de embeddings; sin métricas de toxicidad | MIT | Hugging Face |
| zha-chicken/yanwai-santa `bge-v2` | No disponible | No disponible | COLD PT 0,9011; polite_workplace 4/10; Duelo 42/100 | No disponible | Hugging Face |

La comparativa más pertinente es interna: `edge2x-bge` se presenta como el campeón de defensa adaptativa del autor (35/100), por delante de `lert-v2` (42/100) y `bge-v2` (42/100), aunque `lert-v3` logra 65/100 en duelo y mejor COLD INT4. Frente a `bge-small-zh-v1.5`, el modelo hereda el encoder pero añade cabecera de clasificación pegada a la pragmática, no está pensada para recuperación de información ni embeddings generales.

## Limitaciones y advertencias

- Solo chino (zh): no hay soporte declarado para otros idiomas; las métricas no son extrapolables.
- Punto débil reconocido por el autor: `dialogue_context_flip` con ventana larga (10/10 en T32) y `Live-30` (22/30). El modelo está optimizado para frases o contextos cortos, no para conversaciones largas.
- Riesgo de alucinación de etiquetas: es un clasificador, no un generador, pero puede producir falsos positivos en modismos benignos (por ejemplo, el propio ejemplo `傻人有傻福` está calibrado como benigno, lo que indica que el margen es estrecho en ese tipo de frases).
- Licencia MIT permitida para uso comercial, pero el autor hace afirmaciones de "pureza comercial" (0 % CC BY-NC, ausencia de texto DeepSeek) que son declaraciones de la model card no auditadas de forma independiente; conviene verificarlas si el uso comercial es crítico.
- La cuantización INT4 introduce una pequeña deriva frente a precisión completa (COLD 0,8985 frente a 0,8997; ToxiCloakCN 0,7899/0,7489 frente a 0,7971/0,7572); en entornos sensibles puede convenir la versión INT8 o FP.
- Los benchmarks son internos del autor ("Duelo adaptativo DeepSeek", COLD, SCCD, ToxiCloakCN) y no están validados por terceros ni comparados con sistemas de moderación comerciales.
- Repo con 0 descargas y 0 me gusta en el momento de la ficha: no hay evidencia de uso en producción ni comunidad que reporte casos de fallo.
- Requiere `trust_remote_code=True` para la carga en transformers, lo que implica ejecutar código del repositorio; auditar antes de desplegar en entornos cerrados.
- El despliegue WASM exige fijar `executionProviders: ["wasm"]`; usar WebGL/WebGPU puede fallar según el autor.
- Compatibilidad de runtime: el artefacto INT4 usa opset-21 con MatMulNBits y GatherBlockQuantized, por lo que necesita onnxruntime 1.20 o superior; runtimes antiguos no lo cargarán.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-santa-edge2x-bge
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Demo WASM en el navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Release `yanwai-santa`: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-santa
- Modelo hermano INT8: https://huggingface.co/zha-chicken/yanwai-santa-edge2x-lert-v2
- Modelo hermano 14B-KD: https://huggingface.co/zha-chicken/yanwai-santa-edge2x-lert-v3
- Paper: no disponible
- Blog del autor: no disponible
