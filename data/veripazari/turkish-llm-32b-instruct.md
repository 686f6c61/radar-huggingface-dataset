# veripazari/Turkish-LLM-32B-Instruct

## Resumen

Turkish-LLM-32B-Instruct es un ajuste fino (fine-tuning) del modelo Qwen2.5-32B-Instruct orientado al idioma turco, desarrollado originalmente por el usuario ogulcanaydogan y archivado por VeriPazarı. El modelo parte de la arquitectura transformer densa de Qwen2.5 (32.763.876.352 parámetros) y se entrena mediante QLoRA sobre un conjunto de 173.000 instrucciones en turco, con el objetivo de mejorar el rendimiento del modelo base en tareas de razonamiento, matemáticas y comprensión lectora en turco.

El modelo se presenta como el mayor modelo abierto centrado en turco de su familia (que incluye variantes de 7B y 14B) y reporta mejoras sobre el modelo base en MMLU-TR (+2,71 puntos) y XCOPA-TR (+1,00 punto), aunque con un ligero retroceso en XNLI-TR (-0,64 puntos). La relevancia actual reside en que cubre un nicho de bajos recursos lingüísticos (turco) reutilizando un modelo base de alta calidad y licencia permisiva.

La ficha se basa en la información publicada por el autor en la model card y en los metadatos de Hugging Face. No se dispone de información verificada de forma independiente sobre los resultados declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only |
| Parametros totales | 32.763.876.352 (~32,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de vLLM usa `--max-model-len 4096` y el entrenamiento se hizo con longitud máxima de 2048 |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantización durante el entrenamiento; versiones GGUF Q4/Q5/Q8 publicadas en un repositorio aparte |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-32B-Instruct, un transformer decoder-only denso de la familia Qwen2.5. El entrenamiento se realizó con QLoRA (cuantización 4-bit NF4 con doble cuantización), con rango de LoRA 32 y alpha 64, tasa de aprendizaje 1e-5 con programación coseno, una época, batch efectivo de 16 y longitud máxima de secuencia de 2048 tokens. El entrenamiento completo se ejecutó en una NVIDIA A100 de 80 GB durante aproximadamente 55 horas.

El conjunto de datos (versión v7.1) contiene 173.000 ejemplos de instrucciones en turco, con una composición muy orientada a matemáticas y exámenes: matemáticas en turco (100.000 ejemplos, 57,9 %), instrucciones de exámenes turcos (41.297, 23,9 %), XNLI aumentado en formato de opción múltiple (10.000, 5,8 %), GSM8K en turco (8.760, 5,1 %), datos de alineación (7.245, 4,2 %), XCOPA aumentado (5.000, 2,9 %) y GPQA en turco (545, 0,3 %). El autor documenta una iteración previa (v1) con 242.000 ejemplos que fue sustituida por una versión más pequeña y depurada, con la conclusión de que la calidad del dato prevalece sobre la cantidad. No se menciona el uso de RLHF o DPO explícito más allá del bloque de datos de alineación.

## Capacidades

- Generación de texto conversacional en turco e inglés, con formato de chat compatible con la plantilla de Qwen2.5.
- Razonamiento y resolución de problemas matemáticos, reforzado por la composición del dataset (matemáticas y GSM8K en turco).
- Comprensión lectora y respuesta a preguntas de opción múltiple en turco (evaluado en MMLU-TR, XCOPA-TR y XNLI-TR).
- Razonamiento causal y de inferencia de lenguaje natural (XCOPA, XNLI).
- Capacidades de instrucción general heredadas del modelo base Qwen2.5-32B-Instruct.
- Soporte multilingüe limitado a turco e inglés según los metadatos; no se documentan capacidades de visión, audio ni tool calling específicas en la model card.
- No se documenta un modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Asistencia conversacional en turco: el modelo puede gestionar diálogos multi-turno con la plantilla de chat de Qwen2.5, adecuado para atención al cliente o asistentes virtuales dirigidos al mercado turco.
- Resolución de problemas matemáticos en turco: gracias al peso del dataset de matemáticas (57,9 %), es adecuado para tutores educativos o generación de ejercicios resueltos en turco.
- Preparación de exámenes y evaluación educativa: el entrenamiento con instrucciones de exámenes turcos y formato de opción múltiple lo hace útil para generar preguntas tipo test y explicar respuestas.
- Análisis de inferencia de lenguaje natural: puede emplearse en tareas de clasificación NLI y razonamiento causal en turco, aunque con rendimiento moderado en XNLI.
- Generación de contenido y redacción en turco: útil para resúmenes, reescritura y generación de textos administrativos o divulgativos en turco.
- Investigación en PLN de bajos recursos: sirve como punto de partida para experimentos de ajuste fino adicional, evaluación de técnicas de cuantización o comparación con el modelo base en tareas turcas.
- Despliegue local con GGUF: las versiones Q4/Q5/Q8 permiten ejecutar el modelo en entornos con recursos limitados mediante Ollama o llama.cpp.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Base (Qwen2.5-32B) | v1 (21 mar) | v2 (actual) | Diferencia vs. base |
|---|---|---|---|---|
| MMLU-TR (57 categorías) | 0,6518 | 0,6564 | 0,6789 | +2,71 |
| XCOPA-TR (razonamiento causal) | 0,6800 | 0,6740 | 0,6900 | +1,00 |
| XNLI-TR (NLI) | 0,4578 | 0,4610 | 0,4514 | -0,64 |

Mejoras por categoría en MMLU-TR (v2):

| Categoría | Base | Modelo | Diferencia |
|---|---|---|---|
| Informática universitaria | 0,545 | 0,616 | +7,1 |
| Errores lógicos | 0,640 | 0,696 | +5,6 |
| Matemáticas universitarias | 0,530 | 0,580 | +5,0 |
| Lógica formal | 0,508 | 0,556 | +4,8 |
| Matemáticas de secundaria | 0,507 | 0,548 | +4,1 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 65 GB, por lo que requiere GPUs de 80 GB (A100 80GB, H100 80GB) o múltiples GPUs.
- Con cuantización 8-bit: en torno a 33-35 GB, viable en A100 40GB o en configuraciones de dos RTX 4090 (24 GB cada una).
- Con cuantización 4-bit (GGUF Q4): aproximadamente 18-20 GB, puede caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen ajustado.
- No cabe en GPUs de consumo con menos de 24 GB de VRAM en cuantizaciones de 4 bits.
- Opciones de despliegue: Transformers, vLLM (ejemplo con `--max-model-len 4096`), Ollama y llama.cpp mediante los pesos GGUF del repositorio separado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turkish-LLM-32B-Instruct | ~32,8B | No disponible (entrenamiento a 2048) | 0,6789 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen2.5-32B-Instruct (base) | ~32,8B | No disponible en esta ficha | 0,6518 | Apache 2.0 | Hugging Face |
| Turkish-LLM-14B-Instruct (misma familia) | 14B | No disponible | 0,5977 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Turkish-LLM-7B-Instruct (misma familia) | 7B | No disponible | No disponible | Apache 2.0 | Hugging Face (safetensors y GGUF) |

No se dispone de datos sobre otros modelos comparables de la misma categoría (ajuste fino en turco de ~30B) en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El modelo retrocede ligeramente en XNLI-TR (-0,64) respecto al base, por lo que su rendimiento en inferencia de lenguaje natural no es superior al del modelo original.
- La longitud de contexto efectiva no está documentada y el entrenamiento se realizó con secuencias de 2048 tokens; el ejemplo de vLLM limita a 4096, lo que puede no aprovechar el contexto nativo de Qwen2.5.
- El dataset está muy sesgado hacia matemáticas y exámenes (más del 80 % de los ejemplos), lo que puede reducir el rendimiento en otras tareas conversacionales o de dominio general.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mecanismos específicos de mitigación.
- Idiomas soportados limitados a turco e inglés; el rendimiento en otros idiomas no está evaluado.
- No se documentan evaluaciones de sesgo, seguridad ni robustez.
- Licencia Apache 2.0 permite uso comercial, pero el autor original es ogulcanaydogan y este repositorio es un archivo de VeriPazarı; conviene verificar la procedencia y los términos del repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face (archivo VeriPazarı): https://huggingface.co/veripazari/Turkish-LLM-32B-Instruct
- Repositorio original del autor: https://huggingface.co/ogulcanaydogan/Turkish-LLM-32B-Instruct
- Versiones GGUF: https://huggingface.co/ogulcanaydogan/Turkish-LLM-32B-Instruct-GGUF
- Colección de la familia Turkish LLM: https://huggingface.co/collections/ogulcanaydogan/turkish-llm-family-69b303b4ef1c36caffca4e94
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/ogulcanaydogan/Turkish-LLM-v10-Training
- Plataforma VeriPazarı: https://veripazari.com.tr
