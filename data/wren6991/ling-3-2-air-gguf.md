# wren6991/Ling-3.2-Air-GGUF

## Resumen

Ling-3.2-Air es un modelo de lenguaje multimodal de tipo mezcla de expertos (MoE) desarrollado por inclusionAI, con 127.486.405.600 parámetros totales y aproximadamente 5.500 millones de parámetros activos por token. Combina capas de atención lineal híbrida con un esquema MoE de 512 expertos enrutados (8 activos) más un experto compartido, y acepta entradas de texto e imagen (pipeline `image-text-to-text`). Esta ficha describe la versión cuantizada publicada por wren6991 en formato GGUF, pensada para inferencia local con `llama.cpp`.

El repositorio contiene dos artefactos: el modelo de lenguaje cuantizado (`Ling-3.2-Air-Q4_K_XL.gguf`, 79,6 GB) y un proyector multimodal separado en BF16 (`mmproj-ling-3.2-air-BF16.gguf`, 878 MB). La receta `Q4_K_XL` es una convención de nombres del autor para una mezcla de tipos (Q4_K en las proyecciones gate/up de los expertos, Q5_K en down, Q8_0 en el resto de matrices y BF16 en embeddings y salida), no un tipo nativo de `llama.cpp`.

Su relevancia práctica radica en que permite ejecutar un modelo multimodal de escala 124B con requisitos de memoria muy inferiores a los del checkpoint original en FP8, manteniendo una perplejidad prácticamente idéntica a la conversión Q8_0 según las mediciones de divergencia KL publicadas por el autor de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `bailingmoe3` (MoE con atención lineal híbrida; 42 capas transformer + 1 bloque MTP) |
| Parámetros totales | 127.486.405.600 |
| Parámetros activos | ~5,5B (512 expertos enrutados, 8 activos, 1 experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF mixta: Q4_K (ffn_gate_exps/ffn_up_exps), Q5_K (ffn_down_exps), Q8_0 (resto de matrices derivadas de FP8), BF16 (embeddings, output, ssm_beta, attn_gate de capas 5–41, nextn.eh_proj), F32 (norms, biases, kernels de convolución, router gates, escalares SSM) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo de lenguaje) + GGUF BF16 (proyector multimodal) |

## Arquitectura y entrenamiento

La arquitectura declarada es `bailingmoe3`, con 42 capas transformer más un bloque MTP (multi-token prediction) que suma 43 bloques en el GGUF. El modelo es MoE con 512 expertos enrutados, de los cuales 8 se activan por token, además de un experto compartido. Incorpora atención lineal híbrida y capas gated-MLA (los tensores `attn_gate` de las capas 5, 11, 17, 23, 29, 35 y 41 se conservan en BF16 en esta cuantización). Dispone de un proyector multimodal independiente para entrada de imagen y vídeo.

El checkpoint original se distribuye en FP8 (E4M3 con escalas de bloque 128×128), un formato que GGUF no puede representar directamente. El autor de la cuantización lo convirtió primero a GGUF BF16 y después aplicó una única pasada de `llama-quantize` con Q8_0 como tipo base y anulaciones por tensor para los expertos enrutados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Entrada multimodal de imagen y vídeo mediante el proyector `mmproj` en BF16.
- Modo de razonamiento activable con `enable_thinking=true`, según la model card del modelo base.
- Mezcla de expertos con 8 expertos activos por token, orientada a eficiencia de cómputo en inferencia.
- Bloque MTP (multi-token prediction) presente en la arquitectura, que puede habilitar decodificación especulativa.
- Compatibilidad con plantilla de chat Jinja (`--jinja`) en `llama-server`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multilingüe inglés-chino: el modelo puede mantener diálogos multi-turno en ambos idiomas con la plantilla de chat incluida y los parámetros de muestreo recomendados (temperatura 1.0, top_p 0.95, top_k 20).
- Análisis de documentos con imágenes: gracias al proyector multimodal, puede procesar capturas, diagramas o fotografías junto a texto explicativo en un mismo prompt, útil para extracción de información de informes escaneados.
- Descripción y etiquetado de vídeo e imagen: el pipeline `image-text-to-text` permite generar descripciones textuales de contenido visual para catalogación o accesibilidad.
- Razonamiento asistido con modo thinking: para tareas que requieren cadenas de razonamiento largas, se puede activar `enable_thinking=true` y beneficiarse del bloque MTP y del contexto extendido del modelo base.
- Despliegue local en estaciones de trabajo con GPU de gran memoria: la cuantización Q4_K_XL reduce el peso del modelo a 79,6 GB, lo que permite servirlo con `llama-server` en hardware que no podría cargar el checkpoint FP8 original.
- Evaluación e investigación de arquitecturas MoE híbridas: al ser una cuantización fiel (KLD medido frente a Q8_0), sirve como banco de pruebas para estudiar el comportamiento de atención lineal híbrida y enrutamiento de expertos en entornos con recursos limitados.
- Integración en pipelines de inferencia compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere su uso tras una API compatible con el servidor de `llama.cpp`.

## Benchmarks y rendimiento

El autor publica una comparación de divergencia KL y perplejidad de esta cuantización frente a una conversión Q8_0 del mismo checkpoint, medida con `llama-perplexity --kl-divergence` sobre `wikitext-2-raw/wiki.test.raw` con 16 fragmentos por longitud de contexto:

| Contexto | KLD media ↓ | KLD mediana | PPL Q4_K_XL | PPL Q8_0 | Ratio PPL | RMS Δp |
|---:|---:|---:|---:|---:|---:|---:|
| 512 | 0,0530 ± 0,0019 | 0,0164 | 4,480 | 4,384 | 1,0220 | 7,49% |
| 1024 | 0,0495 ± 0,0020 | 0,0117 | 4,300 | 4,255 | 1,0105 | 7,18% |
| 2048 | 0,0699 ± 0,0029 | 0,0156 | 6,374 | 6,391 | 0,9973 | 8,04% |
| 4096 | 0,0961 ± 0,0037 | 0,0152 | 10,136 | 10,286 | 0,9854 | 7,46% |

La KLD media crece con el contexto por una cola de tokens de alta divergencia (percentil 99,9 de KLD llega a 11,7 en 4096), mientras que la mediana se mantiene en 0,011–0,016. El autor advierte que la muestra es pequeña (16 fragmentos por contexto). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Peso del modelo de lenguaje cuantizado: 79,6 GB (938 tensores); proyector multimodal adicional de 878 MB.
- VRAM estimada para inferencia: superior a 80 GB solo para los pesos, más overhead de contexto KV y buffers de cómputo; no cabe en GPUs de consumo de 24 GB ni de 48 GB.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU (por ejemplo, 2× RTX 4090 de 24 GB no son suficientes por sí solas para los pesos; se requiere reparto entre varias GPU de gran memoria o uso de memoria del sistema con `--n-gpu-layers` parcial).
- Cabe en GPU de consumo: no para el modelo completo; solo mediante descarga parcial de capas a CPU, con la penalización de latencia correspondiente.
- Opciones de despliegue: `llama.cpp` (`llama-server`) con una build que soporte `bailingmoe3` (PR #29151 o posterior); compatible con `--jinja` y `--mmproj` para visión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Ling-3.2-Air (esta cuantización) | 127,5B / ~5,5B | no disponible | MIT | GGUF Q4_K_XL + mmproj BF16 | Multimodal, MoE híbrido |
| Ling-3.2-air (checkpoint original) | 127,5B / ~5,5B | no disponible | MIT | FP8 E4M3 con escalas 128×128 | Requiere hardware con soporte FP8 |
| Conversión Q8_0 del mismo checkpoint | 127,5B / ~5,5B | no disponible | MIT | GGUF Q8_0 | Referencia de calidad usada por el autor; mayor tamaño |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La cuantización introduce divergencia respecto al checkpoint original: KLD media de hasta 0,0961 en contexto 4096, con cola de tokens de alta divergencia (percentil 99,9 de 11,7).
- Las mediciones de KLD y perplejidad se basan en solo 16 fragmentos por longitud de contexto; el autor las califica de indicativas.
- El checkpoint original en FP8 no es representable en GGUF; la conversión pasa por BF16, lo que puede introducir diferencias adicionales respecto al original.
- Requiere una build reciente de `llama.cpp` con soporte de `bailingmoe3`; versiones anteriores no cargarán el modelo.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint base y de los datos de entrenamiento originales.
- El tamaño de 79,6 GB impide el despliegue en GPUs de consumo sin descarga parcial a CPU, lo que degrada la latencia.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/wren6991/Ling-3.2-Air-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- PR de soporte de `bailingmoe3` en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/29151
