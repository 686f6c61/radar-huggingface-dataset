# Xylolabs/Ling-3.0-tiny-MLX-8bit

## Resumen

Ling-3.0-tiny-MLX-8bit es una cuantización en 8 bits del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs y empaquetada específicamente para Apple Silicon mediante la librería MLX de Apple. El modelo base emplea la arquitectura `bailing_hybrid` (un diseño híbrido propietario de inclusionAI) y está orientado a generación de texto y conversación. Esta variante cuantizada reduce el peso del modelo a 8,868 GB en disco, lo que permite ejecutarlo en equipos con memoria unificada desde 16 GB.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en Mac para un modelo conversacional reciente, con métricas de fidelidad frente a la referencia BF16 medidas en KL divergence y top-1 token agreement. Es una de las cuatro cuantizaciones publicadas por Xylolabs (3, 4, 6 y 8 bits) y la de mayor precisión de la serie, manteniendo un 95,44 % de coincidencia top-1 en WikiText-2 respecto al modelo original.

La información disponible sobre el modelo base (parámetros totales, longitud de contexto nativa, datos de entrenamiento) es escasa en la model card; los datos que se indican como "no disponible" no aparecen en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (modelo base inclusionAI/Ling-3.0-tiny) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según tabla de hardware; 8K en configuraciones de 16 GB) |
| Tipos de cuantizacion | 8-bit (MLX); la serie incluye también 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX quantized) |
| Tamano del repo | 8,9 GB |
| Libreria | mlx (mlx-lm) |
| Modelo base | inclusionAI/Ling-3.0-tiny (commit 9a98e35f) |
| Pipeline | text-generation |
| Descargas | 250 |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.0-tiny, cuya arquitectura se identifica en los tags como `bailing_hybrid`. Se trata de un diseño híbrido (previsiblemente combinando mecanismos de atención con componentes recurrentes o de estado, aunque la model card no detalla la composición exacta). No se dispone de información sobre el número de parámetros totales, el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas del base más allá del propio carácter híbrido de la arquitectura.

Esta variante concreta es una cuantización post-entrenamiento en 8 bits realizada con el formato MLX de Apple. La model card reporta métricas de fidelidad frente a la referencia BF16: KL divergence media y acuerdo top-1 en WikiText-2, un conjunto de chat y prosa reservada. El proceso de cuantización no se describe en detalle (no se especifica si es GPTQ, AWQ u otra técnica), aunque el repositorio asociado del autor (`XylolabsInc/tensix-bfp-gptq`) sugiere el uso de GPTQ sobre representaciones BFP.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Conversación multi-turno con ventana de contexto de hasta 32K tokens en configuraciones de 24 GB o más de memoria unificada.
- Ejecución local en Apple Silicon mediante `mlx_lm.generate`.
- Cuantización de 8 bits con alta fidelidad respecto al modelo BF16 (95,44 % de coincidencia top-1 en WikiText-2).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o visión: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno con hasta 32K tokens de contexto en equipos con 24 GB o más de memoria unificada, sin depender de servicios en la nube ni de conectividad.
- Prototipado de aplicaciones de chat en Apple Silicon: gracias a la integración con `mlx-lm`, un desarrollador puede ejecutar el modelo con un único comando (`mlx_lm.generate`) y validar prompts y flujos conversacionales antes de desplegar en producción.
- Evaluación de cuantizaciones para investigación: la model card publica métricas de KL divergence y top-1 frente a BF16, lo que permite usar esta variante como referencia de calidad para estudiar el impacto de la cuantización en modelos híbridos.
- Procesamiento de documentos largos en local: con 32K de contexto, el modelo puede resumir o extraer información de documentos extensos en un MacBook Pro o Mac Studio, manteniendo los datos en el dispositivo.
- Desarrollo de demos y aplicaciones de escritorio: el tamaño de 8,868 GB y la licencia MIT permiten integrar el modelo en aplicaciones macOS distribuidas sin restricciones comerciales de licencia.
- Benchmarking de hardware Apple: la tabla de requisitos de memoria por configuración (16 GB a 256 GB) lo convierte en una referencia útil para medir rendimiento y capacidad de contexto en distintas configuraciones de memoria unificada.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,868 | 0,011073 | 95,44 % | 0,005724 | 96,97 % | 0,008039 | 95,87 % | 6/7 |
| Xylolabs MLX 6-bit | 6,607 | 0,016817 | 94,14 % | 0,008599 | 96,29 % | 0,012662 | 94,72 % | 6/7 |
| Xylolabs MLX 4-bit | 5,521 | 0,061203 | 89,65 % | 0,027711 | 93,25 % | 0,038613 | 90,60 % | 6/7 |
| Xylolabs MLX 3-bit | 4,062 | 0,189333 | 81,98 % | 0,090432 | 87,89 % | 0,130691 | 83,74 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 16 GB (MacBook Air / Mac mini), con contexto limitado a 8K.
- Memoria unificada recomendada: 24 GB o más (MacBook Pro / Mac mini / Mac Studio), con contexto de 32K.
- Configuraciones soportadas según la model card: 16 GB, 24 GB, 36 GB, 48 GB, 64 GB, 128 GB y 256 GB de memoria unificada.
- GPU: exclusivamente Apple Silicon (MLX no soporta CUDA; no se indica compatibilidad con GPU NVIDIA ni AMD).
- Tamaño en disco: 8,868 GB para el modelo en 8 bits.
- Despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Ling-3.0-tiny-MLX-8bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativas de menor huella: las variantes 6-bit (6,607 GB), 4-bit (5,521 GB) y 3-bit (4,062 GB) del mismo autor, para equipos con menos memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Ling-3.0-tiny MLX 8-bit | no disponible | 32K | MLX safetensors 8-bit | MIT | 95,44 % top-1 en WikiText-2 frente a BF16 |
| Xylolabs Ling-3.0-tiny MLX 6-bit | no disponible | 32K | MLX safetensors 6-bit | MIT | 94,14 % top-1; 6,607 GB |
| Xylolabs Ling-3.0-tiny MLX 4-bit | no disponible | 32K | MLX safetensors 4-bit | MIT | 89,65 % top-1; 5,521 GB |
| inclusionAI/Ling-3.0-tiny (BF16) | no disponible | no disponible | safetensors BF16 | no disponible | Referencia de fidelidad |

No se dispone de datos de modelos comparables de otros autores (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de la cuantización.
- Riesgo de alucinación: no evaluado en la información disponible; la única verificación publicada es un "answer check" de 6/7 aciertos.
- Idiomas soportados: no informados, por lo que no se puede garantizar calidad multilingüe.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones relevantes; no obstante, la licencia del modelo base inclusionAI/Ling-3.0-tiny no se detalla en la información proporcionada y conviene verificarla antes de producción.
- Compatibilidad limitada: el formato MLX solo funciona en Apple Silicon; no es desplegable en GPU NVIDIA/AMD ni en servidores x86 convencionales.
- La cuantización introduce degradación medible: el KL divergence en WikiText-2 pasa de 0,011 (8-bit) a 0,189 (3-bit), con caída de top-1 de 95,44 % a 81,98 %.
- El contexto efectivo se reduce a 8K en equipos de 16 GB de memoria unificada.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El modelo base es reciente (commit 9a98e35f) y la documentación sobre su entrenamiento y capacidades es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante 6-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-3bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/ling-3.0-tiny-mlx-8bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
