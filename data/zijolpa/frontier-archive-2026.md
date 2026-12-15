# Zijolpa/frontier-archive-2026

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión de tipo MoE (Mixture of Experts) muy disperso, publicado por Zijolpa en el repositorio `Zijolpa/frontier-archive-2026` bajo licencia Apache 2.0. Según la model card, forma parte de la serie abierta Qwen4 y se presenta como la versión de 35 000 millones de parámetros totales con 3 000 millones activos, orientada a inferencia eficiente en despliegues locales y autoalojados. La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una ventana de contexto nativa de 1 048 576 tokens, lo que lo sitúa en la categoría de modelos de contexto largo para tareas agénticas de largo horizonte.

El modelo incluye un módulo de predicción multi-token (MTP) de 1 capa y 2 000 millones de parámetros, además de 20 000 millones de parámetros en incrustaciones n-gram, que la model card describe como una mejora de calidad sin coste adicional de cómputo ni memoria. Su pipeline declarado es `image-text-to-text`, por lo que admite entradas de imagen y texto. La relevancia actual radica en su relación entre parámetros activos (3B) y contexto (1M tokens), que permite desplegarlo en hardware modesto sin renunciar a ventanas de contexto muy grandes.

No obstante, conviene señalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y que la model card contiene referencias a servicios y productos (Qwen Cloud, Qwen4-Max, Qwen3.8-Flash-Next) que no se pueden verificar con la información disponible. Los resultados de búsqueda web obtenidos no guardan relación con el modelo (tratan sobre fabricantes de depósitos de agua), por lo que no aportan datos adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con MoE y Gated Residual |
| Parámetros totales | 35B (más 20B de incrustaciones n-gram y 2B de MTP) |
| Parámetros activos | 3B |
| Longitud de contexto | 1 048 576 tokens (nativa) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Transformers (safetensors presumiblemente; no confirmado explícitamente) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con codificador de visión, organizado en 40 capas con un patrón de disposición `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`. La dimensión oculta es 2048 y el vocabulario de tokens es 248 320 (con padding). El bloque de atención lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK, con dimensión de cabeza 128. La atención dispersa Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64, un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), y un presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos, con 8 expertos enrutados más 1 compartido activados, y dimensión intermedia de experto 512. El Gated Residual tiene 4 ramas y rango de cuello de botella 256.

El entrenamiento se divide en preentrenamiento y postentrenamiento, según la model card, pero no se especifican el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la combinación de atención lineal y dispersa para reducir la huella de caché y acelerar la inferencia en secuencias largas, junto con las incrustaciones n-gram (10 000 000 de bigramas/trigramas en la capa 2) que mejoran la calidad sin coste adicional. El módulo MTP de 1 capa se entrenó con múltiples pasos y se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación, sin cambiar los pesos principales.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 1 048 576 tokens).
- Capacidades de visión: el pipeline es `image-text-to-text`, con codificador de visión incluido.
- Soporte de tool calling y function calling (la model card menciona herramientas integradas en el servicio Qwen Cloud).
- Capacidades agénticas de largo horizonte: la model card destaca tareas de "long-horizon agentic" y flujos de trabajo profesionales.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso, con niveles de esfuerzo mejor separados.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Modo de razonamiento ("thinking"): la model card menciona niveles de esfuerzo y concisión del razonamiento, pero no se detalla el mecanismo.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1 048 576 tokens, lo que permite mantener el historial completo de un cliente sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y tareas de refactorización, con la ventaja de solo activar 3B parámetros por token.
- Desarrollo frontend y creativo: la model card destaca rendimiento en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, por lo que es adecuado para asistentes de diseño y prototipado.
- Agentes autónomos de largo horizonte: tareas que requieren múltiples pasos y sesiones prolongadas, como investigación documental o automatización de flujos de trabajo administrativos, aprovechando el contexto de 1M tokens y la eficiencia de caché.
- Análisis de documentos extensos con imagen: al ser `image-text-to-text`, puede procesar informes con gráficos, capturas o diagramas junto con texto largo, útil en auditoría y análisis financiero.
- Despliegue local y autoalojado: con 3B parámetros activos y arquitectura de atención lineal, es candidato para entornos con GPU de gama media, sirviendo como asistente personal o backend de aplicaciones internas.
- Procesamiento de código y documentación técnica a gran escala: la ventana de 1M tokens permite analizar repositorios completos o manuales extensos en una sola pasada.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y menciona los siguientes conjuntos: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. Sin embargo, los valores numéricos no están disponibles en el texto proporcionado, ya que solo aparecen en la imagen enlazada. Por tanto:

No se han publicado resultados de benchmarks en la información disponible (los valores están en una imagen no accesible en el texto).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 35B parámetros totales, en FP16 requeriría aproximadamente 70 GB; en cuantización de 8 bits, unos 35 GB; en 4 bits, unos 18-20 GB. Estas cifras son estimaciones basadas en el tamaño, no datos oficiales.
- GPU recomendadas: no disponible. Por el tamaño, cabría en A100 80GB, H100 80GB o configuraciones multi-GPU. En consumer GPU, solo con cuantización agresiva (4 bits) podría caber en RTX 4090 (24 GB) o similar.
- Opciones de despliegue: la model card menciona compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card afirma que la eficiencia y el throughput varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numéricos ni de especificaciones de modelos comparables en la información proporcionada. La model card menciona Qwen4-Max (modelo insignia de la serie) y Qwen3.8-Flash-Next, pero sin datos comparativos. Por tanto:

No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; como todo modelo de lenguaje, existe riesgo, pero no se documenta.
- Limitaciones de contexto o idioma: el contexto es de 1 048 576 tokens, pero no se especifican idiomas soportados ni limitaciones por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de incluir aviso de licencia y atribución.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, y la model card contiene referencias a servicios externos (Qwen Cloud, qwen.ai) que no se pueden verificar. La fecha de creación (2026-12-15) y el nombre del autor (Zijolpa) sugieren que podría no ser un repositorio oficial de Qwen; se recomienda verificar la procedencia antes de usar en producción.
- El módulo MTP se actualizó el 2026-12-07; la model card afirma que los pesos principales no cambian, pero conviene validar la versión descargada.
- No se especifican tipos de cuantización soportados ni formatos de pesos más allá de Transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zijolpa/frontier-archive-2026
- Qwen Cloud (mencionado en la model card): https://www.qwencloud.com
- Qwen4-35B-A3B Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang (enlace truncado en la model card): https://docs.sglang.io/cookb
- Artificial Analysis (fuente de benchmarks citada): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
