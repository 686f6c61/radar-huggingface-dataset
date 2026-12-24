# Xylolabs/Qwen2.5-14B-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-14B-MLX-4bit es una cuantización en 4 bits realizada por Xylolabs del modelo Qwen/Qwen2.5-14B de Alibaba, empaquetada en el formato MLX para su ejecución en hardware Apple Silicon. El modelo base es un transformer denso de 14.000 millones de parámetros, orientado a generación de texto y conversación, con soporte multilingüe amplio y una ventana de contexto nativa de hasta 32.768 tokens. La cuantización emplea un esquema mixto de 4, 6 y 8 bits con escala de grupo de 64, manteniendo normas, escalas y sesgos en BF16.

La relevancia de esta distribución radica en que permite ejecutar un modelo de 14B en MacBooks y Mac minis con 16 GB de memoria unificada, algo imposible con los pesos en BF16 (que ocuparían aproximadamente 28 GB). El repositorio ocupa 8,54 GB, lo que encaja en el perfil de un MacBook Air o Mac mini de 16 GB con contexto limitado a 8K, o en equipos de 24 GB o más con los 32K completos. El modelo se distribuye bajo licencia Apache 2.0 y está pensado para desarrolladores que quieran inferencia local en macOS sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), cuantización mixta 4/6/8 bits con grupo de 64 |
| Parametros totales | 14.000 millones (base Qwen2.5-14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens (8K en equipos de 16 GB) |
| Tipos de cuantizacion | MLX 4-bit mixto (4/6/8 bits, affine g=64), con variante 8-bit disponible por separado |
| Idiomas soportados | No disponibles en la ficha; el modelo base Qwen2.5 es multilingüe (29 idiomas según su documentación oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es la arquitectura Qwen2, un transformer decoder-only denso con atención de múltiples cabezas y RoPE, optimizado para conversación y generación de texto. Esta versión no modifica la arquitectura, sino que aplica una cuantización post-entrenamiento en MLX: los pesos se agrupan en bloques de 64 y se asignan a 4, 6 u 8 bits según el análisis de destrucción de cuantización (OBS, Optimal Brain Surgery, en terminología de la model card), mientras que normas, escalas y sesgos se conservan en BF16 para minimizar la pérdida de precisión.

No hay información en la ficha sobre los datos de entrenamiento del modelo original (número de tokens, composición del dataset o uso de RLHF/DPO), por lo que debe consultarse la documentación oficial de Qwen2.5. La innovación técnica destacable de esta distribución es la cuantización mixta por sensibilidad, que consigue una divergencia KL media de 0,068835 en WikiText-2 frente a la referencia BF16, con una concordancia top-1 del 90,77 %. La variante 8-bit, de 15,69 GB, reduce la divergencia a 0,0016859 y eleva la concordancia top-1 al 97,65 %.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento general y matemáticas (capacidades heredadas del base Qwen2.5-14B).
- Generación de código y soporte de tool calling / function calling (heredado del base).
- Capacidades multilingües amplias, incluido español, inglés, chino y otros idiomas del modelo base.
- Modo de razonamiento innovadorado mediante las etiquetas think del modelo base (no verificado en esta cuantización concreta).
- Inferencia local en Apple Silicon mediante MLX y mlx-lm.
- No incluye visión ni procesamiento de audio: es un modelo puramente de texto.

## Casos de uso

- Asistente de programación local: un desarrollador en un MacBook Pro de 24 GB puede ejecutar el modelo con `mlx_lm.generate` para autocompletar y revisar código sin enviar datos a servidores externos, usando los 32K tokens de contexto para mantener el fichero y los últimos cambios en la ventana.
- Atención al cliente automatizada: conversaciones multi-turno con contexto de hasta 32K tokens en un Mac mini de 24 GB, suficiente para mantener el historial de una sesión o varias consultas encadenadas.
- Procesamiento de documentos largos en local: resumen y extracción de información de informes, contratos o actas, aprovechando los 32K tokens para incluir el documento completo en el prompt.
- Prototipado de agentes con tool calling: integración en flujos de razonamiento multi-paso con llamadas a herramientas, ejecutando el modelo en segundo plano en Apple Silicon sin coste de API.
- Traducción y generación multilingüe: traducción de textos técnicos o atención en varios idiomas aprovechando el soporte multilingüe del base, con la ventaja de no depender de conexión.
- Análisis de datos exploratorio: generación de consultas SQL, explicaciones de esquemas y transformaciones de datos sobre datasets medianos que quepan en el contexto.
- Estudio e investigación offline: reproducción de experimentos con un modelo de 14B en portátiles o estaciones de trabajo sin GPU NVIDIA, útil para trabajo de campo o entornos con conectividad limitada.

## Benchmarks y rendimiento

La model card solo reporta métricas de fidelidad frente a la referencia BF16, no benchmarks estándar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 8,54 GB | 0,068835 | 90,77 % | 0,015175 | 94,10 % |
| Xylolabs MLX 8-bit | 15,69 GB | 0,0016859 | 97,65 % | 0,0007451 | 98,23 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta cuantización concreta. Debe consultarse la ficha del modelo base Qwen2.5-14B para esas métricas.

## Requisitos de hardware

- VRAM/unified memory estimada: 8,54 GB de pesos; el modelo entra en equipos con 16 GB de memoria unificada (contexto limitado a 8K) y con 24 GB o más (contexto completo de 32K).
- GPU recomendadas: Apple Silicon M1/M2/M3/M4 en MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra. No está preparado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, pero solo en Apple Silicon; en consumer GPU NVIDIA el formato MLX no es directamente utilizable.
- Opciones de despliegue: librería MLX y mlx-lm (comando `mlx_lm.generate`), con guía adicional en el Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-MLX-4bit | 14B | 32K | MLX 4-bit mixto | Apache 2.0 | Hugging Face, 8,54 GB |
| Xylolabs/Qwen2.5-14B-MLX-8bit | 14B | 32K | MLX 8-bit | Apache 2.0 | Hugging Face, 15,69 GB |
| Qwen/Qwen2.5-14B (base) | 14B | 32K | BF16 | Apache 2.0 | Hugging Face, ~28 GB |
| Quantizaciones GGUF 4-bit de Qwen2.5-14B | 14B | 32K | GGUF Q4_K_M | Apache 2.0 | Varias, ecosistema llama.cpp |

La comparativa principal es con la variante 8-bit del mismo autor, que sacrifica 7,15 GB adicionales a cambio de una divergencia KL 40 veces menor y una concordancia top-1 7 puntos porcentuales mayor. Frente a cuantizaciones GGUF para llama.cpp, la ventaja de esta distribución es la integración nativa en MLX para Apple Silicon, mientras que GGUF es más portable en CPU y GPU.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión medible: la concordancia top-1 del 90,77 % y la divergencia KL de 0,068835 implican que aproximadamente un 9 % de los tokens generados pueden diferir de la referencia BF16, algo relevante en tareas de código o matemáticas.
- El formato MLX solo se ejecuta en Apple Silicon; en otros entornos hay que recurrir al modelo base o a otras cuantizaciones.
- No hay información sobre sesgos del modelo base en esta ficha; deben consultarse las limitaciones documentadas por Qwen.
- Riesgo de alucinación inherente a los modelos generativos; la cuantización 4-bit puede amplificarlo en tareas de razonamiento largo.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar la licencia del modelo base Qwen2.5-14B por si el autor original añade términos adicionales.
- Los benchmarks de calidad estándar del base (MMLU, HumanEval) no están verificados para esta cuantización concreta; el uso en producción debería validarse con evaluaciones propias.
- El repositorio tiene solo 286 descargas y 0 likes en la fecha de consulta, lo que indica un ecosistema de usuarios muy reducido y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
