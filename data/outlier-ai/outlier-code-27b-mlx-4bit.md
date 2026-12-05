# Outlier-Ai/Outlier-Code-27B-MLX-4bit

## Resumen

Outlier Code 27B (MLX 4-bit) es una conversión cuantizada a 4 bits en formato MLX del modelo base Qwen/Qwen3.6-27B, publicada por Outlier-Ai. Se trata de un artefacto de conversión orientado a la inferencia local en Apple Silicon (chips M1, M2, M3 y M4), con pesos en safetensors y una configuración de plantilla de chat, temperatura y prompt de sistema ajustados para flujos de trabajo de generación de código y edición asistida sobre repositorios.

El modelo cuenta con 26.895.998.464 parámetros totales (aproximadamente 26,9 mil millones) y un repositorio de 15,2 GB en cuantización 4-bit. Hereda del modelo base Qwen3.6-27B la arquitectura transformer con soporte de razonamiento (modo thinking), tool calling y capacidades multilingües en 15 idiomas. La licencia es Apache 2.0, heredada del modelo base.

La relevancia actual del modelo radica en su enfoque: ejecución completamente local y offline en hardware de consumo de Apple, sin dependencia de la nube, con capacidades de agente y function calling. El autor lo etiqueta explícitamente como "research checkpoint" no distribuido en la aplicación Outlier, con métricas declaradas de HumanEval pass@1 de 0,8659 (no verificadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.6, tag qwen3_5), decodificador autoregresivo |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX 4bit) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos, no un entrenamiento desde cero: se parte de Qwen/Qwen3.6-27B y se cuantiza a 4 bits para el framework MLX de Apple. La arquitectura subyacente es un transformer de decodificación de la familia Qwen3.6 (etiquetado internamente como qwen3_5 en los tags), con 26,9 mil millones de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovación principal del artefacto no está en la arquitectura sino en el empaquetado: cuantización 4-bit compatible con mlx-lm, ejecución sobre Metal en Apple Silicon, y una configuración específica para código (plantilla de chat, temperatura baja y prompt de sistema especializado). El modelo base incorpora modo de razonamiento con etiquetas think y soporte de tool use, según los tags de la model card.

## Capacidades

- Generación de texto conversacional y completado de código en múltiples lenguajes.
- Generación y finalización de código (tags code-generation, code-completion).
- Razonamiento con modo thinking (etiquetas think) heredado del modelo base.
- Tool calling y function calling.
- Flujos agénticos y razonamiento multi-paso (tag agentic).
- Capacidades multilingües en 15 idiomas, incluidos español, inglés, chino, francés, alemán, portugués, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local y offline en Apple Silicon, sin nube (tags no-cloud, offline, on-device, private-ai).
- Instrucción y chat (tags instruct, chat, conversational).

## Casos de uso

- Asistente de código en local para desarrolladores en macOS: el modelo se ejecuta con mlx-lm sobre Metal y permite autocompletado y generación de funciones sin enviar código a servicios externos, lo que encaja en entornos con requisitos de privacidad.
- Edición asistida sobre repositorios: con la configuración de prompt de sistema orientada a código y baja temperatura, puede emplearse para refactorizaciones guiadas y cambios acotados en ficheros, manteniendo el contexto de la conversación.
- Automatización de tareas de CI/CD con tool calling: el soporte de function calling permite integrar el modelo en pipelines que invocan herramientas (linters, tests, gestores de dependencias) mediante llamadas estructuradas.
- Agentes multi-paso para resolución de incidencias: el modo thinking y las capacidades agénticas permiten descomponer un problema técnico en subtareas y ejecutar pasos intermedios con verificación.
- Generación de tests unitarios: a partir de una firma de función o de un fragmento de código, el modelo puede producir casos de prueba en distintos frameworks, aprovechando su entrenamiento en código.
- Atención al cliente técnica o soporte interno: con contexto multi-turno y multilingüe, puede gestionar consultas en español y otros idiomas europeos en un despliegue local sin cuotas de tokens.
- Prototipado de herramientas para investigadores: al ser un checkpoint de investigación con licencia Apache 2.0, sirve para experimentar con cuantización 4-bit y medir latencia en hardware Apple antes de decidir un despliegue mayor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Resultado | Verificado |
|---|---|---|---|
| HumanEval (split test) | pass@1 | 0,8659 | No |

No se han publicado en la información disponible resultados de MMLU, GSM8K ni otras evaluaciones. El autor remite a outlier.host/benchmarks para cifras con procedencia completa, pero esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM equivalente: el repositorio ocupa 15,2 GB en cuantización 4-bit; en Apple Silicon la memoria unificada debe cubrir pesos más overhead de contexto y caché KV.
- Hardware objetivo: exclusivamente Apple Silicon (M1, M2, M3, M4), incluidos MacBook Air, MacBook Pro, Mac mini y Mac Studio, según los tags del modelo.
- GPU NVIDIA: no soportado de forma nativa por este artefacto, que es MLX; para CUDA habría que usar los pesos originales de Qwen3.6-27B u otra cuantización.
- Cabe en equipos de consumo Apple con memoria unificada suficiente (orientativamente 16 GB o más para 4-bit con contexto moderado; el dato exacto no está disponible).
- Despliegue: mlx-lm (comando `mlx_lm.generate` o API Python `load`/`generate`), o la aplicación Outlier para Mac.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Entorno |
|---|---|---|---|---|---|
| Outlier Code 27B MLX 4-bit | ~26,9 B | no disponible | 4-bit MLX | Apache 2.0 | Apple Silicon |
| Outlier Core 27B MLX 4-bit | ~26,9 B (mismos pesos) | no disponible | 4-bit MLX | Apache 2.0 | Apple Silicon |
| Outlier Quick 26B-A4B MLX 4-bit | 26 B (MoE, A4B) | no disponible | 4-bit MLX | Apache 2.0 | Apple Silicon |
| Outlier Lite 9B MLX 4-bit | 9 B | no disponible | 4-bit MLX | Apache 2.0 | Apple Silicon |

La comparación con modelos de otros ecosistemas (por ejemplo, cuantizaciones GGUF para llama.cpp o versiones CUDA) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no se distribuye en la aplicación Outlier y que las cifras provienen de experimentos internos, no de tests de release.
- El resultado de HumanEval pass@1 (0,8659) está marcado como no verificado.
- Es un artefacto de conversión: los pesos subyacentes se rigen por la licencia del modelo base (Apache 2.0), y el autor no añade garantías propias.
- Dependencia de hardware: solo funciona en Apple Silicon vía MLX; no es portable a CUDA ni a CPU convencional sin reconversión.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en código con APIs poco comunes o versiones recientes de librerías.
- No se dispone de información sobre sesgos específicos, longitud de contexto efectiva ni degradación de la cuantización 4-bit frente al modelo base.
- La fecha de creación (2026-04-30) y la referencia al modelo base Qwen3.6 deben tratarse con cautela: no se ha podido contrastar la existencia pública de dicho modelo base en la búsqueda web realizada.
- Los resultados de búsqueda web devuelven outlier.ai, una plataforma de anotación de datos no relacionada con Outlier-Ai; no deben confundirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Code-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Aplicación Outlier: https://outlier.host/
- Benchmarks del autor: https://outlier.host/benchmarks
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
