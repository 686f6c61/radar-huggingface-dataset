# Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit

## Resumen

Sophon-Realtime-32B-Flash-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Sophon-Realtime-32B-Flash-BF16, desarrollado originalmente por adventists-ai y cuantizado por Xylolabs para su ejecución en Apple Silicon. El modelo base pertenece a la familia Qwen3 (según los tags del repositorio) y cuenta con 32.762.123.264 parámetros totales, lo que lo sitúa en la categoría de modelos densos de 32B orientados a generación de texto y conversación.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 32B en hardware de consumo de Apple con memoria unificada a partir de 36 GB, manteniendo una ventana de contexto de 32K tokens. La cuantización emplea una técnica mixta OBS (Optimal Brain Surgeon) con precisión de 4, 6 y 8 bits según la sensibilidad de cada capa, junto con normas, escalas y sesgos en BF16, lo que reduce el tamaño del repositorio a 18,98 GB frente a los 34,81 GB de la versión de 8 bits.

El modelo se publica bajo licencia Apache 2.0 y está pensado para despliegues locales en macOS mediante la librería MLX. No se dispone de información sobre los idiomas soportados ni sobre datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, según tags del repositorio) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit OBS mixta (4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16); existe también variante MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Sophon-Realtime-32B-Flash-BF16 de adventists-ai, un transformer denso de 32B parámetros etiquetado como perteneciente a la familia Qwen3. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones arquitectónicas concretas más allá de lo que implica la familia Qwen3.

La aportación técnica de esta ficha es el proceso de cuantización realizado por Xylolabs: una cuantización afín de grupo 64 con asignación mixta de precisión (4, 6 y 8 bits) guiada por el método OBS (Optimal Brain Surgeon), que utiliza información de la matriz Hessiana para decidir qué pesos toleran menor precisión. Las normas, escalas y sesgos se mantienen en BF16. La model card reporta métricas de fidelidad frente al modelo BF16 de referencia: divergencia KL media de 0,019234 y acuerdo top-1 del 94,64 % en WikiText-2, y KL de 0,013142 con top-1 del 95,30 % en prosa reservada.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation, conversational).
- Razonamiento y generación de código: capacidades esperables de la familia Qwen3, aunque no se documentan explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados en el repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución local en Apple Silicon mediante MLX, con ventana de 32K tokens.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar diálogos multi-turno con hasta 32K tokens de contexto ejecutándose íntegramente en un MacBook Pro de 36 GB, sin depender de servicios en la nube.
- Prototipado de aplicaciones de texto en Apple Silicon: desarrolladores que quieran validar prompts, flujos conversacionales o pipelines de generación en hardware local antes de desplegar en servidores, usando `mlx_lm.generate` como punto de entrada.
- Procesamiento de documentos largos en local: con 32K tokens de contexto es viable resumir, extraer información o responder preguntas sobre contratos, informes o artículos sin salir del dispositivo.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse en local, el modelo permite autocompletar o explicar código sin enviar el código fuente a terceros, siempre que se validen sus capacidades reales en esta tarea.
- Investigación sobre cuantización: el repositorio incluye métricas de KL y acuerdo top-1 frente a BF16, lo que lo convierte en un banco de pruebas útil para estudiar el impacto de la cuantización mixta OBS en modelos de 32B.
- Educación y experimentación sin GPU: estudiantes e investigadores sin acceso a GPUs pueden ejecutar un modelo de 32B en un Mac Studio o MacBook Pro, comparando la variante de 4 bits con la de 8 bits.
- Despliegue en estaciones de trabajo de estudio: con 64 GB o 128 GB de memoria unificada se puede mantener el modelo cargado de forma persistente para tareas de generación por lotes.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo se reportan métricas de fidelidad de la cuantización frente al modelo BF16 de referencia:

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 34,81 GB | 18,98 GB |
| WikiText-2 KL | 0,001346 | 0,019234 |
| WikiText-2 top-1 | 98,54 % | 94,64 % |
| Held-out KL | 0,000927 | 0,013142 |
| Held-out top-1 | 98,88 % | 95,30 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 18,98 GB; se necesita margen adicional para el contexto KV y el runtime de MLX.
- Según la model card, cabe con 32K de contexto en: MacBook Pro de 36 GB, MacBook Pro / Mac mini de 48 GB, MacBook Pro / Mac Studio de 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB.
- GPU recomendadas: hardware Apple Silicon con memoria unificada; no se documenta soporte para GPUs NVIDIA (A100, H100, RTX 4090) en esta variante MLX.
- Cabe en GPU de consumo Apple: sí, desde 36 GB de memoria unificada.
- Opciones de despliegue: librería MLX (`mlx_lm.generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-MLX-4bit | 32,76B | 32K | MLX safetensors 4-bit | Apache 2.0 | Hugging Face (0 descargas) |
| Sophon-Realtime-32B-Flash-MLX-8bit | 32,76B | 32K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Sophon-Realtime-32B-Flash-BF16 (base) | 32,76B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento con modelos de otras familias de tamaño similar.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce degradación medible: el acuerdo top-1 con BF16 cae al 94,64 % en WikiText-2 frente al 98,54 % de la variante de 8 bits.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción ni validación externa.
- No se declaran idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano sin evaluación previa.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no deben asumirse en producción.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de seguridad o sesgo en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no están documentados en esta ficha, por lo que conviene revisar la licencia y condiciones del modelo original de adventists-ai.
- Esta variante está ligada a MLX y Apple Silicon; no es directamente portable a ecosistemas CUDA sin reconversión.
- La fecha de creación indicada (2026-12-03) es futura respecto a la información habitual de repositorios; conviene verificar la vigencia del repositorio antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Variante 8-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
