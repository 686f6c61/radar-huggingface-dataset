# staccs/DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF es una cuantización GGUF de un solo archivo del modelo dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8, que a su vez es una versión "abliterated" (sin rechazos de seguridad) del DeepSeek-V4.1-Flash-1017 original de DeepSeek. El autor de esta ficha, staccs, se limita a recuantizar los pesos del modelo base utilizando una cuantización vectorial de 11 bits (VQ11) calibrada por activación sobre los expertos enrutados, junto con una mezcla de q4_K y fp8 para el esqueleto denso y las tablas Engram.

El modelo resultante ocupa 103,43 GB en un único archivo GGUF y conserva los 106.804.403.562 parámetros del modelo original, con una arquitectura MoE (mezcla de expertos) que incluye 557B parámetros en expertos enrutados. La innovación principal de esta versión es el uso de codebooks VQ de 11 bits (2048 entradas) con k-means ponderado por activación sobre 65.536 tokens de calibración, logrando 1,39 bits por peso en los expertos y una similitud coseno ponderada de 0,909 respecto al modelo fuente.

Este modelo es relevante para desarrolladores e investigadores que necesitan ejecutar localmente un modelo de gran tamaño con capacidades de razonamiento y generación de texto, pero con la particularidad de estar "abliterated" (sin mecanismos de rechazo), lo que lo hace adecuado para investigación sobre alineación, generación creativa sin restricciones y estudios de comportamiento de modelos. Sin embargo, su enorme tamaño (más de 100 GB) y la necesidad de archivos complementarios (torre de visión, drafter especulativo, tablas Engram) lo hacen inviable para hardware de consumo típico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) transformer, basada en DeepSeek-V4.1-Flash-1017 |
| Parámetros totales | 106.804.403.562 (106,8B) |
| Parámetros activos | 557B en expertos enrutados (dato de la model card; el total activo por token no está especificado) |
| Longitud de contexto | Hasta 65.536 tokens (según el comando de ejemplo con `-c 65536`); no se especifica el máximo oficial |
| Tipos de cuantización | VQ11 (11 bits) para expertos enrutados y compartidos; q4_K para esqueleto denso, embeddings y cabeza de salida; fp8 para engram_wkv |
| Idiomas soportados | Inglés (según el campo `language: en` de la model card); no se detallan otros |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo único de 103,43 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un transformer con arquitectura de mezcla de expertos (MoE) que cuenta con 106,8B parámetros totales, de los cuales 557B corresponden a expertos enrutados (la cifra parece indicar el total de parámetros en los expertos, no los activos por token). La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se utilizó RLHF o DPO en el modelo original. La versión "abliterated" de dealignai elimina los mecanismos de rechazo mediante técnicas de abliteración, que típicamente consisten en identificar y suprimir direcciones de activación asociadas a comportamientos de rechazo.

La innovación técnica de esta ficha concreta reside en la cuantización: los expertos enrutados se comprimen con cuantización vectorial (VQ) de 11 bits con codebooks de 2048 entradas, calibrada mediante k-means ponderado por activación sobre 65.536 tokens, alcanzando 1,39 bits por peso y una similitud coseno ponderada de 0,909. Los expertos compartidos usan lecore VQ11 con coseno 0,910. El esqueleto denso (atención, FFN de expertos compartidos, indexador, proyección MTP y cabeza de salida) se cuantiza a q4_K, mientras que el token embedding también usa q4_K y engram_wkv se mantiene en fp8. Las tablas Engram n-gram se usan sin modificar desde los shards originales de DeepSeek. El modelo incluye un drafter especulativo DSpark (5,05 MiB) para decodificación especulativa, aunque este drafter fue entrenado para otra abliteración (pqhaz) y puede tener una tasa de aceptación menor con estos pesos.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base DeepSeek-V4.1-Flash-1017.
- Capacidad de procesamiento de imágenes mediante la torre de visión complementaria (DeepSeek-V4.1-Flash.vision.gguf, 0,90 GiB), que debe descargarse por separado.
- Decodificación especulativa mediante el drafter DSpark, que acelera la inferencia aunque con posible menor tasa de aceptación al estar entrenado para otros pesos.
- Soporte de tool calling y function calling: no se menciona explícitamente en la model card, pero es una capacidad esperable en modelos DeepSeek de esta generación; no disponible como dato confirmado.
- Capacidades de agente y razonamiento multi-paso: no se detallan en la información proporcionada.
- Multilingüismo: la model card solo declara inglés (`language: en`); no se confirman otros idiomas.
- Modo "uncensored": el modelo ha sido abliterated, por lo que no aplica rechazos de seguridad típicos, lo que permite generar contenido que otros modelos bloquearían.
- Soporte de contexto largo: hasta 65.536 tokens según el ejemplo de despliegue, aunque no se especifica el máximo oficial.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con las del modelo original para analizar qué direcciones de activación se suprimieron durante la abliteración.
- Generación creativa sin restricciones: escritura de ficción, guiones o poesía que requieran temáticas sensibles o explícitas, donde los modelos convencionales aplican filtros; el contexto de 65k tokens permite mantener coherencia en textos largos.
- Análisis de documentos extensos con imágenes: gracias a la torre de visión y al contexto largo, puede procesar informes técnicos, papers o contratos con figuras y tablas, extrayendo información y resumiendo secciones.
- Evaluación de cuantizaciones: investigadores que estudien técnicas de compresión pueden usar este modelo como referencia para medir el impacto de VQ11 calibrada frente a otras cuantizaciones (q4_K, fp8) en tareas de generación y razonamiento.
- Desarrollo de pipelines de generación aumentada por recuperación (RAG) a gran escala: con 65k tokens de contexto y capacidad de procesar múltiples documentos, puede integrarse en sistemas que requieran responder preguntas sobre corpus extensos, aunque el despliegue requiere hardware de gama alta.
- Experimentación con decodificación especulativa: el drafter DSpark incluido permite probar técnicas de aceleración de inferencia en modelos MoE de gran tamaño, midiendo la tasa de aceptación y el speedup en distintos hardware.
- Fine-tuning y destilación: aunque el modelo es enorme, investigadores con acceso a clústeres pueden usarlo como profesor para destilar conocimiento en modelos más pequeños, aprovechando su licencia MIT para uso comercial.

## Benchmarks y rendimiento

La model card proporciona métricas de evaluación comparando la cuantización con el modelo fuente (dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8) sobre el conjunto de test WikiText-2:

| Métrica | Contexto 2k | Contexto 16k |
|---|---:|---:|
| Perplejidad | 2,817 | 2,936 |
| KL media vs fuente | 0,587 | 0,584 |
| KL mediana vs fuente | 0,047 | 0,093 |
| Acuerdo top-1 con fuente | 80,2% | 78,6% |
| Masa "junk" en ids reservados (media) | 2,10e-07 | 2,44e-07 |
| Masa "junk" en ids reservados (máx) | 7,66e-05 | 8,23e-05 |
| Masa de escape fuera del top-50 fuente | 0,0359 | 0,0316 |
| Jaccard del conjunto top-p 0,95 vs fuente | 0,681 | 0,627 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores miden la fidelidad de la cuantización respecto al modelo fuente, no la calidad absoluta del modelo en tareas.

## Requisitos de hardware

- VRAM/RAM estimada: mínimo 115 GiB para el archivo de pesos principal (96,32 GiB) según la model card; se necesita espacio adicional para las tablas Engram (~203 GB) y los sidecars (torre de visión 0,90 GiB, drafter 5,05 MiB, esqueleto denso 605,8 MiB), por lo que el requisito total supera los 300 GB de almacenamiento.
- GPU recomendadas: no se especifican en la información proporcionada; por el tamaño, se requieren GPUs de centro de datos con gran cantidad de VRAM (A100 80GB, H100 80GB) o configuraciones multi-GPU. No cabe en GPUs de consumo (RTX 4090 24GB, etc.) en su totalidad; sería necesario offloading a RAM del sistema o uso de memoria unificada en Apple Silicon de gama alta.
- Opciones de despliegue: llama.cpp (`llama-server` con `-hf`), y el launcher propietario `qwencoin` (uvx qwencoin run) que autoajusta RAM/VRAM y expone una API compatible con OpenAI `/v1`. También se menciona un plugin de chat en aichat.fyi.
- Latencia y throughput: no se proporcionan datos concretos. La decodificación especulativa con DSpark puede mejorar el throughput, pero no se cuantifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (DeepSeek-V4.1-Flash-1017 abliterated VQ11) | 106,8B totales (557B en expertos) | Hasta 65k | MIT | GGUF (103,43 GB) | Cuantización VQ11 calibrada, abliterated, requiere sidecars |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (original) | 106,8B totales | No disponible | No disponible | No disponible | Modelo base sin abliterar; licencia y formato no confirmados |
| dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 | 106,8B totales | No disponible | No disponible | FP8 | Versión abliterated en FP8, fuente de esta cuantización |
| Otras cuantizaciones del mismo modelo base (p. ej., lecore-vq10sh12) | 106,8B totales | No disponible | MIT (presumible) | GGUF | Cuantización anterior sin calibrar, mencionada en la model card |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~100B parámetros) en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo es "abliterated" y "uncensored": no aplica rechazos de seguridad, por lo que puede generar contenido dañino, ilegal o éticamente cuestionable. No es adecuado para aplicaciones de producción orientadas al público sin moderación externa.
- Riesgo de alucinación: como todo LLM, puede inventar información; la cuantización VQ11 introduce una pérdida adicional (perplejidad 2,817 frente al fuente, acuerdo top-1 del 80,2%) que puede aumentar ligeramente las alucinaciones.
- Limitaciones de idioma: solo se declara inglés; el rendimiento en castellano y otros idiomas no está garantizado y probablemente sea inferior.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el modelo base original de DeepSeek puede tener su propia licencia (no confirmada aquí); el autor de esta cuantización no otorga derechos sobre el modelo base más allá de lo que permita su licencia.
- Requisitos de hardware extremos: más de 300 GB de almacenamiento y al menos 115 GiB de RAM/VRAM para el archivo principal, más las tablas Engram (~203 GB), lo que limita su uso a clústeres o estaciones de trabajo de gama muy alta.
- Dependencia de archivos complementarios: sin la torre de visión, el drafter y las tablas Engram, el modelo no funciona completamente; las tablas Engram deben descargarse por separado desde el repositorio de DeepSeek.
- El drafter DSpark incluido fue entrenado para otra abliteración (pqhaz), por lo que la tasa de aceptación en decodificación especulativa puede ser menor con estos pesos.
- La model card no proporciona información sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; se desconoce el comportamiento del modelo en dominios sensibles.
- El uso de `qwencoin` como launcher propietario para autoajustar RAM/VRAM y exponer API puede introducir dependencias no auditadas; se recomienda usar llama.cpp directamente para mayor control.

## Enlaces

- [Hugging Face: staccs/DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF](https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF)
- [Modelo base (dealignai): DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8](https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8)
- [Modelo original: deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [Sidecars: staccs/ds41-sidecars](https://huggingface.co/staccs/ds41-sidecars)
- [Chat en navegador (aichat.fyi)](https://aichat.fyi/?model=staccs/DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF)
- [Plugin de chat (aichat.fyi/buzz)](https://aichat.fyi/buzz?model=staccs/DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF)
- [Script de ejecución (aichat.fyi/run.sh)](https://aichat.fyi/run.sh)
- [Cuantización anterior mencionada: lecore-vq10sh12](https://huggingface.co/staccs/DeepSeek-V4.1-Flash-101) (enlace incompleto en la model card)
