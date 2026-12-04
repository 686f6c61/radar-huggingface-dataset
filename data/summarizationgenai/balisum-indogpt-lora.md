# SummarizationGenAI/balisum-indogpt-lora

## Resumen

balisum-indogpt-lora es un adaptador LoRA para generación de resúmenes abstractivos de textos en balinés, desarrollado por SummarizationGenAI sobre el modelo base IndoGPT de IndoBenchmark. El adaptador se publica como un conjunto de pesos PEFT que debe cargarse junto al modelo base para funcionar; el repositorio no contiene los pesos completos. Forma parte de una línea de investigación más amplia que compara varios modelos (IndoBART, IndoGPT, mT5-Small, Gemma-2-9B-it, Qwen2.5-1.5B y Llama-3.2-1B) sobre el mismo corpus de resúmenes en balinés.

El modelo base IndoGPT es un transformer causal de estilo GPT-2 con 117 millones de parámetros, entrenado originalmente para indonesio. El adaptador añade capacidad de resumen abstractivo para balinés mediante un ajuste fino ligero (LoRA con r=16), y está pensado para escenarios de generación de resúmenes de documentos cortos, con una ventana de entrada efectiva de 1024 tokens.

La relevancia del modelo radica en su especialización en un idioma de bajos recursos como el balinés, con una licencia MIT y un coste de inferencia muy bajo. Los resultados publicados muestran una mejora sustancial frente al modelo base sin ajustar, aunque todavía por debajo de un baseline extractivo simple (Lead-84) y del techo humano en las métricas ROUGE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (estilo GPT-2) con adaptador LoRA (PEFT) |
| Parametros totales | 117M en el modelo base; el adaptador LoRA añade un número no especificado de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de entrada (truncado head+tail en entrenamiento); generación con max_new_tokens=128 en el ejemplo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | balinés (ban) e indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base indobenchmark/indogpt |
| Rank LoRA (r) | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0.05 |
| Módulos objetivo | c_attn, c_proj, c_fc (fan_in_fan_out=True) |
| Checkpoint | checkpoint-176 |
| Eval loss | 3.9198 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre IndoGPT, un modelo de lenguaje causal de estilo GPT-2 con 117M parámetros. El ajuste fino se realizó con LoRA (PEFT 0.21.3) con r=16, alpha=32, dropout 0.05 y sesgo desactivado, apuntando a los módulos c_attn, c_proj y c_fc con fan_in_fan_out=True. El entrenamiento se ejecutó en Kaggle, con una duración aproximada de 426 segundos y seleccionando el checkpoint-176 como mejor modelo según la pérdida de validación (3.9198). Los hiperparámetros de learning rate, batch size, número de épocas, optimizador y GPU no están disponibles en la información proporcionada.

El formato de prompt utilizado en entrenamiento concatena el texto fuente con la indicación "\n- Hasil Ringkasan:" y trunca las entradas de más de 1024 tokens con una estrategia head+tail (conservando el inicio y el final del documento). El corpus de entrenamiento es el BaliSummarization Dataset, con 339 documentos de entrenamiento (176 de folklore, 155 de noticias y 8 de discursos), 49 documentos de validación con 3 referencias cada uno y 29 documentos de prueba con 3 referencias humanas. No se detalla la composición exacta en tokens del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de resúmenes abstractivos de textos en balinés, con salida en el mismo idioma.
- Procesamiento de documentos de hasta 1024 tokens de entrada mediante truncado head+tail.
- Generación condicionada por prompt con indicación explícita de resumen ("\n- Hasil Ringkasan:").
- Decodificación con búsqueda por haces (num_beams=4) y control de repetición (no_repeat_ngram_size=3) en el ejemplo de uso.
- Capacidad multilingüe limitada a balinés e indonesio, idiomas del modelo base y del corpus de ajuste.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Resumen de noticias locales en balinés: el modelo puede condensar artículos periodísticos en balinés en un párrafo breve, aprovechando su ajuste sobre la categoría Article_News del corpus y su ventana de 1024 tokens.
- Síntesis de relatos de folklore: dado un cuento o leyenda en balinés, el adaptador genera un resumen abstractivo útil para catálogos, archivos etnográficos o materiales educativos.
- Resumen de discursos y alocuciones: para transcripciones de discursos en balinés (categoría Speech del corpus), el modelo produce una síntesis breve que facilita la consulta rápida del contenido.
- Preprocesamiento para sistemas de recuperación de información: los resúmenes generados pueden indexarse como representaciones compactas de documentos largos en un motor de búsqueda o en un sistema de preguntas y respuestas sobre corpus balineses.
- Accesibilidad y divulgación: generación de resúmenes en balinés para lectores con poco tiempo o para personas que necesitan una versión condensada de documentos extensos, con un coste de inferencia muy bajo.
- Investigación en procesamiento de lenguas de bajos recursos: el adaptador sirve como punto de comparación reproducible en estudios sobre resumen abstractivo en balinés, ya que la model card documenta el protocolo de evaluación y los resultados frente a otros modelos.
- Prototipado en entornos con recursos limitados: al requerir solo 117M parámetros en el modelo base más un adaptador ligero, puede ejecutarse en CPU o en GPU de gama baja para experimentación y demos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de prueba de BaliSummarization (29 documentos, 3 referencias por documento). La métrica ROUGE es F1 sin stemmer, tomando el máximo entre las 3 referencias y promediando por documento.

| Configuración | ROUGE-1 | ROUGE-2 | ROUGE-L | METEOR | BLEU | chrF++ | BERTScore |
|---|---|---|---|---|---|---|---|
| Finetune, escenario A | 0.2100 | 0.0853 | 0.1861 | 0.1458 | 0.0780 | 0.2284 | 0.8144 |
| Finetune, escenario B | 0.2322 | 0.1095 | 0.2075 | 0.1621 | 0.0901 | 0.2292 | 0.8198 |
| Baseline, escenario A | 0.0305 | 0.0054 | 0.0298 | 0.0219 | 0.0038 | 0.0890 | 0.5700 |
| Baseline, escenario B | 0.0248 | 0.0057 | 0.0236 | 0.0176 | 0.0040 | 0.0538 | 0.4127 |
| Baseline, escenario C | 0.0422 | 0.0095 | 0.0406 | 0.0330 | 0.0045 | 0.0948 | 0.6753 |
| Baseline, escenario D | 0.0555 | 0.0187 | 0.0547 | 0.0474 | 0.0217 | 0.1244 | 0.7446 |
| Comparativa: Lead-84 | 0.3934 | 0.2082 | 0.3019 | 0.3452 | 0.2222 | 0.4227 | 0.8604 |
| Techo humano | 0.5525 | 0.3327 | 0.4623 | 0.4786 | 0.3586 | 0.5763 | 0.8947 |

Los escenarios C y D del ajuste fino se declaran no válidos porque la mayoría de las salidas copiaban el ejemplo del prompt. Los metadatos YAML del modelo usan el escenario B, que obtiene el ROUGE-L más alto entre los ajustes válidos. Los resultados no están verificados de forma independiente (verified: false).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 0,5-1 GB para el modelo base de 117M parámetros en FP32, y menos aún en FP16 o cuantización de 8 bits; el adaptador LoRA añade un consumo mínimo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también puede ejecutarse en CPU para volúmenes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers junto con peft (carga del adaptador sobre el modelo base), y potencialmente llama.cpp u Ollama si se fusionan los pesos del adaptador con el modelo base y se convierten a GGUF; vLLM y TGI son viables una vez fusionado el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento reportado de unos 426 segundos en Kaggle sugiere un coste de cómputo reducido, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ROUGE-L (test BaliSummarization) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balisum-indogpt-lora | 117M (base) + LoRA | 1024 tokens | 0.2075 (escenario B) | MIT | Hugging Face |
| Lead-84 (baseline extractivo) | no aplica (no neuronal) | no aplica | 0.3019 | no disponible | referencia en la model card |
| IndoBART (mencionado en la investigación) | no disponible | no disponible | no disponible en la información | no disponible | no disponible |
| mT5-Small (mencionado en la investigación) | no disponible | no disponible | no disponible en la información | no disponible | no disponible |
| Gemma-2-9B-it (mencionado en la investigación) | 9B | no disponible | no disponible en la información | no disponible | no disponible |
| Qwen2.5-1.5B (mencionado en la investigación) | 1.5B | no disponible | no disponible en la información | no disponible | no disponible |
| Llama-3.2-1B (mencionado en la investigación) | 1B | no disponible | no disponible en la información | no disponible | no disponible |

La model card menciona estos modelos como parte del mismo estudio comparativo, pero no publica sus resultados en la información disponible, por lo que no es posible establecer una comparación numérica directa más allá del baseline Lead-84 y el techo humano.

## Limitaciones y advertencias

- El repositorio contiene únicamente los pesos del adaptador; es imprescindible cargar el modelo base indobenchmark/indogpt para su uso.
- El rendimiento en ROUGE es inferior al de un baseline extractivo simple (Lead-84) y muy lejano al techo humano, lo que indica que la calidad de los resúmenes generados es limitada.
- Los escenarios de ajuste C y D se descartaron por copiar el ejemplo del prompt, lo que evidencia sensibilidad al formato de la indicación y riesgo de degeneración en la generación.
- La ventana de contexto es de solo 1024 tokens, con truncado head+tail; documentos más largos pierden información intermedia.
- El modelo está especializado en balinés e indonesio; no se ha evaluado su comportamiento en otros idiomas y probablemente degrade fuera de estos.
- Riesgo de alucinación y de generar contenido no fiel al documento fuente, habitual en modelos generativos pequeños.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un corpus pequeño (339 documentos) puede reflejar los sesgos de las fuentes (folklore, noticias y discursos).
- La licencia MIT se hereda del modelo base, pero la licencia del dataset BaliSummarization no está especificada en la model card, lo que puede afectar al uso comercial de los pesos derivados.
- Los resultados de benchmarks no están verificados de forma independiente y proceden únicamente del autor.
- No se documentan hiperparámetros clave de entrenamiento (learning rate, batch size, épocas, optimizador, GPU), lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SummarizationGenAI/balisum-indogpt-lora
- Modelo base IndoGPT: https://huggingface.co/indobenchmark/indogpt
- Paper de IndoGPT (arXiv:2104.08200): https://arxiv.org/abs/2104.08200
- Repositorio PEFT: https://github.com/huggingface/peft
- IndoBenchmark toolkit: https://github.com/indobenchmark/indonlg
