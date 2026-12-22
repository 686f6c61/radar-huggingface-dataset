# Xylolabs/Hy-MT3-30B-A3B-MLX-4bit

## Resumen

Hy-MT3-30B-A3B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo de traducción tencent/Hy-MT3-30B-A3B, realizada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con 30.000 millones de parámetros totales y 3.000 millones activos por token, entrenado específicamente para traducción automática en 102 idiomas.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de traducción multilingüe de gran escala en equipos con memoria unificada de Apple, reduciendo el peso del repositorio a 17,8 GB frente a los 31,96 GB de la variante MLX 8-bit. La cuantización a 4 bits mantiene una calidad de traducción muy cercana a la de 8 bits (chrF++ medio de 43,77 frente a 43,91 en seis direcciones WMT24++) con una pérdida de fidelidad medida en KL respecto a BF16.

El modelo se publica bajo licencia Apache 2.0 y está pensado para inferencia local en macOS mediante `mlx-lm`, no para despliegues en servidores Linux con CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), código `hy_v3` para `mlx-lm` |
| Parametros totales | 30B (según model card del modelo base) |
| Parametros activos | 3B (según model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (esta variante); existe variante MLX 8-bit del mismo autor |
| Idiomas soportados | 102 idiomas, entre ellos es, en, zh, fr, de, it, pt, ja, ko, ar, hi, ru, etc. |
| Licencia | Apache 2.0 (código `hy_v3.py` bajo MIT) |
| Formato de pesos | safetensors en formato MLX (librería `mlx`, `mlx-lm==0.32.2`) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-30B-A3B emplea una arquitectura Mixture of Experts con 30.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamaño. Está especializado en traducción automática y cubre 102 idiomas, incluyendo lenguas de bajos recursos como `yue`, `bo`, `ug`, `ckb`, `sd` o `war`.

Esta variante concreta es una cuantización a 4 bits realizada por Xylolabs mediante su pipeline `tensix-bfp-gptq`, convertida al formato MLX para su ejecución con `mlx-lm`. No se dispone de información detallada sobre el conjunto de datos de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de la cuantización documenta la fidelidad respecto a BF16 mediante divergencia KL y precisión top-1 en WikiText-2, chat y texto reservado, además de chrF++ en seis direcciones de WMT24++.

## Capacidades

- Traducción automática multilingüe en 102 idiomas, con instrucciones en lenguaje natural para indicar el idioma destino.
- Traducción bidireccional documentada en las direcciones en-zh, zh-en, en-ko, ko-en, en-ja y ja-en.
- Soporte de instrucciones de formato: el prompt de ejemplo pide explícitamente "solo el resultado traducido sin explicaciones adicionales", lo que indica capacidad de seguir instrucciones de estilo de salida.
- Ejecución local en Apple Silicon mediante `mlx-lm` con `--trust-remote-code`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Traducción de documentación técnica en local: un desarrollador con un Mac de memoria unificada alta puede traducir manuales y README entre inglés, chino, japonés y coreano sin enviar contenido a servicios en la nube, usando el prompt de traducción directa que documenta la model card.
- Localización de productos para mercados asiáticos: las direcciones en-zh, en-ja y en-ko están evaluadas con chrF++ (36,42, 34,28 y 36,40 respectivamente en la variante 4-bit), lo que permite integrar el modelo en flujos de localización con revisión humana posterior.
- Traducción de soporte al cliente multilingüe: el modelo cubre 102 idiomas, incluidos `es`, `fr`, `de`, `pt`, `ar` e `hi`, adecuado para preprocesar tickets o conversaciones antes de su análisis.
- Prototipado de investigación en traducción automática: la disponibilidad de métricas KL y chrF++ frente a BF16 y a la variante 8-bit permite comparar el impacto de la cuantización en experimentos reproducibles.
- Procesamiento de corpus en equipos sin GPU dedicada: al ejecutarse sobre MLX en Apple Silicon, sirve para traducir lotes de texto en estaciones de trabajo macOS sin acceso a CUDA.
- Evaluación de modelos MoE cuantizados: investigadores que estudian el efecto de la cuantización 4-bit en modelos MoE pueden usar esta ficha y su BENCHMARKS.md como referencia reproducible con métricas publicadas.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización (KL respecto a BF16, top-1 y chrF++ medio en seis direcciones sobre 1.200 segmentos de WMT24++):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 17,76 GB | 0,083759 | 91,824% | 0,045647 | 93,941% | 0,115990 | 91,588% | 43,77 |
| Xylolabs MLX 8-bit | 31,96 GB | 0,035655 | 95,794% | 0,022650 | 96,863% | 0,066562 | 95,235% | 43,91 |

chrF++ por dirección:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 36,42 | 52,27 | 36,40 | 53,60 | 34,28 | 49,62 |
| Xylolabs MLX 8-bit | 36,33 | 52,40 | 36,91 | 53,97 | 34,37 | 49,50 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo, dado que su propósito es la traducción y no el razonamiento general.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 17,8 GB en disco; para inferencia en MLX se necesita memoria unificada suficiente para cargar los pesos más el overhead de activaciones y KV cache, por lo que se recomienda al menos 24 GB de memoria unificada y, preferiblemente, 32 GB o más.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (series M2/M3/M4 Pro, Max o Ultra). No está pensado para GPUs NVIDIA ni CUDA, ya que el formato es MLX.
- Cabe en equipos consumer Apple: sí, en configuraciones con 24-32 GB o más de memoria unificada; en equipos de 16 GB es probable que no quepa con holgura.
- Opciones de despliegue: `mlx-lm==0.32.2` con `--trust-remote-code` (según la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-30B-A3B-MLX-4bit | 30B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors 4-bit | 17,76 GB, chrF++ medio 43,77 |
| Xylolabs/Hy-MT3-30B-A3B-MLX-8bit | 30B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors 8-bit | 31,96 GB, chrF++ medio 43,91 |
| tencent/Hy-MT3-30B-A3B (base) | 30B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo original, 102 idiomas |

No se dispone de información sobre otros modelos de traducción comparables (como NLLB, M2M-100 o SeamlessM4T) en la documentación proporcionada, por lo que no se incluyen cifras comparativas adicionales.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de fidelidad respecto a BF16: la KL en texto reservado sube a 0,115990 frente a 0,066562 en 8-bit, y el top-1 baja a 91,588% frente a 95,235%.
- El modelo está orientado exclusivamente a traducción; no se documentan capacidades de razonamiento general, código o matemáticas.
- Solo se han publicado métricas chrF++ para seis direcciones (en/zh, en/ko, en/ja y sus inversas); el rendimiento en el resto de los 102 idiomas no está cuantificado en la información disponible.
- Requiere hardware Apple Silicon y la librería `mlx-lm`; no es directamente desplegable en infraestructura Linux con CUDA sin reconversión.
- La ejecución con `--trust-remote-code` implica cargar código Python del repositorio (`hy_v3.py`), lo que conlleva un riesgo de seguridad que debe evaluarse antes de usarlo en producción.
- No se documentan sesgos conocidos ni tasas de alucinación específicas en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el código `hy_v3.py` está bajo MIT y debe respetarse el archivo `NOTICE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-8bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-30b-a3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
