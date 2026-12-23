# potatoHF/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es una cuantización en formato GGUF del modelo Qwen3.5-9B, publicada por el usuario potatoHF a partir de los pesos originales de Qwen (Alibaba). El modelo base es un modelo causal multimodal de 9B parámetros con codificador de visión, entrenado con fusión temprana de tokens multimodales, arquitectura híbrida de Gated DeltaNet y atención dispersa, y una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000. Esta publicación concreta ofrece los pesos cuantizados para inferencia local con llama.cpp y derivados, generados con la metodología Unsloth Dynamic 2.0.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de última generación en hardware de consumo, algo impensable con los pesos originales en precisión completa (8.953.803.264 parámetros, 147,8 GB de repositorio). Al estar bajo licencia Apache 2.0 y soportar 201 idiomas y dialectos según la documentación del modelo base, es una opción atractiva para despliegues en local, prototipado rápido y entornos con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention, con MTP (multi-token prediction) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No disponible (no se indica que sea MoE en la información proporcionada) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | GGUF (metodología Unsloth Dynamic 2.0); niveles concretos no disponibles |
| Idiomas soportados | 201 idiomas y dialectos (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo derivado); pesos originales en safetensors/Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida poco convencional: un layout de 8 bloques compuestos por 3 capas de Gated DeltaNet (atención lineal, 32 cabezas para V y 16 para QK, dimensión de cabeza 128) seguidas de 1 capa de Gated Attention (16 cabezas Q, 4 KV, dimensión 256, RoPE de 64 dimensiones). La dimensión oculta es 4096, con 32 capas totales, FFN de dimensión intermedia 12288 y embeddings de 248.320 tokens (padded). Incluye MTP entrenado con múltiples pasos, lo que habilita decodificación especulativa.

El entrenamiento combina pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales, lo que según la documentación del modelo base logra paridad con Qwen3 en razonamiento, código y agentes, y supera a Qwen3-VL en comprensión visual. Se menciona escalado de RL en entornos de millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto a texto solo. No se detallan el número exacto de tokens de entrenamiento ni la composición del dataset en la información disponible.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas.
- Comprensión visual (pipeline image-text-to-text): el modelo acepta imágenes y texto como entrada.
- Soporte de tool calling / function calling (implícito en el enfoque agéntico de la familia Qwen3.5).
- Razonamiento agéntico multi-paso y orquestación de herramientas.
- Capacidades multilingües amplias: 201 idiomas y dialectos.
- Modo de razonamiento extendido (etiquetas think) según la familia Qwen3.5.
- Decodificación especulativa mediante MTP.
- Contexto largo: 262K nativo, extensible a más de 1M tokens.

## Casos de uso

- **Atención al cliente automatizada**: con 262K tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar información.
- **Análisis de documentos e imágenes**: al ser image-text-to-text, permite extraer información de capturas, formularios o gráficos combinados con texto, útil en back-office y validación documental.
- **Generación de código en producción**: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias con acceso a herramientas.
- **Agentes autónomos multi-paso**: el entrenamiento con RL en entornos de agentes y el soporte de MTP lo hacen adecuado para flujos que requieren planificación y ejecución de varias acciones.
- **Despliegue en local con privacidad**: al estar en GGUF y bajo Apache 2.0, se puede ejecutar en estaciones de trabajo sin enviar datos a la nube, cumpliendo requisitos de soberanía del dato.
- **Asistentes multilingües**: con 201 idiomas, es viable en productos con audiencias internacionales sin modelos específicos por idioma.
- **Prototipado rápido con llama.cpp/Ollama**: la cuantización GGUF permite iterar en portátiles o GPUs de consumo antes de escalar a producción.

## Benchmarks y rendimiento

La model card del modelo base incluye una tabla comparativa (GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507, Qwen3.5-9B y Qwen3.5-4B) en categorías de Knowledge & STEM, pero los valores numéricos no están disponibles en la información proporcionada (la tabla aparece truncada). No se han publicado resultados de benchmarks completos en la información disponible para esta cuantización GGUF concreta.

## Requisitos de hardware

- **VRAM estimada**: no disponible para niveles concretos de cuantización; como referencia, un modelo de 9B en GGUF suele requerir entre 6 y 18 GB según el nivel (Q4 a Q8), pero no se confirma en la información.
- **GPU recomendadas**: no disponible explícitamente; por tamaño, cabría en RTX 4090 (24 GB) en cuantizaciones medias-altas y en A100/H100 sin problemas.
- **Consumer GPU**: previsiblemente sí en GPUs de 8-24 GB según cuantización, aunque no se detalla.
- **Opciones de despliegue**: llama.cpp, Ollama, y potencialmente vLLM/SGLang/KTransformers para los pesos originales en Transformers (mencionados en la model card del base).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B (base) | 9B | 262K (ext. 1M) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4B | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada más allá de la tabla truncada de la model card.

## Limitaciones y advertencias

- **Riesgo de alucinación**: como todo LLM, puede generar contenido plausible pero incorrecto; no se documentan mitigaciones específicas en esta ficha.
- **Sesgos**: no se detallan sesgos conocidos en la información disponible; el entrenamiento multilingüe amplio puede introducir sesgos culturales variables.
- **Cuantización GGUF**: la cuantización introduce pérdida de precisión respecto a los pesos originales; el impacto exacto por nivel no está documentado aquí.
- **Licencia Apache 2.0**: permisiva para uso comercial, pero conviene verificar el LICENSE enlazado del modelo base.
- **Repositorio con 0 descargas y 0 likes**: publicación reciente (creada el 2026-12-23) sin validación comunitaria; se recomienda verificar integridad de los archivos antes de producción.
- **Idiomas**: aunque se declaran 201, no hay evaluación específica por idioma en la información disponible.
- **Contexto extensible a 1M**: la extensión más allá de 262K puede degradar la calidad; no se documentan métricas de rendimiento en contextos largos.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/potatoHF/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Guía de Unsloth para Qwen3.5: https://unsloth.ai/docs/models/qwen3.5
- Guía de fine-tuning: https://unsloth.ai/docs/models/qwen3.5/fine-tune
- Documentación Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Qwen Chat: https://chat.qwen.ai
