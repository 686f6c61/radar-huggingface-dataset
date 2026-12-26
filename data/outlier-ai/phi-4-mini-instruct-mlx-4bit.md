# Outlier-Ai/Phi-4-mini-instruct-MLX-4bit

## Resumen

Phi-4-mini-instruct-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo microsoft/Phi-4-mini-instruct, publicada por Outlier-Ai para su ejecución local en ordenadores con Apple Silicon (M1 a M4) usando la librería mlx-lm. El objetivo es ofrecer un modelo pequeño de chat, con capacidad de function calling, ejecutable íntegramente en local sin conexión a la nube, apto para MacBook Air, MacBook Pro, Mac mini y Mac Studio.

La ficha original del autor indica que esta conversión no se distribuye dentro de la app Outlier y que las cifras de la model card proceden de experimentos internos, no de tests de release. El modelo hereda la licencia MIT y la información de microsoft/Phi-4-mini-instruct. La relevancia actual radica en la disponibilidad de un LLM de instrucciones multilingüe (inglés, alemán, francés, español, italiano, portugués, neerlandés y polaco) empaquetado en 4 bits para inferencia en Metal, con un tamaño de repositorio de 2,2 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Phi-3 (tag `phi3`), según los metadatos del repositorio; no se detalla si es densa o MoE |
| Parametros totales | No disponible (el recuento de parámetros del repositorio figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Inglés, alemán, francés, español, italiano, portugués, neerlandés y polaco |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizado para MLX) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura en detalle. Los metadatos etiquetan el modelo como `phi3`, lo que indica que la conversión de Outlier-Ai parte de la implementación de Phi-3 en mlx-lm, y el pipeline es text-generation con librería mlx. Se trata de una conversión cuantizada de microsoft/Phi-4-mini-instruct: Outlier-Ai no reentrena el modelo, sino que transforma los pesos originales a una representación de 4 bits compatible con MLX.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni sobre innovaciones técnicas del modelo base. La model card de Outlier-Ai indica explícitamente que las cifras que incluye proceden de experimentos internos y no de pruebas de release. Tampoco se documenta el método de cuantización (por ejemplo, si se aplica group-wise o con corrección de pesos).

## Capacidades

- Generación de texto y conversación multi-turno en modo chat (etiquetas de plantilla de Phi-3).
- Soporte de function calling y tool use, indicado en las etiquetas del repositorio.
- Capacidades multilingües en ocho idiomas: inglés, alemán, francés, español, italiano, portugués, neerlandés y polaco.
- Ejecución local sin nube ("no-cloud", "offline", "on-device", "private-ai"), orientada a privacidad.
- Inferencia optimizada para Apple Silicon mediante Metal y MLX.
- Modelo pequeño (`small-llm`) pensado para edge-ai y despliegue en dispositivos personales.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido ("thinking mode").

## Casos de uso

- Asistente de chat local en macOS: el modelo puede cargarse con mlx-lm y ejecutarse completamente en memoria unificada del Mac, sin envío de datos a servidores externos, lo que encaja con casos sensibles en privacidad.
- Automatización de tareas en un MacBook Air o Mac mini: con un repositorio de 2,2 GB en 4 bits, cabe en portátiles con 16 GB de RAM unificada como un modelo de uso diario para resúmenes, redacción y preguntas cortas.
- Integración de function calling en aplicaciones de escritorio: las etiquetas del modelo incluyen tool-use y function-calling, lo que permite conectar el modelo con herramientas locales (calendario, ficheros, APIs internas) en una app tipo agente.
- Atención al cliente o soporte interno offline: al soportar ocho idiomas, puede gestionar consultas en inglés, español, francés, alemán, italiano, portugués, neerlandés y polaco sin salida a internet.
- Generación de borradores y corrección de textos en un editor propio: uso como modelo de autocompletado o reescritura local en pipelines de edición que exijan privacidad y baja latencia en hardware de Apple.
- Prototipado rápido de aplicaciones de IA en entornos de desarrollo macOS: carga directa con `python -m mlx_lm.generate`, útil para validar prompts, plantillas de chat y flujos de tool calling antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de Outlier-Ai no aporta cifras de MMLU, HumanEval, GSM8K ni de otras evaluaciones, y remite a la ficha original de microsoft/Phi-4-mini-instruct para los datos del modelo base.

## Requisitos de hardware

- Ámbito de ejecución: Apple Silicon (series M1, M2, M3 y M4), mediante MLX y Metal; no está destinado a GPUs NVIDIA ni a CPUs genéricas.
- Tamaño del repositorio: 2,2 GB, lo que da una referencia orientativa del espacio en disco ocupado por los pesos en 4 bits. La VRAM/RAM exacta en inferencia no está disponible en la documentación.
- Equipos sugeridos por las etiquetas del modelo: MacBook Air, MacBook Pro, Mac mini y Mac Studio.
- El modelo puede funcionar en equipos con memoria unificada moderada (los portátiles Apple Silicon habituales de 16 GB suelen ser suficientes para un modelo de este tamaño en 4 bits, aunque no se aportan cifras concretas de memoria de inferencia).
- Opciones de despliegue: mlx-lm (librería oficial de Apple) y la app Outlier de terceros. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formatos / plataformas | Licencia | Notas |
|---|---|---|---|---|---|
| Outlier-Ai/Phi-4-mini-instruct-MLX-4bit | No disponible | No disponible | MLX 4-bit, Apple Silicon | MIT | Conversión cuantizada del Phi-4-mini-instruct; 8 idiomas |
| microsoft/Phi-4-mini-instruct | No disponible en la información | No disponible | safetensors, base del anterior | MIT | Modelo base original; el repositorio no porta su ficha extendida |
| Outlier-Ai/Outlier-Nano-4B-MLX-4bit | 4B (por nombre) | No disponible | MLX 4-bit | No disponible en la información | Distribuido dentro de la app Outlier, según la model card |
| Outlier-Ai/Outlier-Lite-9B-MLX-4bit | 9B (por nombre) | No disponible | MLX 4-bit | No disponible en la información | Distribuido dentro de la app Outlier, según la model card |

La comparación es limitada: no se dispone de datos de benchmarks ni de longitud de contexto de ninguna de las alternativas, por lo que la decisión entre ellas debe basarse en tamaño (la conversión de Phi-4-mini es la más pequeña de las listadas) y en el hecho de que esta ficha corresponde a una conversión publicada por la comunidad, no a un modelo entrenado por Outlier-Ai.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo de lenguaje pequeño, puede generar contenido incorrecto o inventado; la información disponible no aporta evaluaciones de fiabilidad.
- Sesgos: no se documenta ningún análisis de sesgos ni de seguridad del modelo base ni de la cuantización.
- Pérdida de calidad por cuantización: el modelo es una conversión a 4 bits y el autor no publica métricas de degradación respecto al original.
- Las cifras de la model card proceden de experimentos internos según el propio autor ("not our release tests"); no deben tratarse como benchmarks fiables.
- El recuento de parámetros del repositorio está marcado como no verificado, por lo que no debe inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- Licencia MIT: permite uso comercial siempre que se conserve el aviso de copyright y la licencia; no obstante, deben revisarse también las condiciones de la model card del modelo base.
- Limitación de plataforma: la conversión está en formato MLX y depende de Apple Silicon y Metal; no es portable directamente a entornos CUDA o CPU sin re-convertir.
- No se documenta la longitud de contexto efectiva, por lo que no se recomienda asumir ventanas largas en producción.
- La model card incluye contenido promocional de la app Outlier y enlaces comerciales que conviene tratar como información ajena al modelo.
- Los requisitos de dependencias (`mlx-lm`) implican Python y macOS reciente; no se documenta soporte en Linux o Windows.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Phi-4-mini-instruct-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- App Outlier: https://outlier.host/
- Datos de benchmarks de la app Outlier: https://outlier.host/data/
- Conversión relacionada Outlier-Nano-4B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Conversión relacionada Outlier-Lite-9B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Conversión relacionada Outlier-Quick-26B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Conversión relacionada Outlier-Core-27B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
