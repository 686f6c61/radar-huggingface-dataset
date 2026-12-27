# Xylolabs/phi-4-MLX-4bit

## Resumen

phi-4-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo microsoft/phi-4, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx-lm`. El modelo resuelve el problema de desplegar un modelo de ~14 000 millones de parámetros en equipos Mac con memoria unificada limitada (desde 16 GB en un MacBook Air o Mac mini), manteniendo una fidelidad respecto a la referencia BF16 medida en divergencia KL y acuerdo top-1.

La cuantización emplea OBS (Optimal Brain Surgeon) con precisión mixta: capas de 4, 6 y 8 bits con grupos afines de tamaño 64, y normas, escalas y sesgos en BF16. El repositorio ocupa 8,6 GB y se publica bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales. La ventana de contexto soportada varía según el hardware: 8K en equipos de 16 GB y 32K en configuraciones de 24 GB o superiores.

Su relevancia actual radica en que demuestra que un modelo de 14B con buena precisión numérica (92,37 % de acuerdo top-1 en WikiText-2) cabe en un portátil Apple de 16 GB, abriendo la puerta a despliegues locales sin GPU dedicada ni servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia phi3 (según tags del repositorio) |
| Parametros totales | No especificado en la información disponible (basado en microsoft/phi-4) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8K con 16 GB de memoria unificada; 32K con 24 GB o más (según tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits OBS con precisión mixta (4/6/8 bits), grupos afines g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de microsoft/phi-4 (referencia `²2db69c1c`), presentado en los tags del repositorio como familia phi3. Xylolabs aplica una cuantización de posentrenamiento con OBS (Optimal Brain Surgeon) y precisión mixta, asignando 4, 6 u 8 bits según la sensibilidad de cada capa, con grupos afines de 64 elementos. Las normas, escalas y sesgos se mantienen en BF16 para reducir la degradación.numérica.

El autor no documenta el proceso de entrenamiento original de phi-4 (composición del dataset, número de tokens, si hubo RLHF o DPO), por lo que esa información figura como no disponible. La innovación técnica destacable de esta release es la estrategia de cuantización mixta con OBS: frente a la referencia BF16, reporta una KL media de 0,022090 y 92,37 % de acuerdo top-1 en WikiText-2, y KL de 0,011095 con 95,12 % top-1 en prosa reservada. Además se publica una variante de 8 bits (Xylolabs/phi-4-MLX-8bit, 15,58 GB) con KL de 0,000678 y 97,91 % top-1 en WikiText-2.

## Capacidades

- Generación de texto conversacional, tal como indica el pipeline `text-generation` y el tag `conversational`.
- Razonamiento y matemáticas: capacidades heredadas de microsoft/phi-4 (no verificadas en esta cuantización con benchmarks propios).
- Generación de código: capacidad heredada de microsoft/phi-4 (no verificada con benchmarks propios).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card más allá de la mención del prompt de inicio rápido para agentes de programación.
- Capacidades multilingües: no disponible (el campo de idiomas figura como no disponible).
- Modo de pensamiento o etiquetas think: no se menciona en la información disponible.

## Casos de uso

- Asistente de código local en Mac: el modelo puede invocarse con `mlx_lm.generate` desde la terminal o integrarse en editores y agentes de programación locales, aprovechando que cabe en un MacBook Air de 16 GB sin GPU dedicada.
- Atención al cliente automatizada: con hasta 32K de contexto en equipos de 24 GB o más, el modelo puede gestionar conversaciones multi-turno con historial extendido y documentación de referencia dentro del mismo contexto.
- Generación y revisión de documentación técnica: el modelo puede producir borradores de documentación y reescribir secciones largas usando la ventana de 32K, con la ventaja de ejecución 100 % local que elimina la exposición de datos internos a terceros.
- Prototipado y evaluación de modelos en investigación: investigadores pueden ejecutar comparativas locales frente a la referencia BF16 midiendo KL y acuerdo top-1, tal como documenta el autor en su tabla de precisión.
- Educación y experimentación offline: en entornos sin acceso a internet o sin presupuesto de API, el modelo sirve como base para demostraciones de prompting, fine-tuning ligero y análisis de cuantización en Apple Silicon.
- Preprocesado y resumen de contenido en pipelines locales: con 8K de contexto en equipos de 16 GB, se puede usar para resumir artículos, extraer entidades o clasificar textos dentro de un flujo automatizado en un Mac mini de escritorio.
- Despliegue embebido en aplicaciones macOS: al usar MLX y safetensors, puede integrarse en apps nativas de Apple Silicon mediante el framework de MLX, evitando dependencias de CUDA o servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Variante | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (esta release) | 8,57 GB | 0,022090 | 92,37 % | 0,011095 | 95,12 % |
| Xylolabs MLX 8-bit | 15,58 GB | 0,000678 | 97,91 % | 0,000487 | 98,37 % |

## Requisitos de hardware

- Memoria unificada estimada: 16 GB para contexto de 8K; 24, 36, 48, 64, 128 y 256 GB para contexto de 32K, según la tabla oficial del autor.
- Equipos compatibles listados por el autor: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra (todos con Apple Silicon, requisito de MLX).
- Cabe en GPU de consumidor de Apple Silicon (16 GB de memoria unificada), lo que equivale en práctica a un MacBook Air base.
- Despliegue: `mlx_lm.generate --model Xylolabs/phi-4-MLX-4bit --prompt "Hello"`. Opciones alternativas como vLLM, llama.cpp, Ollama o TGI no están soportadas en la información disponible, ya que el formato es MLX y la librería indicada es `mlx`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Precisión | Contexto | Licencia | Plataforma |
|---|---:|---|---:|---|---|
| phi-4-MLX-4bit (esta release) | 8,57 GB | 4-bit OBS mixto (4/6/8) | 8K/32K según RAM | MIT | Apple Silicon (MLX) |
| Xylolabs/phi-4-MLX-8bit | 15,58 GB | 8-bit (ver BENCHMARKS.md del autor) | no disponible | MIT | Apple Silicon (MLX) |
| microsoft/phi-4 (referencia BF16) | no disponible en la información | BF16 | no disponible | MIT | multiplataforma |

## Limitaciones y advertencias

- Al ser una cuantización de 4 bits, existe degradación medible frente a BF16: 92,37 % de acuerdo top-1 en WikiText-2 implica aproximadamente un 7,6 % de tokens en los que el modelo 4-bit difiere de la referencia en la predicción más probable.
- La model card no documenta sesgos conocidos; al heredar la base de microsoft/phi-4, arrastra los sesgos de su dataset de entrenamiento, que no se detalla en la información proporcionada.
- Riesgo de alucinación: no se han publicado métricas de tareas que permitan cuantificarlo en esta cuantización.
- No se especifican los idiomas soportados; no se recomienda asumir cobertura multilingüe sin verificación.
- Restricción de hardware: MLX solo funciona en Apple Silicon; no es desplegable en GPU NVIDIA o AMD sin reconversión del formato de pesos.
- La restricción de contexto (8K en 16 GB, 32K en 24 GB o más) está marcada por el autor como límite práctico según memoria unificada, no necesariamente como límite del modelo original.
- Licencia MIT: permite uso comercial y modificación sin restricciones adicionales documentadas en la información proporcionada.
- El campo de recuento de parámetros del repositorio no está verificado; no debe usarse para inferir el tamaño efectivo de la cuantización.

## Enlaces

- [Hugging Face: Xylolabs/phi-4-MLX-4bit](https://huggingface.co/Xylolabs/phi-4-MLX-4bit)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/phi-4-mlx-4bit/)
- [ml-explore/mlx-lm (GitHub)](https://github.com/ml-explore/mlx-lm)
- [microsoft/phi-4 (Hugging Face)](https://huggingface.co/microsoft/phi-4)
- [Xylolabs/phi-4-MLX-8bit (Hugging Face)](https://huggingface.co/Xylolabs/phi-4-MLX-8bit)
- [BENCHMARKS.md (repositorio del modelo)](./BENCHMARKS.md)
