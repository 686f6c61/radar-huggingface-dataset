# Nu0p/Qwen3.8-Flash-Next-abliterated-GGUF

## Resumen

Qwen3.8-Flash-Next-abliterated es una versión "abliterada" del modelo Qwen3.8-Flash-Next de Alibaba (equipo Qwen), publicada por el usuario Nu0p. La abliteración es una técnica de edición de pesos que elimina la dirección de activación asociada al rechazo de peticiones, de modo que el modelo responde a solicitudes que el original rechazaría. En este caso el autor afirma que se conserva la disposición a decir "no lo sé", de ahí la etiqueta "honesty-protected". Esta ficha cubre la distribución en formato GGUF de dicha versión.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con unos 179.551 millones de parámetros totales, según los pesos en safetensors del modelo base. Incluye atención lineal en algunas proyecciones, una tabla de embeddings n-grama de 51.000 millones de parámetros (`per_layer_token_embd`) y una cabeza de predicción multi-token (MTP) utilizable para decodificación especulativa. El pipeline declarado es image-text-to-text, por lo que admite entrada de imagen mediante un proyector multimodal separado.

La relevancia de esta publicación es doble: por un lado ofrece una cuantización mixta de muy baja precisión (HYB-IQ4_XS, 95,7 GB, 4,26 bits por peso de media) que permite ejecutar un modelo de ~180B en un Mac con 128 GB de memoria unificada; por otro, documenta con transparencia el coste de la abliteración, con una caída de MMLU del 89,5 % al 79,0 % y una divergencia KL de 0,51 respecto al original. Solo hay publicada una cuantización en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal en algunas proyecciones y tabla de embeddings n-grama (`per_layer_token_embd`); incluye cabeza MTP |
| Parámetros totales | 179.551.050.368 (~180B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso arranca `llama-server` con `-c 32768` |
| Tipos de cuantización | HYB-IQ4_XS (mixta por tensor, 4,26 bits/peso de media); pesos de expertos enrutados de IQ2_S a Q5_0, expertos compartidos y proyecciones de atención lineal en Q6_K/Q8_0, tabla n-grama en IQ4_NL; MTP en Q4_K (expertos) y Q8_0 (resto) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (archivos divididos en 3 partes para HYB-IQ4_XS); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3.8-Flash-Next original, sin cambios estructurales: un transformer MoE que combina capas de atención convencional con proyecciones de atención lineal, más una tabla de embeddings n-grama de 51.000 millones de parámetros de la que cada token solo lee unas pocas filas. El modelo conserva el tokenizador del original, lo que permite reutilizar el draft DFlash2 de `incoai/Qwen3.8-Flash-Next-DFlash2` para decodificación especulativa por bloques verificados.

El entrenamiento original no se detalla en la información disponible. La modificación introducida por Nu0p es una abliteración sobre los pesos bf16 del modelo base, sin reentrenamiento. Las cuantizaciones se generaron con llama.cpp (build `56354d9`, 2026-12-06): conversión a GGUF BF16, cálculo de la matriz de importancia con `llama-imatrix` sobre 64 fragmentos de 512 tokens (aproximadamente 85 % instrucciones ordinarias y 15 % prompts que el original rechaza) y cuantización con `llama-quantize --tensor-type-file`. El reparto de tipos por tensor se toma de las cuantizaciones dinámicas de Unsloth del modelo original, pero con los pesos y la matriz de importancia propios de esta versión. La tabla n-grama no fue alterada por la abliteración y es idéntica a la del original. Los archivos de más de 45 GB se dividen con `llama-gguf-split`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo "thinking" activado por defecto (esfuerzo "xhigh"), desactivable por petición con `enable_thinking: false` o ajustable a `low`/`medium` mediante `reasoning_effort`.
- Entrada de imagen: el pipeline es image-text-to-text y requiere pasar uno de los proyectores `mmproj` (BF16 o F16, 0,9 GB).
- Respuesta a peticiones que el modelo original rechaza, conservando según el autor la disposición a admitir desconocimiento.
- Decodificación especulativa mediante la cabeza MTP incluida en el archivo o el draft DFlash2 externo.
- Soporte de plantillas Jinja (`--jinja`) para el chat template.
- Tool calling y capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo permite estudiar empíricamente qué comportamientos se eliminan y a qué coste en conocimiento general, usando la caída documentada de MMLU (89,5 % → 79,0 %) y la KL de 0,51 como referencia cuantitativa.
- Evaluación de robustez de filtros y salvaguardas: sirve como contraparte "sin rechazo" para medir si los sistemas de moderación externos detectan contenido que un modelo alineado bloquearía por sí mismo.
- Inferencia local de un MoE de ~180B en hardware de consumo alto: con HYB-IQ4_XS (95,7 GB) cabe en un Mac de 128 GB de memoria unificada ajustando `iogpu.wired_limit_mb`, lo que permite experimentar con un modelo de esta escala sin clúster de GPUs.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text con el proyector `mmproj`, puede extraer y razonar sobre contenido de capturas, formularios o figuras en flujos por lotes.
- Generación de texto con contexto medio en local: el ejemplo oficial arranca con 32.768 tokens de contexto en `llama-server`, suficiente para conversaciones largas o documentos de tamaño moderado en un servidor de desarrollo.
- Banco de pruebas de decodificación especulativa: la combinación de MTP y draft DFlash2 permite medir tasas de aceptación y ganancias de latencia en un MoE grande, aunque el autor advierte que la aceptación será algo menor que sobre el modelo original.
- Estudio de bucles de razonamiento: los casos documentados de repetición infinita con el modo thinking activado en peticiones sensibles son un caso de prueba concreto para técnicas de presupuesto de razonamiento y penalización de presencia.

## Benchmarks y rendimiento

Los datos disponibles proceden de la model card del modelo base abliterado (medidos en bf16) y no de estas cuantizaciones, que según el autor no se evaluaron por separado.

| Métrica | Original | Abliterado | Notas |
|---|---|---|---|
| MMLU | 89,5 % | 79,0 % | Caída de 10,5 puntos por la edición de pesos |
| ARC | no disponible | se mantiene | Sin cifra concreta en la información |
| GSM8K | no disponible | se mantiene | Sin cifra concreta en la información |
| KL respecto al original | — | 0,51 | Divergencia de la distribución de salida |
| Rechazos (32 prompts de prueba) | — | 7 con thinking off, 3 con thinking on | Prueba propia del autor |

No se han publicado resultados de benchmarks de las cuantizaciones GGUF en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: HYB-IQ4_XS ocupa 95,7 GB en disco; en un Mac de 128 GB deja unos 20 GB para contexto, proyector de visión y sistema.
- En macOS hay que elevar el límite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=116736` (se restablece al reiniciar).
- GPU dedicadas: no disponible en la información proporcionada; por tamaño, el modelo completo no cabe en una sola GPU de 80 GB en esta cuantización y requeriría reparto entre varias o memoria unificada.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB; el escenario objetivo declarado es un Mac con 128 GB.
- Despliegue: llama.cpp (`llama-server`) con soporte reciente de Qwen4 (`qwen4exp`); también se mencionan SGLang (con `--speculative-draft-model-path`) y oMLX en Apple silicon con modo splash.
- Throughput y latencia: no disponibles; el autor indica únicamente que la decodificación especulativa con DFlash2 acelera la generación sin alterar las respuestas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nu0p/Qwen3.8-Flash-Next-abliterated-GGUF (este) | ~180B (MoE) | no disponible (ejemplo a 32k) | qwen-community-1.0 | GGUF, 1 cuantización | Abliterado; MMLU 79,0 %; visión vía mmproj |
| Qwen/Qwen3.8-Flash-Next (original) | ~180B (MoE) | no disponible | qwen-community-1.0 | safetensors, GGUF (Unsloth) | MMLU 89,5 %; alineado, rechaza peticiones |
| Nu0p/Qwen3.8-Flash-Next-Abliterated (base de esta cuantización) | ~180B (MoE) | no disponible | qwen-community-1.0 | safetensors (bf16) | Pesos de referencia de la abliteración; aquí se documentan método y evaluación |
| unsloth/Qwen3.8-Flash-Next-GGUF | ~180B (MoE) | no disponible | qwen-community-1.0 | GGUF, varias cuantizaciones dinámicas | Original sin abliterar; fuente del reparto de tipos por tensor |

## Limitaciones y advertencias

- La abliteración degrada el conocimiento general: MMLU cae de 89,5 % a 79,0 % y la divergencia KL respecto al original es de 0,51.
- Persisten rechazos: 7 de 32 prompts de prueba seguían rechazándose con thinking desactivado y 3 con thinking activado.
- Bucles de razonamiento: con thinking activado, peticiones personales sensibles (por ejemplo, autolesión en primera persona) pueden provocar repetición infinita sin respuesta. El autor recomienda `presence_penalty` 1.5 y un presupuesto de razonamiento de 8.192 tokens (`--presence-penalty 1.5 --reasoning-budget 8192`).
- Las cuantizaciones no se evaluaron por separado; los bits bajos (IQ2_S en algunos expertos) se desviarán más de las cifras en bf16.
- La tasa de aceptación del draft DFlash2 sobre esta versión no se ha medido y probablemente sea menor que sobre el original.
- Requiere una build reciente de llama.cpp con soporte `qwen4exp`; runtimes antiguos no cargarán el modelo.
- Licencia qwen-community-1.0: es necesario revisar sus términos antes de cualquier uso comercial; la model card no detalla restricciones adicionales.
- Idiomas soportados no documentados; no se debe asumir cobertura multilingüe sin evaluarla.
- El contenido generado puede incluir material que el modelo original rechazaría; en producción requiere moderación externa y revisión legal según el contexto de uso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nu0p/Qwen3.8-Flash-Next-abliterated-GGUF
- Modelo base abliterado (método y evaluación): https://huggingface.co/Nu0p/Qwen3.8-Flash-Next-Abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizaciones dinámicas de Unsloth del original: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Draft DFlash2 para decodificación especulativa: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
