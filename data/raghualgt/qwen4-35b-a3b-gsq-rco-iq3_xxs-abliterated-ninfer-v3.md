# raghualgt/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-abliterated-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por el equipo Qwen (Alibaba). Esta ficha concreta describe una versión derivada publicada por el usuario raghualgt: un paquete empaquetado en formato NInfer v3 a partir de la cuantización IQ3_XXS del modelo, con la modificación "abliterated" (eliminación quirúrgica de la dirección de rechazo en las capas residuales) aplicada por SC117 sobre la asignación de precisión mixta GSQ-RCO de ISTA-DASLab.

El modelo base declara 35.000 millones de parámetros totales con 3.000 millones activos por token, ventana de contexto de 131.072 tokens, torre de visión y capacidad de generación de texto e imagen-a-texto. Esta variante añade una tabla de n-gramas externa de 160 millones de filas para decodificación especulativa, un cabezal de propuesta de 131.072 tokens y un bloque MTP (multi-token prediction) en Q4_K.

La relevancia de esta ficha es doble: por un lado documenta el estado del ecosistema de cuantización y empaquetado para modelos MoE grandes (GSQ-RCO, NInfer v3, decodificación especulativa con n-gramas); por otro, la modificación abliterated elimina los mecanismos de rechazo del modelo original, lo que tiene implicaciones directas de seguridad y de cumplimiento en producción. El paquete requiere un fork específico de NInfer (iamwavecut/ninfer-all) y no funciona con builds upstream estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa (QSA, 10 capas) y Gated DeltaNet (GDN, 30 capas); bloque MTP adicional |
| Parametros totales | 35.000 millones (según nombre del modelo base) |
| Parametros activos | 3.000 millones (según nombre del modelo base) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ3_XXS (texto, mezcla GSQ-RCO con IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S); Q8_0 (expertos compartidos, hiperconexiones); Q4_K (bloque MTP); Q6_K (cabezal de salida y cabezal de propuesta); IQ4_NL (tabla de n-gramas); BF16 (torre de visión, embeddings, indexador) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | .ninfer (contenedor NInfer v3) + tabla de n-gramas .ninfer separada; origen GGUF |
| Tamano del repo | 28,1 GB (15,48 GiB modelo + 10,73 GiB tabla n-gramas) |
| Libreria | ninfer |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B → ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF → SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención en un esquema híbrido: 10 capas usan atención dispersa (QSA) con un indexador en BF16, y 30 capas usan Gated DeltaNet (GDN) con proyecciones mixtas IQ4_XS/Q4_K/Q5_K/Q6_K y controles en BF16/FP32 (A_log, dt_bias, conv1d). El componente MoE tiene 40 capas con 256 expertos enrutados por capa (expert-major) más expertos compartidos en Q8_0. Incluye hiperconexiones con matrices down/inject en Q8_0 y 80 matrices up convertidas de BF16 a Q8_0. El bloque MTP (bloque 40) añade predicción multi-token con proyecciones y expertos en Q4_K.

La cuantización GSQ-RCO asigna precisión variable por capa y por tensor: los expertos enrutados gate/up usan IQ1_M (1 capa), IQ2_XXS (5), IQ2_XS (4), IQ2_S (9), IQ3_XXS (3) e IQ3_S (18); los down usan IQ2_XXS (1), IQ2_XS (1), IQ2_S (4), IQ3_XXS (4) e IQ3_S (30). La modificación abliterated de SC117 aplica una abliteración quirúrgica de rango 2 (P3 Rank-2) sobre 78 escritores residuales en las capas L8–L33, dejando intactos el resto de pesos de texto, los embeddings y el bloque MTP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo thinking (soporta `--preserve-thinking` y `--default-reasoning-effort high` en el servidor NInfer).
- Procesamiento de imagen a texto mediante torre de visión BF16 (~0,9 GB) con preprocesadores de Qwen/Qwen4-35B-A3B.
- Decodificación especulativa con MTP (draft de 3 tokens) y tabla de n-gramas externa de 160.003.584 filas × 128 dimensiones.
- Cabezal de propuesta de 131.072 tokens frecuentes para acelerar el drafting.
- Capacidad de "uncensored": la abliteración elimina la dirección de rechazo en 78 escritores residuales, lo que modifica el comportamiento ante peticiones que el modelo original rechazaría.
- Soporte de contexto largo de hasta 131.072 tokens.
- No se documenta en la información disponible soporte explícito de tool calling ni de function calling.

## Casos de uso

- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar empíricamente cómo la eliminación de la dirección de rechazo afecta al comportamiento del modelo, comparando respuestas contra el modelo base original en un entorno controlado.
- Evaluación de cuantización extrema en MoE: el paquete permite medir la degradación de calidad de una mezcla GSQ-RCO con capas en IQ1_M/IQ2_XXS frente al modelo en BF16, útil para decidir asignaciones de precisión en despliegues con VRAM limitada.
- Despliegue en una sola GPU de 16–24 GB: con residencia de expertos en dispositivo y tabla de n-gramas en disco (4 GiB de RAM), el servidor NInfer permite servir un MoE de 35B en hardware consumer, adecuado para prototipos y demos internas.
- Generación de descripciones de imágenes en inglés o chino: la torre de visión con `--vision-max-merged 16384` permite tareas image-text-to-text con contexto visual amplio, por ejemplo para catalogación de imágenes o accesibilidad.
- Experimentación con decodificación especulativa: la tabla de n-gramas y el bloque MTP permiten medir ganancias de throughput frente a decodificación autoregresiva estándar en cargas de texto repetitivo o dominios acotados.
- Investigación lingüística comparada en en/zh: el soporte bilingüe y el contexto de 131K permiten analizar documentos largos en ambos idiomas, con la advertencia de que no hay soporte declarado de español.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto de modelo ocupa 15,48 GiB; el ejemplo del autor apunta a una GPU única de 16–24 GB con residencia de expertos en dispositivo (`--expert-residency device`) y caché KV en `rk8v4`.
- La tabla de n-gramas (10,73 GiB) puede residir en disco con 4.096 MiB de RAM asignados (`--ngram-residency disk --ngram-ram-mib 4096`).
- GPU recomendadas: no especificadas por el autor; por tamaño encaja en RTX 4090 (24 GB), RTX 4080 (16 GB, al límite) y GPUs de datacenter como A100/H100 con holgura.
- Cabe en GPU consumer de 24 GB; en 16 GB requiere verificar el reparto de residencia de expertos y visión.
- Opciones de despliegue: exclusivamente `ninfer-serve` del fork iamwavecut/ninfer-all (tag 2026-12-05.1, commit 09d8227). Los builds upstream de NInfer no soportan Qwen4-35B-A3B ni bloques gguf_*.
- Latencia y throughput: no disponibles. El autor configura draft de 3 tokens con MTP, lo que sugiere una ganancia de decodificación no cuantificada en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Esta ficha (Qwen4-35B-A3B IQ3_XXS abliterated NInfer v3) | 35B | 3B | 131.072 | Apache-2.0 | .ninfer | Requiere fork de NInfer; abliterated; visión |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | 131.072 | Apache-2.0 | safetensors/GGUF | Modelo original alineado; sin abliteración |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | 3B | 131.072 | Apache-2.0 | GGUF | Cuantización GSQ-RCO sin abliterar |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B | 3B | 131.072 | Apache-2.0 | GGUF | Abliterado en GGUF, sin empaquetado NInfer |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo: no es apta para aplicaciones orientadas al público sin capas de moderación externas.
- Riesgo de alucinación inherente al modelo base; la cuantización IQ3_XXS con capas en IQ1_M e IQ2_XXS puede incrementar la degradación en tareas de razonamiento fino.
- Soporte de idiomas limitado a inglés y chino; el español no está declarado.
- Dependencia de un fork no oficial de NInfer: el paquete no funciona con builds upstream, lo que añade riesgo de mantenimiento y de seguridad de la cadena de suministro.
- La licencia Apache-2.0 permite uso comercial, pero la modificación abliterated traslada al desplegador la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.
- El tamaño total de 28,1 GB y la necesidad de gestionar dos contenedores (.ninfer de modelo y de n-gramas) complican el despliegue frente a un GGUF convencional.
- No se documentan capacidades de tool calling ni de agentes multi-paso, por lo que no deben asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/raghualgt/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-abliterated-NInfer-v3
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante abliterated GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Repositorio NInfer-all (fork requerido): https://github.com/iamwavecut/ninfer-all
- Release 2026-12-05.1: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-05.1
- Paper referenciado (arxiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arxiv:2605.00649): https://arxiv.org/abs/2605.00649
