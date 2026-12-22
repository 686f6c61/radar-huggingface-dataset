# OSMIA1/OPO-IA-Qwen4-35B-A3B

## Resumen

OPO-IA-Qwen4-35B-A3B es un re-upload del modelo Qwen/Qwen4-35B-A3B publicado por el usuario OSMIA1 en Hugging Face. Se trata de un modelo de lenguaje causal con codificador de visión, de tipo Mixture of Experts (MoE), que activa aproximadamente 3.000 millones de parámetros de un total de 35.000 millones, y que incorpora además unos 20.000 millones de parámetros de n-gram embeddings y 2.000 millones correspondientes al módulo de Multi-Token Prediction (MTP). El repositorio pesa 113,7 GB y sus pesos completos suman 56.823.261.843 parámetros según los metadatos del Hub.

El modelo está orientado a aplicaciones agénticas de largo horizonte y a escenarios de contexto extenso, con una ventana nativa de 1.048.576 tokens. Su arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), lo que reduce el coste de caché y acelera la inferencia en secuencias largas. La licencia Apache 2.0 y la compatibilidad con Transformers, vLLM, SGLang y TokenSpeed lo hacen relevante para despliegues autoalojados.

Este repositorio concreto no añade información propia más allá de la model card heredada del modelo original: no incluye datos sobre idiomas soportados ni resultados de benchmarks en texto, solo una imagen de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con capas MoE y n-gram embeddings |
| Parametros totales | 35B en el LM + 20B de n-gram embedding + 2B de MTP (56.823.261.843 según metadatos del Hub) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 40 capas con un layout de 10 bloques compuestos por 3 subcapas (Gated DeltaNet seguida de MoE) y 1 subcapa de Qwen Sparse Attention seguida de MoE. La dimensión oculta es 2048 y el vocabulario (token embedding y salida LM) es de 248.320 tokens con padding. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. El bloque MoE tiene 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. Incluye además un Gated Residual de 4 ramas con rango de cuello de botella 256 y n-gram embeddings de 10 millones de bigramas/trigramas en la capa 2.

El módulo MTP consta de 1 capa entrenada con múltiples pasos y fue actualizado el 7 de diciembre de 2026 para mejorar la velocidad de generación sin modificar los pesos principales. La model card indica que el modelo ha pasado por pre-entrenamiento y post-entrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. La innovación principal es la combinación de atención lineal y atención dispersa para reducir el footprint de caché y habilitar el contexto de 1M tokens, junto con los n-gram embeddings que mejoran la calidad sin coste adicional de cómputo ni memoria.

## Capacidades

- Generación de texto y razonamiento en modo causal, con niveles de esfuerzo de pensamiento ("thinking") diferenciados según la model card.
- Comprensión de imágenes: el pipeline declarado es image-text-to-text y el modelo incorpora un codificador de visión.
- Capacidades agénticas de largo horizonte: la model card destaca mejoras en tareas sostenidas de conocimiento y productividad.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Compatibilidad con tool calling y function calling a través de la API oficial de Qwen Cloud con herramientas integradas.
- Multilingüismo: no disponible en la información proporcionada.
- Decodificación especulativa mediante el módulo MTP de 1 capa.

## Casos de uso

- Agentes autónomos de largo horizonte: el modelo puede mantener tareas multi-paso durante sesiones extensas gracias a su ventana nativa de 1.048.576 tokens y a las mejoras declaradas en tareas de conocimiento sostenido.
- Atención al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y documentos de referencia sin truncar contexto.
- Generación de código en producción: la model card menciona mejoras en frontend, 3D y videojuegos; puede integrarse en pipelines de CI/CD con tool calling para tareas de revisión, generación y refactorización.
- Análisis de documentos largos con visión: el pipeline image-text-to-text permite procesar documentos escaneados o capturas junto con texto extenso en una sola pasada.
- Despliegue autoalojado de bajo coste: al activar solo 3B de parámetros de 35B, es viable servir el modelo con vLLM, SGLang o TokenSpeed en infraestructura propia con menor coste por token que un modelo denso equivalente.
- Asistente de conocimiento profesional: la model card menciona el benchmark Work360 para flujos industriales y profesionales, lo que sugiere uso en asistentes especializados de dominio.
- Evaluación y prototipado rápido: al estar en formato Transformers con licencia Apache 2.0, es adecuado para experimentación en investigación sin restricciones comerciales.

## Benchmarks y rendimiento

La model card original incluye una imagen de resultados de benchmarks (enlace en la sección de enlaces) que cita puntuaciones de Artificial Analysis, Mercor y benchmarks propios como Work360 y ChartoGraphy. Sin embargo, los valores numéricos no están disponibles en texto en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño, los pesos completos del repositorio ocupan 113,7 GB en safetensors; la cuantización a 8 bits o 4 bits reduciría sustancialmente el requisito, pero no se documentan formatos cuantizados oficiales.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (113,7 GB) sugiere que no cabe en GPU de consumo sin cuantización agresiva.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. También existe servicio gestionado en Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OPO-IA-Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face (re-upload) |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face (original) |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable es el modelo original Qwen/Qwen4-35B-A3B, del que este repositorio es un re-upload sin modificaciones declaradas. La model card menciona Qwen4-Max como el modelo insignia de la serie y Qwen3.8-Flash-Next como predecesor de la arquitectura Qwen4, pero no se proporcionan parámetros, contexto ni licencia de esos modelos en la información disponible.

## Limitaciones y advertencias

- Este repositorio es un re-upload de terceros (OSMIA1) del modelo Qwen/Qwen4-35B-A3B; no hay evidencia en la información proporcionada de que los pesos hayan sido modificados, pero conviene verificar la integridad frente al repositorio original.
- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones específicas de idioma.
- No se especifican los idiomas soportados, lo que impide confirmar cobertura multilingüe más allá de lo que indique el modelo original.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el re-upload no incluye garantías sobre el mantenimiento o la actualización de los pesos.
- El módulo MTP se actualizó en diciembre de 2026; la model card indica que los pesos principales no cambiaron, pero no se ofrecen métricas de verificación.
- El tamaño del repositorio (113,7 GB) y la ausencia de cuantizaciones oficiales dificultan el despliegue en hardware limitado.
- La información de benchmarks está solo en imagen; no se pueden verificar numéricamente los resultados desde el texto de la model card.
- La model card incluye un enlace a un servidor de Discord externo; no debe considerarse una fuente técnica fiable para decisiones de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Discord del autor del re-upload: https://discord.gg/hKrYsatX9X
