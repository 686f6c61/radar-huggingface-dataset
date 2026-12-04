# Syninresearch/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por Syninresearch bajo licencia Apache 2.0, construido sobre la arquitectura Qwen4 de la familia Qwen. Combina un transformer híbrido con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), junto con una capa de mezcla de expertos (MoE) de 256 expertos y embeddings de n-gramas de gran tamaño. El modelo declara 35B parámetros con 3B activos, más 20B de embeddings n-gram y 2B de MTP; el recuento real de safetensors asciende a 56.823.261.843 parámetros.

Su rasgo más destacable es la ventana de contexto nativa de 1.048.576 tokens, orientada a aplicaciones agénticas de horizonte largo y a cargas de trabajo con documentos o conversaciones muy extensas. La arquitectura híbrida reduce la huella de caché KV y acelera la inferencia en secuencias largas, lo que resulta relevante para despliegues autohospedados con vLLM, SGLang o TokenSpeed.

El modelo se distribuye en formato Transformers (safetensors) con un repositorio de 113,7 GB. La model card lo presenta como parte de la serie abierta Qwen4 y menciona compatibilidad con el servicio gestionado Qwen Cloud, aunque no se detallan los idiomas soportados ni se incluyen resultados numéricos de benchmarks en texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con encoder de visión; Gated DeltaNet + Qwen Sparse Attention + MoE |
| Parámetros totales | 56.823.261.843 (recuento real de safetensors); 35B declarados + 20B n-gram + 2B MTP |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas organizadas en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el vocabulario está acolchado a 248.320 tokens.

La capa MoE contiene 256 expertos con 8 enrutados más 1 compartido activados por token, y dimensión intermedia de experto de 512. Incorpora además un mecanismo de residual con compuerta de 4 ramas y rango de cuello de botella 256, embeddings de n-gramas (bigramas y trigramas en la capa 2) con 10.000.000 de entradas, y una capa MTP entrenada con múltiples pasos. La model card indica que el modelo pasó por preentrenamiento y postentrenamiento, pero no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de horizonte largo, con modo de pensamiento (etiquetas think) y niveles de esfuerzo diferenciados.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante encoder de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de múltiples pasos y tareas de larga duración (Terminal Bench, APEX-Agents, AutomationBench).
- Soporte de tool calling y function calling, con herramientas integradas en el servicio Qwen Cloud.
- Contexto extremadamente largo (1M tokens) para documentos, repositorios y conversaciones extensas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un árbol de código extenso y responder preguntas de arquitectura o refactorización sin trocear el contenido.
- Agentes autónomos de larga duración: adecuado para flujos que requieren decenas de pasos con tool calling, como automatización de tareas de Terminal Bench o pipelines de CI/CD.
- Asistencia en desarrollo frontend y 3D: la model card destaca mejoras en entregables visuales y creativos, útil para generar componentes, escenas o prototipos con herramientas profesionales.
- Atención al cliente multirretorno: la ventana de 1M tokens permite mantener historiales completos y documentación de producto en el mismo contexto, reduciendo pérdida de información entre turnos.
- Procesamiento de documentación técnica y legal: ingesta de contratos, manuales o normativa extensa con preguntas de detalle y resumen estructurado.
- Automatización de flujos de trabajo profesionales (Work360): tareas de conocimiento sostenidas en industrias como finanzas, legal o ingeniería, donde el modelo actúa como asistente de trabajo.
- Análisis de imágenes en contexto documental: al ser image-text-to-text, puede extraer información de capturas, diagramas o gráficos combinados con texto largo.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en texto. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 56,8B parámetros reales, en FP16 requeriría aproximadamente 114 GB, en FP8 unos 57 GB y en cuantizaciones de 4 bits alrededor de 29 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar H100, A100 80GB o múltiples RTX 4090 para FP16.
- ¿Cabe en GPU de consumo? En cuantización de 4 bits podría caber en una RTX 4090 de 24 GB solo si se aplican técnicas agresivas; no confirmado.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput: no disponibles; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificables de modelos comparables en la información proporcionada. La model card menciona Qwen4-Max como modelo insignia de la misma familia, pero sin cifras comparativas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B reales (3B activos) | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos de mitigación específicos.
- Idiomas soportados no declarados; el rendimiento multilingüe no está verificado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del servicio Qwen Cloud si se usa la API gestionada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-04); no hay evidencia de validación comunitaria.
- El recuento real de parámetros (56,8B) difiere del declarado en la model card (35B + 20B n-gram + 2B MTP), lo que afecta a los requisitos de memoria.
- Los benchmarks solo están disponibles como imagen, sin cifras textuales verificables.
- No se especifican tipos de cuantización oficiales ni recetas de despliegue validadas.

## Enlaces

- Hugging Face: https://huggingface.co/Syninresearch/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook SGLang Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
