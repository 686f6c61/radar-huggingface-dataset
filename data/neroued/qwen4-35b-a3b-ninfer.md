# neroued/Qwen4-35B-A3B-NInfer

## Resumen

Qwen4-35B-A3B-NInfer es un artefacto cuantizado de un solo archivo del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario neroued para su uso con el motor de inferencia NInfer. No se trata de un modelo entrenado desde cero, sino de una conversión optimizada del modelo base de Qwen que aplica cuantización NVFP4 a los expertos enrutados del MoE, FP8 con escalado por fila a las proyecciones lineales y una tabla n-gram PLE paginada en NF4. El objetivo es hacer viable la ejecución de un MoE de 35B parámetros (3B activos) en hardware Blackwell de consumo, concretamente una RTX 5090 de 32 GiB o un DGX Spark.

La arquitectura subyacente es `Qwen4MoeForCausalLM`: un transformer híbrido de 40 capas que combina 30 capas de Gated DeltaNet con 10 capas de Qwen Sparse Attention, 256 expertos enrutados con top-8 y residuales conmutados de 4 flujos. El artefacto incorpora además un codificador de visión de 27 capas, una cabeza MTP de una capa y un modelo borrador especulativo DFlash2 de 5 capas, todo empaquetado en un único fichero `.ninfer` de 31,86 GiB.

Su relevancia actual radica en que demuestra una ruta práctica para servir un modelo multimodal MoE de gran tamaño en una sola GPU de consumo, con decodificación especulativa integrada y sin descarga de expertos a CPU gracias a la colocación de la tabla PLE en RAM del host. La licencia Apache 2.0 del modelo base facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForCausalLM: transformer híbrido (30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention), 40 capas, residuales conmutados de 4 flujos (HC) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (top-8 de 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos MoE; FP8 E4M3 con escala por fila en proyecciones; NF4 paginado en tabla PLE; q8/q6/q5/q4 en encoder de visión y drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero único de 31,86 GiB; 34.205.684.228 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una columna vertebral híbrida: 30 capas de Gated DeltaNet (atención lineal con estado recurrente) combinadas con 10 capas de Qwen Sparse Attention (2 cabezas KV de 256 dimensiones con claves de indexador comprimidas 4x). El bloque MoE contiene 256 expertos enrutados con activación top-8, lo que resulta en 3B parámetros activos sobre 35B totales. Los residuales conmutados de 4 flujos (HC) son una innovación estructural del modelo base.

El artefacto NInfer no reentrena el modelo, sino que aplica una representación cuantizada calibrada offline. Los expertos enrutados usan NVFP4 con escala de bloque `batched_block_scale_k16_m128x4_v1` y divisores de activación calibrados sobre 272 muestras mixtas de texto, chat y visión (870.979 tokens por capa entre Main y MTP). Según el autor, esta calibración W4A4 mejoró la NLL en texto retenido en -0,0075 respecto a la política A16Only. Las proyecciones lineales, el embedding y la cabeza de salida usan FP8 E4M3 con escala por fila. La tabla n-gram PLE de 10M filas y 20B parámetros se almacena en NF4 paginado (128 fragmentos, ~10,73 GiB) y reside en RAM del host en RTX 5090 o en memoria de dispositivo en DGX Spark. El drafter especulativo DFlash2 de 5 capas (ventana deslizante causal W=2048, bloque=8, ~410 MiB) se integra para decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático y de dominio científico (resultados declarados en AIME 2025/2026 y GPQA-Diamond).
- Seguimiento de instrucciones complejas (IFBench).
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`, encoder de visión de 27 capas, MMMU-Pro evaluado).
- Procesamiento de vídeo (configuración de procesador de vídeo incluida en el artefacto).
- Decodificación especulativa nativa mediante drafter DFlash2 integrado y cabeza MTP de una capa.
- Servido compatible con APIs OpenAI y Anthropic a través de NInfer.
- Soporte de plantilla de chat `qwen4.jinja` embebida.
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistencia científica y técnica en local: con un 87,12% declarado en GPQA-Diamond, el modelo es adecuado para responder preguntas de nivel posgrado en física, química y biología en un despliegue de una sola GPU, sin depender de APIs externas.
- Razonamiento matemático en producción: los resultados de 96,67% en AIME 2025 y 94,44% en AIME 2026 lo hacen viable para tutores automáticos de matemáticas o verificación de soluciones en plataformas educativas.
- Análisis de documentos con imágenes: al soportar image-text-to-text con un encoder de 27 capas, puede extraer información de capturas, diagramas o documentos escaneados en flujos de digitalización y extracción estructurada.
- Asistente conversacional con contexto largo: el formato `.ninfer` con decodificación especulativa DFlash2 permite servirlo como backend compatible con OpenAI/Anthropic para chatbots multi-turno en entornos con requisitos de privacidad.
- Procesamiento de vídeo en el borde: la inclusión de configuraciones de procesador de vídeo permite tareas de descripción, resumen o moderación de contenido audiovisual en hardware Blackwell local.
- Evaluación e investigación de cuantización: el artefacto documenta con detalle la geometría de cuantización (NVFP4, FP8, NF4, q4-q8) y los resultados de calibración, lo que lo convierte en una referencia para estudiar el impacto de W4A4 en modelos MoE.
- Despliegue en DGX Spark: al residir la tabla PLE en memoria de dispositivo, es adecuado para prototipos en estaciones compactas con `sm_121a` sin necesidad de un servidor multi-GPU.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| GPQA-Diamond | Mean sample accuracy (4 repeticiones, 0-shot, rule) | 87,12 |
| AIME 2026 | Mean sample accuracy (3 repeticiones, 0-shot, rule) | 94,44 |
| AIME 2025 | Mean sample accuracy (3 repeticiones, 0-shot, rule) | 96,67 |
| IFBench | Prompt-level strict accuracy (0-shot, rule) | 45,67 |
| IFBench | Prompt-level loose accuracy (0-shot, rule) | 54,33 |
| MMMU-Pro (standard, 10 opciones) | Accuracy (0-shot, rule) | 76,3 |

Fuente: NInfer / EvalScope 1.10.0, según `evaluation.json` del repositorio del autor.

## Requisitos de hardware

- VRAM estimada: el artefacto completo ocupa 31,86 GiB en disco; en RTX 5090 (32 GiB) la tabla PLE (~10,73 GiB) se coloca en RAM del host para evitar descarga de expertos a CPU, por lo que la VRAM efectiva requerida en dispositivo es inferior al tamaño total del fichero. El valor exacto de VRAM en dispositivo no está disponible.
- GPU soportadas: RTX 5090 (`sm_120a`) y DGX Spark (`sm_121a`), ambas arquitecturas Blackwell.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GiB según el autor.
- Opciones de despliegue: motor NInfer (CLI y servido HTTP compatible con OpenAI y Anthropic), compilado con el preset `rtx5090-release`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NInfer | 35B | 3B | no disponible | Apache 2.0 | `.ninfer` | Cuantizado NVFP4/FP8, drafter DFlash2, orientado a RTX 5090 y DGX Spark |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar; requiere hardware de mayor capacidad |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | no disponible | Modelo borrador especulativo integrado en este artefacto |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible contrastar rendimiento entre ellos.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tomarse con cautela hasta su replicación independiente.
- El artefacto está atado al motor NInfer y al formato `.ninfer`; no es directamente cargable en vLLM, llama.cpp, Transformers u otros runners estándar.
- El hardware soportado se limita a Blackwell (`sm_120a` y `sm_121a`); no hay soporte declarado para GPU Ampere, Hopper ni AMD.
- La colocación de la tabla PLE en RAM del host en RTX 5090 implica dependencia del ancho de banda PCIe y de la RAM del sistema, lo que puede afectar a la latencia.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que dificulta planificar despliegues multilingües o de contexto largo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones del artefacto cuantizado y de las dependencias del motor NInfer.
- El tamaño del repositorio (102,2 GB) incluye posiblemente ficheros auxiliares además del artefacto principal de 31,86 GiB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neroued/Qwen4-35B-A3B-NInfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor NInfer: https://github.com/Neroued/ninfer
- Instrucciones de compilación: https://github.com/Neroued/ninfer#build
- Resultados de evaluación: https://github.com/Neroued/ninfer/blob/master/model-cards/Qwen4-35B-A3B-NInfer/evaluation.json
