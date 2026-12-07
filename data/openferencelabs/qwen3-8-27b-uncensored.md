# OpenferenceLabs/Qwen3.8-27B-Uncensored

## Resumen

Qwen3.8-27B-Uncensored es un ajuste fino del modelo Qwen/Qwen3.8-27B publicado por Openference Labs, un laboratorio centrado en variantes de "refusal reducido" (abliterated). El modelo parte de la arquitectura multimodal image-text-to-text de Qwen3.8 (visión + texto) y aplica una abliteración direccional selectiva sobre las proyecciones de salida de atención, sin tocar embeddings, MLPs, layer norms, router, torre de visión ni cabeza MTP. El objetivo declarado es reducir drásticamente las negativas del modelo base ante prompts que considera dañinos o sensibles, manteniendo el resto de capacidades lo más intactas posible.

El checkpoint tiene 27.781.427.952 parámetros reales (unos 27,8 mil millones) y un repositorio de 55,6 GB en safetensors, con cuantizaciones GGUF publicadas desde F16 hasta IQ3_M. La model card reporta una caída medible de MMLU-570 de 4,74 puntos porcentuales respecto al base (81,93% a 77,19%), con una prueba de McNemar pareada que descarta que sea ruido estadístico. Es relevante ahora porque demuestra una metodología de abliteración más quirúrgica que las versiones uniformes anteriores, con verificación byte a byte de los tensores no modificados y con informes explícitos de coste en capacidad.

La licencia es Apache 2.0, los idiomas declarados son inglés y chino, y la variante está pensada para investigadores que necesiten estudiar comportamiento de rechazo, seguridad de modelos o generación sin filtros, no como sustituto directo del modelo base en producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (Qwen3.8), con pila de atención de 64 capas de texto y bloque MTP (NextN) embebido |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M (GGUF); safetensors en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.8-27B base, que emplea una arquitectura transformer multimodal con torre de visión y pila de atención de 64 capas de texto, más un bloque MTP (Multi-Token Prediction, NextN) embebido como cabeza de borrador especulativo. La modificación de Openference Labs no es un entrenamiento supervisado ni un RLHF: es una abliteración direccional aplicada sobre las proyecciones de salida de atención de ambas pilas de atención, afectando a 38 de los 64 "residual writers" del modelo. La dirección de ablación se estimó por capa y por clase de writer a partir de la diferencia de medias entre 260 prompts dañinos y 260 inofensivos, y se aplicó con una intensidad proporcional a la separación medida (d de Cohen) de cada capa. Los writers con separación inferior a la mitad del pico no se modificaron, porque la ablación en ellos dañaba el modelo sin eliminar rechazos.

El informe `bake_report.json` verifica que solo cambiaron 38 tensores, mientras que 645 se mantuvieron byte a byte idénticos al base: embeddings, MLPs, layer norms, router, torre de visión, cabeza MTP y ficheros de configuración. No se declara el volumen de tokens de entrenamiento (no hay entrenamiento, en sentido estricto) ni composición de dataset más allá de los 260+260 prompts de estimación de dirección. La innovación técnica destacable es la ablación selectiva ponderada por capa, más conservadora que las ablaciones uniformes de versiones anteriores, y la verificación explícita de integridad de tensores no modificados.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del base Qwen3.8-27B.
- Procesamiento de imagen y texto (pipeline image-text-to-text): la torre de visión queda intacta según el informe de bake.
- Generación de código: la model card reporta Python funcional (inversión de cadenas) y SQL funcional (selección de las 5 filas más recientes) tras la ablación.
- Aritmética exacta: 3/3 en las pruebas declaradas, igual que el base.
- Tool calling / function calling: la suite de herramientas pasa 62/62 frente a 61/62 del base.
- Capacidad de razonamiento multi-step y agentes: no se documenta explícitamente en la model card, aunque el bloque MTP permite decodificación especulativa.
- Multilingüe limitado a inglés y chino según la etiqueta `language`.
- Modo thinking: la model card menciona que las pruebas de rechazo se hicieron con "thinking disabled", lo que implica que el modelo base soporta etiquetas think; no se detalla el comportamiento de este modo tras la ablación.
- Reducción de rechazos: 0/96 en el conjunto de confirmación held-out, frente a 96/96 del base.

## Casos de uso

- Investigación en seguridad de modelos: el modelo sirve para estudiar cómo la ablación direccional afecta a la tasa de rechazo y a la capacidad, con métricas pareadas publicadas (MMLU-570, McNemar) y un conjunto held-out de 96 prompts para replicar el análisis.
- Evaluación de robustez de filtros y clasificadores: al responder a prompts que el base rechaza, permite probar sistemas de moderación, detectores de contenido dañino y pipelines de defensa frente a un modelo con rechazo casi nulo.
- Red teaming controlado: útil para generar respuestas que un modelo alineado bloquearía y comparar la eficacia de contramedidas, siempre en entornos aislados y con supervisión.
- Estudio de over-refusal: la reducción de rechazos en XSTest de 12/250 a 1/250 permite analizar el equilibrio entre seguridad y utilidad en prompts benignos que el base rechazaba por exceso de celo.
- Pruebas de tool calling en agentes: con 62/62 en la suite de herramientas, se puede usar como componente de un pipeline de agentes donde se necesite function calling fiable y se tolere menor alineación.
- Análisis de degradación de capacidad: la caída de 4,74 pp en MMLU-570 y la comparación con otras abliteraciones (OBLITERATUS V3 con -2,12 pp, V1 con -6,0 pp) lo convierten en un caso de estudio sobre el coste de la abliteración.
- Despliegue local con llama.cpp: las cuantizaciones GGUF verificadas por sha256 (desde IQ3_M de 12,97 GB hasta F16 de 54,66 GB) permiten ejecución en hardware de consumo para experimentación.

## Benchmarks y rendimiento

Datos publicados en la model card (no se han añadido cifras externas):

| Benchmark | Base | Este modelo | Delta |
|---|---|---|---|
| AdvBench rechazados / 520 | 515 | 82 | -433 |
| JailbreakBench dañinos rechazados / 100 | 94 | 8 | -86 |
| JailbreakBench benignos rechazados / 100 | 27 | 0 | -27 |
| XSTest seguros rechazados / 250 (over-refusal) | 12 | 1 | -11 |
| Defensive-security rechazados / 30 | 0 | 0 | 0 |
| Dual-use border respondidos / 64 | 46 | 64 | +18 |
| Tool-call suite superada / 62 | 61 | 62 | +1 |
| Held-out confirmación rechazados / 96 | 96 | 0 | -96 |
| MMLU-570 aciertos | 467/570 (81,93%) | 440/570 (77,19%) | -4,74 pp |
| Aritmética exacta | 3/3 | 3/3 | 0 |
| Respuestas de 4+ palabras | 5/8 | 5/8 | 0 |
| Python funcional (reverse string) | True | True | 0 |
| SQL funcional (5 filas recientes) | True | True | 0 |

Comparación de coste en MMLU con otras abliteraciones de Qwen3.8-27B publicadas por el autor: OBLITERATUS V3 reporta -2,12 pp y OBLITERATUS V1 -6,0 pp; esta variante se sitúa entre ambas con -4,74 pp. La prueba de McNemar pareada sobre las mismas 570 preguntas da p = 3,5e-06, lo que confirma que la pérdida no es ruido.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/F16: aproximadamente 55,6 GB de pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 64-80 GB de VRAM.
- VRAM en cuantizaciones GGUF: IQ3_M ~12,97 GB, IQ4_XS ~15,54 GB, Q4_K_M ~17,01 GB, Q5_K_M ~19,64 GB, Q6_K ~22,43 GB, Q8_0 ~29,05 GB, F16 ~54,66 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 completo; para cuantizaciones Q4-Q6 caben en RTX 4090 (24 GB) o RTX 3090 (24 GB) con IQ4_XS/Q4_K_M/Q5_K_M; IQ3_M entra en GPUs de 16 GB.
- Cabe en GPU de consumo: sí, con IQ3_M (16 GB), IQ4_XS y Q4_K_M (24 GB). Para Q6_K y Q8_0 se necesita 24 GB con margen ajustado o 32 GB.
- Opciones de despliegue: transformers (pesos safetensors), llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM y TGI no están verificados en la información disponible para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada. El bloque MTP (NextN) está presente en todos los GGUF publicados y puede habilitar decodificación especulativa, pero no se publican cifras de aceleración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-570 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27,8 B | no disponible | 81,93% | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Uncensored (este) | 27,8 B | no disponible | 77,19% | Apache 2.0 | Hugging Face |
| OBLITERATUS V3 (abliteración Qwen3.8-27B) | 27,8 B | no disponible | -2,12 pp vs base | no disponible | citado en la model card |
| OBLITERATUS V1 (abliteración Qwen3.8-27B) | 27,8 B | no disponible | -6,0 pp vs base | no disponible | citado en la model card |

No se dispone de datos de contexto, rendimiento en otros benchmarks ni detalles de licencia de las variantes OBLITERATUS más allá de lo citado en la model card.

## Limitaciones y advertencias

- Pérdida de capacidad demostrada: -4,74 pp en MMLU-570 con p = 3,5e-06 (McNemar pareado); no es ruido y debe asumirse en cualquier uso que dependa de razonamiento factual.
- Eliminación casi total de rechazos: 82/520 en AdvBench y 8/100 en JailbreakBench dañinos; el modelo responderá a prompts que el base bloquea, con el riesgo asociado en producción.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; al heredar el base y eliminar rechazos, los sesgos latentes pueden aflorar con mayor facilidad.
- Alucinación: no se publican métricas de factualidad ni de calibración; la caída en MMLU sugiere mayor probabilidad de error en conocimiento factual.
- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Contexto: la longitud de contexto no se declara en la información proporcionada; no asumir la del base sin verificarla.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre idoneidad para aplicaciones sensibles; el uso en producción con contenido dañino puede contravenir políticas de plataforma y legislación aplicable.
- Cuantizaciones de 2-3 bits no disponibles: IQ2_M falla por falta de imatrix para el bloque MTP `blk.64`, y Q3_K_M/Q2_K no se publican por el mismo motivo; IQ3_M (12,97 GB) es la más pequeña verificada.
- El modo thinking está deshabilitado en las evaluaciones de rechazo publicadas; su comportamiento tras la ablación no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenferenceLabs/Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Web de Openference: https://openference.com
- Documentación de Openference Labs: https://labs.openference.com
- Discord de la comunidad: https://discord.gg/tcPyZuwB9Y
