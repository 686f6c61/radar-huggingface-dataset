# NTRanch/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF

## Resumen

Este repositorio no contiene un modelo original, sino un espejo (mirror) de un único archivo GGUF procedente de la publicación upstream de DavidAU, identificada como `Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF`. El autor del espejo, NTRanch, indica explícitamente en la model card que "no es un modelo de NTRanch" y que el archivo se subió sin modificar el 13 de diciembre de 2026 tras pasar un escaneo de admisión propio (gguf-radar, resultado CLEAN). El archivo concreto es `Qwen3.6-27B-Fable-Fus-711-UnHeretic-NM-DAU-NEO-MAX-NEO-Q5_K_M.gguf`, de 20.730.954.272 bytes, con hash sha256 `8b92b4cdd0a0cdd1bb12f6568a41ae12ad4f0d0818d12e89bf89ecb2c0876860`.

El modelo subyacente se presenta como una variante "uncensored" y "heretic" derivada de la familia Qwen3.6, con 26.895.998.464 parámetros según los metadatos del Hub (aproximadamente 27B, coherente con el nombre). La nomenclatura del autor encadena múltiples modificaciones (Fable-Fusion, 711, Uncensored, Heretic, NM, DAU, NEO, MAX, MTP), lo que sugiere un proceso de fusión de modelos, desalineación de filtros de seguridad y posible decodificación especulativa multi-token (MTP), aunque la model card no documenta ninguno de estos detalles técnicos.

La relevancia de esta ficha es limitada y fundamentalmente práctica: sirve para identificar qué hay exactamente en el repositorio, qué licencia declara y qué precauciones tomar. No hay información publicada sobre arquitectura interna, datos de entrenamiento, benchmarks ni idiomas soportados. Además, la búsqueda web asociada a este identificador no devolvió ningún resultado técnico relacionado, solo contenido no pertinente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere base Qwen3.6 con posible MTP, sin confirmar) |
| Parámetros totales | 26.895.998.464 (~26,9B) según metadatos del Hub |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q5_K_M (único archivo publicado en este espejo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (declarada en el repo upstream y replicada aquí) |
| Formato de pesos | GGUF (archivo único, 20,7 GB) |

## Arquitectura y entrenamiento

No hay información técnica publicada en la model card de este repositorio. El espejo no incluye documentación sobre la arquitectura del transformer subyacente, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otras técnicas de alineación. El sufijo "MTP" en el nombre upstream podría indicar multi-token prediction (decodificación especulativa integrada), y "Fable-Fusion" sugiere una fusión de modelos, pero ninguna de estas hipótesis está confirmada por documentación del autor.

El proceso conocido es únicamente el de mirroring: descarga del archivo upstream, verificación mediante un escaneo de admisión (gguf-radar) y re-subida sin modificaciones. No se realizó ningún entrenamiento, cuantización ni conversión adicional en este repositorio.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del Hub indica uso previsto para diálogo, aunque no se detallan capacidades específicas.
- Modo "uncensored"/"heretic": el nombre indica que se han eliminado o atenuado los filtros de seguridad y rechazo del modelo base; esto es una característica declarada por el autor upstream, no verificada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el GGUF puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Tool calling, agentes, visión, audio, razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de modelos derivados sin censura: investigadores que estudian el efecto de la desalineación de filtros de seguridad pueden cargar este GGUF en llama.cpp para comparar respuestas frente al modelo base original.
- Pruebas de robustez y red teaming: el archivo permite reproducir exactamente el mismo binario (hash sha256 verificado) en distintos entornos, lo que facilita auditorías reproducibles de comportamiento.
- Inferencia local en hardware de consumo: al ser un GGUF Q5_K_M de ~20,7 GB, puede ejecutarse en estaciones con GPU de 24 GB o en configuraciones CPU+GPU con llama.cpp u Ollama, para experimentación offline.
- Archivado y preservación: el propósito declarado del espejo es permitir la re-descarga futura del archivo sin depender del repositorio upstream, útil para conservación a largo plazo en entornos de investigación.
- Fine-tuning o destilación sobre respuestas: siempre que se respete la licencia Apache-2.0, el modelo puede servir como generador de datos sintéticos en dominios donde el modelo base rechazaría peticiones, con las cautelas éticas y legales correspondientes.
- Integración en pipelines de inferencia compatibles con OpenAI: mediante servidores como llama.cpp server o vLLM (con soporte GGUF), puede exponerse como endpoint para pruebas de aplicaciones conversacionales.
- Comparación de cuantizaciones: sirve como referencia Q5_K_M para medir degradación de calidad frente a otras cuantizaciones del mismo modelo upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q5_K_M ocupa 20,7 GB, por lo que la inferencia completa en GPU requiere al menos ~22-24 GB de VRAM (sin contar overhead de contexto).
- GPU recomendadas: RTX 3090/4090 (24 GB) para carga completa; A100 40/80 GB y H100 para despliegues con contexto largo o mayor throughput.
- GPU de consumo: cabe en RTX 3090 y RTX 4090 con contexto moderado; en GPUs de 16 GB o menos es necesario descargar capas a CPU (offloading) mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, servidores compatibles con la API de OpenAI que acepten GGUF; vLLM solo si su soporte GGUF cubre esta arquitectura (no confirmado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este espejo (Qwen3.6-27B Fable-Fusion 711, Q5_K_M) | ~26,9B | no disponible | GGUF | Apache-2.0 | Repo espejo, 0 descargas |
| Upstream DavidAU/Qwen3.6-27B-Fable-Fusion-711-...-MTP-GGUF | ~26,9B (mismo modelo) | no disponible | GGUF (varias cuantizaciones) | Apache-2.0 | Repo original del autor |
| Qwen3 original (familia oficial) | según variante | según variante | safetensors, GGUF | Apache-2.0 (mayoría de variantes) | Repos oficiales de Qwen |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial: no hay garantía de mantenimiento, soporte ni actualizaciones por parte de NTRanch.
- El modelo se declara "uncensored" y "heretic": cabe esperar que genere contenido que los modelos alineados rechazarían, con riesgos de seguridad, legales y reputacionales en producción.
- No hay documentación sobre sesgos, tasas de alucinación ni evaluación de calidad; se desconoce el impacto de la fusión y desalineación sobre el rendimiento real.
- La licencia Apache-2.0 se hereda de la declaración upstream, pero las modificaciones del autor original (fusión, desalineación) pueden plantear dudas sobre la procedencia de los datos de entrenamiento; conviene revisar el repo upstream antes de uso comercial.
- Idiomas, contexto y arquitectura no están documentados; no se debe asumir ningún valor por el nombre del modelo.
- El contenido devuelto por la búsqueda web asociada a este identificador no es pertinente ni fiable; no se ha utilizado como fuente técnica.
- El archivo tiene un hash sha256 publicado, lo que permite verificar integridad, pero no autenticidad ni seguridad del contenido más allá del escaneo declarado.

## Enlaces

- Repositorio espejo: https://huggingface.co/NTRanch/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Repositorio upstream: https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Modelo base declarado (según metadatos): https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-MTP
