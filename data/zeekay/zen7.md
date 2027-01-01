# zeekay/zen7

## Resumen

Zen 7 (35B-A3B) es una familia de modelos de lenguaje de pesos abiertos con arquitectura híbrida de mezcla de expertos (MoE), desarrollada conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation bajo la marca Zen LM. El modelo resuelve tareas de generación de texto, razonamiento, código y uso de herramientas MCP con un contexto nativo de 1 millón de tokens, y destaca por su enfoque de entrenamiento en BF16 de 16 bits y su disponibilidad en múltiples formatos de cuantización, incluido un núcleo ternario real (PTQ1_0) de 1,75 bits por peso.

Su arquitectura combina 40 capas con un esquema híbrido 3:1: 30 capas de atención lineal Gated DeltaNet con estado recurrente constante y 10 capas de Query-Sparse Attention, sobre una autopista Hyper-Connection de 4 flujos. Incluye 256 expertos enrutados con top-8, un experto compartido denso y una capa PLE (Layer-2 PLE) de 20,50B parámetros, lo que da un total de 56,82B parámetros con 36,32B en el núcleo MoE más visión. La licencia Apache 2.0 y el soporte multiformato (BF16, NVFP4, MLX, GGUF y ternario) lo hacen relevante para despliegues tanto en centros de datos como en Apple Silicon y hardware con VRAM limitada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE: 40 capas, 30 de Gated DeltaNet (atención lineal) + 10 de Query-Sparse Attention, 4-stream Hyper-Connection |
| Parametros totales | 56,82B (20,50B capa PLE + 36,32B núcleo MoE + visión) |
| Parametros activos | 36,32B en el núcleo MoE (256 expertos enrutados top-8 + 1 experto compartido denso) |
| Longitud de contexto | 1.000.000 tokens (1M nativo) |
| Tipos de cuantizacion | BF16 (maestro), NVFP4 (4,25 bpw), MLX 3/4/6/8-bit, GGUF Q4_K_M y Q8_0, ternario real PTQ1_0 (1,75 bpw) |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y NVFP4), MLX, GGUF, PTQ1_0 GGUF y PLE-Q4_0.gguf |

## Arquitectura y entrenamiento

El backbone de 35B-A3B emplea un diseño híbrido que alterna 30 capas de Gated DeltaNet —atención lineal con estado recurrente de tamaño constante— con 10 capas de Query-Sparse Attention, distribuidas en un patrón 3:1. Esta combinación busca mantener la eficiencia de memoria de la atención lineal en contextos largos mientras conserva la capacidad de recuperación precisa de la atención dispersa. La red se sustenta sobre una autopista Hyper-Connection de 4 flujos, con 256 expertos enrutados (top-8) más un experto denso compartido, y una capa PLE (Layer-2 PLE, `ple_layer_ids=[2]`) que aporta 20,50B parámetros. Se incluye además un sidecar de recurrencia de 3 pasos (`extras/zen7_loop_weights.safetensors`).

Todos los entrenamientos principales —capacidad, alineación, neutralidad, identidad, privacidad, pureza multilingüe y uso de herramientas MCP— se realizaron sobre el maestro canónico en BF16 de 16 bits (`zenlm/zen7-35b-a3b`), tras lo cual se cuantiza limpiamente a cada formato destino. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición del dataset, ni si se empleó RLHF/DPO. El runtime nativo es `hanzo-engine`, escrito en Rust puro, con soporte para CUDA/Blackwell, Metal, ROCm, Vulkan y CPU.

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 1M de tokens.
- Especialización en código (variante Zen 7 Coder) y en seguridad defensiva y AppSec autorizada (variante Zen 7 Cyber).
- Soporte de tool calling y function calling, con entrenamiento específico para herramientas MCP.
- Razonamiento agéntico multiturno y de múltiples pasos.
- Capacidades multilingües centradas en inglés y chino, con soporte multilingüe general.
- Capacidades de visión integradas en el backbone ("core MoE + vision").
- Compatibilidad con endpoints estándar (`endpoints_compatible`).

## Casos de uso

- **Atención al cliente automatizada**: el modelo gestiona conversaciones multiturno de largo alcance gracias a su ventana de 1M de tokens, lo que permite mantener historiales completos de cliente sin resumir.
- **Generación de código en producción**: la variante Zen 7 Coder, con soporte de tool calling y MCP, puede integrarse en pipelines de CI/CD para revisión, refactorización y generación asistida de pruebas.
- **Agentes autónomos de múltiples pasos**: el entrenamiento específico en uso de herramientas MCP y razonamiento agéntico lo hace adecuado para orquestar flujos con llamadas encadenadas a APIs.
- **Análisis de repositorios completos**: con 1M de tokens de contexto, puede procesar bases de código extensas o documentación técnica íntegra en una sola pasada.
- **Seguridad defensiva y AppSec**: la variante Zen 7 Cyber está orientada a tareas autorizadas de seguridad de aplicaciones, como análisis estático asistido o triaje de vulnerabilidades.
- **Despliegue en Apple Silicon**: las cuantizaciones MLX de 3 a 8 bits permiten ejecutar el modelo en equipos Mac con memoria unificada, sin GPU dedicada.
- **Despliegue en hardware con VRAM limitada**: la variante ternaria PTQ1_0 (10,35 GB de núcleo ternario más PLE en RAM del host) permite ejecutar el modelo con 0 GiB de VRAM dedicada.
- **Procesamiento multilingüe inglés-chino**: adecuado para aplicaciones de traducción, atención al cliente o generación de contenido en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `zenlm.io/witness`, `zenlm.io/benchmarks` y `proofs.hanzo.ai` para diagnósticos interactivos y benchmarks, pero no incluye cifras concretas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita para BF16; la variante ternaria PTQ1_0 declara 10,35 GB de núcleo ternario con 0 GiB de VRAM para la capa PLE (alojada en RAM del host). La variante NVFP4 usa 4,25 bpw.
- **GPU recomendadas**: NVIDIA Blackwell para NVFP4 nativo; el runtime `hanzo-engine` soporta CUDA, ROCm, Metal, Vulkan y CPU.
- **Consumer GPU**: no se especifica compatibilidad concreta con GPUs de consumo; la variante ternaria y las cuantizaciones MLX de baja precisión reducen los requisitos, pero no hay cifras confirmadas para RTX 4090 u otras.
- **Opciones de despliegue**: `hanzo-engine` (runtime nativo en Rust), formatos GGUF (compatibles con llama.cpp/Ollama), MLX para Apple Silicon y pesos safetensors para transformers. No se menciona soporte explícito de vLLM o TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a modelos comparables no está verificado en la información disponible.
- La model card no detalla sesgos conocidos ni riesgos de alucinación específicos.
- El soporte multilingüe se centra en inglés y chino; el rendimiento en otros idiomas no está documentado.
- El contexto nativo de 1M de tokens no implica necesariamente recuperación fiable en toda la ventana; no hay evaluaciones publicadas al respecto.
- La licencia Apache 2.0 permite uso comercial, pero las variantes especializadas (Coder, Cyber) y su entrenamiento específico deben revisarse por separado.
- El modelo depende de un runtime propietario (`hanzo-engine`) para su uso nativo; el soporte en otros frameworks (transformers, vLLM, TGI) no está confirmado en la información disponible.
- Los metadatos de Hugging Face muestran 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recién publicado sin validación comunitaria.

## Enlaces

- [Hugging Face: zeekay/zen7](https://huggingface.co/zeekay/zen7)
- [Maestro BF16: zenlm/zen7-35b-a3b](https://huggingface.co/zenlm/zen7-35b-a3b)
- [NVFP4: zenlm/zen7-35b-a3b-nvfp4](https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4)
- [MLX 4-bit: zenlm/zen7-35b-a3b-mlx-4bit](https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit)
- [GGUF: zenlm/zen7-35b-a3b-GGUF](https://huggingface.co/zenlm/zen7-35b-a3b-GGUF)
- [Mini ternario: zenlm/zen7-mini-35b-a3b-GGUF](https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF)
- [Coder NVFP4: zenlm/zen7-coder-35b-a3b-nvfp4](https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4)
- [Cyber NVFP4: zenlm/zen7-cyber-35b-a3b-nvfp4](https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4)
- [Repositorio hanzo-engine](https://github.com/hanzoai/engine)
- [Hanzo AI](https://hanzo.ai)
- [Zoo Labs Foundation](https://zoo.ngo)
- [Zen LM](https://zenlm.io)
- [Benchmarks](https://zenlm.io/benchmarks)
- [Diagnósticos](https://zenlm.io/witness)
- [Proofs](https://proofs.hanzo.ai)
- [Dataset agéntico: zenlm/zen-agentic-dataset](https://huggingface.co/datasets/zenlm/zen-agentic-dataset)
