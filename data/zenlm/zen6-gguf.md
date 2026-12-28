# zenlm/zen6-gguf

## Resumen

Zen 6 (27B) es un modelo multimodal de tipo imagen-texto a texto desarrollado por Hanzo AI y Zen LM en colaboración con Zoo Labs Foundation, distribuido en Hugging Face como el paquete GGUF `zenlm/zen6-gguf`. El modelo se publica bajo licencia Apache-2.0 y está orientado a cargas de trabajo agénticas con soporte de tool calling y MCP (Model Context Protocol), además de capacidades de visión mediante un proyector multimodal (`mmproj`).

La característica técnica más destacable es su cuantización True Ternary `PTQ1_0` (tipo GGML `143`, 1,75 bits por peso), que reduce el artefacto principal a 5,95 GB para un modelo de 27B parámetros. El backbone es híbrido: intercala bloques de atención lineal Gated-DeltaNet (GDN) con bloques de atención completa Grouped-Query, e incorpora una rotación Hadamard de outliers para preservar capacidad tras la cuantización ternaria.

Es relevante ahora porque combina un formato de pesos extremadamente compacto con despliegue nativo en CUDA, Metal, ROCm, Vulkan y CPU a través de `hanzo-engine`, lo que facilita ejecutar un modelo de 27B en hardware de consumo. No obstante, el propio autor lo marca como pre-release a la espera de la certificación completa `hanzo-gate` (12/12).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: bloques Gated-DeltaNet (atención lineal) intercalados con bloques Grouped-Query Full Attention (3x GDN por cada 1x GQA), MLPs SwiGLU y proyector de visión multimodal |
| Parametros totales | 1.924.404.480 (según metadatos del Hub); la model card denomina al modelo "27B" |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | True Ternary `PTQ1_0` (1,75 bpw, GGML type 143); `Q4_K_M`; `Q8_0`; BF16 (proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en esta publicación) |

## Arquitectura y entrenamiento

El backbone es un transformer híbrido que alterna bloques de atención lineal Gated-DeltaNet (GDN) con bloques de atención completa Grouped-Query en una proporción de 3 a 1, usando MLPs SwiGLU. Esta combinación busca reducir el coste de atención en contextos largos manteniendo bloques de atención completa para las dependencias globales. El modelo incorpora además un proyector de visión (`mmproj`) para procesar entradas de imagen junto con texto.

La cuantización se apoya en dos técnicas descritas en la model card. Por un lado, una rotación de outliers en base Hadamard ortonormal (matriz Sylvester-Walsh-Hadamard de bloque) aplicada a los pesos lineales, que elimina outliers de activación para que los pesos ternarios verdaderos `{-d, 0, +d}` con grupo de 128 conserven capacidad. Por otro lado, un esquema de recuperación QAT con profesor BF16 sobre los maestros canónicos de 16 bits. El empaquetado `PTQ1_0` usa codificación en base 3 (5 trits por byte) y ocupa 28 bits cada 128 pesos, es decir, 1,75 bpw.

El proceso de alineamiento se ejecuta sobre los maestros BF16 canónicos (`zen6-*-aligned-bf16`), seguido de exportaciones directas a `Q4_K_M`, `Q8_0` y MLX 4 bits, y de la recuperación QAT para el GGUF ternario. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto conversacional y multimodal imagen-texto (pipeline `image-text-to-text`).
- Tool calling y function calling con ejecución multi-paso mediante etiquetas think de tipo `<tool_call>` y síntesis de `<tool_response>`.
- Recuperación de errores y abstención calibrada de herramientas, con soporte explícito para las herramientas `fs`, `exec`, `code`, `git`, `test` y `hanzo`.
- Integración con Hanzo MCP (Model Context Protocol) para flujos agénticos.
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingües: no disponible.
- Capacidades especiales: proyector de visión multimodal y borrador especulativo DFlash2 de difusión por bloques (`zen6-27b-DFlash2-Q8_0.gguf`).

## Casos de uso

- Agentes de automatización de repositorios: el modelo ejecuta secuencias de tool calling sobre `fs`, `git`, `exec` y `test` para inspeccionar un proyecto, modificar archivos y lanzar pruebas unitarias de forma autónoma en un bucle multi-paso.
- Atención al cliente multimodal: integrado en un endpoint compatible con OpenAI, puede atender conversaciones en las que el usuario adjunta capturas o imágenes y responder con contexto textual previo.
- Integración en CI/CD sin coste por token: la model card propone servir `zen6-nano-2b-PTQ1_0.gguf` (~429 MB) en runners de CPU para pruebas de integración de LLM y tool calling sin claves de API.
- Asistencia al desarrollo de código: combinando function calling con las herramientas `code` y `test`, el modelo puede proponer cambios, ejecutar pruebas y corregir errores en pipelines de desarrollo.
- Orquestación de herramientas MCP: su compatibilidad con Hanzo MCP permite conectarlo a servidores de herramientas externos para flujos agénticos con recuperación de errores y abstención cuando ninguna herramienta aplica.
- Despliegue local en estación de trabajo: el formato `PTQ1_0` de 5,95 GB se sirve con `hanzo-engine` en CUDA, Metal, ROCm, Vulkan o CPU, útil para prototipado de agentes sin infraestructura en la nube.
- Revisión documental con imágenes: el proyector de visión (`mmproj`) permite analizar documentos escaneados o capturas junto a texto, con un coste de proyector de entre 629 MB y 931 MB según la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los ficheros `eval_receipts/*.json` y `SHA256SUMS` se publicarán tras la certificación completa `hanzo-gate` (12/12), por lo que la versión actual es pre-release y carece de credenciales de evaluación publicadas.

## Requisitos de hardware

- VRAM estimada: ~6 GB para el artefacto principal `zen6-27b-PTQ1_0.gguf` (5,95 GB) más el proyector de visión (629 MB en `Q8_0` o 931 MB en BF16) y la caché KV, cuyo tamaño no está especificado.
- GPU recomendadas: no disponible en la información proporcionada; el autor indica ejecución nativa en CUDA, Metal, ROCm, Vulkan y CPU mediante `hanzo-engine`.
- Cabe en GPU de consumo: sí, con el artefacto ternario de 5,95 GB más el proyector de visión, aunque la model card no detalla modelos concretos de GPU verificados.
- Opciones de despliegue: `hanzo-engine` (servidor local compatible con `/v1/chat/completions`), `hanzo model serve`, `hanzo up`; los formatos `Q4_K_M` y `Q8_0` son compatibles con runtimes GGUF estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen 6 27B (`zenlm/zen6-gguf`) | 1.924.404.480 (metadatos Hub) / "27B" según el autor | no disponible | Apache-2.0 | GGUF con `PTQ1_0`, `Q4_K_M` y `Q8_0` | Híbrido GDN + GQA, multimodal, tool calling y MCP |
| Zen 6 Nano 2B (`zenlm/zen6-nano-2b`) | no disponible | no disponible | no disponible en esta ficha | GGUF (`PTQ1_0`, ~429 MB) | Mismo linaje, orientado a CI en CPU |
| Zen 6 27B BF16 (`zen6-*-aligned-bf16`) | no disponible | no disponible | no disponible en esta ficha | Maestros BF16 citados como origen de la cuantización | Base canónica antes de cuantizar |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables |

## Limitaciones y advertencias

- Estado pre-release: el autor declara explícitamente que el modelo está pendiente de la certificación completa `hanzo-gate` (12/12) y de publicar `eval_receipts/*.json` y `SHA256SUMS`. No hay garantías de calidad ni verificaciones criptográficas disponibles todavía.
- Sin benchmarks publicados: no existen cifras de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, por lo que el rendimiento real no está contrastado.
- Discrepancia de tamaño: los metadatos del Hub indican 1.924.404.480 parámetros, mientras que la model card denomina al modelo "27B". Conviene verificar el recuento real antes de dimensionar despliegues.
- No se han documentado sesgos conocidos ni tasas de alucinación.
- Idiomas soportados y longitud de contexto no disponibles: la ausencia de datos de contexto impide planificar aplicaciones con ventanas largas.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero la certificación pendiente y la falta de pruebas publicadas aconsejan validar internamente antes de producción.
- Latencia y throughput no documentados: el rendimiento de `PTQ1_0` frente a `Q4_K_M`/`Q8_0` no está cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen6-gguf
- Zen LM: https://zenlm.io
- Documentación de Zen LM: https://docs.zenlm.io
- Papers de Zen LM: https://papers.zenlm.io
- Colección Zen 6 27B: https://huggingface.co/collections/zenlm/zen-6-dense-27b-and-flash
- Hanzo AI: https://hanzo.ai
- Zen 6 Nano 2B: https://huggingface.co/zenlm/zen6-nano-2b
- Repositorio `hanzo-engine`: https://github.com/hanzoai/engine
- Zoo Labs Foundation: https://zoo.ngo
