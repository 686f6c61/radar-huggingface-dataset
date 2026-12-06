# tahamajs/bert-comp-astro-quantizer-sst2

## Resumen

`tahamajs/bert-comp-astro-quantizer-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased`, afinado sobre GLUE SST-2 y procesado con el motor de cuantización `AstroQuantizer` de la librería NeuralOps. Lo publica el usuario tahamajs como parte de un zoo de modelos comprimidos orientado a demostrar técnicas de compresión física y recuperación mediante LoRA ("LoRA healing") sobre arquitecturas transformer estándar.

El modelo conserva la arquitectura BERT-base original (12 capas, dimensión oculta 768, 109.483.778 parámetros) y, según la model card, no aplica reducción física de parámetros: el ratio de compresión declarado es 1,00x con un 0,0 % de ahorro. El interés no reside tanto en el resultado final como en la metodología: el autor evalúa varios rangos de compresión (k=256, 128, 64 y 32) con una política de recuperación LoRA cuando la caída de precisión supera el 2,0 % y la reducción supera 1,10x.

La relevancia actual es acotada: se trata de una pieza de investigación y demostración del pipeline NeuralOps, no de un modelo de producción. Su valor está en servir como referencia reproducible de cómo aplicar cuantización uniforme min-max con asignación adaptativa de bits por canal, y en verificar que el proceso no degrada la precisión de la tarea SST-2 (91,86 % frente al 91,63 % del profesor). El idioma soportado es únicamente inglés y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT-base; no confirmado en la model card) |
| Tipos de cuantizacion | Cuantización uniforme min-max / simétrica con asignación adaptativa de bits por canal (Fisher-Adaptive Bit Allocation) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); tokenizer en formato estándar BERT (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased, un transformer encoder de 12 capas con 768 dimensiones ocultas y 109.483.778 parámetros, preentrenado por Google y afinado posteriormente sobre GLUE SST-2 para clasificación binaria de sentimiento. Sobre ese checkpoint, NeuralOps aplica `AstroQuantizer`, un motor de cuantización que combina cuantización uniforme min-max/simétrica con una asignación adaptativa de bits por canal de salida basada en la información de Fisher. El motor soporta `LoRALinear`, `nn.Linear` y `Conv1D` (GPT-2), y ofrece un parámetro `target_attention_only` que omite FFN/MLP y preserva las cabezas de clasificación.

El proceso de evaluación del autor recorre cuatro rangos (k=256, 128, 64 y 32) sobre el split de validación de SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. La política de "LoRA healing" se activa cuando la compresión zero-shot cae más de 2,0 puntos y la reducción supera 1,10x; en ese caso se aplica un adaptador LoRA de rango 8 durante 50 pasos con lr=2e-4 y un presupuesto de 45 segundos. En este checkpoint concreto, el ratio de compresión es 1,00x (sin reducción de parámetros) y no se aplicó recuperación LoRA (`LoRA Recovery Applied: False`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de GLUE SST-2 ni si hubo RLHF o DPO.

## Capacidades

- Clasificación binaria de sentimiento (negativo/positivo) sobre texto en inglés, con salida de dos logits.
- Afinado específicamente sobre GLUE SST-2, lo que limita su uso a esa tarea o a tareas muy próximas.
- No soporta tool calling ni function calling: es un modelo encoder de clasificación, no un modelo generativo.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés (vocabulario uncased de BERT-base).
- Compatible con el ecosistema Hugging Face Transformers mediante `BertForSequenceClassification` tras reconstruir la topología NeuralOps.
- Integrable en pipelines de clasificación estándar (`pipeline_tag: text-classification`).

## Casos de uso

- Análisis de sentimiento en reseñas de producto en inglés: el modelo clasifica cada reseña como positiva o negativa con una precisión declarada del 91,86 % en SST-2, suficiente para monitorización de opiniones a gran escala.
- Moderación de comentarios y detección de toxicidad indirecta: como clasificador binario rápido sobre texto corto en inglés, puede actuar como primera etapa de filtrado antes de modelos generativos más costosos.
- Enrutamiento de tickets de soporte: clasificar el tono del mensaje del cliente (positivo/negativo) para priorizar casos con riesgo de insatisfacción o escalado.
- Investigación en compresión de modelos: sirve como referencia reproducible para comparar el efecto de `AstroQuantizer` frente a otras técnicas de cuantización sobre un mismo checkpoint base.
- Evaluación de pipelines NeuralOps: permite validar extremo a extremo el flujo de compresión, serialización y reconstrucción (`compress_model` + `load_state_dict`) en un entorno controlado.
- Benchmarking de hardware: al ser un BERT-base de 109 M de parámetros, es útil para medir throughput y latencia de inferencia en GPUs consumer antes de escalar a modelos mayores.
- Docencia y experimentación: ejemplo didáctico de cómo aplicar cuantización con asignación adaptativa de bits y recuperación LoRA sobre un transformer encoder clásico.

## Benchmarks y rendimiento

Los resultados que se muestran a continuación son los declarados por el autor en el model-index y en la model card; no están verificados de forma independiente (`verified: false`).

| Benchmark | Metrica | Resultado |
|---|---|---|
| GLUE SST-2 (validation) | Accuracy | 91,86 % |
| GLUE SST-2 (teacher baseline) | Accuracy | 91,63 % |
| Delta frente al teacher | Accuracy | +0,23 % |

Evaluación multi-rango declarada por el autor (misma precisión en los cuatro rangos):

| Rango (k) | Ratio fisico | Parametros comprimidos | Zero-shot Acc | Healed Acc |
|:---:|:---:|---:|---:|---:|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % |
| 32 | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 (208,9 MB de pesos más activaciones y overhead de framework); en fp16 alrededor de 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobradamente pequeño para GPUs mucho menores.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, GTX 1660, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers con `BertForSequenceClassification` (requiere reconstruir la topología NeuralOps antes de cargar el state dict); el formato `pytorch_model.bin` no es directamente compatible con llama.cpp, Ollama o vLLM sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-astro-quantizer-sst2` | 109,5 M | 512 (estándar BERT) | 91,86 % (declarado) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 109,5 M | 512 | ~92-93 % (referencia habitual) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face |
| `roberta-base` (fine-tuned SST-2) | 125 M | 512 | ~94-95 % (referencia habitual) | MIT | Hugging Face |

Las cifras de los modelos alternativos son referencias habituales de la literatura y no se han verificado en esta ficha; se incluyen solo como orientación. El modelo de este repositorio no aporta ventaja de compresión física (ratio 1,00x) frente al BERT-base original, por lo que su interés es metodológico más que práctico.

## Limitaciones y advertencias

- El checkpoint no aplica compresión física real: el ratio declarado es 1,00x y la reducción de parámetros es del 0,0 %, por lo que no ofrece ventajas de tamaño frente al BERT-base original.
- La precisión de 91,86 % está declarada por el autor y marcada como no verificada (`verified: false`); no hay validación independiente.
- El modelo solo soporta inglés; cualquier uso en otros idiomas producirá resultados poco fiables.
- Es un clasificador binario de sentimiento, no un modelo generativo: no puede emplearse para tareas de generación, razonamiento o agentes.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en dominios alejados de SST-2 (reseñas de películas); el modelo puede degradarse con texto técnico, irónico o de otros dominios.
- Sesgos heredados de BERT-base uncased y del dataset SST-2 (predominantemente reseñas de películas en inglés), incluyendo posibles sesgos de género, raza o registro lingüístico.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) y del dataset GLUE SST-2 antes de desplegar en producción.
- La carga requiere reconstruir la topología NeuralOps con `compress_model` antes de aplicar `load_state_dict`; no es un checkpoint plug-and-play con `AutoModelForSequenceClassification`.
- El formato `pytorch_model.bin` no es directamente compatible con motores de inferencia optimizados (llama.cpp, vLLM, TGI) sin conversión.
- No se documentan métricas de calibración, robustez adversarial ni comportamiento fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-astro-quantizer-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `AstroQuantizer`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/astro_quantizer.py
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
