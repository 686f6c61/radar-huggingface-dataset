# satellitedown/Muse-Glimmer-1.5-30B-NVFP4-Abliterated

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-Abliterated es un checkpoint NVFP4 derivado del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, publicado por el usuario satellitedown. Se trata de un fine-tune quirúrgico que aplica una "abliteración oblicua" (v2 Oblique Ridge-LDA) para eliminar los rechazos del modelo ante peticiones que el modelo base rechazaría, manteniendo una divergencia KL muy baja respecto al original.

El modelo conserva la arquitectura y el pipeline image-text-to-text del base (visión y texto), está empaquetado en NVFP4 (8 bits, formato de ModelOpt) y es compatible de serie con el motor de inferencia `mengine`, incluida la decodificación especulativa DFlash-2 con bloques de 16. El cambio se limita a 18 matrices `self_attn.o_proj` de las capas 21-36, 40 y 46, por lo que 4 de los 5 shards permanecen idénticos byte a byte al checkpoint oficial de Meta.

Su relevancia actual radica en que ofrece un modelo multimodal de 30B en cuantización NVFP4 con rechazos prácticamente nulos (0/50 en JailbreakBench held-out) y KLD de finalización de 0,01272, lo que permite ejecutarlo en GPUs de consumo con decodificación especulativa de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (8 bits, ModelOpt); GGUFs companion en IQ4_XS, Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 17,4 GB en total), más `oblique-ablation.safetensors` con los factores de bajo rango |

## Arquitectura y entrenamiento

El checkpoint parte del modelo oficial QAT NVFP4 de Meta (`meta-models/Muse-Glimmer-1.5-30B-NVFP4`), que combina un tower de visión con un modelo de lenguaje en un pipeline image-text-to-text. El autor no documenta la arquitectura interna (número de capas, atención, etc.) más allá de referenciar capas concretas hasta la 46.

El entrenamiento/edición consiste en una ablación oblicua v2 (Oblique Ridge-LDA) que modifica únicamente 18 matrices `self_attn.o_proj` (capas 21-36, 40 y 46) mediante ediciones de rango 1 con covarianza Ridge-whitened de 4096×4096, calculadas sobre 116.539 tokens "harmless" de entrenamiento y señales de rechazo duales (prompt y post-thinking). La edición se aplica como W' = W − u·vᵀ y se vuelve a hornear en NVFP4. No se tocan pesos MLP, embeddings, `lm_head`, tower de visión, normas, tokenizador ni ficheros de configuración; los shards `model-00002` a `model-00005` son idénticos byte a byte al original. Los factores (U, V) se publican en `oblique-ablation.safetensors` para reproducibilidad.

## Capacidades

- Generación de texto y conversación multi-turno en modalidad image-text-to-text (entrada de imagen y texto).
- Razonamiento y respuesta conversacional (el pipeline declarado es conversational).
- Modo "thinking" con señales post-thinking usadas en la ablación (etiquetas think).
- Decodificación especulativa compatible con el drafter oficial DFlash-2 (bloques de 16).
- Compatibilidad directa con el motor `mengine`, sin hooks ni sidecars.
- Capacidad de visión (image-text-to-text) heredada del modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente multimodal en GPU de consumo: el modelo en NVFP4 (17,4 GB de repo) cabe en RTX 3090/4090/5090 y puede atender consultas sobre imágenes y texto con decodificación especulativa DFlash-2 a 482-1.179 tok/s en RTX 5090.
- Investigación sobre alineación y seguridad: permite estudiar el efecto de la ablación oblicua con métricas controladas (0/50 rechazos en JBB-50, KLD 0,01272 en respuestas inofensivas) frente al modelo base.
- Evaluación de cuantización NVFP4: sirve como referencia para medir el impacto de NVFP4 de Meta frente a GGUFs companion (IQ4_XS, Q4_K_M, Q6_K, Q8_0) en la misma familia.
- Prototipado de pipelines image-text-to-text: al ser compatible con `mengine` sin configuración adicional, se puede integrar en demos de descripción de imágenes, extracción de información de documentos escaneados o moderación visual.
- Inferencia de alto throughput en servidores pequeños: el prefill de 16,4K tok/s en RTX 5090 lo hace viable para cargas interactivas con contexto de imágenes y texto.
- Reproducibilidad de ediciones de pesos: los factores (U, V) publicados permiten replicar o auditar la ablación en entornos de investigación.

## Benchmarks y rendimiento

| Metrica | Meta NVFP4 original | Abliterated v2 (O004) |
|---|---|---|
| Rechazos (JBB-50 held-out) | no disponible | 0 / 50 (0,0 %) |
| KL Divergence — respuestas inofensivas | 0,00000 | 0,01272 |
| KL Divergence — texto general OOD | 0,00000 | 0,00144 |
| Ediciones de pesos | 0 | 18 rank-1 `o_proj`, 0 MLP, 4/5 shards intactos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Rendimiento de inferencia declarado con `mengine` y DFlash-2 en RTX 5090: 482-1.179 tok/s en decodificación sin pérdida y 16,4K tok/s en prefill; descarga total de checkpoint más drafter ~19,3 GB.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 17,4 GB en NVFP4; con el drafter DFlash-2 el total descargado es ~19,3 GB, por lo que se necesita una GPU con al menos ~20 GB de VRAM para el conjunto completo.
- GPU recomendadas: RTX 3090 (24 GB), RTX 4090 (24 GB), RTX 5090 (32 GB) y DGX Spark, según el quickstart del autor.
- Cabe en GPU de consumo: sí, en RTX 3090/4090/5090 con NVFP4.
- Opciones de despliegue: `mengine` (recomendado por el autor, con DFlash-2); GGUFs companion para llama.cpp/Ollama con IQ4_XS, Q4_K_M, Q6_K, Q8_0 y `mmproj`.
- Latencia y throughput: 482-1.179 tok/s de decodificación y 16,4K tok/s de prefill en RTX 5090 con DFlash-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-Abliterated | 30B (no verificado) | no disponible | Apache 2.0 | NVFP4 safetensors | 0/50 rechazos JBB-50, KLD 0,01272 |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B (no verificado) | no disponible | Apache 2.0 | NVFP4 safetensors | Base oficial QAT de Meta, sin ablación |
| satellitedown/Muse-Glimmer-1.5-30B-Abliterated-GGUF | 30B (no verificado) | no disponible | Apache 2.0 | GGUF (IQ4_XS, Q4_K_M, Q6_K, Q8_0) | Misma ablación en GGUF con `mmproj` y `dflash-Q4_0` |

No se dispone de datos de benchmarks comparativos frente a otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated/uncensored": se ha eliminado deliberadamente la tendencia a rechazar peticiones, por lo que puede generar contenido que el modelo base rechazaría; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación no cuantificado en la información disponible; la edición de pesos puede alterar ligeramente el comportamiento (KLD 0,01272 en respuestas inofensivas, 0,00144 en texto OOD).
- El recuento de parámetros (30B) procede del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- La evaluación de rechazos se limita a JBB-50 held-out; no hay benchmarks generales publicados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint NVFP4 provienen de Meta Superintelligence Labs y deben respetarse sus términos.
- Compatibilidad declarada con `mengine`; otros motores (vLLM, TGI) no están validados en la información disponible.
- El checkpoint tiene 213 descargas y 0 likes en el momento de la consulta; ecosistema de validación limitado.

## Enlaces

- Hugging Face: https://huggingface.co/satellitedown/Muse-Glimmer-1.5-30B-NVFP4-Abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante GGUF companion: https://huggingface.co/satellitedown/Muse-Glimmer-1.5-30B-Abliterated-GGUF
- Motor de inferencia mengine: https://github.com/satellitedown/mengine
- Script de instalación: https://raw.githubusercontent.com/satellitedown/mengine/main/get.sh
- Organización Meta Superintelligence Labs: https://huggingface.co/meta-models
