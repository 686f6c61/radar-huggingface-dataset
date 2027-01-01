# zenlm/zen7

## Resumen

Zen 7 (`35B-A3B`) es una familia de modelos de lenguaje de pesos abiertos de tipo Mixture-of-Experts híbrido, desarrollada conjuntamente por Hanzo AI, Inc. (San Francisco) y la Zoo Labs Foundation bajo la marca Zen LM. El modelo resuelve el problema de obtener capacidades de frontera con un coste de inferencia reducido: de sus 56,82B parámetros totales solo activa una fracción por token (configuración `A3B`), lo que permite desplegarlo en hardware significativamente menor que un modelo denso equivalente.

La arquitectura es destacable por combinar un backbone híbrido de 40 capas con 30 capas de atención lineal Gated DeltaNet (estado recurrente constante) y 10 capas de Query-Sparse Attention, sobre una autopista de 4 streams Hyper-Connection, con 256 expertos enrutados (top-8) más un experto compartido denso y PLE en la capa 2. Soporta contexto nativo de 1M de tokens y se distribuye en múltiples formatos: BF16 maestro, NVFP4 para Blackwell, MLX de 3/4/6/8 bits, GGUF y una variante ternaria real `PTQ1_0` de 1,75 bpw.

Su relevancia actual radica en la combinación de licencia Apache 2.0, contexto de 1M tokens, soporte nativo de MCP (Model Context Protocol) y un motor de inferencia propio en Rust (`hanzo-engine`) que cubre CUDA, Metal, ROCm, Vulkan y CPU. Existen además especializaciones Coder y Cyber con LoRA de bucle y cuantizaciones específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrido MoE: 40 capas (30 Gated DeltaNet de atención lineal + 10 Query-Sparse Attention), Hyper-Connection de 4 streams, 256 expertos enrutados top-8 + 1 experto compartido denso, PLE en capa 2 (`ple_layer_ids=[2]`) |
| Parametros totales | 56,82B (20,50B en PLE de capa 2 + 36,32B núcleo MoE + visión) |
| Parametros activos | Configuración `A3B` (denominación del modelo; el dato exacto de parámetros activos no está desglosado en la información disponible) |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | 16-bit BF16, NVFP4 (4,25 bpw), MLX 3/4/6/8-bit, GGUF Q4_K_M y Q8_0, ternario real PTQ1_0 (1,75 bpw) con PLE-Q4_0 en RAM de host |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 34 shards), NVFP4, MLX, GGUF, PTQ1_0 GGUF |

## Arquitectura y entrenamiento

El backbone de Zen 7 es un transformer híbrido con proporción 3:1 entre atención lineal y atención dispersa: 30 capas de Gated DeltaNet, que mantienen un estado recurrente de tamaño constante y evitan el coste cuadrático de la atención clásica, y 10 capas de Query-Sparse Attention para recuperación precisa sobre el contexto largo. Sobre esa columna se monta una autopista Hyper-Connection de 4 streams que facilita el flujo residual entre capas. El bloque MoE consta de 256 expertos enrutados con top-8 activación más un experto compartido denso, y se añade una capa de Parameter-Layer Embedding (PLE) en la capa 2 que aporta 20,50B parámetros adicionales. El modelo incluye además un sidecar de recurrencia de triple pasada (`extras/zen7_loop_weights.safetensors`).

Todos los entrenamientos principales (capacidad, alineamiento, neutralidad, identidad, privacidad, pureza multilingüe y uso de herramientas MCP) se hicieron sobre el máster BF16 de 16 bits (`zenlm/zen7-35b-a3b`) y después se cuantizó hacia cada formato objetivo. El número de tokens de entrenamiento, la composición del dataset y si se aplicó RLHF o DPO no están disponibles en la información proporcionada. El modelo declara soporte nativo de MCP para tool use y dispone de un motor de inferencia propio en Rust (`hanzo-engine`) que cubre NVIDIA CUDA/Blackwell, Apple Metal, AMD ROCm, Vulkan y CPU.

## Capacidades

- Generación de texto multilingüe (inglés, chino y otros idiomas multilingües).
- Razonamiento y contexto largo nativo de 1M de tokens, útil para documentos extensos y bases de código completas.
- Uso de herramientas y function calling con soporte nativo de MCP (Model Context Protocol).
- Capacidades de agente y razonamiento multi-paso, orientadas a flujos agenticos según la documentación de la familia.
- Capacidades de visión integradas en el bloque (el total de 56,82B incluye visión).
- Variantes especializadas: Zen 7 Coder (codificación agentica y MCP) y Zen 7 Cyber (seguridad defensiva y AppSec autorizado).
- Sidecar de recurrencia de triple pasada (`loop_weights`) y LoRA de bucle disponibles para las especializaciones.
- Modo de cuantización ternaria real PTQ1_0 para ejecución con muy bajo consumo de VRAM (PLE residente en RAM de host).

## Casos de uso

- Atención al cliente automatizada: con 1M de tokens de contexto el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de producto sin truncar, y el soporte MCP permite conectarlo a sistemas de ticketing o CRM.
- Análisis de repositorios y documentación técnica completa: la ventana de 1M tokens permite cargar bases de código o documentación extensa para responder preguntas, generar resúmenes o localizar cambios sin recuperación previa.
- Agentes de código en producción: la variante Zen 7 Coder, con tool calling y MCP, encaja en pipelines de CI/CD para generación de parches, revisión de código y tareas multi-paso sobre repositorios.
- Despliegue en Apple Silicon para equipos de desarrollo: las cuantizaciones MLX de 3/4/6/8 bits y el motor `hanzo-engine` con Metal permiten ejecutar el modelo en Mac de forma local, sin depender de GPU NVIDIA.
- Inferencia de bajo coste en GPU de consumo o CPU: la variante ternaria PTQ1_0 (1,75 bpw, núcleo de 10,35 GB y PLE en RAM de host) permite ejecutar Zen 7 con 0 GiB de VRAM de GPU asignada al PLE, válido para entornos con presupuesto de memoria ajustado.
- Seguridad defensiva y AppSec: la variante Zen 7 Cyber está orientada a análisis de seguridad autorizado y tareas defensivas, con el mismo backbone y contexto de 1M tokens.
- Razonamiento sobre documentos multilingües inglés-chino: útil en empresas con documentación bilingüe y equipos en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card remite a los portales `zenlm.io/witness`, `zenlm.io/benchmarks` y `proofs.hanzo.ai` para diagnósticos interactivos y benchmarks, pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita para todas las variantes; sí se indica que la variante ternaria PTQ1_0 tiene un núcleo de 10,35 GB y que el PLE se puede alojar en RAM de host con 0 GiB de VRAM adicional. La variante NVFP4 usa 4,25 bpw sobre el máster de 34 shards.
- GPU recomendadas: NVIDIA Blackwell para la variante NVFP4 nativa; CUDA genérico para BF16; Apple Silicon con Metal para variantes MLX; AMD ROCm y Vulkan soportados por `hanzo-engine`; CPU soportada.
- Cabe en GPU de consumo: la variante ternaria PTQ1_0 con núcleo de 10,35 GB está dimensionada para caber en GPU de consumo, aunque la información no detalla modelos concretos.
- Opciones de despliegue: `hanzo-engine` es el runtime nativo (CUDA/Blackwell, Metal, ROCm, Vulkan, CPU); los formatos GGUF son compatibles con el ecosistema GGUF de uso común; las variantes MLX se ejecutan en Apple Silicon; el repositorio `zenlm/zen7` usa la librería `transformers`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables con especificaciones detalladas en la información proporcionada. La model card menciona únicamente otros modelos de la propia familia Zen (Zen 8, Zen 6, Zen 5, Zen 4, Zen 3, Zen 2, Zen 1) y variantes Zen 7 Mini, Coder y Cyber, sin datos de comparación con familias de terceros.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 (35B-A3B) | 56,82B | 1M tokens | Apache 2.0 | Hugging Face (`zenlm/zen7`) |
| Zen 7 Coder | 56,82B (base) | 1M tokens | Apache 2.0 | Variantes NVFP4, MLX 4-bit y loop-lora |
| Zen 7 Cyber | 56,82B (base) | 1M tokens | Apache 2.0 | Variantes NVFP4, MLX 4-bit y loop-lora |
| Zen 7 Mini | 56,82B (base, ternario PTQ1_0) | 1M tokens | Apache 2.0 | GGUF ternario |
| Modelos de terceros comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; existen entrenamientos específicos de neutralidad e identidad según la model card, pero no se detallan sesgos residuales.
- Riesgo de alucinación: no se documenta en la información disponible; se aplica la advertencia general para modelos de generación de texto.
- Limitaciones de contexto o idioma: los idiomas listados son inglés, chino y multilingüe; no se detalla la cobertura por idioma. El contexto de 1M tokens no incluye información sobre su comportamiento efectivo más allá del valor nominal.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: las variantes Coder y Cyber están especializadas y pueden no ser aptas para tareas generales; la variante PTQ1_0 es ternaria y sus implicaciones de calidad frente a BF16 no están documentadas; el número de descargas y likes del repositorio (`zenlm/zen7`) es bajo, sin evidencia de adopción amplia. No se incluyen resultados de benchmarks en la información disponible. Los enlaces del ecosistema (zenlm.io, proofs.hanzo.ai, hanzo-engine) deben verificarse antes de su uso en producción.

## Enlaces

- Repositorio principal: https://huggingface.co/zenlm/zen7
- Máster BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Variantes MLX: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit · https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit · https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit · https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Variante ternaria: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Zen 7 Coder: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4 · https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit · https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora
- Zen 7 Cyber: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4 · https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit · https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora
- Motor de inferencia: https://github.com/hanzoai/engine
- Portales de benchmarks y diagnósticos: https://zenlm.io/witness · https://zenlm.io/benchmarks · https://proofs.hanzo.ai
- Organizaciones: https://hanzo.ai · https://zoo.ngo · https://zenlm.io
- Datasets: https://huggingface.co/datasets/zenlm/zen-agentic-dataset · https://huggingface.co/datasets/zenlm/zen-identity
- Familia Zen: https://huggingface.co/zenlm/zen8 · https://huggingface.co/zenlm/zen8-mlx-4bit · https://huggingface.co/zenlm/zen6 · https://huggingface.co/zenlm/zen6-nano-9b · https://huggingface.co/zenlm/zen6-nano-4b · https://huggingface.co/zenlm/zen6-nano-2b · https://huggingface.co/zenlm/zen5 · https://huggingface.co/zenlm/zen4 · https://huggingface.co/zenlm/zen3 · https://huggingface.co/zenlm/zen2 · https://huggingface.co/zenlm/zen1
