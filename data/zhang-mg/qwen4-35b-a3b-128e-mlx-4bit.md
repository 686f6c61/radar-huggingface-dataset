# Zhang-mg/Qwen4-35B-A3B-128e-MLX-4bit

## Resumen

Qwen4-35B-A3B-128e-MLX-4bit es una versión podada y cuantizada en 4 bits, en formato MLX, del modelo MoE Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario Zhang-mg. El modelo original tiene 40 capas con 256 expertos enrutados con top-8, un experto compartido, una torre de visión y una tabla PLE (parameter lookup embedding); esta variante conserva solo el 50 % de los expertos (40×128) y aplica una receta de precisión mixta para reducir el peso en disco a unos 22 GB y el uso de memoria residente a unos 11,54 GB.

El objetivo declarado es ejecutar el modelo en un Mac mini M4 de 16 GB sin OOM y sin escrituras en SSD, mediante una tabla PLE leída con `os.pread()` en modo solo lectura y prefill por bloques (`prefill_step_size=256`). El autor reporta 29,4 tok/s de media (picos de 31-34 tok/s) y capacidad para procesar prompts de 2.615 tokens con una salida total de 6.389 tokens.

Es relevante ahora porque el modelo base Qwen4-35B-A3B-FP8 no ofrece una variante de 16B y esta versión comunitaria demuestra que es posible ejecutar un MoE de ese tamaño en hardware Apple Silicon de gama de entrada, manteniendo el modo de razonamiento nativo y capacidades de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas, 256 expertos enrutados top-8 + 1 experto compartido, torre de visión y tabla PLE en el modelo base; esta variante conserva 40×128 expertos enrutados |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se debe inferir de él) |
| Parametros activos | No disponible (el nombre indica A3B, pero no hay cifra verificada en la información proporcionada) |
| Longitud de contexto | No disponible (el autor reporta prompts de hasta 2.615 tokens con prefill por bloques, pero no se especifica el límite oficial) |
| Tipos de cuantizacion | 4-bit affine con group_size=64 en los expertos enrutados (`switch_mlp`); router, shared_expert, attention, vision y PLE en alta precisión (precisión mixta) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (6 shards, ~22 GB en disco, incluye tabla PLE completa de 11,53 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 es un transformer con mezcla de expertos: 40 capas con 256 expertos enrutados (top-8) más un experto compartido, una torre de visión y una tabla PLE. Esta variante de Zhang-mg poda los expertos enrutados a 128 por capa (50 %) y cuantiza únicamente los `switch_mlp` a 4 bits afines con group_size=64, dejando el router, el experto compartido, la atención, la visión y la PLE en alta precisión. También elimina 1.565 claves MTP (multi-token prediction) del entrenamiento.

La innovación principal es la gestión de memoria: la tabla PLE (11,53 GB) no se carga en RAM, sino que se consulta por filas mediante `os.pread()` en modo `O_RDONLY`, evitando swap y escrituras en SSD. El autor probó podas más agresivas (32e = 12,5 %, 64e = 25 %, tapered64) y todas producían repeticiones graves; 128e (50 %) es el punto mínimo sin fine-tuning que mantiene coherencia. No se han publicado datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento con modo de pensamiento nativo (etiquetas think), preservado tras la cuantización.
- Generación de código y JSON; el autor reporta 100 % de acierto en dos preguntas de JSON en su mini-bench V2.
- Capacidades de visión heredadas de la torre de visión del modelo base (mantenida en alta precisión).
- Generación de SVG animado nativo (SMIL), con un ejemplo de 7.013 caracteres y 16 grupos de animación generado en una sola pasada.
- Conversaciones multi-turno con prompts largos (hasta ~2.600 tokens de entrada en 16 GB con prefill por bloques).
- No se menciona soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistente local en Mac mini M4 de 16 GB: el modelo cabe en memoria residente (11,54 GB) sin swap, lo que permite un asistente de texto y visión siempre encendido en hardware de consumo.
- Generación de código y JSON en local: el autor reporta 100 % de acierto en tareas JSON y el modelo soporta el modo de razonamiento, útil para pipelines de extracción estructurada sin conexión.
- Procesamiento de documentos largos: con `prefill_step_size=256` procesa prompts de 2.615 tokens y genera hasta 3.774 tokens de salida, adecuado para resúmenes y análisis de documentos en local.
- Generación de gráficos vectoriales y SVG animados: el ejemplo del autor (SVG animado de 7.013 caracteres con SMIL) muestra que puede generar contenido gráfico complejo en una sola pasada.
- Prototipado de agentes con razonamiento multi-paso: el modo think nativo permite cadenas de razonamiento antes de responder, útil para investigación y experimentación en local.
- Evaluación de modelos MoE podados: sirve como referencia reproducible para estudiar el impacto de la poda de expertos y la cuantización mixta en calidad y velocidad.
- Inferencia sin desgaste de SSD: la consulta PLE con `os.pread()` en solo lectura evita escrituras, relevante para equipos con almacenamiento limitado o de vida útil reducida.

## Benchmarks y rendimiento

Los únicos datos disponibles son las mediciones del autor en Apple M4 de 16 GB:

| Metrica | Resultado |
|---|---|
| Mini Bench V2 (autor) | 8/10 (80 %), 2/2 en preguntas JSON |
| Velocidad de generación | 29,4 tok/s de media (picos 31,0-34,1 tok/s) |
| Prefill con prompt de 2.615 tokens | 127,8 tok/s |
| Generación con prompt de 2.615 tokens | 24,97 tok/s |
| Memoria residente / pico | 11,54 GB / 12,09-12,25 GB |
| Tiempo de carga | 4,0 s |
| Escrituras en SSD | 0 bytes |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~11,54 GB residentes y 12,09-12,25 GB de pico en Apple Silicon (memoria unificada), según las mediciones del autor.
- GPU recomendadas: Apple M4 de 16 GB (hardware objetivo declarado); no hay datos para NVIDIA.
- Cabe en GPU de consumo: sí, en Mac mini M4 de 16 GB; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX con `mlx-vlm` y el script incluido `run_qwen4_pread.py`; dependencias: mlx, mlx-vlm, numpy, tiktoken y xgrammar. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29,4 tok/s de media en generación; 127,8 tok/s de prefill con prompt largo; carga en 4,0 s.
- Para prompts de más de 1.000 tokens es obligatorio usar `prefill_step_size=256` para evitar OOM.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada. La única referencia directa es el modelo base:

| Modelo | Expertos enrutados | Cuantizacion | Memoria en M4 16 GB | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-128e-MLX-4bit (esta variante) | 40×128 (50 %) | 4-bit mixta | 11,54 GB residentes | Apache 2.0 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 40×256 | FP8 | No disponible (el autor indica que no cabe en 16 GB) | Apache 2.0 |

No hay datos disponibles de otros modelos comparables.

## Limitaciones y advertencias

- Es una versión no oficial, podada y cuantizada por la comunidad; no está respaldada por el equipo de Qwen.
- La poda al 50 % de expertos puede degradar la calidad respecto al modelo base; el autor solo valida la ausencia de repeticiones y un mini-bench de 10 preguntas.
- Solo soporta chino e inglés; no hay datos de otros idiomas.
- Riesgo de alucinación no evaluado con benchmarks estándar.
- La cuantización 4-bit de los expertos enrutados introduce pérdida de precisión no cuantificada.
- La longitud máxima de contexto no está especificada; el autor solo demuestra hasta 6.389 tokens totales.
- Requiere usar `prefill_step_size=256` con prompts largos para evitar OOM en 16 GB.
- No se menciona soporte de tool calling ni de function calling.
- El recuento de parámetros del repo no está verificado y no debe usarse para estimar tamaño de pesos o VRAM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y esta variante deben cumplir las condiciones de atribución correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/Zhang-mg/Qwen4-35B-A3B-128e-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Vídeo del autor en Bilibili: 《Qwen4 不发 16B，我来发！》 (referenciado en la model card; no se proporciona URL directa)
