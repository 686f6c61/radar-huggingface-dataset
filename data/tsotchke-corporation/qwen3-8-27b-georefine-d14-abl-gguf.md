# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-D14-abl-GGUF

## Resumen

Qwen3.8-27B-GeoRefine-D14-abl-GGUF es una cuantización mixta en formato GGUF del modelo huihui-ai/Huihui-Qwen3.8-27B-abliterated, a su vez una variante "abliterated" (sin rechazos) del Qwen/Qwen3.8-27B de Alibaba. El artefacto lo publica Tsotchke-Corporation como parte de su serie experimental "Selenite" y está pensado para ejecutarse en LM Studio, Ollama y llama.cpp.

El modelo conserva aproximadamente 27.320 millones de parámetros en pesos y se distribuye en un único archivo GGUF de 14,2 GB con cuantización mixta: 292 tensores en IQ4_XS, 76 en IQ3_S, 128 en Q8_0, 9 en Q4_K, 1 en Q5_K y 360 tensores F32. La variante abliterated elimina mecanismos de rechazo del modelo base, lo que la hace atractiva para casos de uso conversacionales sin filtros, pero también implica riesgos de seguridad y sesgo.

El repositorio se publica con estado "candidate" y "uncertified": no hay evaluación de calidad conductual ni cualificación de runtime completadas. La licencia declarada es Apache 2.0, heredada del modelo base Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, según el modelo base) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ4_XS (292 tensores), IQ3_S (76), Q8_0 (128), Q4_K (9), Q5_K (1), F32 (360) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (866 tensores, 51 entradas de metadatos, alineación de 32 bytes) |
| Tamano del archivo | 14.199.740.480 bytes (~14,2 GB) |
| SHA-256 | `afe9e0cb33a232fe4735635e9cbb95a2f3fa4d8de2990de0d5fdb9e8a979299d` |
| Modelo base | huihui-ai/Huihui-Qwen3.8-27B-abliterated (commit 739e3c5b) |
| Calibracion imatrix | v1 (matriz stock Qwen3.8-27B, SHA-256 0405bcb3...) |
| Estado | Candidato, sin certificar |
| Descargas / likes | 923 / 2 |

## Arquitectura y entrenamiento

El artefacto no redefine la arquitectura: es una cuantización de un modelo existente. El modelo base Qwen3.8-27B es un transformer de la familia Qwen de Alibaba; sobre él, huihui-ai aplicó una técnica de "abliteration" que identifica y elimina las direcciones de activación asociadas a los rechazos, produciendo un modelo sin censura conductual. Tsotchke-Corporation empaqueta después ese modelo en GGUF con cuantización mixta de precisión (predominantemente IQ4_XS) y reutiliza la matriz imatrix stock del Qwen3.8-27B original para la calibración.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El artefacto emplea una disposición mixta de tensores: el nombre del archivo (IQ4_XS) indica el tipo cuantizado más frecuente por número de tensores, no una cuantización uniforme. Se incluyen sidecars pequeñas (config.json, generation_config.json, tokenizer_config.json, chat_template.jinja) fijadas a la revisión del modelo padre; el tokenizador va embebido en el GGUF.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas multilingües.
- Razonamiento y generación de código (según los tags del repositorio: "coding", "reasoning").
- Conversación sin rechazos conductuales gracias a la variante abliterated.
- Compatible con endpoints y con las herramientas LM Studio, Ollama y llama.cpp.
- Etiquetas think: la model card no las menciona explícitamente; no se confirma su soporte.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo abliterated permite estudiar cómo se comporta un LLM sin mecanismos de rechazo, útil para analizar sesgos y riesgos antes de desplegar sistemas en producción.
- Generación de código en local: con 27,3 B parámetros en IQ4_XS cabe en una GPU de 24 GB, por lo que puede usarse en estaciones de trabajo para autocompletado y generación de código sin depender de APIs externas.
- Asistente conversacional en escritorio con LM Studio u Ollama: el formato GGUF y los sidecars permiten cargar el modelo directamente en estas herramientas para prototipado rápido.
- Evaluación de cuantizaciones: al tratarse de un artefacto con manifiesto de identidad y verificador SHA-256, sirve como caso de estudio para medir el impacto de la cuantización mixta IQ4_XS/IQ3_S frente al modelo en BF16.
- Procesamiento multilingüe inglés-chino: útil para tareas de traducción o generación bilingüe en contextos donde no se requiere censura editorial.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp, los datos no salen del equipo, adecuado para prototipos internos.
- Docencia e investigación académica: la licencia Apache 2.0 y la disponibilidad en GGUF facilitan su uso en laboratorios con presupuesto de hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la calidad conductual está "UNTESTED" y que no se reclama ningún PASS de comportamiento. Los resultados de la serie D14 research pertenecen a un artefacto distinto y no son transferibles a este archivo.

## Requisitos de hardware

- VRAM estimada: ~14,2 GB solo para los pesos en IQ4_XS mixto; con overhead de contexto y KV cache, entre 16 y 20 GB según longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), A100 (40/80 GB), H100 (80 GB).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090/4090) con cuantización IQ4_XS; en 16 GB requeriría cuantizaciones más agresivas no incluidas en este repo.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (tags del repo); vLLM y TGI no están confirmados para este GGUF.
- Latencia y throughput: no disponible en la información proporcionada. La colección hermana Selenite-Qwen3.8-27B menciona 48+ tok/s en 1× 24 GB con MTP=3, pero ese dato corresponde a otro artefacto y no se puede atribuir a este.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Qwen3.8-27B-GeoRefine-D14-abl-GGUF (este) | 27,3 B | no disponible | Apache 2.0 | GGUF mixto IQ4_XS | Candidato, sin certificar |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27,3 B | no disponible | Apache 2.0 | safetensors | Modelo padre, publicado |
| Qwen/Qwen3.8-27B | 27,3 B | no disponible | Apache 2.0 | safetensors | Modelo oficial |
| Selenite-Qwen3.8-27B (colección hermana) | 27,3 B | no disponible | Apache 2.0 | GGUF lossless | Certificado SAE según la colección |

## Limitaciones y advertencias

- Estado "candidate" y "uncertified": no hay evaluación conductual, certificación SAE ni cualificación de runtime completadas. No se debe asumir calidad de producción.
- Variante abliterated: elimina los rechazos del modelo base, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado. No apta para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no evaluado en este artefacto; se desconoce el impacto de la cuantización mixta IQ4_XS/IQ3_S sobre la fidelidad factual.
- Cuantización mixta no uniforme: el nombre IQ4_XS no implica que todos los tensores estén en ese formato; hay 76 tensores en IQ3_S y 360 en F32, lo que puede producir degradación desigual según la capa.
- Calibración imatrix v1: se reutilizó la matriz stock del Qwen3.8-27B original en lugar de una matriz específica del modelo abliterated (v2 disponible pero no usada).
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificar el config.json del modelo padre.
- Idiomas: solo inglés, chino y multilingüe genérico; el rendimiento en castellano no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la variante abliterated pueden tener implicaciones legales según jurisdicción por el contenido sin filtros.
- Sin benchmarks públicos: cualquier decisión de despliegue debe basarse en evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-D14-abl-GGUF
- Modelo padre abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Colección Selenite-Qwen3.8-27B: https://huggingface.co/collections/Tsotchke-Corporation/selenite-qwen38-27b-6b2183548286e6dede91dad6
- Colección Selenite-Qwen4-35B-A3B: https://huggingface.co/collections/Tsotchke-Corporation/selenite-qwen4-35b-a3b-6b21835578928de6f579d9d7
- Colección Selenite Clear: https://huggingface.co/collections/Tsotchke-Corporation/selenite-clear-bit-exact-lossless-6b218353034ac9b7321ed056
- Colección Selenite Facet: https://huggingface.co/collections/Tsotchke-Corporation/selenite-facet-certified-lossless-6b2183537564a803f36f1af0
