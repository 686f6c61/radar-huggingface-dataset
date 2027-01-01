# YuvrajSingh9886/mathy-gemma-sft-k1

## Resumen
`mathy-gemma-sft-k1` es un ajuste fino supervisado (SFT) de Gemma 3 270M en su variante de instrucciones (`google/gemma-3-270m-it`), publicado por el usuario YuvrajSingh9886 en Hugging Face. El objetivo del autor es especializar un modelo de 268 M de parámetros en la resolución de problemas aritméticos de tipo GSM8K mediante entrenamiento de un solo turno («single-turn») con ejemplos con `train-k=1` y semilla de few-shot 7, usando Unsloth y el `SFTTrainer` de TRL.

Es relevante como ejemplo reproducible de un experimento pequeño de terapia de especialización matemática: el propio autor informa de un `pass@1` de 0,0986 en GSM8K test (n = 1.319), una señal modesta que conviene interpretar con prudencia. El repositorio ocupa 0,6 GB y se distribuye con licencia Apache 2.0, lo que facilita inspeccionar pesos y reproducir la evaluación.

La ficha se basa en los metadatos del Hub y en la model card; cualquier dato ausente se marca explícitamente como «no disponible».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer de Gemma 3; detalles internos no disponibles) |
| Parametros totales | 268.098.176 (≈ 268 M) |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos están en `bfloat16`/safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | `en` (según la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-3-270m-it`, un transformer de texto de 268 M de parámetros de la familia Gemma 3. La model card no documenta innovaciones arquitectónicas adicionales; el ajuste se realizó con full fine-tuning usando Unsloth + TRL `SFTTrainer` en precisión `bf16` con `packing=true`, `train-k=1`, `fewshot_seed=7`, batch efectivo 4×4 = 16 y `lr=4.7329942350547225e-05` (valor original de Optuna). La configuración LoRA se indica como `r=16, alpha=128` «si se aplica LoRA», lo que deja ambigüedad sobre si el checkpoint final es full-FT o LoRA fusionado. El dataset de entrenamiento es `openai/gsm8k` con particiones `train=6.726`, `val=747` y `test=1.319` reservado para evaluación.

No se informa de RLHF, DPO ni otros pasos de alineamiento posteriores al SFT. El autor deja constancia de un experimento adicional con salida estructurada: la métrica `strict_tag` (etiqueta `<answer>`) y el porcentaje de etiquetas exactas (14,63 %).

## Capacidades
- Generación de texto en inglés en formato de pregunta y respuesta de un solo turno («single-turn»).
- Resolución de problemas aritméticos de enunciado (GSM8K), con `pass@1` de 0,0986 medido por el autor.
- Salida con etiqueta `<answer>`: el 12,9 % de las respuestas cumplen el formato estricto y el 14,63 % contienen etiquetas exactas.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, uso de agentes o razonamiento multi-paso.
- No se documentan capacidades multimodales, de visión, audio ni modo de razonamiento («thinking»); el backbone es `gemma3_text`, solo texto.
- Multilingüismo: limitado al inglés según la model card.

## Casos de uso
- Evaluación de recetas de SFT: usar el checkpoint como referencia para comparar configuraciones de `train-k`, LR y empaquetado en GSM8K; el autor publica la configuración exacta y los logs.
- Docencia y experimentación académica: un modelo de 268 M es entrenable en una sola GPU consumer y sirve para explicar el flujo Unsloth + TRL `SFTTrainer` de extremo a extremo.
- Generación de respuestas con formato controlado: el campo `strict_tag` permite probar parsers de etiquetas `<answer>` en pipelines de evaluación de matemáticas.
- Tests de regresión en pipelines de evaluación (Inspect AI): el autor usa el backend `hf/` en `bfloat16` con decodificación greedy (`eval-k=0`), lo que facilita reproducir curvas y comparar checkpoints.
- Prototipado de asistentes de aritmética elemental en entornos sin GPU de gran memoria: el modelo cabe en VRAM muy reducida y puede servir como línea base de calidad antes de escalar a modelos mayores.
- Investigación sobre límites de capacidad: un 270M con `pass@1` ≈ 0,10 es útil como cota inferior para estudiar el efecto del tamaño y de los datos en el razonamiento aritmético.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| GSM8K test (n = 1.319) | `pass@1` con `math-verify` | 0,0986 | Decodificación greedy, `bfloat16`, backend `hf/` de Inspect AI |
| GSM8K test | `strict_tag` (`<answer>`) | 0,0129 | Formato estricto de etiqueta |
| GSM8K test | Exact tags | 14,63 % | Porcentaje de etiquetas exactas |
| GSM8K val | `eval_loss` | 0,5217 | Pérdida de validación |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. Tampoco hay comparación con modelos similares en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia en `bfloat16`: en torno a 0,6-1 GB de pesos más memoria de activaciones; un presupuesto conservador de 1-2 GB cubre inferencia con contextos cortos.
- GPU recomendadas: cualquier GPU con ≥ 4 GB puede ejecutar el modelo; en el rango profesional, A100, H100, L40S o RTX 4090 ofrecen amplio margen. El propio autor no documenta requisitos concretos.
- Cabe en GPU consumer: sí, incluidas RTX 3060 6 GB, RTX 4060 y superiores; también es viable en CPU con cuantización.
- Opciones de despliegue: al publicarse solo en safetensors, la vía directa es `transformers`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas por el autor y requerirían conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mathy-gemma-sft-k1` (este modelo) | 268 M | no disponible | GSM8K test `pass@1` = 0,0986 | Apache 2.0 | Hugging Face |
| `google/gemma-3-270m-it` (base) | 268 M | no disponible | no disponible | Gemma Terms (no Apache 2.0) | Hugging Face |
| Alternativas de 270M para matemáticas | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación defendible es con su propio modelo base: este checkpoint es una especialización sobre `google/gemma-3-270m-it`, pero la model card no incluye el rendimiento del base en GSM8K, por lo que no se puede cuantificar la mejora.

## Limitaciones y advertencias
- Rendimiento bajo en GSM8K: `pass@1` = 0,0986 significa que aproximadamente 9 de cada 10 problemas quedan sin respuesta correcta según `math-verify`.
- Formato estricto muy frágil: solo el 1,29 % de las salidas cumple el `strict_tag` (`<answer>`), lo que complica el uso en pipelines que dependan de un formato exacto.
- Riesgo de alucinación elevado: al ser un modelo de 268 M, el razonamiento aritmético y la coherencia en enunciados largos son limitados; conviene no usarlo en producción sin verificación externa.
- Idiomas: el autor declara únicamente inglés; el rendimiento en castellano no está evaluado ni documentado.
- Licencia: el modelo se publica como Apache 2.0, pero hereda la procedencia de `gemma-3-270m-it`; conviene comprobar las condiciones de Gemma Terms antes de un uso comercial.
- Ambigüedad en el método de ajuste: la model card indica full-FT y, a la vez, «`LoRA r=16, alpha=128` (if LoRA)», por lo que no queda claro si el checkpoint publicado está fusionado o si se trata de LoRA.
- Single-turn: el entrenamiento está orientado a una sola interacción; riesgos de degradación en conversaciones multi-turno.
- Repositorio recién creado (0 descargas, 0 likes en la fecha de los metadatos): no hay evidencia de comunidad, validación independiente ni mantenimiento continuado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k1
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de entrenamiento: https://huggingface.co/datasets/openai/gsm8k
- Logs del entrenamiento: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/gemma-full-k1
