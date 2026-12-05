# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix es una cuantización del modelo microsoft/Phi-4-mini-reasoning, adaptada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent basados en la arquitectura Tensix. Lo desarrolla Xylolabs y se distribuye bajo licencia MIT, la misma del modelo base. El problema que resuelve es el despliegue eficiente de un modelo de razonamiento de tamaño pequeño en hardware no convencional (NPUs Tenstorrent), mediante cuantización en formatos de bloque de coma flotante (block-floating-point, BFP) que el hardware Tensix soporta de forma nativa.

El modelo base Phi-4-mini-reasoning es un transformer denso de la familia Phi-4 de Microsoft, orientado a tareas de razonamiento con etiquetas think. Esta versión cuantizada conserva la arquitectura y el tokenizador del original, pero reorganiza los pesos en carpetas con distintos formatos: una carpeta `bfp4/` donde las capas MLP usan bfloat4_b, las de atención bfloat8_b y el resto queda en bf16. El repositorio ocupa 8,9 GB, y la carpeta cuantizada empaquetada pesa 3,444 GB.

La relevancia actual radica en que permite ejecutar un modelo de razonamiento de ~3.800 millones de parámetros en NPUs Tenstorrent con una degradación de calidad medida (KL medio de 1,162884 frente a BF16), lo que facilita despliegues en entornos con hardware de aceleración alternativo a GPU. La model card documenta tanto la ejecución vía Transformers como el empaquetado nativo en Tensix mediante ttnn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-4-mini-reasoning), cuantizado para Tensix |
| Parametros totales | no disponible (modelo base Phi-4-mini-reasoning, ~3,8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); block-floating-point |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta `bfp4/`), con metadatos `quant4.json` e indice de safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantización del transformer denso microsoft/Phi-4-mini-reasoning. No se ha reentrenado: los pesos originales se han convertido a formatos de bloque de coma flotante compatibles con la NPU Tensix de Tenstorrent. La cuantización se realiza mediante la herramienta tensix-bfp-gptq de Xylolabs (repositorio en GitHub), que aplica GPTQ sobre formatos BFP. La asignación de precisión es mixta: las proyecciones MLP emplean bfloat4_b, las capas de atención bfloat8_b y el resto de parámetros se mantienen en bf16.

La model card reporta la calidad de la cuantización mediante divergencia KL media frente a BF16, calculada sobre 16.192 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). El valor para la carpeta `bfp4/` es 1,162884, comparable al de una cuantización Q4_K_M de llama.cpp (1,147011) pero con un tamaño empaquetado mayor (3,444 GB frente a 2,486 GB). No se documentan en la información disponible detalles sobre el dataset de entrenamiento del modelo base, número de tokens ni procesos de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredadas del modelo base Phi-4-mini-reasoning, con etiquetas think para el razonamiento explícito.
- Ejecución de inferencia vía Transformers en bf16 (carpeta `bfp4/` cargada con `dtype="bfloat16"`).
- Ejecución nativa en NPU Tensix mediante ttnn, con empaquetado de matrices en `ttnn.bfloat4_b` y `ttnn.bfloat8_b` y layout TILE_LAYOUT.
- Verificación de empaquetado mediante scripts `pack_tensix.py` y `verify_grid.py`, con opción `--device` para round-trip de valores.
- Soporte de chat template mediante `apply_chat_template`.
- Capacidades multilingües limitadas al inglés según el campo `language: en` (aunque la evaluación KL incluye coreano).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el modelo está empaquetado para ejecutarse en hardware Tensix con ttnn, lo que permite inferencia de razonamiento en aceleradores alternativos a GPU en entornos de borde o centros de datos con esta plataforma.
- Investigación en cuantización BFP: sirve como referencia para estudiar el impacto de formatos block-floating-point (bfloat4_b, bfloat8_b) en la calidad de un modelo de razonamiento, con métricas KL documentadas frente a BF16 y Q4_K_M.
- Prototipado con Transformers: la carpeta `bfp4/` se puede cargar con `AutoModelForCausalLM` en bf16 para pruebas rápidas de generación y razonamiento sin necesidad de hardware Tenstorrent.
- Evaluación comparativa de cuantizaciones: al incluir métricas KL frente a BF16 y Q4_K_M, es útil para decidir qué formato usar según el compromiso tamaño/calidad en pipelines de despliegue.
- Generación de respuestas de razonamiento en inglés: adecuado para tareas de pregunta-respuesta y resolución de problemas donde se requiere cadena de razonamiento, con la ventaja de un tamaño reducido (3,444 GB empaquetado).
- Integración en flujos de verificación de pesos: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar la integridad del empaquetado antes de desplegar en producción sobre Tensix.
- Docencia y experimentación con hardware Tenstorrent: modelo pequeño y con licencia MIT que facilita prácticas sobre NPUs Tensix sin coste de licencia.

## Benchmarks y rendimiento

| Modelo / formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| `bfp4/` (este modelo) | 3,444 | 1,162884 |
| BF16 (microsoft/Phi-4-mini-reasoning) | 7,67 | 0 |
| Q4_K_M (llama.cpp) | 2,486 | 1,147011 |

La KL cubre 16.192 posiciones de texto en inglés y coreano (WikiText-2 test, Wikipedia en coreano). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia en Transformers: la carpeta `bfp4/` empaquetada ocupa 3,444 GB; cargada en bf16 para ejecución vía Transformers requiere aproximadamente el tamaño del modelo base en bf16 (~7,67 GB), según indica la tabla de la model card.
- Hardware objetivo: NPUs Tenstorrent basadas en Tensix, con soporte de ttnn, bfloat4_b y bfloat8_b.
- GPU consumer: no se documenta soporte específico; la ejecución vía Transformers en bf16 podría caber en GPUs con al menos ~8-10 GB de VRAM, pero no se confirma en la información disponible.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), ttnn (empaquetado nativo en Tensix), scripts `pack_tensix.py` y `verify_grid.py`.
- Latencia y throughput: no disponibles en la información proporcionada.
- GPU recomendadas (A100, H100, RTX 4090): no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Tamano empaquetado |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix (este) | ~3,8B (base) | no disponible | MIT | NPU Tenstorrent Tensix | 3,444 GB (bfp4) |
| microsoft/Phi-4-mini-reasoning (BF16) | ~3,8B | no disponible | MIT | GPU/CPU | 7,67 GB |
| Phi-4-mini-reasoning Q4_K_M (llama.cpp) | ~3,8B | no disponible | MIT | CPU/GPU (llama.cpp) | 2,486 GB |

No se dispone de datos de rendimiento (benchmarks) para comparar calidad más allá de la KL reportada. Alternativas de otros fabricantes con tamaño similar no se detallan en la información disponible.

## Limitaciones y advertencias

- Idiomas: el campo `language` declara únicamente inglés; el rendimiento en otros idiomas no está garantizado, aunque la evaluación KL incluyó coreano.
- Calidad: la cuantización introduce una divergencia KL media de 1,162884 frente a BF16, lo que implica una degradación medible en la distribución de salida; evaluar en la tarea concreta antes de producción.
- Hardware: el formato está optimizado para Tensix; fuera de esa plataforma se ejecuta en bf16 vía Transformers, perdiendo la ventaja de compresión.
- Sesgos y alucinación: no se documentan análisis específicos de sesgos ni tasas de alucinación en la información disponible; se heredan los del modelo base.
- Contexto: la longitud de contexto no se especifica en la model card de esta versión.
- Licencia: MIT, permite uso comercial, pero se recomienda revisar el fichero `NOTICE` por los cambios respecto al modelo base; los scripts `pack_tensix.py` y `verify_grid.py` son Apache-2.0.
- Fecha de creación del repositorio (2026-11-12) y actualizaciones recientes (2026-12-04); verificar la versión de ttnn y tt-metal compatible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Código de cuantización (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia del modelo: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix/blob/main/LICENSE
