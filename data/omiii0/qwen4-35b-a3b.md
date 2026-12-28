# Omiii0/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión y arquitectura de mezcla de expertos (MoE) perteneciente a la serie abierta Qwen4, publicada en el repositorio de Hugging Face `Omiii0/Qwen4-35B-A3B`. La model card lo describe como parte de la familia Qwen4, cuya arquitectura combina atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) para reducir el coste de inferencia en secuencias largas.

El modelo declara 35.000 millones de parámetros totales con 3.000 millones activos por token, más 20.000 millones en embeddings n-gram y 2.000 millones adicionales en un módulo de predicción multi-token (MTP). Su contexto nativo alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de ventana ultra-larga orientados a tareas agénticas de largo horizonte.

Es relevante por su propuesta de eficiencia: menos parámetros activos que un modelo denso equivalente, presupuesto de atención dispersa limitado a 2048 tokens por consulta y un módulo MTP para acelerar la decodificación. La licencia Apache 2.0 y la compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed facilitan su despliegue autoalojado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE; layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), 40 capas |
| Parámetros totales | 35B en el LM + 20B de embeddings n-gram + 2B de MTP (metadatos del Hub: 56.823.261.843) |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); repo de 113,7 GB |
| Dimensión oculta | 2048 |
| Cabezas de atención dispersa | 16 para Q, 2 para KV; dimensión de cabeza 256; RoPE 64 |
| Presupuesto de atención dispersa | 512 bloques o 2048 tokens |
| MoE | 256 expertos, 8 enrutados + 1 compartido activos; dimensión intermedia de experto 512 |
| Embeddings n-gram | 10.000.000 (bigramas/trigramas en la capa 2) |
| MTP | 1 capa, entrenada con múltiples pasos |
| Pipeline declarado | image-text-to-text (visión + texto) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido en el que tres de cada cuatro bloques usan Gated DeltaNet, un mecanismo de atención lineal con 32 cabezas para V y 16 para QK y dimensión de cabeza de 128, y el cuarto bloque usa Qwen Sparse Attention. Esta última incorpora un indexador con estructura MQA (4 cabezas de consulta y 1 cabeza de clave compartida, dimensión 128) que selecciona un presupuesto de 512 bloques o 2048 tokens, lo que reduce el coste de caché frente a una atención densa completa sobre ventanas de un millón de tokens. A esto se suma un módulo de residuo con puerta de 4 ramas y rango de cuello de botella 256, además de embeddings n-gram (bigramas y trigramas) inyectados en la capa 2, que según la model card mejoran la calidad sin coste adicional de cómputo ni de memoria de acelerador.

El entrenamiento declarado abarca fases de preentrenamiento y postentrenamiento, e incluye un módulo MTP de una capa entrenado con múltiples pasos para acelerar la generación. La actualización del 7 de diciembre de 2026 modificó únicamente el módulo MTP para mejorar la velocidad, manteniendo sin cambios los pesos principales. No se detalla en la información proporcionada el volumen de tokens de entrenamiento, la composición del dataset ni el uso concreto de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con niveles de esfuerzo de razonamiento que la model card describe como mejor separados entre sí.
- Procesamiento de imágenes y texto (pipeline `image-text-to-text`): el modelo incorpora un codificador de visión.
- Capacidades agénticas de largo horizonte: tareas sostenidas de varios pasos y flujos de trabajo profesionales.
- Generación de código, incluyendo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades multilingües: no se especifican los idiomas soportados en la información disponible.
- Eficiencia de tokens: menos rondas de interacción y razonamiento más conciso para completar tareas.
- Compatibilidad con tool calling y function calling a través de los frameworks de servicio (la model card menciona herramientas integradas en la versión de API gestionada).
- Decodificación acelerada mediante el módulo MTP.

## Casos de uso

- Atención al cliente automatizada: el contexto nativo de 1.048.576 tokens permite mantener conversaciones multi-turno o consultar documentación extensa sin trocear, con 3B de parámetros activos para reducir el coste por token.
- Agentes autónomos de tareas largas: la arquitectura está orientada explícitamente a flujos agénticos de largo horizonte, de modo que puede encadenar pasos de planificación, ejecución y verificación sobre repositorios o herramientas externas.
- Generación de código asistida en producción: el soporte declarado de tool calling y la compatibilidad con SGLang, vLLM y TokenSpeed permiten integrarlo en pipelines de CI/CD para revisión, generación de parches y documentación técnica.
- Análisis de documentos extensos y multimodales: al combinar codificador de visión y contexto de un millón de tokens, resulta adecuado para extraer información de informes, manuales o capturas de pantalla en una sola pasada.
- Desarrollo de interfaces y prototipado 3D: la model card destaca mejoras en entregables visuales (frontend, modelado 3D, videojuegos), por lo que puede usarse como asistente de generación de código de interfaz y activos.
- Servicio autoalojado con perfil de coste controlado: con 3B de parámetros activos y cuantización disponible en el ecosistema de inferencia, encaja en entornos on-premise que no pueden asumir un modelo denso de 35B por token generado.
- Investigación sobre arquitecturas híbridas de atención: el modelo sirve como referencia para estudiar el rendimiento de Gated DeltaNet combinado con atención dispersa y embeddings n-gram en tareas de contexto ultra-largo.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) y cita como fuentes Artificial Analysis, el leaderboard de Mercor y benchmarks propios, pero no transcribe cifras numéricas en el texto disponible. Los benchmarks mencionados en las notas al pie son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy.

No se han publicado resultados numéricos de benchmarks en la información proporcionada, por lo que no se incluye tabla comparativa de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Como referencia, el repositorio de pesos ocupa 113,7 GB en precisión completa; con 35B de parámetros del LM más el módulo MTP y los embeddings n-gram, la inferencia en BF16 requeriría del orden de 70-80 GB solo de pesos del LM si se cargan todos los parámetros no activos, y las cuantizaciones de 4-8 bits reducirían esta cifra de forma sustancial. No hay datos oficiales en la información proporcionada.
- GPUs recomendadas: la model card no especifica modelos de GPU concretos. Los parámetros activos (3B) y la atención lineal reducen el cómputo por token, pero el conjunto de pesos debe residir en memoria o repartirse entre dispositivos.
- Cabeza en GPU de consumo: no confirmado en la información disponible; el tamaño total de pesos sugiere que no cabría en una única GPU de consumo sin cuantización agresiva y reparto de capas.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. La compatibilidad explicitada no incluye llama.cpp u Ollama, aunque podrían existir conversiones comunitarias no documentadas.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes para un rendimiento óptimo.

## Comparativa con modelos similares

| Modelo | Parámetros (total / activos) | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Arquitectura híbrida Gated DeltaNet + atención dispersa |
| Qwen4-Max | No disponible | No disponible | No disponible | Flagship de la serie Qwen4 citado en la model card, descrito como ultra-disperso |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Versión previa mencionada en la model card como antecedente comunitario |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No se dispone de especificaciones de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo; no hay sección de sesgos en la información proporcionada.
- Riesgo de alucinación: no se documenta ninguna evaluación específica ni política de mitigación en la información disponible.
- Idiomas soportados no especificados: no se puede confirmar el alcance multilingüe ni la calidad por idioma.
- El contexto nativo de 1.048.576 tokens depende de la atención dispersa con presupuesto de 2048 tokens; el rendimiento efectivo en posiciones muy largas puede degradarse y no se aporta evaluación oficial al respecto.
- Los embeddings n-gram son un componente adicional de 20B de parámetros: conviene revisar su gestión de memoria en despliegues con cuantización parcial.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos, sin cláusulas de uso adicionales declaradas en la información disponible.
- El repositorio proviene de una cuenta de usuario (`Omiii0`), no de la organización oficial de Qwen: las descargas y likes son cero y el modelo se creó el 28 de diciembre de 2026. Debe verificarse la autenticidad y procedencia de los pesos antes de usarlos en producción.
- La model card recomienda frameworks actualizados porque la eficiencia cambia mucho entre versiones; fijar versiones antiguas puede degradar throughput o compatibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Omiii0/Qwen4-35B-A3B
- Modelo en Qwen Cloud (API gestionada): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Receta de despliegue de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Resultados de benchmarks (imagen): https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
