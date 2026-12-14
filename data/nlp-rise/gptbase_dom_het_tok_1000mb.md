# NLP-RISE/gptbase_dom_het_tok_1000mb

## Resumen

`gptbase_dom_het_tok_1000mb` es un modelo de lenguaje de tipo GPT-2 base desarrollado por el grupo NLP-RISE. Se trata de un experimento controlado de entrenamiento multilingüe con dominancia del inglés: el autor entrena el modelo y el tokenizador sobre un corpus donde el inglés representa la mayor parte de los datos (3000 MB de inglés frente a 500 MB repartidos entre el resto de idiomas en el conjunto de entrenamiento, y 300 MB frente a 50 MB en el tokenizador). El objetivo declarado es estudiar cómo afecta esta dominancia del inglés al rendimiento en griego, turco, estonio y árabe.

El modelo tiene 124.770.816 parámetros, lo que lo sitúa en la escala de GPT-2 base (124 M), y se distribuye en formato safetensors con un tamaño de repositorio de 1,5 GB. Los idiomas soportados según la model card son griego (el), turco (tr), estonio (et), inglés (en) y árabe (ar).

Es relevante como artefacto de investigación sobre sesgo lingüístico y balanceo de datos en modelos multilingües pequeños, más que como modelo de producción. La model card es escasa: no documenta pipeline, licencia ni resultados de benchmarks, y los metadatos de entrenamiento presentan inconsistencias que conviene revisar antes de reutilizarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 base (transformer decoder-only) |
| Parametros totales | 124.770.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (max sequence length de entrenamiento registrado: 20) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego (el), turco (tr), estonio (et), ingles (en), arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia GPT-2 en su variante base, con 124,77 M de parámetros. No se documentan innovaciones arquitectónicas: no hay mezcla de expertos, atención lineal ni decodificación especulativa. El interés del modelo está en el diseño del corpus, no en la arquitectura.

El entrenamiento se realizó en una única GPU H100 durante 9,99975 épocas y 360.651 pasos, con batch de 64, learning rate 1e-4, weight decay 0,01, optimizador `adamw_torch_fused`, scheduler lineal, semilla 43 y 36.065 pasos de warmup. Los FLOPs totales registrados son 6,0309e+18 y la utilización media de GPU fue del 97 %. El corpus de entrenamiento usa 3000 MB de inglés y 500 MB del resto de idiomas (con escalado por byte premium), y el tokenizador se entrena con 300 MB de inglés y 50 MB del resto. No se documenta uso de RLHF, DPO ni ajuste por instrucciones.

Advertencia sobre los metadatos: la model card indica `Max sequence length: 20` y `Precision: False`, valores que probablemente reflejan un error de registro en W&B más que la configuración real de entrenamiento de un GPT-2. Conviene verificar la configuración efectiva antes de asumir una ventana de contexto concreta.

## Capacidades

- Generación de texto autoregresiva en inglés, griego, turco, estonio y árabe, con clara ventaja esperada para el inglés por el desbalanceo del corpus.
- Modelo base sin ajuste por instrucciones: no está diseñado para seguir instrucciones ni para formato conversacional.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras capacidades multimodales.
- Capacidad multilingüe limitada y deliberadamente desbalanceada hacia el inglés, que es precisamente la variable que el experimento pretende medir.

## Casos de uso

- Investigación sobre sesgo lingüístico: usar el modelo como línea base para medir la degradación de perplejidad en griego, turco, estonio y árabe frente a un modelo entrenado con corpus balanceado.
- Estudio de tokenizadores multilingües: analizar cómo el desbalanceo del corpus del tokenizador (300 MB inglés frente a 50 MB por idioma) afecta a la fertilidad de tokens y a la longitud efectiva de las secuencias en cada idioma.
- Reproducibilidad de experimentos: replicar el pipeline de entrenamiento (W&B, H100, hiperparámetros documentados) para comparar variantes de balanceo de datos.
- Generación de texto de dominio general en inglés: completar textos y evaluar coherencia local en tareas de lenguaje natural con un modelo pequeño y ligero.
- Fine-tuning posterior para tareas downstream en alguno de los cinco idiomas, partiendo de los pesos base y ajustando con datos específicos del dominio.
- Evaluación comparativa de modelos pequeños: servir como referencia de 124 M parámetros en estudios de escalado o de eficiencia frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento (loss, warmup y telemetría de GPU), sin valores numéricos de MMLU, HumanEval, GSM8K ni perplejidad por idioma.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB de pesos (124,77 M de parámetros × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: en torno a 0,25 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de baja concurrencia.
- GPU de entrenamiento documentada: una H100.
- Opciones de despliegue: transformers con safetensors, llama.cpp u Ollama si se convierte a GGUF, y vLLM/TGI para servir a mayor throughput (aunque el tamaño reducido hace que el beneficio sea limitado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gptbase_dom_het_tok_1000mb | 124,77 M | no disponible | el, tr, et, en, ar | no disponible | Hugging Face |
| GPT-2 base (OpenAI) | 124 M | 1024 tokens | principalmente inglés | MIT | Hugging Face, ampliamente disponible |
| GPT-2 multilingual (varias comunidades) | ~124 M | 1024 tokens | multilingüe variable | variable según checkpoint | Hugging Face |
| DistilGPT-2 | 82 M | 1024 tokens | inglés | Apache 2.0 | Hugging Face |

La comparación con GPT-2 base es la más directa por tamaño y arquitectura; la diferencia principal es el corpus multilingüe desbalanceado y la ausencia de licencia declarada. No se dispone de datos de rendimiento comparativo para este modelo.

## Limitaciones y advertencias

- Sesgo lingüístico conocido y documentado por el propio autor: el inglés domina tanto el corpus de entrenamiento como el del tokenizador, lo que previsiblemente degrada la calidad en griego, turco, estonio y árabe.
- Riesgo alto de alucinación y de texto incoherente: es un modelo base de 124 M sin ajuste por instrucciones.
- Limitación de contexto: la model card registra `Max sequence length: 20`, valor probablemente erróneo pero no verificado; no debe asumirse una ventana de contexto estándar de GPT-2 sin comprobación.
- Licencia no declarada: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Metadatos de entrenamiento inconsistentes (`Precision: False`, `Max sequence length: 20`) que reducen la fiabilidad de la documentación.
- Sin pipeline declarado en el Hub: no se garantiza compatibilidad con tareas estándar de transformers sin configuración manual.
- No apto para producción en atención al cliente, agentes ni tool calling sin un fine-tuning específico previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NLP-RISE/gptbase_dom_het_tok_1000mb
- Run de W&B: https://forge.coreweave.com/wandb/sjzahra-ri-se/huggingface/runs/dy9jdmqz
- Proyecto W&B: https://wandb.ai/sjzahra-ri-se/huggingface
