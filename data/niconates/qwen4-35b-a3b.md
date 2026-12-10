# niconates/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se distribuye en Hugging Face bajo el identificador `niconates/Qwen4-35B-A3B` y forma parte de la serie abierta Qwen4, construida sobre la misma arquitectura y técnicas de entrenamiento que el modelo insignia Qwen4-Max. El modelo está diseñado para cargas de trabajo agénticas de largo horizonte y despliegue local autoalojado, combinando una arquitectura híbrida de atención lineal y atención dispersa que reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas.

La arquitectura es un transformer con mezcla de expertos (MoE) de 256 expertos, de los cuales se activan 8 enrutados más 1 compartido. El modelo declara 35B de parámetros con 3B activados, a los que se suman 20B de embeddings n-gram y 2B del módulo de predicción multi-token (MTP); el recuento real de pesos en safetensors asciende a 56.823.261.843 parámetros. Incorpora un codificador de visión, lo que lo habilita para tareas image-text-to-text, y soporta una ventana de contexto nativa de 1.048.576 tokens.

Su relevancia actual radica en la combinación de contexto de un millón de tokens, eficiencia de inferencia por la atención híbrida y capacidades agénticas y multimodales, todo bajo licencia Apache 2.0, lo que facilita su adopción comercial y su integración en motores de servicio como vLLM, SGLang o TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos (MoE), híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con codificador de visión |
| Parametros totales | 56.823.261.843 (pesos en safetensors); el modelo declara 35B + 20B de embeddings n-gram + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de atención: 40 capas organizadas en un patrón de 10 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet (atención lineal) seguidas de 1 subcapa de Qwen Sparse Attention. La dimensión oculta es de 2048. Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256, dimensión de RoPE de 64 y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. El modelo incorpora además un mecanismo de residual con compuertas de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos para acelerar la generación. Los embeddings n-gram (10.000.000 de bigramas/trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria. El vocabulario de tokens y la salida LM son de 248.320 entradas (con padding).

El modelo ha pasado por etapas de preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La actualización del 7 de diciembre de 2026 modificó el módulo MTP para mejorar la velocidad de generación sin alterar los pesos principales, por lo que la calidad de salida no debería verse afectada.

## Capacidades

- Generación de texto y razonamiento de propósito general.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Capacidades agénticas de largo horizonte, con soporte para tareas sostenidas y de múltiples pasos.
- Programación y desarrollo de software, con especial énfasis en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Soporte de tool calling y function calling (integrado en la API oficial de Qwen Cloud con herramientas nativas).
- Modo de razonamiento con niveles de esfuerzo diferenciados (etiquetas think).
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Asistentes agénticos de largo horizonte: el modelo puede mantener tareas sostenidas durante muchas rondas gracias a su contexto nativo de 1.048.576 tokens y a su eficiencia de tokens, lo que reduce el número de interacciones necesarias para completar un flujo de trabajo.
- Desarrollo frontend y creativo: genera código de interfaces y componentes visuales, y su codificador de visión permite interpretar maquetas o capturas como entrada para iterar sobre el diseño.
- Modelado 3D y desarrollo de videojuegos: integrado con herramientas profesionales, puede asistir en la generación de scripts, lógica de juego y activos descritos en texto o imagen.
- Automatización de flujos de trabajo profesionales: con soporte de tool calling, puede orquestar llamadas a APIs y software de oficina en pipelines de automatización de procesos.
- Análisis de documentos extensos y multimodal: la ventana de un millón de tokens permite procesar manuales, informes o expedientes completos junto con imágenes asociadas en una sola pasada.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y puede combinar texto e imágenes del usuario (por ejemplo, capturas de error) para resolver incidencias.
- Despliegue local autoalojado: su diseño para inferencia eficiente y su licencia Apache 2.0 lo hacen adecuado para entornos con requisitos de privacidad que necesitan ejecutar el modelo en infraestructura propia con SGLang, vLLM o TokenSpeed.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y cita fuentes externas, pero no proporciona los valores numéricos en texto. Los benchmarks mencionados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con min_pixels de 4096×32×32). No se han publicado los valores numéricos de estos benchmarks en la información disponible, por lo que no se presentan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823.261.843 parámetros en safetensors, los pesos en precisión completa superan los 113 GB (tamaño del repo), por lo que la inferencia en FP16 requiere múltiples GPU. La cuantización reduciría el requisito, pero no se detallan tipos soportados.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño de pesos, se requiere un entorno multi-GPU para precisión completa; el despliegue en una sola GPU consumer no es viable sin cuantización agresiva.
- Cabe en GPU consumer: no disponible; improbable en precisión completa.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed. La model card recomienda SGLang, vLLM y TokenSpeed para cargas de producción y alto throughput.
- Latencia y throughput estimados: no disponibles. La arquitectura híbrida de atención lineal y dispersa reduce la huella de caché y acelera la inferencia en secuencias largas, y el módulo MTP actualizado mejora la velocidad de generación, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numéricos ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo de referencia estructural, el propio modelo se sitúa en la serie Qwen4 junto a Qwen4-Max (modelo insignia ultra-disperso para aplicaciones agénticas de largo horizonte) y Qwen3.8-Flash-Next (predecesor de la arquitectura Qwen4), pero no se detallan sus parámetros, contexto ni licencia en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; como modelo generativo de gran escala, es esperable, pero no se aportan evaluaciones específicas.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se detallan limitaciones por idioma ni la lista de idiomas soportados.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveats para producción: la model card advierte que la eficiencia de inferencia y el throughput varían significativamente entre frameworks y recomienda usar las versiones más recientes de SGLang, vLLM o TokenSpeed. El módulo MTP se actualizó el 7 de diciembre de 2026 sin cambiar los pesos principales, por lo que conviene verificar la versión del framework para aprovechar la mejora de velocidad.
- El repositorio indica 0 descargas y 0 likes en el momento de la consulta, y el autor del espacio de Hugging Face es `niconates`, no el equipo oficial de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/niconates/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
