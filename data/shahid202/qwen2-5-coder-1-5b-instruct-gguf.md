# shahid202/Qwen2.5-Coder-1.5B-Instruct-GGUF

## Resumen

Qwen2.5-Coder-1.5B-Instruct es la variante instruida de 1.500 millones de parámetros de la familia Qwen2.5-Coder de Alibaba Cloud, sucesora de CodeQwen1.5 y especializada en generación, razonamiento y corrección de código. Este repositorio concreto, publicado por el usuario shahid202, distribuye el modelo original de Qwen en formato GGUF, cuantizado para su ejecución local en CPU y GPU mediante llama.cpp y herramientas compatibles.

El modelo emplea una arquitectura transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados, con 28 capas y una ventana de contexto completa de 32.768 tokens. La familia Qwen2.5-Coder se entrenó sobre 5,5 billones de tokens que incluyen código fuente, datos de grounding texto-código y datos sintéticos, con un enfoque explícito en el uso como agentes de código.

Su relevancia actual radica en que permite ejecutar un asistente de programación competente en hardware muy modesto: los ficheros GGUF de 4 bits ocupan menos de 1 GB en disco y pueden cargarse enteros en una GPU de consumo sencilla o en CPU, lo que facilita despliegues locales, entornos sin conexión y integraciones ligeras en herramientas de desarrollo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados |
| Parámetros totales | 1,54B (1.777.088.000 según los metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Parámetros no-embedding | 1,31B |
| Capas | 28 |
| Cabezas de atención | GQA: 12 cabezas de consulta y 2 de clave-valor |
| Longitud de contexto | 32.768 tokens (cobertura completa); hasta 131.072 con YARN en modelos no-GGUF respaldados por vLLM |
| Tipos de cuantización | q2_K, q3_K_M, q4_0, q4_K_M, q5_0, q5_K_M, q6_K, q8_0 |
| Idiomas soportados | Inglés (según metadatos); el modelo base de Qwen2.5 mantiene capacidades multilingües más amplias |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo de tipo decoder-only con 28 capas, atención con Grouped Query Attention (12 cabezas de consulta y 2 de clave-valor, lo que reduce el tamaño de la caché KV), activación SwiGLU, normalización RMSNorm y sesgo en los QKV. Los embeddings de entrada y salida están atados. El modelo base se entrenó sobre 5,5 billones de tokens, una ampliación significativa respecto a CodeQwen1.5, combinando código fuente, datos de grounding texto-código y datos sintéticos generados por el propio pipeline de Qwen.

Tras el preentrenamiento se aplicó un postentrenamiento centrado en instrucciones y conversación de chat, orientado a tareas de programación pero conservando capacidades de matemáticas y competencia general. La familia completa de Qwen2.5-Coder cubre seis tamaños (0,5B, 1,5B, 3B, 7B, 14B y 32B), de modo que esta variante de 1,5B funciona como el punto de entrada ligero a la serie. La publicación en GGUF la realizó el usuario shahid202 y su formato está optimizado para llama.cpp.

## Capacidades

- Generación de código en múltiples lenguajes de programación a partir de instrucciones en lenguaje natural.
- Razonamiento sobre código, explicación de fragmentos y depuración de errores.
- Corrección de código (code fixing) y finalización de fragmentos incompletos.
- Generación de texto general y conversación multi-turno en inglés.
- Nociones de matemáticas y razonamiento lógico básico heredadas del modelo base Qwen2.5.
- Compatibilidad con plantillas de chat y modo conversacional en llama.cpp.
- Soporte de tool calling y function calling según la funcionalidad de la familia Qwen2.5-Coder (no detallado de forma específica en la documentación de este repositorio GGUF).
- Capacitación para uso como agente de código (Code Agent) gracias al entrenamiento orientado a tareas de edición y corrección.

## Casos de uso

- Autocompletado y asistencia de código local: el modelo puede integrarse en editores o extensiones para sugerir completaciones y corregir fragmentos sin enviar código a servicios externos, aprovechando su tamaño reducido y su ventana de 32K tokens.
- Generación de scripts y utilidades en pipelines de desarrollo: útil para producir scripts de automatización, transformaciones de datos o pruebas unitarias a partir de especificaciones breves.
- Explicación de código y documentación técnica: puede resumir clases, funciones y módulos, o generar comentarios y descripciones de API con contexto suficiente para absorber archivos completos.
- Depuración asistida en entornos con restricciones de red: al ejecutarse en CPU o GPU modesto, sirve para entornos de trabajo aislados donde no se permite tráfico saliente.
- Prototipado de agentes de código en fase temprana: aunque con menor fiabilidad que los modelos de mayor tamaño, permite validar pipelines de agentes, integraciones de tool calling y flujos de edición de archivos antes de escalar a variantes de 7B, 14B o 32B.
- Educación y aprendizaje de programación: responde a preguntas de sintaxis, explica conceptos y muestra ejemplos en conversación multi-turno, con la ventaja de ejecutarse íntegramente en un portátil.
- Generación de pruebas automáticas simples: puede redactar tests básicos para funciones con contexto acotado, integrándose en tareas de CI/CD como paso previo a la revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información proporcionada. La model card remite al blog oficial de Qwen2.5-Coder para las evaluaciones detalladas, pero no incluye tablas con valores concretos (HumanEval, MBPP, MMLU u otros). Tampoco se aportan cifras de throughput ni latencia.

## Requisitos de hardware

- VRAM estimada: los GGUF de 4 bits (q4_K_M) requieren aproximadamente 1,1-1,3 GB de VRAM o RAM; q8_0 en torno a 1,8-2 GB; q5 y q6 entre ambos. La caché KV para 32K tokens con 2 cabezas KV añade una cantidad reducida, aunque crece con la longitud de la secuencia.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 3060, RTX 4060, RTX 4090) puede cargarlo íntegramente. En entornos de servidor, una A100 o H100 no es necesaria; el modelo está claramente orientado a inferencia de borde.
- Cabe en GPU consumer: sí, incluso en GPU integradas y en CPU con al menos 2-4 GB de RAM libres.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, vLLM (con soporte de YARN para extrapolación a 131K en modelos no-GGUF), y servidores compatibles con la plantilla conversacional de Qwen. La model card recomienda clonar el repositorio de llama.cpp y usar los ficheros GGUF directamente.
- Latencia y throughput: no disponible en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad en GGUF |
|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (este repo) | 1,54B | 32.768 (131K con YARN en vLLM) | Apache 2.0 | Sí |
| Qwen2.5-Coder-3B-Instruct | 3B | 32.768 | Apache 2.0 | Sí (repo oficial Qwen) |
| CodeQwen1.5-7B-Chat | 7B | 32.768 | Apache 2.0 | Sí |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 (131K con YARN en vLLM) | Apache 2.0 | Sí (repo oficial Qwen) |

Los modelos de la misma familia con mayor número de parámetros ofrecen presumiblemente mejor rendimiento en generación y corrección de código, pero este 1,5B es el más ligero y el que menos VRAM exige, lo que lo hace adecuado para despliegues en CPU y dispositivos con memoria muy limitada. No se dispone de cifras de benchmark para comparar cuantitativamente.

## Limitaciones y advertencias

- Alucinación: como cualquier modelo de 1,5B, tiende a inventar APIs, nombres de funciones y detalles de sintaxis; las salidas deben revisarse antes de usarlas en producción.
- Contexto: la ventana de 32.768 tokens es completa en el modelo, pero la extrapolación a 131.072 tokens requiere vLLM y modelos no-GGUF; en GGUF no se garantiza más allá de 32K.
- Idiomas: los metadatos declaran únicamente inglés; aunque el modelo base de Qwen2.5 maneja más idiomas, la variante Coder está orientada al inglés y puede degradarse en castellano u otros idiomas.
- Sesgos: el modelo refleja sesgos de sus datos de entrenamiento (código y datos sintéticos), lo que puede afectar a la calidad o la neutralidad de las respuestas.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; conviene revisar la licencia original del modelo base en el repositorio oficial.
- Publicación de terceros: este GGUF es un repositorio de un usuario comunitario (shahid202), no el oficial de Qwen; la trazabilidad de la conversión no está documentada en la model card, por lo que se recomienda verificar los ficheros o usar los GGUF oficiales si se necesita mayor confianza.
- Repositorio grande: el tamaño del repo es de 10,9 GB, por lo que conviene descargar solo el fichero cuantizado deseado con huggingface-cli o selección manual en lugar de clonar el repositorio completo.
- Producción: el tamaño de 1,5B limita la profundidad del razonamiento; para tareas complejas de agentes de código se recomienda escalar a variantes de 7B o superiores.

## Enlaces

- Hugging Face: https://huggingface.co/shahid202/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio oficial GGUF de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Blog Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder-family/
- GitHub Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Guía llama.cpp: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Licencia: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/blob/main/LICENSE
