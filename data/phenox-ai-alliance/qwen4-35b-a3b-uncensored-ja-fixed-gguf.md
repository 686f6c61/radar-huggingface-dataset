# PhenoX-AI-Alliance/Qwen4-35B-A3B-Uncensored-ja-fixed-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-ja-fixed-GGUF es una distribucion de cuantizaciones GGUF del modelo base soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed, publicada por PhenoX-AI-Alliance. Se trata de una variante afinada para japones y sin censura (uncensored) de la familia Qwen4, con una arquitectura de mezcla de expertos (MoE) que, segun la nomenclatura del nombre, cuenta con 35B parametros totales y 3B parametros activos por token. El repositorio de pesos completo registrado en el Hub asciende a 56.376.690.560 parametros, lo que sugiere que el etiquetado "35B" del nombre no coincide exactamente con el recuento real de pesos del checkpoint.

El valor practico de esta publicacion no esta en el modelo en si, sino en el empaquetado: ofrece cuantizaciones calibradas con imatrix (c4_en_ja_imatrix.txt) pensadas explicitamente para flujos de Google Colab con Ollama, incluyendo una version Q8_0 dividida en dos shards para A100 de 80 GB con contexto de hasta 256k, una IQ2_XXS de un solo archivo (~20,8 GiB) para L4 de 24 GB con contexto recomendado de 65.536 tokens, y un proyector visual multimodal opcional en BF16. Es relevante para quienes quieren ejecutar un modelo Qwen4 en japones con capacidad de vision en hardware de consumo o en entornos Colab sin montar un pipeline de cuantizacion propio.

La ficha se limita a lo que puede verificarse en los metadatos y la model card; no hay datos publicados de benchmarks, licencia, idiomas declarados ni pipeline en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun nomenclatura A3B del nombre; detalles no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica "35B", discrepancia no aclarada |
| Parametros activos | 3B (segun sufijo A3B del nombre); no confirmado en model card |
| Longitud de contexto | Hasta 262.144 tokens (256k) en Q8_0 segun la model card; 65.536 recomendados en IQ2_XXS |
| Tipos de cuantizacion | Q8_0 (dos shards), IQ2_XXS (imatrix calibrada), BF16 (proyector visual mmproj) |
| Idiomas soportados | Japones (por el sufijo ja y el imatrix c4_en_ja); lista oficial no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que sugiere el nombre: un modelo de la familia Qwen4 con mezcla de expertos, 35B parametros totales y 3B activos. El recuento real de pesos del Hub (56,4B) es superior al "35B" del nombre, lo que puede deberse a parametros no activos, embeddings, cabezas o a un etiquetado impreciso del autor; no hay documentacion que lo aclare. El modelo base es soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed, un ajuste en japones y sin censura sobre el que PhenoX-AI-Alliance solo realiza la conversion a GGUF.

El trabajo tecnico documentado en esta publicacion es la cuantizacion: la IQ2_XXS se calibro con un imatrix propio (c4_en_ja_imatrix.txt) que protege las capas hc_* en BF16 y mantiene blk.40 en Q4_K/Q8_0, una estrategia habitual para preservar calidad en cuantizaciones agresivas de 2 bits. No se especifican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en el modelo base. Tampoco se confirma si el modelo emplea atencion lineal, decodificacion especulativa u otras innovaciones; la model card solo menciona Flash Attention y cache KV en q8_0 como recomendaciones de despliegue.

## Capacidades

- Generacion de texto y conversacion multi-turno en japones, con contexto configurable de hasta 256k tokens en la cuantizacion Q8_0.
- Capacidad multimodal: el repositorio incluye un proyector visual opcional (mmproj en BF16), lo que habilita entrada de imagenes si se carga junto con el modelo en llama.cpp u Ollama.
- Modo sin censura (uncensored): el ajuste del modelo base elimina filtros de rechazo, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Razonamiento y generacion de codigo: capacidades heredadas de la familia Qwen4; no hay evaluacion publicada en este repositorio.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card.
- Multilingue: el imatrix incluye datos en ingles y japones (c4_en_ja), pero la lista oficial de idiomas no esta disponible.

## Casos de uso

- Inferencia local en Google Colab: la cuantizacion IQ2_XXS (~20,8 GiB) cabe en una L4 de 24 GB con contexto de 65.536 tokens, lo que permite prototipar un modelo Qwen4 en japones sin infraestructura propia.
- Despliegue en A100 de 80 GB con contexto largo: los dos shards Q8_0 se fusionan con llama-gguf-split y se registran en Ollama con num_ctx 262144, adecuado para analisis de documentos extensos en japones.
- Procesamiento de documentos japoneses con imagenes: cargando el mmproj BF16 junto al modelo, se pueden hacer preguntas sobre capturas, formularios o diagramas en japones.
- Generacion creativa sin restricciones: el ajuste uncensored resulta util para escritura de ficcion o guiones donde los filtros estandar bloquean contenido adulto o sensible, siempre con revision humana.
- Investigacion sobre cuantizacion: la IQ2_XXS calibrada con imatrix y capas protegidas sirve como referencia para estudiar la perdida de calidad a 2 bits en modelos MoE.
- Asistente de codigo en japones: integrable en Ollama para autocompletado y explicacion de codigo con comentarios en japones, aunque sin benchmarks que respalden su rendimiento frente a alternativas.
- Traduccion y resumen ja-en: el imatrix bilingue sugiere buen comportamiento en ambos idiomas, util para pipelines de localizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para IQ2_XXS: aproximadamente 20,8 GiB de pesos; con cache KV y contexto de 65.536 tokens se recomienda una GPU de 24 GB (L4, RTX 3090, RTX 4090).
- VRAM para Q8_0: dos shards de menos de 40 GB cada uno; requiere A100 de 80 GB o H100 de 80 GB para contexto completo de 256k con Flash Attention y cache KV q8_0.
- Proyector visual: el mmproj BF16 anade una carga adicional pequena pero no cuantificada en la model card.
- GPU de consumo: la IQ2_XXS cabe en RTX 3090/4090 de 24 GB; las versiones Q8_0 no caben en GPU de consumo.
- Despliegue: Ollama es el flujo recomendado por el autor; tambien es compatible con llama.cpp. vLLM y TGI no se mencionan y pueden no soportar GGUF de forma nativa.
- Latencia y throughput: no disponibles; dependen del hardware y del contexto configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-ja-fixed-GGUF (este) | 56,4B en Hub (nombre indica 35B/3B activos) | Hasta 256k | no disponible | GGUF | Cuantizaciones para Colab + Ollama, vision opcional |
| Modelo base soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed | Mismo checkpoint | no disponible | no disponible | Probablemente safetensors | Origen del ajuste ja uncensored |
| Familia Qwen4 estandar | Variantes 35B-A3B | no disponible | no disponible | Multiples | Version oficial con censura y soporte documentado |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El ajuste uncensored elimina filtros de seguridad: puede producir contenido ofensivo, ilegal o danino sin aviso; requiere moderacion externa en produccion.
- Riesgo elevado de alucinacion: no hay evaluaciones publicadas y las cuantizaciones de 2 bits (IQ2_XXS) degradan la fidelidad de forma notable.
- Discrepancia entre el nombre (35B) y los pesos reales (56,4B): conviene verificar el checkpoint antes de dimensionar infraestructura.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar el modelo base.
- Idiomas no declarados oficialmente: el soporte fuerte parece limitado a japones e ingles; el rendimiento en castellano es incierto.
- El contexto de 256k solo es viable en Q8_0 con A100/H100; en IQ2_XXS el autor recomienda bajar a 65.536 tokens.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad, mayor riesgo de errores en la conversion o en los shards.
- La cadena de responsabilidad es multiple (Qwen4 original, ajuste de soyaakinohara, cuantizacion de PhenoX-AI-Alliance): auditar cada eslabon antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/PhenoX-AI-Alliance/Qwen4-35B-A3B-Uncensored-ja-fixed-GGUF
- Modelo base: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed
- GitHub del autor: https://github.com/PhenoX-AI-Alliance
- GitHub Sponsors: https://github.com/sponsors/PhenoX-AI-Alliance
