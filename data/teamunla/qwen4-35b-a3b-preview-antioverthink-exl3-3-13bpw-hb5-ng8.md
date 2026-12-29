# TeamUNLa/Qwen4-35B-A3B-Preview-AntiOverthink-exl3-3.13bpw-hb5-ng8

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado en el marco de la serie Qwen4 (Alibaba Qwen). Usa una arquitectura híbrida que combina capas de Gated DeltaNet (atención lineal) con capas de Qwen Sparse Attention, e intercala bloques de mezcla de expertos (MoE) con 256 expertos, de los que se activan 8 enrutados más 1 compartido. El modelo declara 35 000 millones de parámetros totales con 3000 millones activos, a los que se suman 20 000 millones de parámetros de embeddings n-gram y 2000 millones del módulo de predicción multi-token (MTP).

La relevancia principal reside en su ventana de contexto nativa de 1 048 576 tokens: la combinación de atención lineal y atención dispersa reduce el coste de caché KV y acelera la inferencia en secuencias largas, lo que lo orienta a cargas de trabajo agénticas de largo horizonte. Adicionalmente, el diseño incluye embeddings n-gram (bigramas y trigramas en la capa 2) para mejorar la calidad sin incrementar el coste de cómputo, y un presupuesto de atención dispersa de 2048 tokens.

La ficha corresponde a una cuantización comunitaria publicada por TeamUNLa: `Qwen4-35B-A3B-Preview-AntiOverthink-exl3-3.13bpw-hb5-ng8`, en formato EXL3 (ExLlamaV3) a 3,13 bits por peso, derivada de los pesos de post-entrenamiento en formato Transformers del modelo base. El repositorio ocupa 37,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 10 bloques de 3 × (Gated DeltaNet → MoE) + 1 × (Qwen Sparse Attention → MoE) |
| Parametros totales | 35B en el LM (3B activos) + 20B de embeddings n-gram + 2B de MTP; el repositorio cuantizado ocupa 37,2 GB |
| Parametros activos | 3B (MoE con 256 expertos: 8 enrutados + 1 compartido, dimensión intermedia de experto 512) |
| Longitud de contexto | 1 048 576 tokens nativos |
| Tipos de cuantizacion | EXL3 a 3,13 bits por peso (esta variante); el modelo base se publica en safetensors sin cuantizar |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (repositorio cuantizado); safetensors y Transformers para el modelo base |

## Arquitectura y entrenamiento

El layout oculto son 40 capas organizadas en 10 bloques repetidos, cada uno con tres pares Gated DeltaNet → MoE seguidos de un par Qwen Sparse Attention → MoE. La dimensión oculta es 2048; Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128). El presupuesto de atención dispersa es de 512 bloques o 2048 tokens. La salida y el vocabulario están acolchados a 248 320 tokens, y hay embeddings n-gram de 10 000 000 bigramas/trigramas en la capa 2, además de una residual con 4 ramas y rango de cuello de botella 256.

El modelo tiene una etapa de pre-entrenamiento y otra de post-entrenamiento; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni los procedimientos concretos de alineación (RLHF, DPO u otros), por lo que estos datos deben considerarse no disponibles. El módulo MTP es de 1 capa, entrenado en varios pasos, y se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin modificar los pesos principales. La cuantización EXL3 a 3,13 bpw de TeamUNLa no es la referencia oficial de Qwen y su efecto sobre la calidad no está cuantificado.

## Capacidades

- Generación de texto conversacional multi-turno con ventana nativa de más de un millón de tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, con codificador de visión), orientado a entregables visuales y creativos.
- Generación de código, desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, según la model card del modelo base.
- Capacidades agénticas de largo horizonte: tareas sostenidas con múltiples pasos e interacción con herramientas.
- Tarea de razonamiento con niveles de esfuerzo de pensamiento diferenciados; la model card menciona que el razonamiento es más conciso en todos los niveles y que los niveles están mejor separados.
- Modo de escritura/razonamiento controlable mediante etiquetas think (la model card del derivado indica "AntiOverthink" en el nombre, sin documentar el procedimiento aplicado).
- Compatibilidad de endpoints y despliegue con Transformers, vLLM, SGLang y TokenSpeed.
- Soporte multilingüe: no disponible (no declarado en la model card).

## Casos de uso

- Análisis de repositorios completos y documentación técnica: la ventana de 1 048 576 tokens permite ingerir una base de código extensa y hacer preguntas cruzadas sin fragmentar el contexto, algo que con ventanas de 128K obligaría a resumen y recuperación.
- Agentes de desarrollo frontend: el modelo base está entrenado para entregables visuales y de código, y su contexto largo permite iterar sobre componentes y hojas de estilo manteniendo el historial de cambios completo.
- Automatización de flujos de trabajo profesionales de largo horizonte: tareas que requieren decenas de pasos y consultas a herramientas, donde la arquitectura de atención lineal reduce el coste de caché de las conversaciones largas acumuladas.
- Asistente sobre bases de conocimiento internas: cargar manuales, actas e informes de hasta un millón de tokens y responder con citas; el presupuesto de atención dispersa de 2048 tokens limita el coste por paso.
- Atención al cliente con historial extenso: conversaciones multi-turno muy largas con memoria de caso, ideal para escalados donde el cliente arrastra múltiples interacciones previas.
- Revisión documental multimodal: extracción de información de planos, capturas o diagramas mediante el codificador de visión junto con texto técnico asociado.
- Evaluación comparativa local de modelos cuantizados: el EXL3 a 3,13 bpw reduce el tamaño del peso respecto al safetensors de referencia, y permite experimentar con el modelo en hardware de consumo antes de decidir un despliegue en servidor.

## Benchmarks y rendimiento

La model card del modelo base incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están en texto y no se han podido extraer de la información disponible. No hay datos de benchmarks para esta cuantización EXL3 de TeamUNLa.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio cuantizado EXL3 a 3,13 bits por peso ocupa 37,2 GB; como orientación, la carga completa en GPU exige al menos 40–48 GB de VRAM si se quiere mantener el contexto corto. No se ha verificado la asignación exacta de bytes por tensor en los archivos.
- Con esa huella, el modelo entra en GPU de clase profesional A100 80 GB, H100 80 GB o H200, y en GPU de gama alta de un solo dispositivo de 48 GB o más.
- En GPU de consumo es probable que requiera dos RTX 4090 (24 GB cada una) o una RTX 5090 (32 GB) solo si la carga real de pesos queda por debajo de la VRAM disponible; el tamaño de 37,2 GB del repositorio supera los 24 GB de una RTX 4090, por lo que un solo dispositivo no es suficiente salvo cuantización adicional o descarga parcial a RAM.
- La ventana de 1 048 576 tokens implica un coste de caché KV sustancial incluso con atención lineal y dispersa; no hay mediciones publicadas de KV por token para esta cuantización.
- Motores recomendados por la model card del base: SGLang, vLLM y TokenSpeed para alto rendimiento, y Transformers para integración básica. Para EXL3 se requiere un runtime compatible con ExLlamaV3/ExLlamaV2-Lite o el soporte EXL3 del ecosistema llama.cpp/vLLM según versión, dato no confirmado en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base oficial) | 35B totales, 3B activos (+20B n-gram, +2B MTP) | 1 048 576 tokens | Benchmarks publicados en imagen, valores no extraíbles | Apache 2.0 (según esta ficha) | Repositorio oficial de Qwen (referenciado en la model card) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Referencia a blog oficial de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Mencionado como generación anterior en la model card |
| Este derivado (TeamUNLa, EXL3 3,13 bpw) | Mismo modelo base, cuantizado a 3,13 bpw | Hasta 1 048 576 tokens (heredado del base) | Sin mediciones; riesgo de degradación por cuantización | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |

No se dispone de cifras verificables de modelos comparables de la misma categoría (MoE de ~35B con activación de ~3B) en la información proporcionada, por lo que la tabla se limita a las variantes y referencias citadas en la model card.

## Limitaciones y advertencias

- Cuantización agresiva: 3,13 bits por peso con EXL3 puede degradar la calidad respecto al safetensors de referencia; no hay evaluación publicada del impacto en calidad, ni en razonamiento, ni en las tareas agénticas que el modelo base reivindica.
- Procedencia comunitaria: el derivado no pertenece a la organización Qwen; la model card original remite a Qwen Cloud para la versión gestionada, lo que sugiere que las garantías de calidad y mantenimiento no aplican a este repositorio.
- El nombre sugiere un ajuste "AntiOverthink", pero la model card no documenta el procedimiento, los datos ni el efecto esperado; debe tratarse como una modificación no verificada del comportamiento de razonamiento.
- Riesgo de alucinación: es inherente a los modelos generativos, y no se han publicado tasas de alucinación ni evaluaciones de fidelidad para esta cuantización.
- Idiomas: no se declara la lista de idiomas soportados, por lo que el rendimiento en castellano no está garantizado ni medido.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base oficial de Qwen4-35B-A3B, ya que la ficha procede del repositorio derivado y no del autor original.
- Módulo MTP: la model card del base indica que se actualizó para acelerar la generación; el impacto de esta actualización sobre los pesos cuantizados EXL3 de este repositorio no está verificado.
- Ventana de contexto efectiva: aunque se anuncia un contexto nativo de 1 048 576 tokens, no hay pruebas publicadas de recuperación ("needle in a haystack") para esta variante cuantizada, y la atención dispersa con presupuesto de 2048 tokens puede afectar la precisión de la recuperación en posiciones lejanas.
- Repositorio con 0 descargas y 0 likes en el momento del análisis: sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-Preview-AntiOverthink-exl3-3.13bpw-hb5-ng8
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado Qwen4-35B-A3B): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (URL truncada en la información disponible)
- Benchmarks de referencia (imagen): https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
