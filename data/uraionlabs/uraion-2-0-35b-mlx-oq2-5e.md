# UraionLabs/Uraion-2.0-35B-MLX-oQ2.5e

## Resumen

Uraion-2.0-35B-MLX-oQ2.5e es una cuantización de precisión mixta en formato MLX del modelo Uraion-2.0-35B, desarrollada por UraionLabs y orientada a ejecución local en Apple Silicon. Se ha generado directamente desde el checkpoint BF16 sin cuantizar mediante la cuantización mejorada `oQe` con matrices de importancia de oMLX (`0.8.10.dev2`), con `group_size=64` y calibración en BF16 por capas.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura `qwen4_moe`, etiquetado como `35b-a3b` (35.000 millones de parámetros totales y 3.000 millones activos), con soporte declarado de contexto de 1M de tokens y DeltaNet. Esta variante concreta pesa 27,83 GB en disco, con 15,03 GB residentes gracias a la tabla PLE mapeada en SSD, y una media de 3,92 bits por peso efectivos.

Su relevancia radica en que permite ejecutar un MoE de 35B en equipos Apple con memoria unificada de 24-32 GB, a costa de una degradación medible frente al BF16: KLD medio de 0,2960, divergencia Top-1 del 18,44% y aumento de perplejidad del 11,88%. Las etiquetas del repositorio indican capacidades de generación de código, razonamiento con etiquetas think, agentes y llamada a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`, familia `qwen4-35b-a3b`) con DeltaNet |
| Parametros totales | ~35B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | ~3B (según nomenclatura `35b-a3b`) |
| Longitud de contexto | 1M de tokens (declarado en etiquetas) |
| Tipos de cuantizacion | MLX oQ2.5e (precisión mixta, imatrix, `group_size=64`, bfloat16); media de 3,92 BPW |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`library_name: mlx`) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos con 35B de parámetros totales y alrededor de 3B activos por token, lo que reduce el coste computacional por paso frente a un modelo denso del mismo tamaño. Las etiquetas del repositorio mencionan componentes DeltaNet y una ventana de contexto de 1M de tokens. No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La variante publicada es una cuantización, no un modelo entrenado desde cero. Se generó con la herramienta `oQe` de oMLX `0.8.10.dev2` usando matrices de importancia (imatrix) y calibración en BF16 por capas, con `group_size=64` en bfloat16. Incluye una tabla PLE (`qwen4_ple_ssd_offload`) que puede mapearse en SSD para reducir la memoria residente a 15,03 GB. La fidelidad se evaluó sobre una muestra fija de 64 secuencias de 512 tokens (32.704 posiciones de predicción del siguiente token) procedente de WikiText-2, MBPP y MMLU STEM, comparando con los logits BF16 de referencia (perplejidad de referencia: 4,872).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento explícito mediante etiquetas think, con modo de razonamiento conciso orientado a reducir el número de tokens de pensamiento.
- Generación de código y tareas de ingeniería de software (las etiquetas incluyen `code`, `coding`, `swe`, `software-engineering`).
- Matemáticas y razonamiento científico (etiquetas `math`, `gpqa`).
- Llamada a herramientas y funciones (`tool-calling`, `function-calling`).
- Flujos agénticos y razonamiento multi-paso (`agent`, `agentic`, `coding-agent`).
- Contexto largo de hasta 1M de tokens, según etiquetas.
- Ejecución local y privada en Apple Silicon mediante MLX y memoria unificada.
- No se declaran capacidades de visión ni de audio, aunque el repositorio incluye la etiqueta `mlx-vlm`.

## Casos de uso

- Asistente de código en local para desarrolladores en Mac: el modelo puede completar, revisar y explicar código sin salir del equipo, aprovechando el soporte de tool calling y las etiquetas de ingeniería de software para integrarse en flujos de edición asistida.
- Agente de programación multi-paso: con llamada a herramientas y razonamiento agéntico, puede planificar cambios en un repositorio, ejecutar comandos y corregir errores en iteraciones sucesivas.
- Análisis de repositorios completos: la ventana declarada de 1M de tokens permite cargar ficheros y contextos extensos para resúmenes de arquitectura, búsqueda de referencias o generación de documentación.
- Atención al cliente y asistentes conversacionales privados en inglés: la ejecución local evita enviar conversaciones a servicios externos, y la ventana larga facilita mantener historiales extensos.
- Resolución de problemas matemáticos y científicos: las etiquetas de matemáticas y GPQA indican uso para ejercicios y preguntas de razonamiento cuantitativo, con modo de razonamiento configurable.
- Prototipado de agentes en entornos con requisitos de privacidad: equipos de investigación pueden probar pipelines agénticos y de llamada a funciones en estaciones Mac sin depender de GPU dedicadas.
- Evaluación comparativa de cuantizaciones: este repositorio sirve para medir el impacto de una cuantización de 3,92 BPW frente a variantes superiores (oQ3e, oQ4e) en las mismas tareas.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo padre y no se han vuelto a ejecutar sobre esta build MLX. Se midieron con `llama.cpp b13733` (`UD-IQ4_XS` más delta en float32 exacto), en una NVIDIA L4 de 24 GB, con `temperature = 0.0`, `seed = 42`, `reasoning_effort = high` y una muestra por ítem.

| Benchmark (referencia del padre) | Ítems | Uraion 2.0 35B | Qwen4-35B-A3B | Delta de tokens de pensamiento |
|---|---:|---:|---:|---:|
| Held-out multi-domain overall | 500 | 85,2% (426/500) | 80,8% (404/500) | −39,5% |

Métricas de fidelidad de esta cuantización (oQ2.5e) frente al BF16:

| Métrica | Valor |
|---|---|
| Tamaño en disco | 27,83 GB |
| Residentes con PLE en SSD | 15,03 GB |
| BPW efectivos | 3,92 |
| KLD medio | 0,2960 |
| Divergencia Top-1 | 18,44% |
| Delta de perplejidad | +11,88% |

Para contexto, las variantes superiores de la misma familia alcanzan KLD de 0,0563 (oQ4e, 35,22 GB) y 0,1224 (oQ3e, 30,86 GB).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24-32 GB según el autor, con la tabla PLE mapeada en SSD; el total en disco es de 27,83 GB y la residencia es de 15,03 GB más caché KV y margen para macOS.
- Plataforma: Apple Silicon (Metal), con memoria unificada; no es un formato para GPU NVIDIA/AMD.
- GPU recomendadas: equipos Mac con 24 GB o más de memoria unificada; un Mac de 32 GB es el mínimo realista para esta build.
- No cabe en GPUs de consumo con 16 GB o menos.
- Opciones de despliegue: `oMLX` (con `qwen4_ple_ssd_offload`), `mlx-lm` y `mlx-vlm`; para GPUs NVIDIA existe la build GGUF del mismo modelo (1-16 bit).
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativa recomendada por el autor para mayor fidelidad: oQ4e (35,22 GB, KLD 0,0563), que requiere 32 GB o más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Fidelidad o tamaño |
|---|---|---|---|---|---|
| Uraion-2.0-35B-MLX-oQ2.5e | 35B (A3B) | 1M | Apache 2.0 | MLX safetensors | 27,83 GB, KLD 0,2960 |
| Uraion-2.0-35B-MLX-oQ3e | 35B (A3B) | 1M | Apache 2.0 | MLX safetensors | 30,86 GB, KLD 0,1224 |
| Uraion-2.0-35B-MLX-oQ4e | 35B (A3B) | 1M | Apache 2.0 | MLX safetensors | 35,22 GB, KLD 0,0563 |
| Uraion-2.0-35B-GGUF | 35B (A3B) | 1M | Apache 2.0 | GGUF (1-16 bit) | no disponible |
| Qwen4-35B-A3B | 35B (A3B) | no disponible | no disponible | no disponible | 80,8% en overall held-out de 500 tareas |

## Limitaciones y advertencias

- Pérdida de fidelidad notable: KLD medio de 0,2960, divergencia Top-1 del 18,44% y aumento de perplejidad del 11,88% frente al BF16; es la build de cuantización más agresiva de la familia junto con oQ2e.
- Los benchmarks del modelo padre se midieron con una build GGUF y en otra plataforma; no deben atribuirse a esta build MLX sin reevaluación.
- Idioma: solo se declara inglés; el rendimiento en español no está documentado.
- Riesgo de alucinación elevado en tareas sensibles por la cuantización agresiva; conviene validar en producción con evaluaciones propias.
- Sesgos: no se documenta información sobre sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, según los términos estándar.
- Exclusividad de plataforma: el formato MLX solo funciona en Apple Silicon; para otros entornos hay que usar la build GGUF o el BF16.
- Etiqueta `experimental`: el autor clasifica el repositorio como experimental.
- Contexto de 1M: no hay verificación independiente de que la ventana completa sea utilizable con memoria de 24-32 GB.
- Uso de memoria: la residencia de 15,03 GB depende de la carga PLE en SSD; sin ella, la huella aumenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2.5e
- Modelo base BF16: https://huggingface.co/UraionLabs/Uraion-2.0-35B
- Repositorio GGUF: https://huggingface.co/UraionLabs/Uraion-2.0-35B-GGUF
- Colección Uraion 2.0: https://huggingface.co/collections/UraionLabs/uraion-20-6b369436e4e58d34941122d7
- Variante oQ8e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ8e
- Variante oQ6e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ6e
- Variante oQ5e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ5e
- Variante oQ4e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ4e
- Variante oQ3.5e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3.5e
- Variante oQ3e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3e
- Variante oQ2.7e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2.7e
- Variante oQ2e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2e
- Sitio de Uraion Labs: https://uraionlabs.com/
- Licencia: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2.5e/blob/main/LICENSE
