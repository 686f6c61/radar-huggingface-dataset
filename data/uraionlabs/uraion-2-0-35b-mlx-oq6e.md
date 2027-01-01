# UraionLabs/Uraion-2.0-35B-MLX-oQ6e

## Resumen
Uraion-2.0-35B-MLX-oQ6e es una cuantización en formato MLX optimizada para Apple Silicon del modelo base UraionLabs/Uraion-2.0-35B, un modelo de lenguaje de arquitectura MoE con 35B parámetros totales y 3B activos (denominación 35B-A3B). El modelo emplea una arquitectura híbrida que combina capas DeltaNet con mezcla de expertos y un mecanismo de atención que soporta hasta 1M de tokens de contexto, orientado a tareas de razonamiento, generación de código, ingeniería de software, agentes y llamadas a herramientas. La versión cuantizada aquí presentada alcanza 48,72 GB en disco con 6,86 bits por peso efectivos y 30,80 GB residentes en memoria unificada mediante tablas PLE mapeadas por SSD.

Esta ficha corresponde a una cuantización experimental generada con oMLX 0.8.10.dev2 mediante cuantización por matriz de importancia (imatrix) con tamaño de grupo 64 y calibración en bfloat16. El objetivo de esta build es permitir la ejecución local en equipos con Apple Silicon y memoria unificada de 48 GB o más, manteniendo una fidelidad cuantitativa con pérdida mínima: KLD media de 0,0269 nats y divergencia top-1% del 5,80% frente a los logits de referencia en BF16.

La relevancia de esta versión radica en que ofrece una alternativa de 6 bits para despliegue privado y local en macOS con Metal, orientada a flujos de trabajo de agentes de código y razonamiento con ahorro de tokens (razonamiento conciso), aunque el modelo base y la cuantización tienen estado experimental y la información de benchmarks públicos disponible es limitada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con DeltaNet (qwen4_moe), 35B-A3B |
| Parametros totales | 35B (según tags del autor; recuento no verificado) |
| Parametros activos | 3B (según tags del autor; recuento no verificado) |
| Longitud de contexto | 1M tokens (según tags del autor) |
| Tipos de cuantizacion | MLX oQ6e (6 bits efectivos, 6,86 BPW, group_size=64, imatrix, mixed-precision) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); cuantización general en GGUF también disponible en el mismo proyecto |

## Arquitectura y entrenamiento
El modelo base Uraion-2.0-35B emplea una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, combinando bloques DeltaNet con capas de MoE. Soporta una ventana de contexto declarada de 1M tokens y está etiquetado para tareas de razonamiento, código, agentes y llamadas a herramientas, con un modo de razonamiento conciso orientado a reducir el número de tokens de razonamiento (el autor declara una reducción del 39,5% frente a Qwen4-35B-A3B en tareas multi-dominio, según la tabla de benchmarks del modelo padre).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF/DPO. La cuantización oQ6e se generó a partir del checkpoint BF16 sin cuantizar mediante cuantización por matriz de importancia (imatrix) con group_size=64, calibración en bfloat16 y streaming de capas; la fidelidad se evaluó con una rebanada pública de retención de 64×512 tokens (WikiText-2, MBPP y MMLU STEM) comparando logits en float32, con una PPL de referencia de 4,872.

## Capacidades
- Generación de texto y conversación multi-turno.
- Razonamiento y modo de pensamiento conciso, con etiquetas think para control de esfuerzo de razonamiento.
- Generación de código y tareas de ingeniería de software (SWE, HumanEval, MBPP).
- Matemáticas (GSM8K, GPQA) y razonamiento científico.
- Llamada a herramientas y funciones (tool calling / function calling).
- Flujos de agentes y razonamiento multi-paso.
- Contexto largo declarado de hasta 1M tokens.
- Capacidades de visión según los tags (mlx-vlm): capacidades multimodales declaradas por el autor, aunque no se detallan experimentos concretos en la información disponible.
- Multilingüe limitado al inglés según la model card.

## Casos de uso
- Agente de programación local en macOS: el modelo permite usar tool calling y razonamiento multi-paso para editar código, ejecutar tests y resolver tareas SWE en un entorno privado sin enviar datos a la nube, aprovechando la ventana de contexto declarada de 1M tokens.
- Asistente de IDE en equipos Apple Silicon con 48 GB o más de memoria unificada: mediante mlx-lm/mlx-vlm se puede integrar en flujos de autocompletado y revisión de código con contexto largo de repositorio.
- Atención al cliente técnica multi-turno: el contexto de 1M tokens permite mantener historiales extensos y documentación de referencia en la misma ventana sin truncamiento agresivo.
- Generación y reparación de código en pipelines de CI/CD: el soporte de function calling permite conectar el modelo a herramientas de compilación, ejecución de tests y análisis estático para proponer parches automáticos.
- Investigación reproducible y evaluación privada: el modelo Apache 2.0 puede ejecutarse offline para estudios que requieran confidencialidad de datos, con la cuantización oQ6e como compromiso entre tamaño y fidelidad (KLD 0,0269).
- Tutoría y resolución de problemas matemáticos: el modo de razonamiento conciso reduce el consumo de tokens en problemas GSM8K/GPQA, útil en entornos con límites de contexto o presupuesto computacional.
- Prototipado de capacidades multimodales: los tags mlx-vlm indican soporte de vision en el ecosistema MLX, aplicable a transcripción y análisis de imágenes en pruebas locales, aunque no se ofrecen benchmarks concretos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks propios de esta build MLX en la información disponible. La model card indica explícitamente que los benchmarks del modelo padre no se volvieron a ejecutar en esta build MLX. Se muestran aquí únicamente como referencia del modelo padre, medidos con llama.cpp b13733 (UD-IQ4_XS + delta float32, NVIDIA L4 24 GB, temperature 0,0, seed 42, reasoning_effort high):

| Benchmark (referencia del padre) | Items | Uraion 2.0 35B | Qwen4-35B-A3B | Delta tokens de pensamiento |
|---|---:|---:|---:|---:|
| Held-out multi-dominio global | 500 | 85,2% (426/500) | 80,8% (404/500) | −39,5% |

Métricas de fidelidad de la cuantización oQ6e frente a BF16 (no son benchmarks de tarea, sino de cuantización):

| Métrica | Valor oQ6e | Referencia BF16 |
|---|---:|---:|
| Mean KLD | 0,0269 nats | 0 (referencia) |
| Top-1% divergencia | 5,80% | 0% |
| Delta PPL | +0,28% | PPL 4,872 |
| BPW efectivo | 6,86 | 16 (BF16) |
| Tamaño en disco | 48,72 GB | — |
| Memoria residente (PLE SSD-mapped) | 30,80 GB | — |

## Requisitos de hardware
- VRAM/memoria unificada estimada: 48 GB+ de RAM sugerida por el autor para esta build oQ6e; 30,80 GB residentes con la tabla PLE mapeada por SSD y margen para macOS y caché KV.
- GPU recomendadas: equipos Apple Silicon con memoria unificada de 48 GB o más (por ejemplo, Mac Studio M2 Ultra/M3 Ultra de 64 GB+); el autor sugiere 48 GB+ para oQ6e.
- ¿Cabe en GPU de consumo? En Apple Silicon sí, siempre que la memoria unificada sea de 48 GB o superior; en GPUs NVIDIA no aplica directamente porque este formato es MLX (Metal).
- Opciones de despliegue: MLX / oMLX 0.8.10.dev2, mlx-lm y mlx-vlm; el proyecto ofrece además una versión GGUF para otras plataformas.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Uraion-2.0-35B-MLX-oQ6e (esta build) | 35B totales / 3B activos | 1M (declarado) | KLD 0,0269; top-1% 5,80%; sin benchmarks propios en MLX | Apache 2.0 | Hugging Face, MLX (Apple Silicon) |
| Uraion-2.0-35B-MLX-oQ4e | 35B / 3B | 1M | KLD 0,0563; top-1% 8,27%; 35,22 GB | Apache 2.0 | Hugging Face, MLX |
| Uraion-2.0-35B-MLX-oQ8e | 35B / 3B | 1M | KLD 0,0246; top-1% 5,62%; 62,04 GB | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B | 35B / 3B | No disponible | 80,8% en held-out multi-dominio (referencia del autor) | No disponible | Referencia empleada por el autor |

## Limitaciones y advertencias
- Modelo etiquetado como experimental por el autor: no debe asumirse estabilidad de producción sin validación propia.
- La cuantización introduce divergencia frente a BF16: 5,80% top-1% y KLD 0,0269; en tareas sensibles a precisión (matemáticas, código) conviene comparar con oQ8e o la versión GGUF.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está evaluado.
- Contexto: la longitud de 1M tokens está declarada en tags, pero no hay benchmarks de recuperación en contexto largo en la información disponible.
- Sesgos: no se documentan análisis de sesgo en la model card.
- Riesgo de alucinación: no disponible; el modelo de razonamiento conciso puede omitir pasos intermedios y aumentar el riesgo en tareas de alta precisión.
- Licencia Apache 2.0: permite uso comercial con atribución; verificar el archivo LICENSE en el repositorio y las condiciones del modelo base.
- Requisitos: esta build MLX es específica de Apple Silicon/Metal; en otras plataformas debe usarse la versión GGUF del proyecto.
- El tamaño del repo (48,7 GB) exige almacenamiento y ancho de banda significativos; la tabla PLE mapeada por SSD implica dependencia del rendimiento del disco.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ6e
- Modelo base BF16: https://huggingface.co/UraionLabs/Uraion-2.0-35B
- Versión GGUF: https://huggingface.co/UraionLabs/Uraion-2.0-35B-GGUF
- Colección Uraion-2.0: https://huggingface.co/collections/UraionLabs/uraion-20-6b369436e4e58d34941122d7
- Build hermana oQ8e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ8e
- Build hermana oQ5e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ5e
- Build hermana oQ4e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ4e
- Build hermana oQ3.5e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3.5e
- Build hermana oQ3e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3e
- Build hermana oQ2.7e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2.7e
- Build hermana oQ2.5e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2.5e
- Build hermana oQ2e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2e
- Licencia: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ6e/blob/main/LICENSE
- Sitio del autor: https://uraionlabs.com/
