# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw

## Resumen
Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw es una cuantización de precisión mixta del modelo multimodal denso meta-models/Muse-Glimmer-1.5-30B (29,78B parámetros en BF16), publicada por el usuario precisit y orientada a Apple Silicon mediante la librería MLX. El modelo original procesa entradas de imagen y texto (pipeline image-text-to-text) con una ventana de contexto de 1 millón de tokens y un codificador visual ViT-G/14 de 50 capas, e incluye capacidades de razonamiento, tool calling y conversación multiturno. Esta variante concreta pesa 22,00 GiB en disco (23,7 GB de repositorio) y aplica una asignación de bits guiada por sensibilidad (SegKGB) que promedia 6,35 bits por peso.

La relevancia de esta ficha radica en que demuestra que un modelo multimodal de ~30B con contexto de 1M puede ejecutarse en Macs de 32 GB de RAM unificada con una fidelidad cercana al BF16: la divergencia KL sobre 32.768 tokens es de 0,00465 frente al profesor BF16 de 55,46 GiB, unas 11 veces más ajustada que una cuantización uniforme de 4 bits (0,05054), con un 97,48 % de acuerdo Top-1. Además, se distribuye bajo licencia Apache 2.0 y carga en mlx-vlm estándar (PR #3022) sin parches privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (modelo de lenguaje + codificador visual ViT-G/14 de 50 capas); detalles internos de atención no disponibles |
| Parametros totales | 29,78B (modelo base BF16); el recuento del repositorio cuantizado no está verificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Precisión mixta SegKGB: niveles 8@32 (mxfp8), 8@64, 6@64, 5@64, 4@64 y 4@128; escalera híbrida affine + MXFP4/MXFP8; promedio 6,35 bpw |
| Idiomas soportados | Inglés y multilingüe (etiquetas `en`, `multilingual`; el autor reporta evaluación en sueco) |
| Licencia | Apache 2.0 (incluye LICENSE y USAGE_POLICY.md sin modificar del modelo original) |
| Formato de pesos | safetensors (5 shards, 23.621.720.064 bytes), librería MLX |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 29,78B parámetros con un codificador visual ViT-G/14 de 50 capas y soporte de contexto de 1M tokens. Esta versión cuantizada no ha sido reentrenada: se obtiene aplicando una asignación de precisión mixta directamente sobre los pesos BF16 originales (55,46 GiB). El método SegKGB combina sensibilidad de Fisher multi-eje (dominios `en`, `code` y `math`, con β = 1,0) y una asignación minimax de tasa-distorsión sobre una escalera de 12 niveles que mezcla cuantización affine y MXFP4/MXFP8. Se calibraron 418 matrices del modelo de lenguaje con un pico de RAM inferior a 7 GiB en un Mac de 32 GB.

La distribución de bits resultante es: 1 matriz en 8@32 (mxfp8), 132 en 8@64, 166 en 6@64 (incluyendo `embed_tokens` y `lm_head`), 115 en 5@64, 3 en 4@64 y 1 en 4@128. El torre de visión (303 capas lineales) se cuantiza de forma conservadora a 8@64, manteniendo normas y tensores pequeños en BF16. La model card menciona además decodificación especulativa DFlash-2 mediante un modelo asistente complementario de 4 bits (1,59 GiB), que acelera la decodificación entre 2,09× y 2,30× con coincidencia exacta de prefijo en modo greedy. No se dispone de datos sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y conversación multiturno con contexto de hasta 1M tokens.
- Razonamiento explícito (la model card referencia `reasoning_effort="low"` como modo de evaluación).
- Generación y comprensión de código (HumanEval-64: 96,9 %) y matemáticas (GSM8K-100: 97,0 %).
- Comprensión de imágenes: entrada image-text-to-text con codificador ViT-G/14; 4/4 sondas visuales deterministas superadas.
- Tool calling y function calling (etiqueta `tool-calling`).
- Capacidades multilingües (inglés y multilingüe; evaluación de perplejidad en sueco).
- Recuperación en contexto largo: prueba needle de 64K con KV en Q8 superada.
- Decodificación especulativa opcional con DFlash-2 (modelo asistente de 4 bits).

## Casos de uso
- Asistente multimodal local en Mac: un desarrollador puede ejecutar el modelo en un Mac de 32 GB para consultas sobre capturas de pantalla, diagramas o documentos escaneados, con un pico de 24,76 GiB a 1K de contexto y 6,64 tok/s en un M6 base.
- Análisis de documentos extensos: la ventana de 1M tokens permite cargar contratos, informes o bases de código completas; a 64K con KV en Q8 el modelo mantiene 21,48 tok/s y supera la prueba de recuperación needle.
- Generación de código en pipelines locales: con 96,9 % en HumanEval-64 y soporte de tool calling, puede integrarse en flujos de revisión o autocompletado en entornos sin conexión a la nube.
- Razonamiento matemático asistido: con 97,0 % en GSM8K-100, es adecuado para tutores o validadores de problemas aritméticos en local.
- Atención al cliente multilingüe: el soporte multilingüe y la conversación multiturno con contexto largo permiten gestionar hilos extensos con historial completo.
- Agentes con múltiples pasos: el tool calling y el razonamiento habilitan bucles de planificación-acción en aplicaciones de escritorio para Apple Silicon.
- Aceleración con decodificación especulativa: en un M5 Max el modelo alcanza 50,50 tok/s con DFlash-2 activo (26,55 GiB de pico), útil para aplicaciones interactivas con requisitos de latencia estrictos.

## Benchmarks y rendimiento

| Prueba | BF16 (referencia) | 6.35bpw (este modelo) | Uniforme 4-bit (control) |
|---|---:|---:|---:|
| KL 32k tokens vs BF16 | 0,00000 | 0,00465 | 0,05054 |
| Acuerdo Top-1 | 100,00 % | 97,48 % | 91,57 % |
| GSM8K-100 | 98,0 % | 97,0 % | 98,0 % |
| HumanEval-64 | 95,3 % | 96,9 % | 95,3 % |
| Perplejidad inglés (en) | 9,562 | 9,584 | no disponible |
| Perplejidad sueco (sv) | 5,865 | 5,890 | no disponible |
| Perplejidad código | 3,253 | 3,258 | no disponible |
| Perplejidad recent2026 | 4,978 | 4,984 | no disponible |

Rendimiento en hardware (mlx-vlm PR #3022, mlx 0.33.0):

| Hardware | Contexto y KV | Prompt (tok/s) | Decode (tok/s) | RAM pico (GiB) |
|---|---|---:|---:|---:|
| Apple M5 Max (128 GB) | 1K, BF16 KV | 1.017,1 | 24,13 | 24,76 |
| Apple M5 Max (128 GB) | 1K, DFlash-2 | — | 50,50 | 26,55 |
| Apple M5 Max (128 GB) | 16K, BF16 KV | 1.025,4 | 23,51 | 25,46 |
| Apple M5 Max (128 GB) | 16K, Q8 KV | 961,4 | 23,31 | 27,33 |
| Apple M5 Max (128 GB) | 64K, Q8 KV | 712,0 | 21,48 | 34,82 |
| Apple M6 (32 GB) | 1K, BF16 KV | 262,0 | 6,64 | 24,55 |
| Apple M6 (32 GB) | 1K, DFlash-2 | — | 15,30 | 26,41 |

## Requisitos de hardware
- VRAM/RAM unificada estimada: 24,76 GiB de pico a 1K de contexto en BF16 KV; 26,55 GiB con DFlash-2 activo; 34,82 GiB a 64K con KV en Q8.
- GPU recomendadas: Apple M5 Max (128 GB) para máximo rendimiento (24,13 tok/s en decodificación, 50,50 tok/s con DFlash-2); Apple M6 base (32 GB) como mínimo funcional (6,64 tok/s, 15,30 tok/s con DFlash-2).
- Cabe en Macs de 32 GB de RAM unificada; no está pensado para GPUs NVIDIA ni CUDA (formato MLX).
- Opciones de despliegue: mlx-vlm estándar (PR #3022), con el modelo asistente DFlash-2 (`assistant-MLX-4bit`) para decodificación especulativa. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: prompt de 1.017 tok/s y decode de 24,13 tok/s en M5 Max a 1K; 262 tok/s de prompt y 6,64 tok/s de decode en M6 de 32 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento clave |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B BF16 (upstream) | 29,78B | 1M | Apache 2.0 | BF16 (55,46 GiB) | KL 0; 10,29 tok/s en M5 Max |
| Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw (este) | 29,78B | 1M | Apache 2.0 | MLX safetensors (22,00 GiB) | KL 0,00465; 24,13 tok/s |
| Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw | 29,78B | 1M | Apache 2.0 | MLX safetensors (16,20 GiB) | KL 0,04095; 32,50 tok/s; GSM8K 99,0 % |
| Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw | 29,78B | 1M | Apache 2.0 | MLX safetensors (12,50 GiB) | KL 0,17730; 38,27 tok/s; Top-1 84,35 % |
| Muse-Glimmer-1.5-30B-NVFP4 (oficial) | 29,78B | 1M | Apache 2.0 | NVFP4 | No carga en mlx-vlm estándar |

No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual.
- La cuantización introduce una pérdida medible: KL de 0,00465 y 97,48 % de acuerdo Top-1 frente al BF16, con caída de 0,022 en perplejidad de inglés y de 1 punto en GSM8K.
- Restricción de plataforma: los pesos están en formato MLX y requieren Apple Silicon; no son utilizables en CUDA sin reconversión.
- El modelo oficial NVFP4 de Meta no carga en mlx-vlm estándar por incompatibilidad con las escalas globales aplicadas a `embed_tokens`.
- El contexto de 1M es teórico: las pruebas publicadas llegan a 64K con KV en Q8, que ya consume 34,82 GiB de pico.
- El recuento de parámetros del repositorio cuantizado no está verificado; no debe inferirse el tamaño de los pesos a partir de él.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el USAGE_POLICY.md incluido.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria extensa.

## Enlaces
- Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 4.67bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Variante 3.61bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Modelo asistente DFlash-2: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Visualización de asignación de bits: https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Paper referenciado: https://arxiv.org/abs/2504.13181
- Paper referenciado: https://arxiv.org/abs/2609.19969
