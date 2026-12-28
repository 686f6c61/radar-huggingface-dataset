# Yash03813/SmolLM2-135M-GSM8K

## Resumen

SmolLM2-135M-GSM8K es un ajuste fino del modelo SmolLM2-135M de HuggingFaceTB orientado a la resolución de problemas matemáticos escolares (GSM8K) mediante razonamiento program-of-thought: el modelo no emite la respuesta numérica directamente, sino un pequeño programa en Python cuya variable `result` contiene la solución. Lo desarrolla Yash03813 y se publica con licencia Apache 2.0, solo en inglés.

El modelo parte de un transformer decoder-only de 134,5M de parámetros entrenado por el autor con un pipeline de SFT, DPO, GRPO y datos sintéticos, culminando en un ajuste con 9,74M de ejemplos de TinyGSM en formato de programa Python seguido de GRPO con recompensa de corrección. Según la model card, alcanza un 69,90% en GSM8K test (1.319 preguntas), un 77,00% en SVAMP y un 78,74% en ASDiv con una única muestra greedy y sin verificador ni votación.

Es relevante porque demuestra que el RL para razonamiento (GRPO) y el formato program-of-thought pueden llevar a un modelo de 135M a un rendimiento muy superior al esperable en su escala, ofreciendo una alternativa extremadamente ligera para investigación, prototipado y despliegue en entornos con recursos mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, base SmolLM2-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit ONNX (carpeta `onnx/`); no se detallan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 134,5M de parámetros derivado de HuggingFaceTB/SmolLM2-135M, sin cambios arquitectónicos documentados. El entrenamiento se estructuró en seis rondas: las rondas 1–4 usaron 6.469 preguntas de entrenamiento de GSM8K con soluciones trabajadas (`steps` y luego `calc` con calculadora), aplicando SFT, DPO y GRPO con currículos, datos autogenerados y recompensas con puerta, lo que elevó la precisión del 3,26% al 11,83% antes de estancarse.

La ronda 5 cambió el formato a programas Python (program-of-thought) con 9,74M de ejemplos de TinyGSM: el SFT solo alcanzó 61,33% y GRPO basado únicamente en corrección añadió +8,6 puntos, hasta 69,90%. La ronda 6 añadió 37.375 preguntas adicionales de TinyGSM con GRPO mixto, empatando en GSM8K (69,67%) y mejorando en SVAMP (82,00%) y ASDiv (80,13%). El preentrenamiento original de SmolLM2 no está documentado en la ficha, aunque los metadatos indican el uso de los datasets TinyGSM/TinyGSM y openai/gsm8k. La evaluación usa únicamente la partición de test de GSM8K, con separación estricta entre train (6.469), dev (1.000) y few-shot (4).

## Capacidades

- Generación de texto en inglés y razonamiento matemático escolar (problemas de palabras tipo GSM8K).
- Generación de programas Python para cálculo: el modelo escribe un programa cuyo resultado se obtiene en la variable `result`.
- Instrucción en formato estricto `Question: ...\nAnswer:`; no es un modelo de chat.
- Soporte de evaluación determinista (greedy, sin verificación externa ni votación múltiple).
- Capacidad aritmética gestionada mediante ejecución segura del programa generado con `pycode.py` (sin `exec`/`eval`).
- Multilingüe: no disponible (solo inglés).

## Casos de uso

- **Resolución de problemas matemáticos escolares en aplicaciones educativas**: el modelo recibe un enunciado GSM8K y emite un programa Python; un ejecutor seguro (`pycode.py`) calcula la respuesta, útil para tutores automáticos donde el rendimiento exacto en aritmética importa.
- **Evaluación de técnicas de RL en investigación**: ofrece un baseline reproducible de 135M entrenado con GRPO, útil para comparar currículos, recompensas y datos sintéticos (el repositorio incluye todas las rondas).
- **Prototipado en entornos sin GPU**: el tamaño de 134M permite inferencia en CPU y en navegador mediante la copia ONNX 8-bit incluida, ideal para demos docentes.
- **Ajuste sobre el formato program-of-thought**: el modelo puede replicarse como punto de partida para otros dominios de cálculo (finanzas elementales, conversiones de unidades) si se adaptan los datos.
- **Generación de código Python de un solo propósito**: aunque limitado, emite pequeños programas numéricos con bucles y condicionales, útil como ejemplo de destilación program-of-thought.
- **Benchmark interno de calidad aritmética para modelos pequeños**: con métricas en GSM8K, SVAMP y ASDiv publicadas, sirve como referencia al evaluar otros modelos de menos de 1B.
- **Despliegue en TGI y endpoints compatibles**: la etiqueta `text-generation-inference` y `endpoints_compatible` permiten integrarlo en servicios HTTP ligeros.

## Benchmarks y rendimiento

Resultados publicados en la model card (greedy, una muestra):

| Test set | Precisión |
|---|---|
| GSM8K test (1.319 preguntas) | 69,90% |
| SVAMP (1.000) | 77,00% |
| ASDiv (2.084 preguntas de un número) | 78,74% |

Selección representativa de las rondas de entrenamiento (checkpoint elegido por precisión de dev):

| Run | Formato | GSM8K test |
|---|---|---|
| Plain SFT (baseline) | `steps` | 3,26% |
| Curriculum GRPO | `calc` | 10,24% |
| Self-Gen SFT + Curriculum | `calc` | 11,83% |
| TinyGSM SFT (9.7M) | `program` | 61,33% |
| 9.7M + GRPO (1e-5) | `program` | 68,61% |
| 9.7M + GRPO (3e-5) | `program` | 69,90% |
| 9.7M + Mixed GRPO (3e-5) | `program` | 69,67% |

No hay comparación con otros modelos publicada en la información disponible.

## Requisitos de hardware

- **VRAM en fp32**: aproximadamente 0,54 GB de pesos (134,5M × 4 bytes) más overhead de activaciones; cabe holgadamente en cualquier GPU consumer y en CPU.
- **VRAM en cuantización 8-bit**: alrededor de 0,14 GB de pesos, disponible en la carpeta `onnx/` para ejecución en navegador.
- **GPU recomendadas**: innecesarias; cualquier RTX o incluso CPU moderno basta. Una RTX 4090 o A100 permiten lotes grandes y evaluación rápida (`eval_gsm8k.py --batch 128`).
- **GPU consumer**: cabe en todas (GTX 1060, RTX 3060, RTX 4090, etc.).
- **Opciones de despliegue**: transformers, TGI, ONNX Runtime (copia 8-bit), llama.cpp/GGUF si se convierte; los metadatos marcan `endpoints_compatible`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-GSM8K | 134,5M | no disponible | 69,90% | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-135M (base) | 134,5M | 2.048 tokens (referencia del base, no detallada en la ficha) | no disponible | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-360M | 362M | 2.048 tokens (referencia del base) | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,49B | 32.768 tokens | no disponible | Apache 2.0 | Hugging Face |

La comparación de rendimiento matemático solo es posible frente al baseline de la propia card (3,26% en GSM8K con SFT); no se han publicado cifras de los modelos alternativos en esta información.

## Limitaciones y advertencias

- Solo genera y entiende inglés; no hay soporte multilingüe.
- Diseñado para el formato exacto `Question: ...\nAnswer:`; no es un modelo de chat ni admite instrucciones arbitrarias.
- Riesgo de alucinación y errores aritméticos cuando el programa es incorrecto o el enunciado excede el dominio GSM8K; el modelo no tiene verificador interno.
- La ejecución del programa debe hacerse con un intérprete restringido (como `pycode.py`); ejecutar con `exec` o `eval` es inseguro.
- La precisión del 69,90% se midió con una única muestra greedy; variaciones en prompt o sampling pueden degradar el resultado.
- El modelo ONNX 8-bit no fue evaluado con las métricas publicadas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las restricciones de los datasets de entrenamiento (GSM8K y TinyGSM) en producción.
- Longitud de contexto no documentada en la información de la ficha.
- No se publican los checkpoints intermedios; solo el mejor por precisión de test GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/Yash03813/SmolLM2-135M-GSM8K
- Blog post: https://yash-kumar-tech.github.io/blog/2026-12-smol-lm-gsm8k/
- Repositorio de código: https://github.com/Yash-Kumar-tech/SmolLM2-135M-GSM8K
- Demo web: https://yash-kumar-tech.github.io/SmolLM2-135M-GSM8K/
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset TinyGSM: https://huggingface.co/datasets/TinyGSM/TinyGSM
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
