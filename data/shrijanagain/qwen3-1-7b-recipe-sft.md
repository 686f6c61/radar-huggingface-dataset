# Shrijanagain/Qwen3-1.7B-RECIPE-SFT

## Resumen

Qwen3-1.7B-RECIPE-SFT es un ajuste fino completo (full fine-tune) del modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario Shrijanagain. El modelo se ha entrenado sobre los corpus de resolución de problemas Recipe-8 y Recipe-5, orientados a programación y matemáticas con trazas de razonamiento (thinking traces). El objetivo declarado es reforzar el estilo de razonamiento paso a paso del modelo base sobre tareas de tipo problema-cadena-de-pensamiento.

El modelo mantiene la arquitectura transformer densa del Qwen3-1.7B original, con 1.720.574.976 parámetros totales y un repositorio de 3,5 GB en formato safetensors. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y es compatible con transformers y text-generation-inference.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de ajuste fino reproducible sobre infraestructura Databricks con GPU serverless; por otro, evidencia un patrón habitual en fine-tunes de razonamiento: el modelo aprende el formato verboso de la cadena de pensamiento pero degrada la concisión en tareas de instrucción directa, como muestran sus propios benchmarks internos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el entrenamiento aplico un cap de 4096 tokens) |
| Tipos de cuantizacion | No especificados por el autor; al ser safetensors en bf16 se puede cuantizar a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de la familia Qwen3 con mecanismos de atención estándar y soporte nativo de etiquetas think para razonamiento. El ajuste fino es completo (no LoRA), con AdamW, learning rate 2e-5 con schedule coseno, batch efectivo de 32 (micro-batch 2 × acumulación de gradiente 16) y 1500 pasos. El entrenamiento se ejecutó sobre GPU serverless de Databricks con una NVIDIA RTX PRO 6000 Blackwell de 96 GB.

Los datos de entrenamiento combinan Sample-Recipe-8 (60.000 ejemplos en formato de mensajes limpios) y Sample-Recipe-5 (18.700 ejemplos en pseudo-diccionario parseado), sumando 78.729 ejemplos, de los cuales 71.660 sobreviven al recorte a 4096 tokens. La pérdida es LM de texto completo sobre el ejemplo entero, sin truncar el contenido, lo que refuerza el estilo de respuesta larga y razonamiento explícito. No se documenta RLHF, DPO ni ninguna innovación arquitectónica adicional; la innovación es puramente de datos y de receta de entrenamiento.

## Capacidades

- Generación de texto conversacional con plantilla de chat compatible con el tokenizador de Qwen3.
- Razonamiento paso a paso con trazas de pensamiento extensas (etiquetas think heredadas del modelo base y reforzadas por los corpus Recipe).
- Resolución de problemas de programación: el autor reporta razonamiento correcto en casos como la base de una función recursiva `add(a, b)`.
- Razonamiento matemático elemental: el benchmark factual interno (2+2, Francia, cielo, planeta, presidente) da 5/5 en pass@5.
- Conocimiento de comandos de terminal: el modelo menciona `ls`, `chmod` y `ls -a` en su razonamiento, aunque no los emite como línea de comando concisa.
- Soporte de tool calling / function calling: no documentado de forma explícita; hereda lo que ofrezca el Qwen3-1.7B base, pero el ajuste no lo refuerza.
- Capacidades de agente multi-paso: limitadas; el benchmark mini terminal-bench da 1/10 en pass@1.
- Capacidades multilingües: no documentadas; no se especifican idiomas en la model card.

## Casos de uso

- Generación de explicaciones didácticas de problemas de programación: el modelo produce cadenas de razonamiento largas y detalladas, útil para materiales de formación donde se prioriza el "por qué" sobre la respuesta escueta.
- Tutoría de matemáticas y algoritmia: dado su entrenamiento en corpus Recipe con trazas, puede desglosar pasos intermedios en problemas tipo competición o ejercicios de entrevista técnica.
- Generación de datos sintéticos de razonamiento: sirve como generador de trazas de pensamiento para destilar o aumentar datasets de entrenamiento de modelos mayores.
- Investigación sobre estilos de respuesta: útil para estudiar cómo el ajuste fino con corpus verbosos afecta a la concisión y al cumplimiento de instrucciones.
- Prototipado rápido en local: con 1,7B parámetros y safetensors en bf16, se puede cargar en una GPU consumer de 8-12 GB para experimentos de prompting.
- Evaluación de recetas de fine-tuning: el repositorio documenta hiperparámetros, hardware y datos, por lo que sirve como referencia reproducible para recetas SFT sobre Qwen3.
- No recomendado para agentes de terminal o automatización de shell: el propio autor reporta 1/10 en mini terminal-bench por falta de concisión.

## Benchmarks y rendimiento

| Test | Resultado | Notas |
|---|---|---|
| Factual pass@5 (Francia, 2+2, cielo, planeta, presidente) | 5/5 | Evaluación rápida interna del autor, diciembre 2026 |
| Mini terminal-bench (10 tareas, pass@1) | 1/10 | El modelo conoce los comandos pero no los emite de forma concisa |
| Razonamiento de código (recursión `add`) | Correcto | Caso cualitativo, no benchmark estandarizado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son una evaluación interna del autor, no comparable con suites públicas.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica 6-8 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB de pesos.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): alrededor de 1,2-1,5 GB de pesos.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100 o cualquier GPU con al menos 8 GB para bf16; el entrenamiento se hizo en RTX PRO 6000 Blackwell de 96 GB, pero la inferencia no requiere ese hardware.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y superiores; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-RECIPE-SFT | 1,72B | No disponible (cap de entrenamiento 4096) | Apache 2.0 | SFT sobre corpus Recipe de razonamiento | Hugging Face, 10 descargas |
| Qwen/Qwen3-1.7B (base) | 1,72B | Definido por el modelo original | Apache 2.0 | Modelo generalista con thinking mode | Hugging Face, ampliamente usado |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32k típicamente | MIT | Destilación de razonamiento | Hugging Face, muy popular |
| SmolLM2-1.7B-Instruct | 1,7B | 8k | Apache 2.0 | Instrucción generalista | Hugging Face |

La comparativa es orientativa: no hay benchmarks públicos comunes entre estos modelos y el RECIPE-SFT, por lo que la comparación de rendimiento no es posible con datos verificables.

## Limitaciones y advertencias

- Estilo verboso: el ajuste con corpus Recipe enseña al modelo a razonar largamente, lo que degrada el cumplimiento de instrucciones que piden respuestas concisas o comandos directos (1/10 en mini terminal-bench).
- Riesgo de alucinación: no se ha evaluado con benchmarks de factualidad; los 5/5 del test factual interno son preguntas triviales y no indican robustez general.
- Idiomas: no se documentan; el modelo base Qwen3 es multilingüe, pero el ajuste puede haber sesgado la distribución hacia el inglés de los corpus Recipe.
- Contexto: no se especifica la ventana nativa; el entrenamiento se recortó a 4096 tokens, por lo que el rendimiento más allá de esa longitud no está validado.
- Tool calling y agentes: no reforzados por el ajuste; no se recomienda su uso en pipelines de agentes sin evaluación previa.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; es un fine-tune experimental con 10 descargas y 0 likes.
- Reproducibilidad: los corpus Recipe-8 y Recipe-5 no se enlazan en la model card; no se puede verificar la composición exacta de los datos.
- Sesgos: no evaluados; al derivar de Qwen3-1.7B hereda los sesgos del modelo base, sin mitigación documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shrijanagain/Qwen3-1.7B-RECIPE-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Perfil del autor: https://huggingface.co/Shrijanagain
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
