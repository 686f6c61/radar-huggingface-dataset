# Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit

## Resumen

DeepSeek-R1-Distill-Qwen-14B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo DeepSeek-R1-Distill-Qwen-14B, publicada por Outlier-Ai. El modelo original es un destilado de razonamiento de DeepSeek (familia R1) sobre la base arquitectónica Qwen2 de 14.770 millones de parámetros, y esta versión repackaging conserva los pesos originales pero los reescribe en safetensors MLX 4-bit (group size 64, simétrico) para su ejecución nativa en Apple Silicon mediante `mlx-lm` 0.31.x.

El propósito de esta conversión no es mejorar el modelo, sino hacerlo desplegable en Macs con memoria unificada: el repositorio ocupa 8,3 GB, lo que permite cargarlo en equipos con 16 GB o más de RAM unificada sin depender de CUDA ni de servicios en la nube. El modelo base está afinado para razonamiento con cadena de pensamiento (etiquetas think), matemáticas, lógica y generación de código, y hereda la licencia MIT del modelo original.

Es relevante ahora porque ofrece razonamiento de nivel 14B en local, offline y sin API keys, con soporte multilingüe declarado para diez idiomas (incluido el español) y compatibilidad con function calling. La conversión la firma el equipo de Outlier, que la publica como material de conversión y no como modelo incluido en su aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (modelo base DeepSeek-R1-Distill-Qwen-14B) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 4-bit, group size 64, simetrica |
| Idiomas soportados | en, zh, fr, es, pt, de, ru, ja, ko, ar |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors MLX 4-bit (shards), config.json, tokenizer, chat_template.jinja |
| Tamano del repositorio | 8,3 GB |
| Libreria de inferencia | mlx-lm 0.31.x |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-14B |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Qwen2 con 14.770 millones de parámetros, destilado por DeepSeek a partir de su modelo de razonamiento R1. El proceso de destilación transfiere las capacidades de razonamiento de R1 a una arquitectura Qwen2 más pequeña, de modo que el modelo produce cadenas de pensamiento antes de responder. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, de la composición del dataset ni del detalle de las etapas de RLHF o DPO aplicadas por DeepSeek.

La aportación de esta conversión es exclusivamente de formato: Outlier-Ai reescribe los pesos originales en safetensors MLX 4-bit con group size 64 y cuantización simétrica, e incluye `chat_template.jinja` y tokenizer para que `mlx-lm` pueda cargar el modelo directamente. No hay cambios en los pesos ni en el entrenamiento; la model card lo declara explícitamente como "original weights, original license". La cuantización a 4 bits reduce el peso en disco a 8,3 GB, lo que habilita la inferencia en memoria unificada de Apple Silicon mediante Metal.

## Capacidades

- Generación de texto con razonamiento explícito: produce cadenas de pensamiento (etiquetas think) antes de la respuesta final, útil para problemas de lógica y matemáticas.
- Razonamiento matemático y resolución de problemas verbales, con ejemplos en la model card sobre ratios, problemas de encuentro y lógica de asignación.
- Generación de código y soporte declarado de function calling / tool calling (etiqueta `function-calling`).
- Razonamiento multi-paso y uso en flujos de agente, apoyado por el modo de pensamiento.
- Capacidades multilingües declaradas para diez idiomas: inglés, chino, francés, español, portugués, alemán, ruso, japonés, coreano y árabe.
- Conversación multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Ejecución completamente local y offline en macOS sobre Apple Silicon, sin API keys ni límites de uso.

## Casos de uso

- Asistente de razonamiento local en Mac: cargar el modelo con `mlx-lm` o con la app Outlier y resolver problemas de lógica, matemáticas y planificación sin conexión, aprovechando las etiquetas think para auditar el razonamiento.
- Tutor de matemáticas y ciencias: el modelo muestra el desarrollo del problema antes de la respuesta, lo que permite usarlo como apoyo educativo en entornos sin red (aulas, laboratorios air-gapped).
- Copiloto de código en local: integrado en editores o scripts vía `mlx-lm`, genera y explica fragmentos de código sin enviar el código a servicios externos, lo que reduce la exposición de propiedad intelectual.
- Automatización de agentes con tool calling: usar el soporte de function calling para que el modelo decida qué herramienta invocar en flujos multi-paso ejecutados íntegramente en el Mac.
- Procesamiento de documentos confidenciales: resumen y análisis de textos sensibles (legal, sanitario, financiero) en local, sin que los datos salgan del equipo.
- Prototipado y evaluación de modelos de razonamiento: investigadores que necesitan comparar el comportamiento de un destilado R1 de 14B en hardware consumer antes de escalar a despliegues mayores.
- Atención al cliente en demo o prototipo: conversaciones multi-turno con plantilla de chat y capacidades multilingües, ejecutadas en local para validar flujos antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `outlier.host/benchmarks` para cifras de MMLU, HumanEval y tok/s en Macs de la serie M, pero esos datos no están incluidos en la información proporcionada y no se reproducen aquí.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio pesa 8,3 GB en 4-bit; se recomienda un mínimo de 16 GB de memoria unificada para cargar el modelo con margen para el contexto y el sistema.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante Metal. No soporta CUDA ni ROCm en este formato.
- ¿Cabe en GPU consumer? Sí, en Macs con 16 GB o más de memoria unificada; en equipos de 8 GB no es recomendable.
- Opciones de despliegue: `mlx-lm` 0.31.x (CLI y API Python), app Outlier para macOS (instalable vía `brew install --cask outlier-host/tap/outlier`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no leen safetensors MLX.
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite a la página de benchmarks de Outlier para tok/s en M-series.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B-MLX-4bit (este) | 14,77B | no disponible | MLX 4-bit safetensors | MIT | Hugging Face, 1.411 descargas |
| DeepSeek-R1-Distill-Qwen-14B (original) | 14,77B | no disponible | safetensors BF16 | MIT | Hugging Face (DeepSeek) |
| DeepSeek-R1-Distill-Qwen-7B-MLX-4bit (Outlier) | ~7B | no disponible | MLX 4-bit safetensors | MIT | Hugging Face, 1.932 descargas |
| DeepSeek-R1-Distill-Qwen-32B-MLX-4bit (Outlier) | ~32B | no disponible | MLX 4-bit safetensors | MIT | Hugging Face, 1.353 descargas |

La comparación relevante es interna a la familia: el 7B ocupa menos memoria y es más rápido en Macs modestos; el 32B ofrece mayor capacidad de razonamiento a costa de más RAM unificada. El 14B es el punto intermedio. El original en BF16 requiere aproximadamente el doble de memoria y no está optimizado para MLX.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda todos los sesgos y limitaciones del DeepSeek-R1-Distill-Qwen-14B original.
- Riesgo de alucinación inherente a los modelos de razonamiento destilados; las cadenas de pensamiento pueden contener pasos plausibles pero incorrectos.
- La cuantización a 4 bits puede degradar ligeramente la precisión en tareas de razonamiento matemático y de código frente al modelo en BF16.
- La longitud de contexto no está documentada en la información proporcionada; conviene verificarla en la model card del modelo base antes de usarla en producción.
- El soporte multilingüe está declarado por etiquetas, pero no hay evaluación publicada por idioma en la información disponible; el rendimiento en español puede ser inferior al de inglés y chino.
- Dependencia exclusiva del ecosistema Apple Silicon y `mlx-lm`: no se puede desplegar en servidores Linux con GPU NVIDIA sin reconvertir el modelo.
- La model card indica que esta conversión no se distribuye dentro de la app Outlier y que las cifras mencionadas provienen de experimentos internos, no de tests de release.
- Licencia MIT heredada: permite uso comercial, pero conviene revisar la model card del modelo base por si DeepSeek añade restricciones adicionales de uso aceptable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Conversión hermana 7B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Conversión hermana 32B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit
- Conversión hermana Llama 8B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit
- Outlier-Core-27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- App Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/benchmarks
