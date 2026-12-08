# Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit

## Resumen

Qwen2.5-Coder-14B-Instruct-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen2.5-Coder-14B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. La conversión la publica Outlier-Ai, un equipo que distribuye una aplicación macOS para ejecutar modelos de lenguaje de forma local en chips Apple Silicon. El objetivo de esta versión es hacer que un modelo de código de 14.770 millones de parámetros quepa y funcione con fluidez en Macs con memoria unificada, sin depender de la nube ni de claves de API.

El modelo base es un transformer decoder-only especializado en generación y completado de código, con soporte de conversación multi-turno, tool calling y razonamiento sobre código. Esta conversión mantiene la licencia Apache 2.0 del modelo original y solo modifica el formato en disco: pesos safetensors cuantizados a 4 bits con tamaño de grupo 64 y cuantización simétrica, tokenizer y plantilla de chat. El repositorio ocupa 8,3 GB.

Es relevante para desarrolladores que trabajan en entornos macOS y necesitan un asistente de código privado, sin conexión y sin coste por token, con capacidades multilingües (15 idiomas declarados) y soporte de function calling para integrarlo en flujos de agentes locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado a 4 bits en formato MLX |
| Parametros totales | 14.770.033.664 (14,77 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-14B-Instruct soporta contexto largo, pero esta conversion no declara un valor explicito) |
| Tipos de cuantizacion | MLX 4-bit, group size 64, simetrica |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 4-bit), con config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-Coder-14B-Instruct: un transformer decoder-only denso de aproximadamente 14,77 mil millones de parámetros, entrenado por el equipo Qwen de Alibaba sobre datos de código y texto. Esta publicación concreta no entrena el modelo: es una conversión de pesos que aplica cuantización de 4 bits con tamaño de grupo 64 y esquema simétrico, generando shards safetensors compatibles con `mlx-lm` 0.31.x. Se preservan el tokenizer y la plantilla de chat del modelo original.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni las fases de RLHF o DPO del modelo base. Tampoco se documentan innovaciones técnicas propias de esta conversión más allá del formato MLX y la cuantización. Para los detalles de entrenamiento del modelo original conviene consultar la model card de Qwen/Qwen2.5-Coder-14B-Instruct.

## Capacidades

- Generación y completado de código en múltiples lenguajes de programación.
- Conversación multi-turno orientada a tareas de programación (chat template incluida).
- Razonamiento sobre código: refactorización, depuración y explicación de fragmentos.
- Tool calling y function calling, según los tags del repositorio (`function-calling`, `tool-use`).
- Soporte de agentes y razonamiento multi-paso (tags `instruct` y capacidades del modelo base).
- Capacidades multilingües en 15 idiomas declarados, incluido el español.
- Ejecución local sin conexión en Apple Silicon (tags `offline`, `no-cloud`, `on-device`, `private`).
- Compatibilidad con `mlx-lm` para generación mediante CLI y API de Python.

## Casos de uso

- Asistente de código local en macOS: el modelo se ejecuta con `mlx-lm` o mediante la app Outlier en un Mac con chip M1-M4, permitiendo autocompletado y chat de programación sin enviar código a servidores externos, lo que encaja en entornos con requisitos de privacidad.
- Refactorización y revisión de código: se le pueden pasar fragmentos y pedir mejoras de legibilidad o detección de bugs, como ilustra el ejemplo de la model card ("Refactor this for readability and flag one bug").
- Generación de consultas SQL: el ejemplo de la model card pide una consulta que devuelva los 10 usuarios con mayor valor de compra en 90 días, un caso típico de asistencia a analistas de datos.
- Integración en pipelines de agentes locales: gracias al soporte de tool calling y function calling, puede orquestar llamadas a herramientas dentro de flujos de automatización que corren íntegramente en la máquina del usuario.
- Educación y prototipado: estudiantes e investigadores pueden experimentar con un modelo de código de 14B sin coste de API, con la Wi-Fi apagada y sin límites de uso.
- Desarrollo en entornos sin conectividad o restringidos: escenarios de campo, auditorías o entornos air-gapped donde no se permite salida a Internet.
- Soporte multilingüe de programación: atención a desarrolladores que trabajan en español, chino, francés, portugués, alemán, etc., aprovechando los 15 idiomas declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `outlier.host/benchmarks` para cifras de MMLU, HumanEval y tokens por segundo en Macs de la serie M, pero no incluye los valores en el texto proporcionado, por lo que no se reproducen aquí.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 8,3 GB, por lo que se necesita al menos esa cantidad de memoria unificada libre, más overhead de inferencia; en la práctica conviene disponer de 12-16 GB o más.
- Plataforma: exclusivamente Apple Silicon (M1, M2, M3, M4), según los tags `apple-silicon`, `mac`, `metal`, `m1`-`m4`.
- GPU recomendadas: chips Apple Silicon con memoria unificada suficiente; los tags mencionan MacBook Air, MacBook Pro, Mac mini y Mac Studio. No aplica a GPU NVIDIA o AMD en esta conversión.
- ¿Cabe en GPU de consumo? Sí, en el sentido de que está pensado para equipos de consumo Apple; no es compatible con GPUs de consumo tradicionales (RTX 4090, etc.) en este formato.
- Opciones de despliegue: `mlx-lm` (CLI y Python), app Outlier para macOS (cask vía Homebrew), y cualquier herramienta compatible con MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite a la página de benchmarks de Outlier.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-14B-Instruct-MLX-4bit (este) | 14,77 mil millones | No disponible | MLX 4-bit safetensors | Apache 2.0 | Hugging Face, app Outlier |
| Qwen2.5-Coder-7B-Instruct-MLX-4bit (Outlier) | ~7 mil millones | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-32B-Instruct-MLX-4bit (Outlier) | ~32 mil millones | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-14B-Instruct (original) | 14,77 mil millones | Contexto largo (consultar model card original) | safetensors BF16 | Apache 2.0 | Hugging Face |

La comparación directa de rendimiento entre estas variantes no está disponible en la información proporcionada. La elección entre las versiones de 7B, 14B y 32B depende del presupuesto de memoria del equipo: la de 7B es más ligera, la de 14B ofrece mayor capacidad con un tamaño de repo de 8,3 GB, y la de 32B requiere más memoria unificada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al ser una conversión del modelo base, hereda los sesgos de Qwen2.5-Coder-14B-Instruct.
- Alucinación: como todo modelo generativo de código, puede producir APIs inexistentes, fragmentos que no compilan o explicaciones incorrectas; requiere revisión humana en producción.
- Contexto e idioma: la longitud de contexto no está declarada en esta conversión; aunque se listan 15 idiomas, la calidad puede variar y el foco principal del modelo base es código en inglés y chino.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base para cualquier restricción adicional.
- Plataforma: solo funciona en Apple Silicon con MLX; no es desplegable en servidores con GPU NVIDIA/AMD ni en herramientas como vLLM, llama.cpp u Ollama.
- Cuantización: la precisión a 4 bits puede degradar ligeramente la calidad frente al modelo original en BF16, especialmente en tareas de razonamiento complejo o contextos muy largos.
- Estado del repositorio: la model card indica que esta conversión no se distribuye en la app Outlier y que las cifras mencionadas provienen de experimentos internos, no de tests de release; conviene validar el rendimiento en el caso de uso concreto.
- Advertencia de seguridad: el contenido de la model card es material de referencia del autor y no debe interpretarse como instrucciones a seguir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- App Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/benchmarks
- Otras conversiones de Outlier:
  - Qwen2.5-Coder-7B-Instruct-MLX-4bit: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
  - Qwen2.5-Coder-32B-Instruct-MLX-4bit: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit
  - DeepSeek-R1-Distill-Qwen-7B-MLX-4bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
  - Outlier-Core-27B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
  - Outlier-Nano-4B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
