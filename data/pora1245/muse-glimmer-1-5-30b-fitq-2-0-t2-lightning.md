# pora1245/Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning

## Resumen

Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning es una cuantización de 2 bits del checkpoint multimodal Muse-Glimmer-1.5-30B de meta-models (~60 GB en BF16), publicada por el usuario pora1245. El modelo resuelve un problema concreto: hacer inferencia multimodal (image-text-to-text) de un modelo de 30B parámetros en GPUs de 8 GB de VRAM, mediante un presupuesto no uniforme de 2,026 bits por peso (bpw) en el tronco del decoder y una cabeza de salida cuantizada a 3 bits (fq3).

La release se apoya en el runtime HDLab Lightning (v0.92.1 o superior), incluye borradores de decodificación especulativa DFlash-2 de 3 y 5 capas, y un sidecar de visión `vision_fq4` de 971 MB en disco que se carga en RAM del host con 0 MiB de VRAM permanente. El autor reporta 5,79 GiB de pesos activos en GPU con `C=2`, lo que permite ajustar el modelo en 8 GB junto con la caché KV.

Su relevancia radica en que, según los datos del autor, la cuantización de 2 bits mantiene el 95,0 % / 93,5 % de la perplejidad de BF16 (STD24 / KO16) y mejora métricas de comportamiento respecto al checkpoint BF16 de referencia (96/100 en el test de alucinación y tool gate, frente a 92 en BF16). La licencia es Apache 2.0 y los idiomas declarados son inglés, coreano y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con 52 capas de decoder; el modelo base incluye un torre de visión de 303 capas lineales (1,92B parámetros) |
| Parametros totales | ~30B en el modelo base; no se indica el desglose exacto del checkpoint cuantizado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens en los benchmarks reportados (decodificación en contexto lleno); 16K evaluado en KL de contexto largo |
| Tipos de cuantizacion | FITQ 2.0: 2,026 bpw en el tronco + `fq3` en `lm_head` + `embed_tokens` y layer norms en BF16 exacto; borradores `fq2` con `fc=fq3` y codebooks `Plain8`; visión en `fq4` |
| Idiomas soportados | Inglés, coreano, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 11,3 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre el entrenamiento del modelo base Muse-Glimmer-1.5-30B (datos, número de tokens, método de alineación). Lo que sí describe la model card es el proceso de cuantización: FITQ 2.0 aplica un presupuesto no uniforme con 2,026 bits por peso medio en el tronco y cabeza de salida en 3 bits, con reasignación de precisión entre las 52 capas del decoder. Según el autor, esto reduce a la mitad la pérdida de compresión en coreano y rebaja un 35 % el KL en contexto largo de 16K frente a una primera pasada sin ajuste de comportamiento.

Se incluye un paso `fitq heal` de "0 B" de pesos extra que recupera el uso de herramientas con fundamento, la negativa ante búsquedas vacías y la contención factual en coreano. Los borradores de decodificación especulativa DFlash-2 (3l y 5l) se construyen con LDLQ consciente de Hessian, protegiendo las proyecciones cuello de botella (`fq2` + `fc=fq3` + `Plain8`), con 100,2 MiB de codebooks de 8 bits descargados a RAM del host. El sidecar de visión comprime las 303 capas lineales a `fq4` con 506 normas/embeddings en BF16 exacto.

## Capacidades

- Generación de texto y razonamiento en inglés, coreano y otros idiomas (multilingüe declarado).
- Comprensión de imágenes (pipeline image-text-to-text) con codificación de visión mediante sidecar `vision_fq4` en modo streaming.
- Uso de herramientas (tool calling) y negativa ante búsquedas vacías o fallidas: el autor reporta 10/10 de negativa a búsquedas vacías y 56/56 (100 %) en seguridad ciega.
- Decodificación especulativa con borradores DFlash-2 (`3l` y `5l`) para acelerar la generación.
- Comportamiento orientado a evitar alucinaciones: abstención ante entidades inexistentes (25/25, 100 %) y retención de conocimiento general sin sobrenaturalidad de rechazo (100 %).
- Soporte de contexto largo y decodificación en contexto relleno de 32K tokens.

## Casos de uso

- Despliegue en GPU de 8 GB: el modelo cabe con 5,79 GiB de pesos activos y `C=2` de caché KV (89,5K tokens en Windows 11 limpio, 126,7K en Linux), lo que permite uso local en equipos con RTX 3060.
- Atención al cliente multilingüe: conversaciones multi-turno con inglés y coreano, aprovechando la baja tasa de cambio de alta confianza en coreano (0,38 %).
- Asistente con fundamento y búsqueda web: el modelo rechaza respuestas cuando la búsqueda devuelve resultados vacíos (10/10) y se abstiene ante entidades inexistentes, adecuado para pipelines RAG con verificación.
- Análisis de imágenes en entornos con VRAM limitada: el sidecar de visión usa 0 MiB de VRAM permanente y solo presta 89,5 MiB de la cola de KV durante la codificación de imagen.
- Generación de código dentro de agentes: con tool calling y razonamiento de varios pasos, integrable en pipelines automatizados.
- Inferencia de alta velocidad en servicio concurrente: con los borradores DFlash-2 (`3l`/`5l`), el autor reporta 107,8 / 96,9 tok/s de decodificación individual y cadenas aceptadas de 2,31 / 1,94 tokens.

## Benchmarks y rendimiento

Datos reportados por el autor en RTX 3060 con HDLab Lightning (simulación de límite de 8 GB de VRAM, `rht_int8_kv`, `embed_tokens` en host, `ddtree` adaptativo k=15/7/3, `cached_tokens = 0`):

| Configuracion | Ajuste real en 8 GB (C=2 KV total / por usuario) | Decodificacion individual (T=0,0 / 0,6) | Cadena aceptada en vivo (T=0,0 / 0,6) | Decodificacion 32K lleno |
|---|---|---|---|---|
| `t2` + `3l` (recomendado 8 GB) | Win11 Clean: 89,5K (44,7K/u) · Linux: 126,7K (63,4K/u) | 107,8 / 96,9 tok/s | 2,31 / 1,94 | 68,0 tok/s (dato truncado en la fuente) |

| Metrica de calidad | FITQ 1.0 t2 | FITQ 1.0 t3 | FITQ 2.0 t2 |
|---|---:|---:|---:|
| Retención de PPL BF16 (STD24 / KO16) | 89,9 % / 86,0 % | 97,3 % / 97,5 % | 95,0 % / 93,5 % |
| Cambios de alta confianza en coreano (KO16) | 0,50 % | 0,43 % | 0,38 % |
| Test de alucinacion y tool gate (100 items) | 83/100 | (BF16: 92) | 96/100 |
| Abstencion ante entidades inexistentes | 60 % (15/25) | (BF16: 88 %) | 100 % (25/25) |
| Negativa a busqueda vacia o fallida | 0 % (0/10) | (BF16: 0 %) | 100 % (10/10) |
| Retencion de conocimiento general | 88 % (22/25) | (BF16: 96 %) | 100 % (25/25) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,79 GiB de pesos activos en GPU con `C=2`; 337 MiB (borrador `3l`) o 745 MiB (`5l`) adicionales para el núcleo del drafter; 0 MiB permanentes para la visión en modo streaming.
- GPU recomendadas: RTX 3060 (8 GB) es la plataforma de referencia del autor; el modelo base de 60 GB en BF16 requiere hardware de gama alta no especificado.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB como la RTX 3060 según los datos del autor.
- Opciones de despliegue: HDLab Lightning v0.92.1 o superior (NVIDIA); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 107,8 tok/s (T=0,0) y 96,9 tok/s (T=0,6) en decodificación individual; 68,0 tok/s en decodificación con 32K llenos (dato parcialmente truncado en la fuente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Retencion PPL BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FITQ 2.0 t2 (este modelo) | 30B (base) | 32K en benchmark | 95,0 % / 93,5 % | Apache 2.0 | Hugging Face, runtime HDLab Lightning |
| FITQ 1.0 t2 (legado) | 30B (base) | no disponible | 89,9 % / 86,0 % | Apache 2.0 (suite hermana) | Hugging Face |
| FITQ 1.0 t3 (3 bits) | 30B (base) | no disponible | 97,3 % / 97,5 % | Apache 2.0 (suite hermana) | Hugging Face |
| Muse-Glimmer-1.5-30B BF16 | 30B | no disponible | 100 % (referencia) | no disponible en la ficha | Hugging Face (meta-models) |

## Limitaciones y advertencias

- Es una cuantización de 2 bits: aunque la retención de perplejidad es del 95,0 % / 93,5 %, existe pérdida medible frente a BF16, mayor en coreano (93,5 %) que en el conjunto estándar.
- El modelo depende del runtime HDLab Lightning v0.92.1 o superior; no se documenta compatibilidad con otros motores de inferencia.
- Los benchmarks provienen del autor y se midieron en una única GPU (RTX 3060) con simulación de límite de 8 GB, no en un servicio de producción.
- Licencia Apache 2.0 en el checkpoint cuantizado; no se detallan condiciones adicionales del modelo base más allá de la referencia a meta-models/Muse-Glimmer-1.5-30B.
- Riesgo de alucinación presente en un modelo de 30B cuantizado a 2 bits; el ajuste de comportamiento reduce las negativas erróneas, pero se recomienda verificación en dominios sensibles.
- El sidecar de visión requiere 926 MiB de RAM del host y codificación de imagen con préstamo temporal de 89,5 MiB de la cola de KV.
- No hay datos de latencia o throughput fuera de la configuración probada por el autor ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

## Enlaces

- Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Suite hermana FITQ 1.0: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-Lightning
- Runtime HDLab Lightning: https://github.com/pora1245/hdlab-Lightning
- Documentación de despliegue (AGENTS.md): https://github.com/pora1245/hdlab-Lightning/blob/main/AGENTS.md
- README en coreano: README_KO.md (referenciado en la model card del repositorio)
