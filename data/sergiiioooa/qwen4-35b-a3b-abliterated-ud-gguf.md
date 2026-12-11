# sergiiioooa/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una versión cuantizada y "abliterated" (con las direcciones de rechazo suprimidas en el espacio residual) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario sergiiioooa (identificado en la model card como SC117). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35B parámetros totales y 3B activos por token, al que se le añaden 20,5B adicionales de parámetros por capa en forma de n-gram PLE, además de visión y decodificación especulativa multi-token (MTP). La modificación abliterated afecta a 78 proyecciones de escritura del flujo residual en las capas L8–L33, que se recuantizan con la imatrix oficial de Unsloth manteniendo los tipos GGML originales por capa; el resto de tensores (834 de 912) permanece byte-idéntico al modelo oficial.

El interés de esta ficha radica en que combina tres técnicas poco habituales en un mismo artefacto: abliteración selectiva sobre pesos BF16 sin pérdida, transplantado dinámico de tensores con cuantización GGUF por capa, y sincronización exacta con la actualización oficial de los pesos MTP de Qwen. Esto lo hace relevante para investigadores en seguridad y red-teaming que necesitan un modelo de 35B MoE con capacidades multimodales y razonamiento, pero sin las capas de rechazo del modelo original, y con la garantía de que el resto del comportamiento se mantiene fiel al modelo base.

La licencia es Apache-2.0, los idiomas declarados son inglés y chino, y el pipeline es image-text-to-text, lo que indica soporte multimodal de entrada. El repositorio ocupa 272,4 GB e incluye 9 niveles de cuantización (tiers) más una LoRA de rango 2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con visión y MTP |
| Parámetros totales | 35B (34.531.328 según safetensors); 20,5B adicionales por capa en n-gram PLE |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantización | GGUF dinámico, 9 tiers; tipos GGML por capa idénticos al original |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama-cpp) |
| Tamaño del repo | 272,4 GB |
| Tensores modificados | 78 / 912 (L8–L33, 26 capas × 3 writers) |
| Tensores byte-idénticos | 834 / 912 |
| Delta de tamaño | ±0 B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos por token, al que se suman 20,5B de parámetros por capa en forma de n-gram PLE (probablemente "positional learned embeddings" o similar, según la nomenclatura del autor). Incluye un codificador de visión (pipeline image-text-to-text) y decodificación especulativa multi-token (MTP), lo que permite generar varios tokens por paso de verificación. La model card menciona además una LoRA de rango 2 activa en los 9 tiers.

La modificación abliterated se realiza mediante transplantado directo de tensores: se identifican exactamente 78 proyecciones de escritura del flujo residual en las capas L8–L33 (26 capas × 3 writers) y se abliteran desde BF16 sin pérdida, recuantizándolas después con la imatrix oficial de Unsloth a los tipos GGML originales por capa. El resto de tensores (834 de 912) permanece byte-idéntico al modelo oficial, verificado con hash blake2b. La sincronización con la actualización oficial de pesos MTP de Qwen (commit e45bb952, 2026-12-07) se hizo mediante injerto in-place de blk.40.* con 30/30 tensores MTP coincidentes y ±0 B de delta. No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso (etiqueta "reasoning").
- Generación de código (implícito en el ecosistema Qwen, aunque no confirmado explícitamente en la model card).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Decodificación especulativa multi-token (MTP) para acelerar la inferencia.
- Soporte multilingüe limitado a inglés y chino.
- Modo "uncensored": las capas de rechazo han sido suprimidas en L8–L33, lo que permite generar contenido que el modelo base rechazaría.
- Compatible con llama.cpp y el ecosistema GGUF (etiqueta "llama-cpp").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que el modelo base rechazaría, lo que lo hace útil para probar filtros de contenido, clasificadores de toxicidad y sistemas de moderación en pipelines de producción antes de desplegar el modelo censurado.
- Investigación en alineación y abliteración: sirve como referencia para estudiar cómo la supresión de direcciones de rechazo en capas intermedias (L8–L33) afecta al comportamiento del modelo sin alterar el resto de pesos, gracias a que 834 de 912 tensores son byte-idénticos al original.
- Generación de datos sintéticos adversarios: con 35B MoE y 3B activos, permite generar grandes volúmenes de texto diverso (incluido contenido sensible) a un coste computacional relativamente bajo por token, útil para aumentar datasets de entrenamiento de clasificadores.
- Análisis multimodal controlado: el pipeline image-text-to-text permite procesar imágenes junto con texto en tareas de descripción, extracción de información o análisis de documentos, con la ventaja de que el modelo no aplicará rechazos en dominios sensibles (por ejemplo, análisis de imágenes médicas o de seguridad).
- Despliegue en local con llama.cpp: los 9 tiers GGUF permiten elegir el nivel de cuantización según la VRAM disponible, desde configuraciones que caben en GPU de consumo hasta versiones de mayor precisión para estaciones de trabajo.
- Experimentación con decodificación especulativa: la inclusión de MTP permite medir el impacto del multi-token prediction en latencia y throughput dentro de llama.cpp, comparando con el modelo base sin MTP.
- Fine-tuning posterior con LoRA: la presencia de una LoRA de rango 2 en los 9 tiers sugiere que el artefacto está pensado para servir como base de adaptaciones ligeras, por ejemplo para dominios específicos donde se quiera mantener el comportamiento "uncensored".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 272,4 GB e incluye 9 tiers, por lo que el tier más pequeño podría caber en GPU de consumo (24 GB o menos) y el más grande requeriría múltiples GPU o CPU offloading.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo (35B MoE, 3B activos), es razonable esperar que tiers bajos funcionen en RTX 4090 (24 GB) y tiers altos en A100/H100, pero no se confirma.
- ¿Cabe en consumer GPU?: probablemente sí en los tiers más bajos, pero no se especifica qué tier corresponde a qué tamaño.
- Opciones de despliegue: llama.cpp (etiqueta "llama-cpp"), y por extensión Ollama, LM Studio y otros frontends compatibles con GGUF. vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD-GGUF (este) | 35B | 3B | no disponible | Apache-2.0 | GGUF | Abliterated, 9 tiers, visión, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | safetensors | Modelo original sin abliterar |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | 3B | no disponible | Apache-2.0 | GGUF | Cuantización oficial de Unsloth, sin abliterar |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La abliteración suprime las capas de rechazo, lo que puede producir contenido ofensivo, peligroso o ilegal; no es apto para despliegues públicos sin moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual para esta variante; la abliteración puede alterar el comportamiento en dominios sensibles más allá del rechazo.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento correcto en castellano.
- Longitud de contexto no especificada, aunque la etiqueta "long-context" sugiere una ventana amplia; no se debe asumir un valor concreto sin verificación.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- El repositorio es muy grande (272,4 GB) y requiere almacenamiento y ancho de banda considerables para su descarga.
- No se han publicado benchmarks ni evaluaciones de seguridad independientes; el uso en producción requiere validación propia.
- La modificación abliterated se limita a 78 tensores, pero no se ha verificado que el resto del comportamiento (razonamiento, código, visión) se mantenga intacto en todos los casos.

## Enlaces

- Hugging Face: https://huggingface.co/sergiiioooa/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (Unsloth GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
