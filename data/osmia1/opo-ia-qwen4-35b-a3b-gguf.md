# OSMIA1/OPO-IA-Qwen4-35B-A3B-GGUF

## Resumen

OPO-IA-Qwen4-35B-A3B-GGUF es una recreación en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario OSMIA1 a partir de la versión cuantizada de Unsloth (unsloth/Qwen4-35B-A3B-GGUF). Se trata de un modelo causal multimodal (lenguaje y visión) basado en la arquitectura Qwen4, un diseño híbrido que combina atención lineal y atención dispersa, con un MoE de 256 expertos y una ventana de contexto nativa de 1.000.000 de tokens. El modelo activa solo 3.000 millones de parámetros por token, lo que lo hace adecuado para inferencia local eficiente.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de la familia Qwen4 con capacidades de agente de largo alcance, codificación y procesamiento de imagen y texto, usando cuantizaciones GGUF dinámicas de Unsloth. El repositorio ocupa 744,4 GB e incluye múltiples variantes de cuantización, y cuenta con 4.166 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention (atención dispersa) + MoE |
| Parametros totales | 35B (más 20B de n-gram embedding y 2B de MTP; 56.376.690.560 parámetros según metadatos del Hub) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.000.000 tokens (nativa) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1; se menciona 3-bit como opción ejecutable en 18 GB de RAM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4, que combina bloques de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) con bloques de Qwen Sparse Attention (16 cabezas Q y 2 KV, dimensión 256, RoPE de 64, indexador MQA con 4 cabezas de consulta y 1 clave compartida, presupuesto de 512 bloques o 2048 tokens). El layout de 40 capas se organiza como 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. La dimensión oculta es 2048 y el embedding de tokens tiene 248.320 entradas (con padding).

Una innovación destacable es el uso de n-gram embeddings (10.000.000 de bigramas/trigramas en la capa 2), que mejora la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador. Además, el modelo incorpora MTP (Multi-Token Prediction) opcional para decodificación especulativa y un mecanismo de "Engram" que descarga a SSD para reducir el uso de RAM/VRAM. El entrenamiento incluye pre-entrenamiento y post-entrenamiento, aunque no se detallan el número de tokens ni la composición del dataset en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking mode) y niveles de esfuerzo configurables.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de visión integrado.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades de agente de largo alcance (long-horizon agentic), con soporte para tareas sostenidas de múltiples pasos.
- Tool calling y function calling (implícito en el diseño para agentes).
- Capacidades multilingües: no se especifican los idiomas soportados.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso en todos los niveles de esfuerzo.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.000.000 de tokens, lo que permite mantener historiales largos y referencias a interacciones previas sin truncamiento.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir código, incluyendo frontend y herramientas de desarrollo.
- Agentes autónomos de largo alcance: adecuado para tareas que requieren múltiples pasos y contexto extenso, como investigación automatizada, gestión de incidencias o flujos de trabajo de conocimiento.
- Análisis de documentos e imágenes: al ser un modelo image-text-to-text, puede procesar capturas de pantalla, diagramas o documentos escaneados junto con texto para extraer información y responder preguntas.
- Asistente de desarrollo de videojuegos y 3D: el modelo está optimizado para entregables visuales y creativos, por lo que puede asistir en la generación de código para motores de juego y herramientas de modelado.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF dinámicas y al offload de Engram a SSD, puede ejecutarse en equipos con 18 GB de RAM en cuantización de 3 bits, lo que facilita prototipado y uso privado sin depender de la nube.
- Procesamiento de secuencias largas: con 1.000.000 de tokens de contexto y atención lineal/dispersa, es adecuado para análisis de repositorios completos, libros o registros de conversaciones extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El modelo activa 3B parámetros por token, pero los pesos completos (35B más 20B de n-gram embedding y 2B de MTP) condicionan la memoria. En cuantización de 3 bits se menciona que puede ejecutarse con 18 GB de RAM gracias al offload de Engram a SSD.
- GPU recomendadas: no disponible. Por el tamaño del repositorio (744,4 GB) y las cuantizaciones GGUF, se orienta a GPUs de gama alta (A100, H100) o a estaciones con suficiente RAM y SSD para el offload.
- Cabe en GPU de consumo: sí, en cuantizaciones bajas (3 bits) con 18 GB de RAM, según la documentación de Unsloth, aunque no se especifica el modelo de GPU concreto.
- Opciones de despliegue: llama.cpp, Unsloth Desktop, y compatibilidad con endpoints (tag endpoints_compatible). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Se menciona MTP opcional para acelerar la inferencia mediante decodificación especulativa.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Se puede señalar que el modelo base es Qwen/Qwen4-35B-A3B y que esta versión es una recreación GGUF de la cuantización de Unsloth (unsloth/Qwen4-35B-A3B-GGUF), pero no se ofrecen métricas comparativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo generativo, existe riesgo inherente de alucinación, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: el contexto es de 1.000.000 de tokens, pero no se especifican los idiomas soportados ni posibles limitaciones por idioma.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución y sin restricciones copyleft. No obstante, al ser una recreación de un modelo base, deben respetarse las condiciones del modelo original Qwen/Qwen4-35B-A3B.
- Caveats para producción: el repositorio ocupa 744,4 GB, lo que implica requisitos de almacenamiento considerables. La ejecución en local requiere gestionar el offload de Engram a SSD y, en cuantizaciones bajas, puede haber pérdida de precisión. No se han publicado benchmarks que validen el rendimiento de esta recreación concreta frente al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4-35B-A3B (Unsloth): https://unsloth.ai/docs/models/qwen4
- Documentación de GGUF dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP (decodificación especulativa): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord del autor: https://discord.gg/hKrYsatX9X
