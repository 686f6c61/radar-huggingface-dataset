# pantoniadis/RAGenome-noRAG

## Resumen

RAGenome-noRAG es un modelo de lenguaje genómico de tipo masked language model desarrollado por Panos Antoniadis como línea base de ablación del proyecto RAGenome. Se trata de un control experimental: comparte arquitectura, código y recuento de parámetros (168M) con RAGenome, pero fue preentrenado sin secuencias recuperadas en ninguna etapa, lo que permite aislar la contribución real del mecanismo de recuperación desde la alineación de genomas completos.

El modelo opera sobre secuencias de ADN en formato de nucleótidos (A, C, G, T) y produce logits de predicción de tokens enmascarados, útil para tareas de feature extraction y modelado de secuencia genómica. Su relevancia es metodológica: sirve para cuantificar cuánto del rendimiento de RAGenome proviene del contexto recuperado frente al propio preentrenamiento sobre el genoma humano.

La arquitectura incorpora capas de cross-attention entre especies que existen únicamente para mantener la compatibilidad de carga con la clase RAGenome; en este checkpoint no recibieron señal de entrenamiento. El modelo fue entrenado sobre hg38 con enmascaramiento de spans de 3 a 6 nucleótidos y se detuvo en la etapa 3 (contexto de 4.096 bp) por límite de tiempo del clúster, sin alcanzar la etapa de 13.312 bp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de cross-attention entre especies (heredadas de RAGenome, sin entrenar en este checkpoint) |
| Parametros totales | 167.884.635 (168M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 bp (etapa 3; entrenado hasta 4.096, sin etapa de 13.312 bp) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (opera sobre secuencias de ADN, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un masked language model de secuencia sobre nucleótidos, con un vocabulario de 11 tokens de salida (out.logits con forma B, L, 11). Incluye capas de cross-attention para secuencias recuperadas de otras especies, pero en este checkpoint no se entrenaron: solo existen para que el state dict cargue en la clase RAGenome. El autor advierte explícitamente que pasarle secuencias recuperadas queda fuera de distribución.

El preentrenamiento sigue las tres primeras etapas del currículo de RAGenome sobre el genoma humano hg38, con span masking de 3 a 6 nucleótidos sobre el 15% de los tokens y batch efectivo de 512. La etapa 1 usó ventanas de 1.024 bp sobre el top 5% de regiones conservadas (125.000 pasos, desde cero); la etapa 2, ventanas de 1.024 bp sobre el top 40% (100.000 pasos, warm start); y la etapa 3, ventanas de 4.096 bp sobre el top 40% (51.000 pasos, warm start). La etapa 3 se detuvo por límite de tiempo del clúster.

## Capacidades

- Modelado de secuencia de ADN mediante predicción de tokens enmascarados (masked language modeling).
- Extracción de representaciones (feature extraction) de secuencias genómicas, con pipeline declarado feature-extraction.
- Predicción de tokens enmascarados con logits sobre un vocabulario de 11 tokens.
- Incorporación de embedding taxonómico de la secuencia consulta (linaje NCBI humano codificado en query_taxonomy).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica (entrada de nucleótidos, no texto).
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Ablación controlada en investigación: usar el modelo como referencia sin recuperación para medir la ganancia atribuible al mecanismo de retrieval de RAGenome en el mismo pipeline y con los mismos datos.
- Reproducción de resultados del paper: ejecutar el checkpoint en las mismas condiciones de evaluación (BEND para gene finding, ClinVar para clasificación de variantes) y comparar con las cifras publicadas de etapas anteriores.
- Extracción de embeddings de ADN: obtener representaciones de secuencias genómicas para alimentar clasificadores downstream ligeros, aprovechando la pipeline feature-extraction.
- Estudio de regiones conservadas: analizar cómo el modelo representa ventanas de hasta 4.096 bp del top 40% de conservación, útil para explorar señal en regiones no codificantes.
- Docencia y formación en genómica computacional: ejemplo didáctico de modelo de lenguaje aplicado a ADN y de diseño de experimentos de ablación con variables controladas.
- Validación de infraestructura de despliegue: al ser un modelo pequeño (0,7 GB en repo, 168M parámetros), sirve para probar pipelines de inferencia con transformers antes de escalar a modelos genómicos mayores.

## Benchmarks y rendimiento

El checkpoint actual (etapa 3, paso 51.000) no ha sido evaluado. El autor publica resultados de checkpoints anteriores del mismo modelo, evaluados igual que RAGenome en la etapa correspondiente:

| Checkpoint | Gene finding (BEND), MCC test | ClinVar AUROC | RAGenome misma etapa (MCC / AUROC) |
|---|---|---|---|
| Etapa 1, paso 125.000 | 0,283 | 0,563 | 0,469 / 0,866 |
| Etapa 2, paso 100.000 | 0,274 | 0,566 | 0,476 / 0,876 |
| Etapa 3, paso 17.000 | 0,272 | 0,567 | 0,516 / 0,882 |

El rendimiento sin retrieval se mantiene plano entre etapas, incluso con contexto más largo, lo que sugiere que la recuperación es el factor determinante en RAGenome.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en bfloat16 para los pesos (168M parámetros), más memoria de activaciones según longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y modelos similares; incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers 4.x con trust_remote_code=True; el pipeline feature-extraction es el declarado. vLLM, llama.cpp, Ollama y TGI no están confirmados para este modelo con código personalizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Gene finding MCC | ClinVar AUROC | Licencia |
|---|---|---|---|---|---|
| RAGenome-noRAG (etapa 3, paso 17k) | 168M | 4.096 bp | 0,272 | 0,567 | MIT |
| RAGenome (etapa 3, paso 5k) | 168M | 13.312 bp | 0,516 | 0,882 | MIT (según repo del autor) |
| RAGenome-noRAG (etapa 1) | 168M | 1.024 bp | 0,283 | 0,563 | MIT |

La comparativa directa con otros modelos genómicos (DNABERT, Nucleotide Transformer, HyenaDNA) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No ha sido entrenado con secuencias recuperadas: pasarle retrieved_ids produce entradas fuera de distribución y resultados no fiables.
- Las capas de cross-attention entre especies no tienen señal de entrenamiento; no deben interpretarse como capacidad funcional.
- El checkpoint actual (etapa 3, paso 51.000) no está evaluado; las cifras publicadas corresponden a checkpoints anteriores.
- El entrenamiento se detuvo por límite de tiempo del clúster y no se completó la etapa de 13.312 bp, por lo que su contexto es menor que el de RAGenome.
- El rendimiento en tareas downstream (gene finding, ClinVar) es notablemente inferior al de RAGenome, por diseño: es un control de ablación, no un modelo de producción.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al operar sobre ADN, el riesgo relevante es la predicción incorrecta de nucleótidos o representaciones poco informativas.
- Licencia MIT permite uso comercial, pero el modelo no está pensado para aplicaciones clínicas ni diagnóstico sin validación adicional.
- Idiomas soportados: no aplica; la entrada es secuencia de nucleótidos, no texto.

## Enlaces

- Hugging Face: https://huggingface.co/pantoniadis/RAGenome-noRAG
- Modelo base RAGenome: https://huggingface.co/pantoniadis/RAGenome
- Paper: https://huggingface.co/papers/2610.11761
- Código: https://github.com/PanosAntoniadis/RAGenome
