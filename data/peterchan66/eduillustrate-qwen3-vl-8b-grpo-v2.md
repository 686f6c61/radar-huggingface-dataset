# PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-v2

## Resumen

EduIllustrate-Qwen3-VL-8B-GRPO-v2 es un checkpoint de ajuste fino del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, desarrollado por el usuario PeterChan66 en el contexto del proyecto EduIllustrate (ECNU-innoSpark). El modelo está especializado en la generación automática de ilustraciones educativas, concretamente en producir código Manim (la librería de animación matemática de Python) a partir de entradas de imagen y texto. El objetivo es que el modelo genere diagramas y animaciones matemáticas visuales que se compilen y ejecuten correctamente sin intervención humana.

Este checkpoint concreto corresponde a la etapa de ablación de cadena de pensamiento (CoT) con etiquetas think: se entrenó primero con SFT sobre trayectorias de "scratchpad" visual-matemático y después con dos rondas de GRPO (Group Relative Policy Optimization) con recompensa verificable en línea. Según la model card, la recompensa media en línea pasó de 0,6006 a 0,6391, alcanzando una tasa de éxito de pipeline del 73,48% y restaurando una longitud narrativa media de 4.678 caracteres por documento.

El modelo tiene 8.767.123.696 parámetros totales (aproximadamente 8,77 mil millones), se distribuye en formato safetensors con un tamaño de repositorio de 17,5 GB y licencia Apache 2.0. Es relevante para investigadores interesados en destilación de CoT y en el uso de RL con recompensas verificables aplicadas a la generación de código ejecutable en dominios educativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_vl), basado en Qwen3-VL-8B-Instruct |
| Parametros totales | 8.767.123.696 (~8,77 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 24.576 tokens (configurado en el ejemplo de vLLM con `--max-model-len 24576`) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible (no se especifican en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa entradas de imagen y texto (pipeline `image-text-to-text`). Sobre esta base se aplicó un proceso de post-entrenamiento en dos etapas: primero un SFT sobre trayectorias de "scratchpad" visual-matemático delimitadas por etiquetas think, y después dos rondas de GRPO con recompensa verificable en línea (RLVR). La recompensa se calcula de forma automática comprobando si el código Manim generado se compila y ejecuta correctamente, lo que constituye la señal de verificación.

La innovación principal es el uso de recompensas verificables en línea aplicadas a la generación de código ejecutable, junto con la ablación de CoT para estudiar su efecto sobre la longitud narrativa y la tasa de éxito. La model card reporta que este checkpoint forma parte de una suite de seis checkpoints de 8B entrenados sobre la misma base, incluyendo variantes SFT, GRPO, WiSE-FT y GRPO-Pro. El entrenamiento se realizó con el objetivo de que el modelo produzca animaciones matemáticas compilables y visualmente correctas.

## Capacidades

- Generación de código Manim a partir de descripciones de texto e imágenes de entrada.
- Razonamiento visual-matemático con trayectorias de cadena de pensamiento (etiquetas think).
- Generación de diagramas y animaciones educativas con compilación y ejecución verificable.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Conversación multi-turno (tag `conversational`).
- Auto-reparación de errores de compilación (traceback fix) documentada en la suite, con una tasa de recuperación destacada en la variante GRPO-Pro.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación automática de animaciones matemáticas educativas: el modelo recibe una descripción textual o una imagen de un concepto matemático y produce código Manim que se compila y ejecuta, adecuado para producir material didáctico animado.
- Creación de diagramas visuales para plataformas de e-learning: integrado en un pipeline que valida la compilación del código generado, permite generar ilustraciones bajo demanda para cursos en línea.
- Investigación en destilación de CoT: al ser un checkpoint de ablación liberado junto a la variante Direct-mode GRPO, sirve para comparar el efecto de las etiquetas think sobre la longitud narrativa y la tasa de éxito.
- Estudio de RL con recompensas verificables: el modelo es un caso práctico de GRPO con recompensa basada en compilación de código, útil para investigadores que diseñan funciones de recompensa verificables.
- Prototipado de asistentes educativos multimodales: al aceptar imagen y texto, puede usarse para interpretar figuras o diagramas de entrada y generar explicaciones animadas.
- Evaluación de robustez en generación de código ejecutable: la métrica de traceback fix permite medir la capacidad del modelo de corregir errores de compilación en producción.

## Benchmarks y rendimiento

Resultados reportados en la model card para este checkpoint y la suite asociada:

| Metrica | GRPO-v2 (este modelo) | GRPO | SFT | GRPO-WiSE | GRPO-Pro |
|---|---|---|---|---|---|
| Tasa de exito de pipeline (N/230) | 73,48% (169) | 75,65% (174) | 69,57% (160) | 71,74% (165) | 74,35% (171) |
| Compilacion al primer intento (v0) | No disponible | 65,3% | 61,7% | 60,7% | 59,5% |
| Reparacion de traceback (Fix) | No disponible | 70,4% | 65,5% | 70,4% | 71,9% |
| Puntuacion de layout 2D | No disponible | 0,7584 | 0,7338 | 0,7510 | 0,7298 |
| Longitud media (chars/doc) | 4.678 | No disponible | No disponible | No disponible | No disponible |
| Recompensa media en linea | 0,6006 -> 0,6391 | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17,5 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto moderado y 40-80 GB para contexto largo (24.576 tokens).
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para despliegue con contexto completo; RTX 4090 (24 GB) puede servir para contexto reducido en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con contexto limitado; en GPUs de 16 GB requeriría cuantización, que no está documentada en el repo.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card con `--max-model-len 24576 --dtype bfloat16`); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EduIllustrate-Qwen3-VL-8B-GRPO-v2 | 8,77B | 24.576 | 73,48% | Apache 2.0 | Hugging Face |
| EduIllustrate-Qwen3-VL-8B-GRPO | 8,77B | 24.576 | 75,65% | Apache 2.0 | Hugging Face |
| EduIllustrate-Qwen3-VL-8B-SFT | 8,77B | 24.576 | 69,57% | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (base) | ~8B | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia suite del proyecto, ya que no se dispone de datos de benchmarks frente a otros modelos de generación de código Manim.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera del dominio de generación de código Manim e ilustraciones educativas no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el código generado puede no compilar o producir animaciones incorrectas; la tasa de éxito del pipeline es del 73,48%, lo que implica que aproximadamente una de cada cuatro generaciones falla.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados; el contexto máximo configurado es de 24.576 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-VL-8B-Instruct.
- Caveat para producción: al ser un checkpoint de ablación con 0 descargas y 0 likes, carece de validación comunitaria; se recomienda evaluar exhaustivamente antes de desplegarlo.
- El modelo está pensado para investigación comparativa de CoT, no necesariamente como checkpoint de producción (la variante GRPO reporta mejor tasa de éxito).

## Enlaces

- Hugging Face: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Checkpoint SFT: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-SFT
- Checkpoint GRPO: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO
- Checkpoint GRPO-WiSE: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-WiSE
- Checkpoint GRPO-Pro: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-Pro
- Checkpoint SFT-v2: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-SFT-v2
- GitHub (rama de post-entrenamiento): https://github.com/ECNU-innoSpark/EduIllustrate/tree/feat/post-train-sft-grpo-8b
- Log tecnico y de metodologia de evaluacion: https://github.com/ECNU-innoSpark/EduIllustrate/blob/feat/post-train-sft-grpo-8b/docs/POST_TRAINING_DATA_SYNTHESIS_LOG.md
