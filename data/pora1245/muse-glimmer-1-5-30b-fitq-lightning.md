# pora1245/Muse-Glimmer-1.5-30B-FITQ-Lightning

## Resumen

Muse-Glimmer-1.5-30B FITQ (`Lightning`) es un conjunto de checkpoints cuantizados con el formato FITQ 1.0 sobre los modelos base `meta-models/Muse-Glimmer-1.5-30B` y su variante `assistant`, que en precisión BF16 original ocupan aproximadamente 60 GB. El checkpoint está publicado por el usuario `pora1245` (repo asociado a HDLab Lightning) y resuelve el problema de desplegar un modelo multimodal de 30B de parámetros en GPU de consumo de 8, 12, 16 y 24 GB o más mediante cuantización mixta no uniforme y decodificación especulativa.

La propuesta se compone de tres piezas: pesos Transformer cuantizados en tres niveles (`t4`, `t3`, `t2`) con asignación de bits guiada por sensibilidad, borradores (drafters) `DFlash-2` de 3 y 5 capas re-destilados en coreano e inglés, y un codificador de visión compartido (`vision_t4`, 967 MB). El modelo base tiene 52 capas y 416 matrices decodificadoras más `lm_head`; la longitud de contexto no aparece explícitamente en la documentación, aunque las mediciones de rendimiento se refieren a ventanas de 32K.

Es relevante ahora porque el autor publica datos medidos de retención de perplejidad frente a BF16 (99,6% en `t4`, 97,3% en `t3`, 89,9% en `t2`) y cifras de throughput que permiten pasar de 200 tok/s en una RTX 5080 con el tier `t3`, algo que cambia la viabilidad de modelos de esta escala en hardware de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas (39 de atención deslizante, 13 de atención completa), multimodal con codificador de visión; incorpora decodificación especulativa con borradores DFlash-2 |
| Parametros totales | 30B (según el nombre del modelo base) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible explícitamente; las evaluaciones y benchmarks se hacen con ventana de 32K |
| Tipos de cuantizacion | FITQ 1.0 mixta no uniforme en formatos `t2`, `t3`, `t3p5`, `t4`, `t5` y `plain8`; `embed_tokens` y layer norms permanecen en BF16 exacto |
| Idiomas soportados | Inglés, coreano y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ (librería `fitq`), repo de 41,2 GB; encoder de visión en archivo `.fitq` y borradores cuantizados en `t2` |

## Arquitectura y entrenamiento

El modelo base es un Transformer denso de 52 capas con un patrón mixto de atención: 39 capas de atención deslizante y 13 de atención completa. Sobre esa arquitectura, el proceso de cuantización FITQ 1.0 reparte la precisión de forma no uniforme entre las 416 matrices decodificadoras y el `lm_head`, de modo que las proyecciones sensibles reciben formatos de mayor precisión (`t3p5`, `t4`, `t5`, `plain8`) y las menos sensibles se comprimen con `t2` o `t3`. Los pesos activos en GPU quedan en 12,65 GiB (`t4`), 9,30 GiB (`t3`) y 5,60 GiB (`t2`), aproximadamente 1/5, 1/6 y 1/10 del BF16 original. `embed_tokens` (2,505 GiB) y las layer norms se mantienen en BF16 exacto en todos los checkpoints; en GPU de 20 GiB o menos, `embed_tokens` reside en RAM del host.

La aceleración de inferencia se consigue con borradores DFlash-2 de 3 (`3l-kor`, +310 MiB) y 5 capas (`5l-kor`, +718 MiB) cuantizados en `t2`, re-destilados sobre corpus equilibrados de coreano e inglés y con borradores separados `t2-only-*` para alinear la distribución de logits con el objetivo cuantizado. La verificación se hace con árboles de decodificación especulativa (`draft_max_k = 11`, `draft_tree = "7,2,1,1"` para `3l-kor`; `draft_max_k = 15`, `draft_tree = "11,2,1,1"` para `5l-kor`), con un factor de velocidad medido de 2,3× a 3,1×. El codificador de visión es único y compartido (`vision_t4.fitq`, 967 MB) entre los tres tiers; en modo streaming ocupa 0 MiB de pesos permanentes en GPU.

No se proporcionan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni detalles sobre RLHF o DPO aplicados al modelo original.

## Capacidades

- Generación de texto y modelado de lenguaje en inglés, coreano y contextos multilingües.
- Capacidades de visión: pipeline `image-text-to-text` con codificador de visión compartido (`vision_t4`).
- Decodificación especulativa integrada mediante borradores DFlash-2 y verificación por árbol, con 2,3×–3,1× de aceleración sin alterar la distribución de salida del modelo objetivo.
- Razonamiento multimodal y comprensión de imágenes (según el pipeline declarado por el autor).
- Despliegue en modo streaming de pesos con `HDLab Lightning`, pensado para GPU de VRAM reducida.
- Ejecución de hasta 13 solicitudes concurrentes de 32K en una RTX 5080 con el tier `t3` y borrador `5l-kor`.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o audio.

## Casos de uso

- Atención al cliente bilingüe (español no incluido, sí inglés y coreano): el modelo atiende conversaciones multi-turno con ventanas efectivas de 32K, con 13 sesiones concurrentes de 32K en una RTX 5080 con el tier `t3` y borrador `5l-kor` a 54,9 tok/s por usuario.
- Asistente multimodal de escritorio en GPU de 16 GB: con `t3` y `5l-kor` se obtiene 216 tok/s en una RTX 5080 y prefill de 4.004 tok/s en corto y 2.850 tok/s a 32K, suficiente para captura de pantalla más consulta sobre ella.
- Procesamiento de documentos con imágenes en infraestructura de 8 GB: el tier `t2` con `3l-kor` deja 5,60 GiB de pesos activos y permite 3 sesiones concurrentes de 32K en RTX 3060 con 97 tok/s, útil para OCR más resumen en lotes pequeños.
- Servidor de inferencia en GPU de 12 GB: con `t3` y `3l-kor` se mantiene el 97,3% de retención de perplejidad frente a BF16 y se sirven 2 sesiones de 32K a 50 tok/s por usuario en RTX 3060.
- Evaluación de investigación con mínima pérdida de fidelidad: el tier `t4` con `5l-kor` retiene 99,6% / 99,2% de perplejidad (KL 0,025) y 99,2% de coincidencia Top-5, adecuado para estudios que requieren comportamiento casi equivalente al BF16 original.
- Generación de chat en edge computing con GPU de 8–16 GB: los borradores `t2` suman solo 310–718 MiB y el encoder de visión no ocupa VRAM permanente en modo streaming, lo que simplifica el empaquetado en equipos con espacio limitado.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización (no benchmarks de tareas como MMLU o HumanEval, que no se publican en la información proporcionada).

| Checkpoint | Pesos activos en GPU | Retención vs. BF16 (STD24 / KO16) | Top-1 / Top-5 Match | PPL STD24 · KL | PPL KO16 · KL | Flips de alta confianza (p≥0,90) |
|---|---:|---:|---:|---:|---:|---:|
| Original BF16 | ~60 GiB (1,0×) | 100,0% / 100,0% | 100% / 100% | 3,245 · 0,000 | 5,130 · 0,000 | 0,000% |
| `t4` | 12,65 GiB (1/5) | 99,6% / 99,2% | 96,2% / 99,7% | 3,258 · 0,025 | 5,170 · 0,037 | 0,040% (-55%) |
| `t3` | 9,30 GiB (1/6) | 97,3% / 97,5% | 93,1% / 99,3% | 3,334 · 0,067 | 5,262 · 0,082 | 0,136% (-67%) |
| `t2` | 5,60 GiB (1/10) | 89,9% / 86,0% | 87,1% / 98,5% | 3,608 · 0,143 | 5,966 · 0,161 | 0,487% |

Las métricas se obtuvieron con `fitq eval` en simulación de servicio `A8`, sobre `STD24` (24 documentos × 2.048 tokens en 6 dominios, 23.893 tokens puntuados) y `KO16` (16 documentos en coreano × 2.048 tokens, 21.728 tokens puntuados).

Rendimiento medido por el autor (HDLab Lightning, Windows 11, T=0,6, 0% de caché de prefijo):

| Configuración | Retención PPL | RTX 5080 (tok/s) | RTX 3060 (tok/s) | Concurrencia 32K |
|---|---:|---:|---:|---:|
| `t3` + `5l-kor` (16 GB, nativa) | 97,3% / 97,5% | 216 single (202 a 32K) | No disponible | 13× 32K (54,9/u, 712 agg) |
| `t3` + `3l-kor` (12 GB) | 97,3% / 97,5% | 165 (sim. 12G) | 65 | 2× 32K (50,0/u) / 3× en 5080 (106,7/u) |
| `t2` + `3l-kor` (8 GB) | 89,9% / 86,0% | 223 (sim. 8G) | 97 | 3× 32K (49,3/u) / 110,0/u en 5080 |
| `t4` + `5l-kor` (16 GB+, nativa) | 99,6% / 99,2% | 167 (194 a T=0,0) | No disponible | 2× 32K (123/u) |

## Requisitos de hardware

- VRAM para pesos activos: 5,60 GiB (`t2`), 9,30 GiB (`t3`), 12,65 GiB (`t4`), aproximadamente 1/10, 1/6 y 1/5 del BF16 de ~60 GiB.
- VRAM adicional: borradores de 310 MiB (`3l-kor`) y 718 MiB (`5l-kor`); encoder de visión compartido de 923 MiB que en modo streaming no consume VRAM permanente.
- Perfiles objetivo declarados: 8 GB (`t2` + `3l-kor`, con capa de simulación de VRAM), 12 GB (`t3` + `3l-kor`), 16 GB (`t3` + `5l-kor`) y 16 GB+ nativo para máxima precisión (`t4` + `5l-kor`).
- GPU con métricas medidas: RTX 5080 y RTX 3060. No se especifican cifras para A100, H100 ni otras GPU de datacenter dentro de la información del repositorio.
- En GPU de 20 GiB o menos, `embed_tokens` (2,505 GiB) se mantiene automáticamente en RAM del host en HDLab Lightning.
- Motor de despliegue: exclusivamente HDLab Lightning (repositorio `pora1245/hdlab-Lightning`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput observado: hasta 223 tok/s (RTX 5080, tier `t2`), 216 tok/s (`t3`), 167 tok/s (`t4`); 97 y 65 tok/s en RTX 3060 para `t2` y `t3` respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B FITQ `t3` (este) | 30B | 32K (medido) | 97,3% retención PPL vs. BF16; 216 tok/s en RTX 5080 | Apache 2.0 | En este repositorio, vía HDLab Lightning |
| Muse-Glimmer-1.5-30B BF16 original | 30B | No disponible | 100% de referencia; requiere ~60 GiB en BF16 | No disponible en la información | En el repositorio `meta-models/Muse-Glimmer-1.5-30B` |
| Muse-Glimmer-1.5-30B FITQ `t4` | 30B | 32K (medido) | 99,6% retención PPL; 167 tok/s en RTX 5080 | Apache 2.0 | En este repositorio |
| Muse-Glimmer-1.5-30B FITQ `t2` | 30B | 32K (medido) | 89,9% retención PPL; 5,60 GiB activos | Apache 2.0 | En este repositorio |

No se dispone de comparativas con modelos externos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El repo indica 0 descargas y 2 likes: es un checkpoint recién publicado (25-12-2026), sin validación de terceros en la fecha de la ficha.
- Las métricas de rendimiento y fidelidad son medidas por el propio autor y sobre un motor concreto (HDLab Lightning), en Windows 11 y sin caché de prefijo; en condiciones de producción las cifras pueden variar.
- `t2` degrada claramente la fidelidad (89,9% en `STD24`, 86,0% en `KO16`, 0,487% de flips de alta confianza): no se recomienda para tareas sensibles a la calidad de la generación.
- La cuantización admite formatos mixtos y los borradores `t2-only-*` están entrenados solo para el objetivo `t2`; mezclar borradores y tiers no garantiza los mismos datos de aceleración.
- No hay resultados de benchmarks estándar de tareas (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo, alucinación o seguridad: no disponibles.
- El soporte de idiomas se limita a inglés, coreano y multilingüe, sin verificación explícita de castellano; usar en producción con castellano requiere evaluar la calidad real del modelo.
- La licencia Apache 2.0 permite uso comercial, pero la licencia y restricciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` no se detallan en la información proporcionada.
- La inferencia depende exclusivamente de HDLab Lightning: no se documenta compatibilidad con ecosistemas habituales como vLLM, llama.cpp o TGI, lo que limita la portabilidad del despliegue.
- Los requisitos de conversión por capas y la gestión de `embed_tokens` en RAM del host implican que en GPU de 20 GiB o menos la latencia pueda verse afectada por el tráfico entre host y GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-Lightning
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Runtime HDLab Lightning: https://github.com/pora1245/hdlab-Lightning
- README en coreano: README_KO.md en el mismo repositorio de Hugging Face
