# pranil00/ONIX-starcoder2-7b-GGUF

## Resumen

ONIX-starcoder2-7b-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo base bigcode/starcoder2-7b, publicada por el usuario pranil00 bajo el sello "ONIX Community". El modelo original, desarrollado por BigCode (colaboración entre Hugging Face y ServiceNow), es un transformer decoder-only especializado en generación de código con 7.173.923.840 parámetros totales y una ventana de contexto de 16.384 tokens en su versión base.

Esta publicación no introduce cambios arquitectónicos ni fine-tuning: se limita a convertir los pesos originales a un formato cuantizado de 4 bits (Q4_K_M) para reducir el tamaño de 4,5 GB en el repositorio y facilitar la inferencia en hardware de consumo mediante llama.cpp u Ollama. La verificación indicada por el autor menciona una conversión de tensores "auténtica" realizada en Apple Silicon con Metal, aunque no se aportan métricas de perplejidad ni comparaciones con la cuantización oficial.

Su relevancia es práctica: permite ejecutar un modelo de código de 7B parámetros en GPU de consumo y en CPU con requisitos de VRAM moderados, manteniendo la licencia Apache 2.0 del modelo original, lo que facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (StarCoder2, basado en arquitectura tipo GPT con atención multi-cabeza y RoPE) |
| Parametros totales | 7.173.923.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (modelo base StarCoder2-7B) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este repositorio) |
| Idiomas soportados | Principalmente ingles; el modelo base entrena con predominio de codigo y texto en ingles. El repositorio no declara lista de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4,15 GB en Q4_K_M) |

## Arquitectura y entrenamiento

El modelo subyacente, StarCoder2-7B, es un transformer decoder-only con normalización LayerNorm, atención con RoPE (Rotary Position Embeddings) y sesgo de atención (attention bias), diseñado específicamente para tareas de código. Fue entrenado por BigCode sobre The Stack v2, un corpus de código fuente con licencias permisivas que abarca más de 600 lenguajes de programación, complementado con repositorios de GitHub, documentación técnica y datos de pull requests. El entrenamiento incluyó técnicas de group query attention (GQA) para optimizar la inferencia y un proceso de filtrado de datos para eliminar código de baja calidad o con licencias restrictivas.

La versión aquí publicada no añade entrenamiento adicional: es una conversión de pesos a GGUF Q4_K_M mediante llama.cpp. La model card del autor indica que la conversión se realizó en Apple Silicon con Metal y que se verificó la integridad de los tensores, pero no se documenta el proceso exacto de cuantización ni se incluyen métricas de degradación (perplejidad, precisión en benchmarks) respecto al modelo original en fp16. No se dispone de información sobre RLHF, DPO ni ajuste por instrucciones en esta variante.

## Capacidades

- Generación de código en múltiples lenguajes de programación (Python, JavaScript, TypeScript, Java, C++, Go, Rust, etc.), con especial énfasis en lenguajes populares de The Stack v2.
- Relleno de código (fill-in-the-middle, FIM), capacidad nativa de la familia StarCoder2 para autocompletar código entre un prefijo y un sufijo.
- Generación de texto técnico y documentación a partir de contexto de código.
- Razonamiento básico sobre fragmentos de código: explicación de funciones, detección de errores sintácticos y sugerencia de correcciones.
- Soporte limitado de tool calling y function calling: el modelo base no fue entrenado explícitamente para ello, por lo que su fiabilidad en este aspecto es baja sin fine-tuning adicional.
- Capacidades multilingües limitadas: el entrenamiento está dominado por inglés y código; el rendimiento en castellano u otros idiomas naturales es inferior al de modelos generalistas.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.

## Casos de uso

- Autocompletado de código en editores: integrado mediante llama.cpp u Ollama, el modelo puede ofrecer sugerencias de línea y bloque en IDE, aprovechando la capacidad FIM nativa de StarCoder2 y su contexto de 16.384 tokens para considerar archivos completos.
- Generación de tests unitarios: dado un fragmento de código fuente, el modelo puede producir casos de prueba en el mismo lenguaje, útil en pipelines de CI para aumentar cobertura de forma semiautomática.
- Documentación técnica automatizada: generar docstrings, comentarios y README a partir de funciones y clases, con la ventaja de que el contexto largo permite procesar módulos enteros en una sola pasada.
- Asistente de refactorización local: en entornos con requisitos de privacidad, el modelo puede ejecutarse en local (CPU o GPU de consumo) para sugerir refactorizaciones sin enviar código a servicios externos, gracias a la licencia Apache 2.0 y al formato GGUF.
- Traducción entre lenguajes de programación: conversión de snippets de un lenguaje a otro (por ejemplo, Python a JavaScript) en tareas de migración acotadas, con revisión humana posterior.
- Enseñanza de programación: generación de explicaciones paso a paso de fragmentos de código y ejercicios prácticos en entornos educativos con hardware limitado, al caber en GPUs de 8 GB.
- Prototipado rápido en estaciones de trabajo sin GPU dedicada: al poder ejecutarse en CPU mediante llama.cpp con el archivo Q4_K_M de 4,15 GB, sirve para pruebas de concepto de asistentes de código en portátiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base en fp16. Tampoco se documenta la degradación introducida por la cuantización Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5,5 GB con Q4_K_M (pesos de 4,15 GB más overhead de contexto y KV cache). Con contexto completo de 16.384 tokens, la KV cache añade varios cientos de MB adicionales.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el ámbito profesional, A10G, L4, A100 y H100 (aunque estas últimas están sobredimensionadas para un modelo de 7B en 4 bits).
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM; también en GPUs de 8 GB con contexto amplio.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (comando indicado en la model card: `ollama run pranil00/ONIX-starcoder2-7b-GGUF`), y servidores compatibles con la API de endpoints. No se menciona compatibilidad con vLLM ni TGI para este formato GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dependerán del hardware; en una RTX 4090 se espera un throughput alto para 7B en 4 bits, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-starcoder2-7b-GGUF (este) | 7,17B | 16.384 | GGUF Q4_K_M | Apache 2.0 | Hugging Face (201 descargas) |
| bigcode/starcoder2-7b | 7,17B | 16.384 | safetensors (fp16/bf16) | Apache 2.0 | Hugging Face (oficial) |
| bigcode/starcoder2-3b | 3B (aprox.) | 16.384 | safetensors | Apache 2.0 | Hugging Face (oficial) |
| Qwen2.5-Coder-7B | 7B (aprox.) | 32.768 | safetensors, GGUF comunitarios | Apache 2.0 | Hugging Face |

La comparación con Qwen2.5-Coder-7B es relevante por tamaño y licencia, aunque este último declara un contexto mayor. No se dispone de datos de benchmarks en la información proporcionada para comparar rendimiento real entre estas variantes.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo en fp16; no se documenta la magnitud de esta degradación, por lo que se recomienda validar en la tarea concreta antes de producción.
- Riesgo de alucinación de APIs, funciones y librerías inexistentes, especialmente en lenguajes poco representados en el corpus de entrenamiento.
- El modelo base está entrenado predominantemente en inglés y código; el soporte de castellano y otros idiomas naturales es limitado y no declarado oficialmente.
- No ha sido ajustado por instrucciones (no es un modelo chat): responde mejor a prompts de completado que a diálogos multi-turno.
- El soporte de tool calling y function calling no está garantizado sin fine-tuning adicional.
- Aunque la licencia Apache 2.0 permite uso comercial, el usuario debe verificar que el código generado no reproduzca fragmentos con licencias incompatibles presentes en los datos de entrenamiento.
- El repositorio tiene un volumen de descargas bajo (201) y cero likes, sin validación comunitaria amplia; se recomienda contrastar la integridad del archivo GGUF antes de desplegarlo.
- La fecha de creación indicada (2026-11-28) es posterior a la fecha actual de referencia habitual; conviene verificar la procedencia y autenticidad de la publicación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-starcoder2-7b-GGUF
- Modelo base: https://huggingface.co/bigcode/starcoder2-7b
- Repositorio de StarCoder2 (BigCode): https://github.com/bigcode-project/starcoder2
- Paper de StarCoder2: https://arxiv.org/abs/2402.19173
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
