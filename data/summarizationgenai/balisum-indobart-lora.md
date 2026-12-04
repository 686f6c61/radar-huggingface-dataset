# SummarizationGenAI/balisum-indobart-lora

## Resumen

balisum-indobart-lora es un adaptador LoRA para el modelo IndoBART (`indobenchmark/indobart`), desarrollado por SummarizationGenAI, que resuelve la tarea de resumen abstractivo de textos en balinés (`ban`). IndoBART es un modelo seq2seq de estilo mBART con 132 millones de parámetros, preentrenado sobre el corpus indonesio Indo4B-Plus, y este adaptador lo ajusta para generar resúmenes de documentos en balinés a partir de noticias, cuentos populares y discursos.

El adaptador es relevante como pieza de investigación sobre resumen en lenguas regionales de Indonesia, donde los recursos son escasos: el conjunto de evaluación contiene solo 29 documentos con 3 referencias humanas cada uno. El adaptador ocupa aproximadamente 13 MB y requiere cargar el modelo base por separado, lo que lo hace ligero de distribuir pero dependiente de la arquitectura y el tokenizador de IndoBART.

La ventana de entrada en entrenamiento es de 1024 tokens con truncamiento en modo head+tail, y la generación se configuró con un `decoder_start_token_id` específico (40002) correspondiente al identificador de idioma usado durante el ajuste. Los resultados publicados muestran que el ajuste apenas mejora a IndoBART sin ajustar y queda por debajo de una línea base extractiva trivial (Lead-84) en ROUGE-2 y ROUGE-L.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2Seq encoder-decoder estilo mBART (`MBartForConditionalGeneration`) |
| Parametros totales | 132 M en el modelo base IndoBART; adaptador LoRA de ~13 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de entrada (truncamiento head+tail); salida de ejemplo con `max_new_tokens=128` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | balinés (`ban`), indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); pesos base en el repositorio de IndoBART |

## Arquitectura y entrenamiento

El modelo base IndoBART es un transformer encoder-decoder de tipo mBART con 132 millones de parámetros, preentrenado sobre Indo4B-Plus. Sobre él se aplicó un ajuste con LoRA (PEFT 0.21.3) con rango `r=16`, `lora_alpha=32`, dropout 0.05, sin sesgos, y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1` y `fc2`. El tipo de tarea configurado es `SEQ_2_SEQ_LM`.

El entrenamiento se realizó sobre el BaliSummarization Dataset, con pares de documento y resumen abstractivo en balinés de tres géneros: noticias, cuentos populares y discursos. La entrada se limitó a 1024 tokens con truncamiento head+tail, preservando el inicio y el final del documento. El mejor checkpoint fue `checkpoint-286`, con una pérdida de evaluación de 3,5657, y el entrenamiento completo duró unos 377 segundos en Kaggle. No se especifican en la información disponible el learning rate, el tamaño de lote, el número de épocas, el optimizador ni la GPU empleada.

## Capacidades

- Generación de resúmenes abstractivos de documentos en balinés.
- Procesamiento de entradas de hasta 1024 tokens, con estrategia de truncamiento head+tail para documentos largos.
- Generación con búsqueda por haces (`num_beams=4`), penalización de n-gramas repetidos (`no_repeat_ngram_size=3`) y parada temprana.
- Control del idioma de decodificación mediante `decoder_start_token_id=40002`, correspondiente al identificador de idioma usado en el ajuste.
- Cobertura de tres géneros textuales: noticias, cuentos populares y discursos.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Resumen de noticias en balinés: el adaptador puede condensar artículos periodísticos de hasta 1024 tokens aplicando truncamiento head+tail, adecuado para boletines o agregadores de noticias regionales.
- Síntesis de cuentos populares: permite generar resúmenes de relatos tradicionales balineses, un género incluido explícitamente en el conjunto de entrenamiento.
- Resumen de discursos: útil para condensar transcripciones de intervenciones públicas en balinés, con la misma ventana de 1024 tokens.
- Línea base de investigación: sirve como referencia reproducible para estudios de resumen en lenguas regionales de Indonesia, dado que el adaptador y la configuración de evaluación están documentados.
- Experimentación académica con PEFT: el adaptador de ~13 MB permite reproducir el ajuste y comparar variantes sobre IndoBART sin reentrenar el modelo completo.
- Prototipado de sistemas de resumen en entornos con recursos limitados: al requerir solo el modelo base de 132 M y el adaptador, puede ejecutarse en hardware modesto, aunque no se especifican requisitos exactos.
- Evaluación comparativa de modelos de resumen multilingües: el protocolo de evaluación con ROUGE, BLEU, chrF++, METEOR y BERTScore permite integrarlo en comparaciones con otros modelos del mismo estudio (IndoGPT, mT5-Small, Gemma-2-9B-it, Qwen2.5-1.5B, Llama-3.2-1B).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de prueba de BaliSummarization (29 documentos, 3 referencias por documento; ROUGE F1 sin stemmer, máximo sobre las 3 referencias y media por documento):

| Configuración | ROUGE-1 | ROUGE-2 | ROUGE-L | METEOR | BLEU | chrF++ | BERTScore |
|---|---|---|---|---|---|---|---|
| Finetune, escenario A (este modelo) | 0,3811 | 0,1646 | 0,2850 | 0,2903 | 0,1941 | 0,3882 | 0,8605 |
| Finetune, escenario B | 0,3795 | 0,1708 | 0,2769 | 0,2928 | 0,1758 | 0,3869 | 0,8602 |
| Baseline sin finetuning, escenario A | 0,3839 | 0,1766 | 0,2846 | 0,3490 | 0,1741 | 0,4333 | 0,8574 |
| Baseline sin finetuning, escenario B | 0,3724 | 0,1792 | 0,2828 | 0,3334 | 0,1782 | 0,4176 | 0,8565 |
| Lead-84 (extractivo) | 0,3934 | 0,2082 | 0,3019 | 0,3452 | 0,2222 | 0,4227 | 0,8604 |
| Límite superior humano | 0,5525 | 0,3327 | 0,4623 | 0,4786 | 0,3586 | 0,5763 | 0,8947 |

Los escenarios C y D para IndoBART se declararon no válidos porque la mayoría de las salidas copiaban el ejemplo del prompt. Las métricas están marcadas como no verificadas en el model-index.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con 132 M de parámetros en el modelo base, la inferencia en precisión completa debería situarse en torno a 1-2 GB, pero es una estimación no confirmada por el autor.
- GPU recomendadas: no especificadas. El entrenamiento se realizó en Kaggle, lo que sugiere GPUs de gama media tipo T4 o P100, aunque el dato no se confirma.
- GPU de consumo: no disponible de forma explícita; por tamaño, el modelo base de 132 M es compatible con GPUs de consumo, pero no se documenta.
- Opciones de despliegue: `transformers` con `peft` y `indobenchmark-toolkit`, cargando IndoBART y aplicando el adaptador con `PeftModel.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Solo se indica que el ajuste LoRA tardó unos 377 segundos en Kaggle.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ROUGE-1 / ROUGE-2 / ROUGE-L | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balisum-indobart-lora | 132 M (base) + LoRA | 1024 tokens | 0,3811 / 0,1646 / 0,2850 | MIT | Hugging Face |
| IndoBART sin ajustar | 132 M | 1024 tokens | 0,3839 / 0,1766 / 0,2846 (escenario A) | MIT (según base) | Hugging Face |
| Lead-84 (extractivo) | no aplica | no aplica | 0,3934 / 0,2082 / 0,3019 | no disponible | no disponible |
| Límite superior humano | no aplica | no aplica | 0,5525 / 0,3327 / 0,4623 | no disponible | no disponible |

En la información disponible no se detallan resultados de los otros modelos del estudio (IndoGPT, mT5-Small, Gemma-2-9B-it, Qwen2.5-1.5B, Llama-3.2-1B) sobre este conjunto, por lo que no se incluyen en la comparativa.

## Limitaciones y advertencias

- La mejora del ajuste fino es limitada: los resultados son prácticamente iguales a IndoBART sin ajustar y quedan por debajo de Lead-84 en ROUGE-2 y ROUGE-L.
- IndoBART se preentrenó en indonesio, no en balinés, lo que limita la calidad en esta lengua.
- El conjunto de prueba es muy pequeño (29 documentos con 3 referencias), por lo que la variabilidad estadística de las métricas es alta.
- Los escenarios C y D se descartaron por degeneración en la generación (copia del ejemplo del prompt), lo que indica fragilidad ante ciertos formatos de entrada.
- No se documentan sesgos específicos, pero al derivar de un corpus indonesio puede heredar sesgos de dicho corpus.
- Riesgo de alucinación no cuantificado; en resumen abstractivo con datos escasos es esperable.
- La licencia MIT se hereda del modelo base, pero no se especifica la licencia del BaliSummarization Dataset, lo que puede afectar al uso comercial de los pesos ajustados.
- No se documentan el learning rate, el tamaño de lote, las épocas, el optimizador ni la GPU, lo que dificulta la reproducibilidad exacta del ajuste.
- El uso previsto declarado es investigación y experimentación, no producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SummarizationGenAI/balisum-indobart-lora
- Modelo base IndoBART: https://huggingface.co/indobenchmark/indobart
- Paper de IndoBART (arXiv:2104.08200): https://arxiv.org/abs/2104.08200
- Repositorio PEFT: https://github.com/huggingface/peft
- No se han encontrado en la información proporcionada enlaces a demos, blogs o repositorios adicionales del autor.
