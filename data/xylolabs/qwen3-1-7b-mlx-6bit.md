# Xylolabs/Qwen3-1.7B-MLX-6bit

## Resumen

Qwen3-1.7B-MLX-6bit es una versión cuantizada a 6 bits en formato MLX del modelo Qwen3-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba. La conversión y cuantización corre a cargo de Xylolabs, que publica esta variante optimizada para ejecución en hardware Apple Silicon mediante el framework MLX. El modelo base pertenece a la generación Qwen3, una familia de modelos densos y MoE centrada en razonamiento, seguimiento de instrucciones y capacidades de agente.

El modelo resuelve el problema de desplegar un LLM de 1.700 millones de parámetros en equipos con memoria unificada limitada, manteniendo una fidelidad alta respecto al modelo BF16 de referencia. Con un tamaño de repositorio de 1,5 GB, el checkpoint cuantizado reduce a la mitad el peso del original y conserva una divergencia KL de 0,0054 en WikiText-2 y un 96,82 % de coincidencia top-1, lo que lo hace adecuado para prototipado local y aplicaciones conversacionales en Mac.

La relevancia actual radica en que combina la ventana de contexto de 32.768 tokens del Qwen3 original, el soporte de modo thinking y no-thinking, y tool calling, todo ello en un paquete que cabe en un portátil Apple. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 28 capas, GQA con 16 cabezas Q y 8 KV |
| Parametros totales | 1.720.574.976 (1,7B); 1,4B sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien variantes de 8 y 4 bits |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun Qwen3); lista concreta no disponible en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado a 6 bits) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer causal denso de 28 capas con atención de consultas agrupadas (GQA), 16 cabezas para Q y 8 para KV, y 1.400 millones de parámetros no-embedding sobre un total de 1.700 millones. El entrenamiento original incluye una fase de preentrenamiento seguida de post-entrenamiento con alineación de preferencias humanas, orientado a razonamiento, seguimiento de instrucciones, escritura creativa y capacidades de agente. La model card de Qwen3 menciona soporte nativo para alternar entre modo thinking y no-thinking dentro del mismo modelo, mediante etiquetas think en la plantilla de chat.

La contribución de Xylolabs es la cuantización a 6 bits en MLX, un framework de arrays para Apple Silicon. El autor reporta métricas de fidelidad medidas contra una referencia BF16 en GPU completa: divergencia KL de 0,005406 en WikiText-2, 0,006347 en el conjunto de chat y 0,005015 en held-out, con coincidencia top-1 del 96,82 %, 96,69 % y 95,92 % respectivamente, y una comprobación de respuesta de 6 sobre 7. No se detalla la composición exacta del dataset de calibración ni el número de tokens empleados en el post-entrenamiento del modelo base en la información disponible.

## Capacidades

- Generación de texto y diálogo multi-turno con contexto de hasta 32.768 tokens.
- Razonamiento lógico y matemático, con modo thinking para cadenas de razonamiento extendidas.
- Generación de código y tareas de programación.
- Cambio entre modo thinking y no-thinking dentro del mismo modelo, controlado por la plantilla de chat.
- Soporte de tool calling y function calling en ambos modos.
- Capacidades de agente para tareas multi-paso con integración de herramientas externas.
- Seguimiento de instrucciones multilingüe y traducción en más de 100 idiomas y dialectos.
- Escritura creativa y role-playing con alineación de preferencias humanas.
- Inferencia local en Apple Silicon mediante MLX.

## Casos de uso

- Asistente de código en local: integrado en un IDE sobre un Mac, el modelo genera y explica fragmentos de código con contexto de hasta 32.768 tokens, suficiente para mantener varios ficheros abiertos en la conversación.
- Atención al cliente automatizada: gestión de conversaciones multi-turno con historial largo gracias a la ventana de contexto, desplegado en un portátil o mini para entornos de desarrollo y demos.
- Prototipado de agentes con herramientas: el soporte de tool calling y razonamiento multi-paso permite construir flujos que consultan APIs, bases de datos o servicios externos antes de responder.
- Traducción y asistencia multilingüe: con más de 100 idiomas soportados, útil para preprocesar o traducir documentación y correos en pipelines locales.
- Razonamiento matemático asistido: el modo thinking permite resolver problemas paso a paso, útil en herramientas educativas o de análisis que corren en el dispositivo.
- Generación de documentación técnica: redacción de READMEs, comentarios de código y guías a partir de especificaciones, con la ventaja de no enviar datos a la nube.
- Análisis de textos largos offline: resumen y extracción de información de documentos de hasta 32.000 tokens en entornos sin conexión o con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Metrica | 6-bit | 8-bit | 4-bit |
|---|---:|---:|---:|
| Tamano | 1,50 GB | 1,83 GB | 0,99 GB |
| WikiText-2 KL | 0,005406 | 0,003834 | 0,096942 |
| WikiText-2 top-1 | 96,82 % | 97,25 % | 86,67 % |
| Chat KL | 0,006347 | 0,004314 | 0,104359 |
| Chat top-1 | 96,69 % | 97,22 % | 87,96 % |
| Held-out KL | 0,005015 | 0,004460 | 0,095403 |
| Held-out top-1 | 95,92 % | 96,55 % | 85,04 % |
| Answer check | 6/7 | no disponible | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 1,5 GB para los pesos en 6 bits, más overhead de activaciones y contexto; en la práctica, entre 2 y 4 GB según longitud de contexto.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. Cabe en cualquier Mac con 8 GB de memoria unificada o superior.
- GPU dedicadas: el formato MLX no está pensado para CUDA; para A100, H100 o RTX 4090 conviene usar el checkpoint original Qwen/Qwen3-1.7B o variantes GGUF.
- Despliegue: MLX (mlx-lm) como runtime principal; para otros entornos, usar el modelo base con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-6bit | 1,7B | 32.768 | MLX safetensors 6-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,7B | 32.768 | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,7B | 32.768 | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,7B | 32.768 | safetensors BF16 | Apache 2.0 | Hugging Face |

La variante de 6 bits ofrece un equilibrio entre tamaño (1,50 GB) y fidelidad (KL de 0,0054), frente al 8-bit (1,83 GB, KL de 0,0038) y el 4-bit (0,99 GB, KL de 0,0970). Para comparaciones con modelos de otros fabricantes del mismo rango de parámetros, no se dispone de datos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 1,7B parámetros: capacidad de razonamiento y conocimiento factual limitada frente a modelos de mayor tamaño; mayor riesgo de alucinación en dominios especializados.
- La cuantización a 6 bits introduce una divergencia medible respecto al BF16 (KL de 0,0054), aceptable para la mayoría de usos pero no despreciable en tareas sensibles a la precisión.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a CUDA sin reconvertir.
- Sesgos conocidos del modelo base Qwen3 no detallados en la información disponible; se recomienda evaluación específica antes de producción.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales para usos comerciales concretos.
- Riesgo de repeticiones infinitas en generación: la model card de Qwen3 recomienda ajustar los parámetros de muestreo y fijar presence_penalty en 1,5.
- Requiere versiones recientes del runtime (transformers 4.51.0 o superior para el modelo base; mlx-lm actualizado para el checkpoint cuantizado).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
