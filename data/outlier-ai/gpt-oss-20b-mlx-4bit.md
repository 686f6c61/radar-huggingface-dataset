# Outlier-Ai/gpt-oss-20b-MLX-4bit

## Resumen

`Outlier-Ai/gpt-oss-20b-MLX-4bit` es una conversión cuantizada a 4 bits en formato MLX del modelo `openai/gpt-oss-20b` de OpenAI, publicada por Outlier-Ai para ejecución local sobre Apple Silicon (M1, M2, M3 y M4). No es un entrenamiento nuevo: el repositorio solo cambia el formato en disco (safetensors MLX 4-bit, `chat_template.jinja`, tokenizador y `config.json`) manteniendo los pesos y la licencia originales del modelo base.

El modelo resuelve el problema de ejecutar un LLM de la familia gpt-oss de OpenAI en Macs y MacBooks sin depender de la nube. La cuantización a 4 bits con grupo de 64 y simetría reduce el peso en disco del repositorio a 11,2 GB, lo que permite cargarlo con `mlx-lm` en máquinas con Apple Silicon y memoria unificada en el rango de 16 a 24 GB. Es relevante ahora por el creciente interés en inferencia local y privada con tool calling y flujos conversacionales, sin enviar datos a servidores externos.

El uso previsto es la generación de texto en inglés (el modelo declara únicamente idioma `en`), con soporte de conversación multi-turno, function calling y despliegue offline en macOS mediante Metal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia gpt-oss (modelo base `openai/gpt-oss-20b`); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado y no se debe inferir del tamaño del repo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | 4-bit, safetensors MLX con group size 64 y cuantización simétrica |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors en formato MLX (shards `model.safetensors`, `config.json`, tokenizador y `chat_template.jinja`) |

Datos de publicación: 583 descargas, 0 likes, pipeline `text-generation`, librería `mlx`, creado el 2026-04-20 y actualizado el 2026-12-25.

## Arquitectura y entrenamiento

Esta ficha corresponde a una conversión cuantizada, no a un modelo entrenado por Outlier-Ai. El modelo base es `openai/gpt-oss-20b`, un modelo abierto de OpenAI de la familia gpt-oss. La información disponible no detalla la arquitectura interna del modelo base (número de capas, atención, MoE o no, datos de entrenamiento, número de tokens o métodos de alineación como RLHF o DPO); todo ello debe consultarse en la model card de `openai/gpt-oss-20b`.

La única modificación técnica de este repositorio es la cuantización a 4 bits en el formato de MLX, con tamaño de grupo 64 y cuantización simétrica, manteniendo el tokenizador y la plantilla de chat (`chat_template.jinja`) del modelo original. El resultado es un conjunto de pesos safetensors compatible con `mlx-lm` 0.31.x, optimizado para ejecutarse mediante Metal en Apple Silicon.

## Capacidades

- Generación de texto conversacional en inglés y flujos multi-turno con plantilla de chat incluida.
- Soporte de function calling / tool calling, según los tags del repositorio (`function-calling`).
- Capacidades de razonamiento y conocimientos generales, según los ejemplos de la model card (explicar modelos mixture-of-experts, resumir diferencias de cuantización).
- Ejecución 100 % local y offline en macOS sobre Apple Silicon, sin llamadas a la nube.
- Integración directa con la librería `mlx-lm` (línea de comandos y API de Python).
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Capacidades de visión, audio o modo de pensamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de chat privado en macOS: el modelo se carga con `mlx-lm` y funciona sin conexión, por lo que es adecuado para consultas sobre documentos sensibles que no deben salir del portátil.
- Automatización de llamadas a herramientas locales: con soporte de function calling, puede invocar scripts o APIs locales dentro de flujos de trabajo personales o de desarrollo en el Mac.
- Resumen y reescritura de texto técnico en inglés: los ejemplos de la model card muestran casos de resumen (diferencias entre cuantización 4-bit y 8-bit) y explicaciones divulgativas, un uso realista para notas de reuniones o documentación.
- Prototipado de agentes multi-paso en local: útil para desarrolladores que quieren iterar en la lógica de agentes sin costes de API ni latencia de red, usando `mlx-lm` en un MacBook.
- Evaluación de modelos en I+D: como conversión 4-bit del modelo base de OpenAI, permite medir el impacto de la cuantización sobre la calidad de respuestas en un entorno reproducible y de bajo coste.
- Generación de texto en scripts y pipelines de automatización locales: la API Python de `mlx-lm` permite integrar el modelo en utilidades CLI o tareas batch ejecutadas en el propio equipo.
- Educación y demostraciones: el modelo se puede ejecutar en un Mac mini o MacBook para explicar conceptos de IA sin requerir GPU dedicada ni servicios cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que cualquier número interno de Outlier no forma parte de sus tests de release.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma verificada. El repositorio ocupa 11,2 GB en disco en cuantización 4-bit; como orientación práctica, conviene disponer de al menos esa cantidad más el margen de contexto y caché KV, lo que sitúa el rango útil en máquinas Apple Silicon con 16 a 24 GB de memoria unificada o más. No se infiere el número exacto de parámetros del tamaño del repositorio.
- GPU recomendadas: no aplica GPU dedicada NVIDIA/AMD; el destino es Apple Silicon (series M1, M2, M3 y M4) con backend Metal.
- Compatibilidad con GPU de consumo: sí, en Macs con Apple Silicon; no está pensado para GPUs de consumo x86 en este formato MLX.
- Opciones de despliegue: `mlx-lm` 0.31.x (línea de comandos y Python). Otros motores aparecen en los tags (`mlx-community`), pero la model card solo documenta `mlx-lm`. vLLM, llama.cpp, Ollama o TGI no están mencionados para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Idiomas | Licencia | Descargas | Notas |
|---|---|---|---|---|---|---|
| `Outlier-Ai/gpt-oss-20b-MLX-4bit` | MLX safetensors | 4-bit (grupo 64, simétrico) | Inglés | Apache 2.0 | 583 | Conversión de `openai/gpt-oss-20b` |
| `openai/gpt-oss-20b` | Original (modelo base) | No aplica (pesos completos) | No disponible en la información proporcionada | Apache 2.0 | No disponible | Referencia canónica de licencia y pesos |
| `Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit` | MLX safetensors | 4-bit | No disponible | No disponible | 1.598 | Orientado a código; parámetros y contexto no disponibles en la información proporcionada |
| `Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit` | MLX safetensors | 4-bit | No disponible | No disponible | 1.932 | Modelo más pequeño de la misma familia de conversiones |

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés; la calidad en castellano u otros idiomas no está garantizada.
- La model card no documenta la longitud de contexto, parámetros, datos de entrenamiento ni benchmarks; cualquier decisión de producción debe basarse en la documentación del modelo base `openai/gpt-oss-20b`.
- Riesgo de alucinación no medido en la información disponible; como todo LLM generativo, puede producir afirmaciones incorrectas con apariencia de certeza.
- Sesgos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 heredada del modelo base; se debe revisar la model card de `openai/gpt-oss-20b` para la versión canónica y cualquier restricción adicional.
- La conversión no ha pasado los tests de release de Outlier; la model card indica que los números de sus experimentos internos no son cifras oficiales de calidad.
- Compatibilidad limitada al ecosistema MLX/Apple Silicon; no es un formato portable a otras plataformas sin reconversión.
- El tamaño de repositorio (11,2 GB) requiere espacio en disco y memoria unificada suficiente; en equipos con menos RAM puede fallar la carga o degradarse el rendimiento por paginación.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/gpt-oss-20b-MLX-4bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- App Outlier: https://outlier.host/
- Datos de benchmarks de Outlier: https://outlier.host/data/
- Otras conversiones de Outlier-Ai: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit · https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit · https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit · https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit · https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
