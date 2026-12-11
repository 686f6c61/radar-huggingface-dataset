# puretensor/Jais-3-7B-NVFP4A16

## Resumen

Jais-3-7B-NVFP4A16 es una cuantización de 4 bits del modelo Jais-3-7B, un LLM bilingüe árabe-inglés desarrollado originalmente por Inception (Grupo G42) y adaptado por el usuario puretensor. El checkpoint aplica cuantización de pesos NVFP4A16 (W4A16) mediante GPTQ y el formato `compressed-tensors`, reduciendo el tamaño del repositorio de 18 GB en BF16 a 8 GB sin recalibrar las activaciones, que permanecen en 16 bits. El objetivo es desplegar el modelo en GPUs con soporte de kernels FP4 nativos (arquitectura Blackwell) para duplicar el throughput de inferencia manteniendo una calidad prácticamente idéntica al modelo original.

El modelo base Jais-3-7B es un transformer decoder-only de aproximadamente 9.000 millones de parámetros (8.999.178.240 según los safetensors), entrenado específicamente para árabe e inglés. Esta versión cuantizada conserva las capacidades conversacionales del original, incluyendo su plantilla de chat con campo de razonamiento (`reasoning_content`), y está pensada para servir mediante vLLM con el kernel `MarlinNvFp4LinearKernel`.

La relevancia de esta ficha radica en que demuestra un caso práctico de cuantización FP4 con evaluación rigurosa: el autor publica comparativas pareadas (test de McNemar), divergencia KL por token y métricas de throughput real en vLLM, lo que permite evaluar con precisión el coste en calidad de pasar de BF16 a FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Jais-3-7B) |
| Parametros totales | 8.999.178.240 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4A16 (W4A16): valores 4-bit E2M1, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor; GPTQ con block_size 128, dampening_frac 0.01, actorder static |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`), custom_code |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 36 bloques con aproximadamente 9.000 millones de parámetros, diseñado por Inception para el árabe y el inglés. La cuantización se aplicó exclusivamente a los pesos de todas las capas `Linear` de los 36 bloques transformer; los embeddings de tokens, la cabeza de salida, todas las normas y todas las activaciones se mantienen en BF16. El método empleado es GPTQ con tamaño de bloque 128, fracción de amortiguamiento 0,01 y orden de activación estático.

La calibración utilizó 2.048 muestras con formato de chat de hasta 2.048 tokens cada una: 1.024 pares instrucción-respuesta en árabe extraídos de las primeras filas de `arbml/CIDAR` y 1.024 muestras de `mlabonne/open-perfectblend`. Las herramientas empleadas fueron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1. La plantilla de chat del modelo base exige un campo de razonamiento en los turnos del asistente; durante la calibración y evaluación se pasó un `reasoning_content` vacío.

## Capacidades

- Generación de texto conversacional en árabe e inglés.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU y ArabicMMLU).
- Resolución de problemas matemáticos de varios pasos (evaluado en GSM8K con 84,08 de exact match).
- Soporte de plantilla de chat con campo de razonamiento (`reasoning_content`), lo que permite un modo de pensamiento estructurado.
- Capacidades bilingües con especial énfasis en árabe, incluyendo variedades dialectales presentes en el corpus de calibración (CIDAR).
- Inferencia eficiente en GPUs Blackwell mediante kernels FP4 de vLLM.
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- **Atención al cliente en árabe**: el modelo puede gestionar conversaciones multi-turno en árabe estándar y dialectal, aprovechando su calibración con CIDAR y su plantilla de chat. Adecuado para entornos donde el coste por inferencia es crítico y se dispone de GPUs Blackwell.
- **Generación de contenido bilingüe**: redacción de artículos, resúmenes y respuestas en árabe e inglés con una sola instancia del modelo, reduciendo la necesidad de mantener dos modelos separados.
- **Asistente educativo de matemáticas**: con un 84,08 de exact match en GSM8K, puede resolver problemas aritméticos de varios pasos y explicar el razonamiento, útil en plataformas de tutoría.
- **Despliegue de alto throughput en vLLM**: el checkpoint ofrece aproximadamente 2,08x de throughput frente a BF16 en flujo único y 8 concurrentes, y 1,86x con 32 concurrentes, lo que lo hace adecuado para servicios con alta concurrencia donde el coste de GPU es el factor limitante.
- **Evaluación de conocimiento en árabe**: con 68,38 en ArabicMMLU, puede emplearse como base para sistemas de respuesta a preguntas sobre cultura, historia y ciencia en árabe.
- **Prototipado en investigación de cuantización**: al publicar métricas de divergencia KL y tests pareados, sirve como referencia reproducible para estudiar el impacto de FP4 en modelos bilingües.
- **Sistemas de chat con razonamiento explícito**: la plantilla de chat con `reasoning_content` permite separar el razonamiento interno de la respuesta final, útil en aplicaciones que requieren trazabilidad del proceso.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | BF16 | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| ArabicMMLU, accuracy (14.455 preguntas) | 68,51 | 68,38 | -0,13 | 565 perdidas, 546 ganadas, p = 0,59 |
| GSM8K, exact match (1.319 problemas) | 85,60 | 84,08 | -1,52 | 70 perdidas, 50 ganadas, p = 0,08 |
| MMLU, accuracy (14.042 preguntas) | 73,54 | 72,75 | -0,79 | 465 perdidas, 353 ganadas, p = 1e-4 |
| WikiText-2 perplexity (131.072 tokens) | 10,13 | 10,42 | +0,29 | — |

Divergencia KL respecto a BF16:

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test (inglés) | 131.072 | 0,038 | 0,33 | 90,4% |
| Chat (`ultrachat_200k`, inglés) | 238.748 | 0,076 | 1,11 | 91,3% |
| Árabe (`arbml/CIDAR`) | 64.040 | 0,057 | 0,71 | 90,8% |

Rendimiento en vLLM 0.34.0 sobre una GPU Blackwell (compute capability 12.0) con `MarlinNvFp4LinearKernel`:

| Métrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K vía API de completions | 85,44 | 84,23 |
| Throughput, flujo único | 1,00x | 2,08x |
| Throughput, 8 concurrentes | 1,00x | 2,08x |
| Throughput, 32 concurrentes | 1,00x | 1,86x |

Los benchmarks se ejecutaron con lm-evaluation-harness 0.4.13, configuraciones por defecto de `arabicmmlu`, `mmlu` y `gsm8k`, sin plantilla de chat y con extracción flexible en GSM8K.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el repositorio ocupa 8,0 GB en disco; en vLLM con kernel FP4 los pesos se mantienen en 4 bits, por lo que se estima un uso de VRAM en torno a 8-10 GB para pesos más overhead de activaciones y caché KV.
- **GPU recomendadas**: NVIDIA Blackwell (compute capability 12.0) para aprovechar el kernel `MarlinNvFp4LinearKernel` de vLLM; sin soporte FP4 nativo, el rendimiento no mejora respecto a BF16.
- **Consumer GPU**: no se dispone de datos de funcionamiento en GPUs de consumo; el autor solo reporta pruebas en una estación de trabajo Blackwell. En GPUs sin soporte FP4, el modelo se expande a 16 bits en Transformers y requiere aproximadamente 18 GB.
- **Opciones de despliegue**: vLLM 0.34.0 (recomendado, con `--trust-remote-code`); Transformers 5.21.0 con `compressed-tensors` (sin ganancia de velocidad, solo ahorro de disco).
- **Latencia y throughput**: 2,08x en flujo único y 8 concurrentes, 1,86x con 32 concurrentes, con generaciones greedy de 256 tokens fijos; los valores variarán en otro hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jais-3-7B-NVFP4A16 | ~9B | no disponible | Apache 2.0 | safetensors NVFP4A16 | Cuantizado W4A16, bilingüe ar/en |
| inception42/Jais-3-7B (BF16) | ~9B | no disponible | Apache 2.0 | safetensors BF16 | Modelo base, 18 GB, referencia de calidad |
| Alternativas de 7-9B bilingües árabe-inglés | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han proporcionado datos de benchmarks de modelos alternativos en la información disponible para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- En Transformers los pesos se expanden a 16 bits al cargar, por lo que la única ventaja es el ahorro de disco y descarga; la ganancia de velocidad requiere un motor con kernel FP4, como vLLM.
- Una sola tirada de calibración, sin semillas repetidas; no se ejecutaron evaluaciones de seguridad, dialecto ni contexto largo sobre el modelo cuantizado.
- El autor advierte que las puntuaciones de benchmark pueden variar uno o dos puntos entre tiradas de calibración de la misma receta; la diferencia en MMLU es real para este archivo pero pequeña.
- La calibración y evaluación árabe comparten familia de dataset con los datos de calibración (aunque con filas distintas), lo que puede inflar ligeramente las métricas de divergencia KL en árabe y chat.
- Es una versión de prueba no afiliada ni respaldada por los autores del modelo base.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de sesgo.
- El modelo está limitado a árabe e inglés; no se garantiza un comportamiento correcto en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el checkpoint cuantizado.
- Es necesario mantener el comportamiento por defecto del tokenizador: todo el texto de calibración y los benchmarks comienzan con el token de inicio de texto que el tokenizador añade por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/puretensor/Jais-3-7B-NVFP4A16
- Modelo base: https://huggingface.co/inception42/Jais-3-7B
- Dataset de calibración árabe: https://huggingface.co/datasets/arbml/CIDAR
- Dataset de calibración inglés: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de chat para KL: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
- Formato compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
