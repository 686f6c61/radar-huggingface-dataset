# SPK1337/Qwen4-35B-A3B-OrcaRouter-Abliterated-MTP-DFlash2-NInfer-v3

## Resumen

Qwen4-35B-A3B OrcaRouter Abliterated MTP + DFlash2 es una conversión comunitaria del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario SPK1337. Se distribuye como artefacto nativo del runtime NInfer v3, no como checkpoint de Transformers ni como GGUF estándar, y está optimizada específicamente para inferencia local en una única GPU RTX 4090 de 24 GB mediante offloading de expertos a memoria del sistema. El modelo base es un MoE de 35B parámetros totales con 3B activos, orientado a generación de texto.

La conversión incorpora dos innovaciones destacables: decodificación especulativa nativa mediante MTP (multi-token prediction) y DFlash2 con cuantización Q8_0, además de una variante "abliterated" que elimina los mecanismos de rechazo del modelo original, resultando en un modelo sin censura. El autor reporta hasta 199,9 tokens/s en una RTX 4090 con prompts cortos de código, aunque estas cifras son medidas históricas específicas del artefacto y no evaluaciones sostenidas de calidad o contexto largo.

Es relevante para desarrolladores que quieran ejecutar un MoE de 35B en hardware consumer con latencia baja, aceptando las limitaciones de un runtime propietario (NInfer), un formato de pesos no estándar y la ausencia de verificación independiente de los binarios publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (basado en Qwen4-35B-A3B) con decodificación especulativa MTP y DFlash2 |
| Parametros totales | 35B (heredado del modelo base) |
| Parametros activos | 3B (heredado del modelo base) |
| Longitud de contexto | Hasta 131072 tokens configurable en runtime (limitado por memoria) |
| Tipos de cuantizacion | Bloques GGUF mixtos originales (IQ4_XS, Q4_K, Q5_K, Q8_0 y otros); DFlash2 en Q8_0; tabla n-gram IQ4_NL nativa |
| Idiomas soportados | no disponible |
| Licencia | mixed-component-licensing (other) |
| Formato de pesos | `.ninfer` (artefacto nativo NInfer v3, no GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts de 35B parámetros totales y 3B activos por token. La conversión de SPK1337 no reentrena el modelo: parte de los pesos del modelo base y los reempaqueta en el formato nativo `.ninfer`, preservando el bloque MTP nativo y aplicando modificaciones de "abliteration" para eliminar los comportamientos de rechazo. El artefacto DFlash2 Q8_0 conserva los pesos del modelo objetivo y el bloque MTP nativo, permitiendo seleccionar el método especulativo en tiempo de ejecución.

La innovación técnica principal es la integración de decodificación especulativa en dos modalidades: MTP nativo (con `--draft-tokens 3`) y DFlash2 Q8_0 (con `--draft-tokens 6` y `--draft-min-p 0.6`). El runtime NInfer v0.1.15 Stable soporta offloading de expertos a host (`--expert-residency host`), caché de expertos configurable (`--expert-cache-mib 12000`), residencia de la tabla n-gram en disco o RAM, y tipos de KV cache int8 o rk4v4 para contexto largo. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generación de código y explicación de complejidad algorítmica (el prompt de ejemplo del autor es una función Python para fusionar listas ordenadas).
- Decodificación especulativa configurable en runtime (MTP o DFlash2) para acelerar la generación.
- Modo sin censura ("abliterated"): elimina los rechazos del modelo original, lo que permite respuestas sin filtros de seguridad.
- Soporte de contexto largo configurable hasta 131072 tokens, sujeto a memoria disponible.
- Servidor compatible con API OpenAI (`ninfer-serve.exe`, base URL `http://127.0.0.1:8080/v1`).
- Solo texto: el artefacto fuente no incluye torre de visión, aunque el runtime NInfer menciona soporte de visión para artefactos compatibles.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de código en local: el modelo puede generar funciones y explicar su complejidad (el ejemplo del autor es una función Python para fusionar listas ordenadas), aprovechando la decodificación especulativa para reducir latencia en una RTX 4090.
- Prototipado de aplicaciones con API OpenAI local: mediante `ninfer-serve.exe` se expone un endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1`, lo que permite integrar el modelo en herramientas que ya hablan ese protocolo sin cambiar el código cliente.
- Procesamiento de documentos largos: con `--max-context 131072` y KV cache en rk4v4 o int8, se pueden analizar contratos, informes o codebases extensos en una sola pasada, siempre que la memoria del sistema lo permita.
- Investigación sobre decodificación especulativa: el artefacto permite comparar MTP frente a DFlash2 Q8_0 con distintos números de draft tokens y umbrales de probabilidad, útil para estudiar el trade-off entre velocidad y calidad.
- Generación de contenido sin filtros: para casos donde se requiere ausencia de rechazos (escritura creativa, simulación de personajes, análisis de contenido sensible), la variante abliterated evita las negativas del modelo original, con las advertencias éticas y legales correspondientes.
- Despliegue en estaciones de trabajo con una sola GPU consumer: equipos con RTX 4090 y 64 GB de RAM pueden ejecutar un MoE de 35B con offloading de expertos, sin necesidad de GPUs de datacenter.
- Evaluación de runtimes alternativos: útil para equipos que comparan NInfer con vLLM, llama.cpp u Ollama en términos de throughput y facilidad de despliegue en hardware consumer.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad (no de calidad) en una RTX 4090 24 GB, Ryzen 9 9950X3D, 64 GB DDR5, Windows y CUDA 13.4.92, con un prompt corto de código de 36 tokens y hasta 128 tokens generados, una sola petición y una ejecución por configuración.

| Configuracion | Metrica reportada |
|---|---|
| MTP (draft-tokens 3) | Hasta 199,9 tokens/s (cifra global del autor) |
| DFlash2 Q8_0 (draft-tokens 6, draft-min-p 0.6) | Máxima velocidad medida según el autor |
| Contexto 128K (DFlash2, kv-dtype rk4v4) | Configuración soportada, sin cifra de throughput publicada |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica explícitamente que no se reclama evaluación de calidad, seguridad, visión ni contexto largo sostenido, y que las cifras son específicas del artefacto y no afirmaciones de velocidad de v0.1.15.

## Requisitos de hardware

- VRAM: 24 GB en una RTX 4090, con offloading de expertos a RAM del sistema (`--expert-residency host`) y caché de expertos de 12000 MiB.
- RAM del sistema: 64 GB DDR5 en la configuración de referencia del autor; la residencia de la tabla n-gram puede ir a disco (`--ngram-residency disk`) con 4096 MiB en RAM.
- GPU recomendadas: RTX 4090 (SM89) es el objetivo declarado; no se documenta soporte para A100, H100 ni otras GPU en la información disponible.
- Cabe en GPU consumer: sí, en RTX 4090 de 24 GB con offloading; no se confirma en GPU con menos VRAM.
- Opciones de despliegue: runtime NInfer v0.1.15 Stable (Windows y Linux, CUDA 12.9/13.4) mediante `ninfer.exe` o `ninfer-serve.exe` con API compatible OpenAI. No se soporta vLLM, llama.cpp, Ollama ni TGI para este formato `.ninfer`.
- Almacenamiento: el archivo MTP ocupa 33,29 GB y el DFlash2 Q8_0 33,83 GB; el repositorio completo son 67,1 GB.
- Latencia y throughput: hasta 199,9 tokens/s en RTX 4090 según el autor, con las salvedades metodológicas indicadas en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B OrcaRouter Abliterated (este) | 35B totales / 3B activos | Hasta 131072 configurable | `.ninfer` / NInfer v3 | mixed-component-licensing | Hugging Face, 1775 descargas |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | Safetensors / Transformers | licencia Qwen (no disponible en detalle) | Hugging Face oficial |
| Qwen4-35B-A3B Uncensored Unsloth NInfer v3 (mismo autor) | 35B totales / 3B activos | no disponible | `.ninfer` / NInfer v3 | no disponible | Hugging Face, variantes IQ3_S e IQ4_XS |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La variante "abliterated" elimina los rechazos de seguridad del modelo original; puede generar contenido dañino, ofensivo o ilegal sin filtros. Requiere mitigaciones externas en producción.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual en esta conversión.
- Las cifras de rendimiento (199,9 tokens/s) provienen de una única ejecución con un prompt corto de 36 tokens y 128 tokens generados; no son representativas de contexto largo ni de cargas sostenidas.
- Los binarios v0.1.15 publicados no han sido verificados de forma independiente en GPU según el propio autor; solo la fuente fusionada pasó pruebas locales.
- El formato `.ninfer` es propietario del runtime NInfer; no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración y crea dependencia del proyecto de un único autor.
- El runtime NInfer v0.1.10 o anterior no soporta Qwen4; se requiere v0.1.15 Stable.
- Idiomas soportados no disponibles; el artefacto fuente es solo texto y no incluye torre de visión.
- La licencia "mixed-component-licensing" es poco clara y puede imponer restricciones adicionales para uso comercial; conviene revisar los términos de cada componente (modelo base, runtime y tabla n-gram).
- El modelo tiene 35B parámetros totales; aunque solo active 3B por token, el offloading de expertos a RAM implica latencia dependiente del ancho de banda de memoria del sistema.
- No se han publicado evaluaciones de seguridad, sesgos ni robustez para esta conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-OrcaRouter-Abliterated-MTP-DFlash2-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del proyecto NInfer RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090
- Release NInfer v0.1.15 Stable: https://github.com/spk-c/ninfer-all-rtx4090/releases/tag/rtx4090-v0.1.15
- Guía de configuración de Qwen4 en NInfer: https://spk-c.github.io/ninfer-all-rtx4090/qwen4.html
- Variante Uncensored Unsloth NInfer v3: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3
- Notas de benchmarks V2: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3/blob/main/BENCHMARKS-V2.md
- Checksums SHA256: https://huggingface.co/SPK1337/Qwen4-35B-A3B-OrcaRouter-Abliterated-MTP-DFlash2-NInfer-v3/blob/main/SHA256SUMS
