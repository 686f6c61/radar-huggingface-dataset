# OrbitLabsCo/Qwen3.8-27B

## Resumen
Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado en el repositorio de Hugging Face OrbitLabsCo/Qwen3.8-27B bajo licencia Apache 2.0. Según la model card, se presenta como la generación más capaz de la familia Qwen de modelos abiertos, construida sobre la base arquitectónica de Qwen3.5 y orientada a tareas de programación, trabajo profesional, investigación y tareas agénticas de largo horizonte. Es un modelo denso de 27.000 millones de parámetros, con 64 capas, dimensión oculta de 5120 y un vocabulario de 248.320 tokens.

La arquitectura combina capas de atención lineal Gated DeltaNet con capas de Gated Attention en un patrón repetido 16 veces, e incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos. La longitud de contexto nativa es de 262.144 tokens, extensible hasta 1.000.000. El modelo soporta comprensión nativa de imágenes y vídeos, control flexible del modo de razonamiento (etiquetas think activadas por defecto, desactivables por petición, con parámetros `reasoning_effort` y `preserve_thinking`) y está pensado para integrarse en harnesses y herramientas de desarrollo habituales.

Su relevancia radica en ofrecer capacidades de nivel frontera en un formato denso de 27B, desplegable en infraestructura propia, con contexto muy largo y soporte multimodal nativo, lo que lo hace adecuado para agentes autónomos y flujos de trabajo complejos sin depender de APIs gestionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido de Gated DeltaNet (atención lineal) y Gated Attention, patrón 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato Hugging Face Transformers (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

Datos adicionales de arquitectura: dimensión oculta 5120; 64 capas; token embedding y LM output de 248.320 (padded); Gated DeltaNet con 48 cabezas lineales para V y 16 para QK, dimensión de cabeza 128; Gated Attention con 24 cabezas para Q y 4 para KV, dimensión de cabeza 256, dimensión de RoPE 64; FFN con dimensión intermedia 17.408; MTP entrenado con múltiples pasos.

## Arquitectura y entrenamiento
El modelo es un transformer causal híbrido que alterna bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques de Gated Attention clásica en una proporción de 3 a 1, repetida 16 veces a lo largo de 64 capas. Esta combinación busca reducir el coste computacional y de memoria de la atención a contextos muy largos (hasta 1M de tokens) manteniendo la calidad de recuperación de la atención completa. Incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos, una técnica que permite decodificación especulativa nativa y mejora el throughput de generación. El codificador de visión es nativo, no un adaptador externo, lo que habilita comprensión de imágenes y vídeos de hasta una hora de duración según la model card.

El entrenamiento pasa por fases de pre-entrenamiento y post-entrenamiento. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineación específicas. Sí se menciona que el modelo se construye sobre la base arquitectónica de Qwen3.5 y que Qwen3.8 introduce mejoras en programación, trabajo profesional, investigación y tareas agénticas de largo horizonte, con mejor planificación autónoma y manejo de retroalimentación del entorno.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento flexible: etiquetas think activadas por defecto, desactivables por petición, con control de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento histórico mediante `preserve_thinking`.
- Programación y tareas de terminal agénticas (la model card cita Terminal Bench 2.1 Terminus).
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Ejecución agéntica autónoma: planificación, manejo de retroalimentación del entorno y completado de tareas de múltiples pasos.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no se detalla explícitamente en la model card, aunque se menciona compatibilidad con herramientas y herramientas integradas en la versión gestionada.

## Casos de uso
- Agentes de programación autónomos: el modelo puede operar en entornos de terminal y editores, planificar cambios de código y reaccionar a la salida de comandos gracias a su entrenamiento en tareas agénticas de terminal y su contexto de 262K tokens.
- Análisis de documentación técnica y diagramas: con su codificador de visión nativo, puede extraer información de diagramas STEM, planos y documentos escaneados en flujos de investigación o ingeniería.
- Procesamiento de vídeo de larga duración: la comprensión de vídeos de hasta una hora permite resumir reuniones, analizar grabaciones de vigilancia o extraer eventos de material audiovisual extenso.
- Asistentes de investigación con contexto masivo: la ventana extensible a 1M tokens permite cargar corpus completos de papers o bases de código y hacer preguntas sobre ellos sin fragmentación.
- Automatización de tareas profesionales multi-paso: elaboración de informes, análisis financiero o revisión de contratos donde el modelo debe mantener coherencia a lo largo de muchos turnos y con razonamiento intermedio.
- Integración en pipelines de CI/CD y herramientas de desarrollo: su compatibilidad con Transformers, vLLM, SGLang y TokenSpeed facilita el despliegue en infraestructura existente para revisión de código, generación de tests o triaje de incidencias.
- Atención al cliente técnica con multimodalidad: puede gestionar conversaciones multi-turno con capturas de pantalla o vídeos de errores, manteniendo contexto largo entre interacciones.

## Benchmarks y rendimiento
La model card incluye una tabla comparativa con las columnas Qwen3.8-27B, Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, organizada por categorías (Coding, con Terminal Bench 2.1 Terminus como primera métrica visible). Sin embargo, los valores numéricos de las celdas no están presentes en la información proporcionada, por lo que no es posible reproducir los resultados.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo denso de 27B, en FP16/BF16 se requerirían aproximadamente 54 GB de pesos más KV cache; en cuantización de 8 bits, alrededor de 27 GB; en 4 bits, alrededor de 14-16 GB. Estas cifras son estimaciones genéricas por tamaño, no datos publicados del modelo.
- GPU recomendadas: no especificadas en la model card. Por tamaño, cabría esperar despliegue en A100 80GB, H100 80GB o H200 para FP16 con contexto largo; en consumer, RTX 4090 (24 GB) solo con cuantización agresiva y contexto reducido.
- Cabe en consumer GPU: previsiblemente en RTX 4090/5090 con cuantización de 4 bits, aunque no hay confirmación oficial.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed (citados explícitamente en la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
La model card incluye una tabla comparativa con los siguientes modelos, aunque sin valores numéricos visibles:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B | 27B denso | 262K nativo, hasta 1M | Apache 2.0 | Multimodal nativo, MTP, modo think flexible |
| Qwen3.6-27B | No disponible | No disponible | No disponible | Generación anterior de la familia |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | Variante Plus de la familia |
| Muse Glimmer-30B | 30B (según nombre) | No disponible | No disponible | Comparativa en la model card |
| Opus4.6 Max | No disponible | No disponible | No disponible | Comparativa en la model card |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta explícitamente; como todo LLM, es un riesgo a mitigar en producción.
- Limitaciones de contexto o idioma: el contexto nativo es de 262.144 tokens; la extensión a 1M puede degradar la calidad y aumentar el coste de memoria. Los idiomas soportados no están listados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías.
- Caveats para producción: el repositorio aparece con 0 descargas y 0 likes y un tamaño de repo de 0.0 GB en los metadatos de Hugging Face, lo que sugiere que los pesos pueden no estar subidos o que el repositorio es reciente/incompleto; conviene verificarlo antes de usarlo. La versión gestionada en Qwen Cloud con contexto de 1M por defecto y herramientas integradas está marcada como "coming soon". No se detallan técnicas de alineación ni composición del dataset de entrenamiento, lo que limita la evaluación de riesgos.

## Enlaces
- Hugging Face: https://huggingface.co/OrbitLabsCo/Qwen3.8-27B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Qwen3.8-27B Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
