# tfyvby/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado bajo el identificador `tfyvby/Qwen4-35B-A3B` en Hugging Face. Según la model card, forma parte de la serie abierta Qwen4 y está construido sobre la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE). El modelo declara 35B de parámetros con 3B activos, más 20B en embeddings n-gram y 2B en un módulo de predicción multi-token (MTP), lo que explica que el recuento real de safetensors ascienda a 56.823.261.843 parámetros.

El modelo está orientado a tareas agénticas de largo horizonte, generación de código, desarrollo frontend, modelado 3D y flujos de trabajo profesionales, con una ventana de contexto nativa de 1.048.576 tokens. La arquitectura incorpora embeddings n-gram (bigramas y trigramas en la capa 2) para mejorar la calidad sin coste computacional adicional, y un diseño de atención híbrida que reduce la huella de caché en secuencias largas.

La relevancia actual del modelo radica en su propuesta de eficiencia: pese a su tamaño nominal, solo activa 3B de parámetros por token, lo que lo hace apto para despliegue autoalojado en infraestructura moderada. La licencia Apache 2.0 facilita su adopción comercial. No obstante, la información pública disponible es limitada: no se han publicado resultados numéricos de benchmarks en la información proporcionada, y el repositorio no registra descargas ni interacciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Gated DeltaNet (atención lineal), Qwen Sparse Attention, MoE y embeddings n-gram |
| Parámetros totales | 56.823.261.843 (según safetensors); 35B declarados en la model card |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo emplea un layout híbrido de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es de 2048. Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones, un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida (dimensión 128) y un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. El modelo incorpora además un embedding de tokens de 248.320 (con padding), un embedding n-gram de 10.000.000 de bigramas y trigramas en la capa 2, y un mecanismo de residual con compuerta de 4 ramas y rango de cuello de botella 256. El módulo MTP consta de 1 capa entrenada con múltiples pasos y se actualizó el 2026/12/07 para mejorar la velocidad de generación sin alterar los pesos principales.

La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa más allá del MTP mencionado.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), gracias al codificador de visión.
- Generación de código, con especial énfasis en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución de tareas sostenidas y multi-paso.
- Soporte de tool calling y function calling, según la orientación del modelo a flujos agénticos.
- Razonamiento multi-paso con modos de esfuerzo diferenciados y thinking más conciso.
- Capacidades multilingües: no disponibles en detalle, aunque la serie Qwen suele cubrir múltiples idiomas.
- Modo de pensamiento (thinking mode) con etiquetas think, según la mención a niveles de esfuerzo.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más breve por ronda.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, lo que permite mantener historiales completos de cliente sin truncamiento.
- Generación de código en producción: su soporte de tool calling y su orientación a desarrollo frontend permiten integrarlo en pipelines de CI/CD para generar, revisar y corregir código con contexto de repositorio extenso.
- Agentes autónomos de larga duración: la arquitectura híbrida y el contexto nativo de un millón de tokens lo hacen adecuado para tareas que requieren mantener estado durante horas o días, como investigación documental o automatización de flujos de trabajo.
- Análisis de documentos extensos con imágenes: al combinar codificador de visión y contexto largo, puede procesar informes, planos o capturas junto con texto para extraer información estructurada.
- Desarrollo de videojuegos y modelado 3D: la model card destaca su rendimiento en entregables visuales y creativos con software profesional, útil para generar scripts, descripciones de escenas o código de shaders.
- Asistente de conocimiento profesional: con su enfoque en flujos de trabajo industriales y profesionales (benchmark Work360), puede emplearse para tareas de soporte a analistas, consultores o ingenieros.
- Procesamiento de imágenes y texto en pipelines multimodales: adecuado para clasificación, descripción o extracción de datos de imágenes combinadas con instrucciones textuales.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card incluye una imagen con resultados (Qwen4-35B-A3B Benchmark Results) y menciona evaluaciones como Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero no se proporcionan los valores numéricos en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823.261.843 parámetros en safetensors y un repositorio de 113,7 GB, la inferencia en precisión completa requiere múltiples GPUs de alta capacidad; en cuantizaciones de 4 bits podría reducirse notablemente, aunque no se especifican formatos soportados.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repositorio, se necesitan GPUs con memoria agregada elevada (por ejemplo, varias A100 o H100) para pesos sin cuantizar.
- ¿Cabe en GPU consumer? No disponible. Con 3B de parámetros activos, el coste computacional por token es bajo, pero el peso total de los 56,8B parámetros exige cuantización agresiva para caber en una RTX 4090 (24 GB) o similar.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. También se menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles. La model card afirma mejoras de velocidad con la actualización del módulo MTP, pero sin cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de razonamiento largo.
- Limitaciones de contexto o idioma: se declara contexto nativo de 1.048.576 tokens, pero no se especifican idiomas soportados ni calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los componentes de terceros y de los frameworks de despliegue.
- Caveats para producción: el repositorio no registra descargas ni interacciones, y la información pública es escasa; se recomienda validar el modelo en el caso de uso concreto antes de desplegarlo. La model card menciona que la eficiencia y el throughput varían significativamente entre frameworks, por lo que se recomienda usar las versiones más recientes de SGLang, vLLM o TokenSpeed.
- El módulo MTP se actualizó para mejorar la velocidad de generación; los pesos principales no cambiaron, pero conviene verificar la versión del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/tfyvby/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
