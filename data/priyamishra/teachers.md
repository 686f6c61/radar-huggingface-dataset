# PriyaMishra/teachers

## Resumen

PriyaMishra/teachers es un repositorio de investigación que agrupa tres modelos "profesor" (teachers) obtenidos por ajuste fino completo (*full fine-tune*) de Qwen/Qwen3-1.7B-Base, uno por habilidad: matemáticas (`sft_math`), respuesta en hindi (`sft_hindi`) y seguimiento de restricciones de formato (`sft_format`). Se complementan con `pimix`, un modelo base mixto de 3.000 filas (1.000 por habilidad) que actúa como inicialización del estudiante y referencia compartida.

El proyecto, denominado SCAR, investiga la destilación *on-policy* multi-profesor con enrutamiento a nivel de token. La relevancia radica en que publica no solo los pesos, sino también los datos compuestos de estudiante (D5, D6, D7) con rivales, placebos y conjuntos de restricciones, lo que permite reproducir experimentos de destilación controlada con un modelo pequeño (1.700 millones de parámetros) y bajo coste computacional.

Los tres profesores parten de la misma inicialización y usan hiperparámetros idénticos; solo cambia el conjunto de datos de entrenamiento, lo que convierte al repositorio en un banco de pruebas limpio para estudiar cómo se transfieren habilidades especializadas desde profesores distintos a un único estudiante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 1.700 millones (Qwen3-1.7B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima de entrenamiento; la ventana nativa del modelo base no se detalla) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | inglés (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, convertidos desde checkpoints fp32) |

## Arquitectura y entrenamiento

Cada subcarpeta (`sft_math`, `sft_hindi`, `sft_format`, `pimix`) contiene un ajuste fino completo de Qwen3-1.7B-Base con TRL `SFTTrainer`, pérdida calculada únicamente sobre los tokens del asistente, precisión mixta bf16, atención SDPA y *gradient checkpointing*. Se usó AdamW con lr 1e-5, programación coseno, 3 % de *warmup*, 2 épocas, tamaño de lote efectivo 64 y semilla 20261218. Las filas de más de 2.048 tokens se eliminaron, nunca se truncaron.

Los datos de entrenamiento son: NuminaMath-1.5 (fuente `cn_k12`, solo respuestas numéricas, 30.000 filas) para `sft_math`; Aya Dataset y Aya Collection en hindi sin filas de tipo matemático (30.000 filas) para `sft_hindi`; y Tülu-3 SFT personas instruction-following (28.102 filas) para `sft_format`. `pimix` se entrenó con 3.000 filas mixtas (1.000 por habilidad). Los pasos y pérdidas finales fueron 938 (0,44 → 0,33) para `sft_math`, 938 (0,76 → 0,60) para `sft_hindi` y 880 (1,11 → 0,92) para `sft_format`.

Se aplicó descontaminación frente a GSM8K (test), GSM8K-Hi, MATH-500, MathIF, IFEval, IFEval-Hi, IndicIFEval e IFBench, eliminando filas con hash normalizado coincidente o con secuencias compartidas de 13 palabras. El formato de chat es la plantilla de Qwen3 con `enable_thinking=False` (etiquetas think desactivadas), que es como se entrenaron los modelos; la generación debe detenerse en `<|im_end|>`.

## Capacidades

- Generación de texto con instrucciones en inglés y hindi.
- Resolución de problemas matemáticos de tipo escolar con respuesta final en `\boxed{}` (`sft_math`).
- Respuesta en hindi, incluyendo problemas matemáticos traducidos o con instrucción de responder en hindi (`sft_hindi`).
- Seguimiento de restricciones de formato: una o dos restricciones de una taxonomía de 12 tipos, escritas en hindi cuando la respuesta debe ser en hindi (`sft_format`).
- Capacidad de actuar como profesor o evaluador en experimentos de destilación (rol para el que fueron diseñados).
- No se documenta soporte de *tool calling*, agentes, visión ni audio.
- No hay modo de razonamiento activado: el entrenamiento usa `enable_thinking=False`.

## Casos de uso

- Destilación multi-profesor: usar `sft_math`, `sft_hindi` y `sft_format` como profesores que generan trayectorias *on-policy* para entrenar un estudiante inicializado en `pimix`, con enrutamiento por token según la habilidad requerida por cada prompt.
- Investigación en enrutamiento a nivel de token: los datos D5/D6 incluyen rivales de idioma, formato y matemáticas, además de placebos de problema y de plantilla, lo que permite medir si el estudiante sigue la habilidad correcta y no atajos espurios.
- Evaluación controlada de transferencia de habilidades: al compartir inicialización e hiperparámetros, las diferencias entre profesores aislan el efecto de los datos de entrenamiento.
- Generación de soluciones matemáticas paso a paso en inglés con formato `\boxed{}` para construir conjuntos de datos sintéticos de razonamiento.
- Adaptación al hindi en tareas educativas: `sft_hindi` sirve para generar respuestas en hindi sobre problemas numéricos o instrucciones generales.
- Cumplimiento estricto de formato en pipelines de datos: `sft_format` puede usarse para producir salidas que respeten restricciones de longitud, estructura o estilo definidas en la taxonomía de 12 tipos.
- Banco de pruebas de descontaminación: el repositorio documenta el procedimiento (hash normalizado y secuencias de 13 palabras) reutilizable en otros proyectos de SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enumera los conjuntos de evaluación previstos (GSM8K test, GSM8K-Hi, MATH-500, MathIF, IFEval, IFEval-Hi, IndicIFEval, IFBench) pero no incluye puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,4 GB solo para pesos (1.700 millones de parámetros × 2 bytes), más caché KV y activaciones; en la práctica, entre 4 y 6 GB según longitud de secuencia y tamaño de lote.
- En cuantización de 8 bits o 4 bits (no publicada por el autor, pero aplicable con herramientas estándar) cabría en GPUs consumer de 8 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 con lotes pequeños (RTX 3060 12 GB, RTX 4070, RTX 4090); A100/H100 solo si se ejecutan los tres profesores en paralelo o se destila con lotes grandes.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: `transformers` (uso documentado con `subfolder`), y previsiblemente vLLM, llama.cpp, Ollama o TGI tras conversión a los formatos correspondientes, aunque el autor no lo documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| PriyaMishra/teachers (este) | 1,7 B | 2.048 (entrenamiento) | en, hi | Apache 2.0 | Tres profesores especializados + `pimix`; sin benchmarks publicados |
| Qwen/Qwen3-1.7B-Base | 1,7 B | no disponible en la ficha | multilingüe (no detallado) | Apache 2.0 | Modelo base del que derivan los profesores |
| Qwen3-1.7B (instruct) | 1,7 B | no disponible en la ficha | multilingüe | Apache 2.0 | Versión con ajuste de instrucciones y modo de razonamiento; uso general |
| Modelos SFT de 1-2 B para matemáticas | ~1-2 B | variable | variable | variable | Alternativas como fine-tunes de Qwen2.5-Math-1.5B; no disponibles en la información proporcionada |

La diferencia clave frente a un asistente general como Qwen3-1.7B instruct es el propósito: estos modelos están especializados por habilidad y carecen de ajuste de seguridad, mientras que el instruct está pensado para uso conversacional general.

## Limitaciones y advertencias

- Son artefactos de investigación, no asistentes de propósito general, y no tienen ajuste de seguridad.
- `sft_math` produce soluciones largas al estilo del currículo chino, lo que puede no encajar con formatos occidentales.
- Los datos de hindi son parcialmente traducciones automáticas, por lo que `sft_hindi` puede producir artefactos de traducción (la model card se corta en este punto).
- Riesgo de alucinación en problemas matemáticos: el entrenamiento no incluye verificación de respuestas más allá de la respuesta numérica de NuminaMath.
- Ventana de contexto efectiva de 2.048 tokens: los prompts más largos no se truncan en entrenamiento, se descartan, así que el modelo no está adaptado a contextos extensos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio pesa 13,8 GB porque incluye los tres profesores, `pimix` y datos; descargar solo una subcarpeta requiere usar `subfolder`.
- Los modelos se entrenaron con `enable_thinking=False`; activar el modo de razonamiento puede degradar el comportamiento esperado.
- No hay resultados de benchmarks publicados, por lo que el rendimiento real frente a alternativas no está cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/PriyaMishra/teachers
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset NuminaMath-1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Dataset Aya Dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Aya Collection (split de idioma): https://huggingface.co/datasets/CohereLabs/aya_collection_language_split
- Dataset Tülu-3 SFT personas instruction-following: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
- Benchmarks citados: `openai/gsm8k`, `nvidia/GSM8K-Hi`, `HuggingFaceH4/MATH-500`, `TingchenFu/MathIF`, `google/IFEval`, `nvidia/IFEval-Hi`, `ai4bharat/IndicIFEval`, `allenai/IFBench_test` (todos en Hugging Face)
- No se han encontrado papers, blogs ni repositorios adicionales en la información proporcionada.
