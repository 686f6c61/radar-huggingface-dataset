# ron-jo/hubert-base-phoneme-en-onnx

## Resumen

`ron-jo/hubert-base-phoneme-en-onnx` es una conversión a ONNX del modelo `Peacockery/hubert-base-phoneme-en`, un fine-tune de HuBERT-base (95M parámetros) sobre LibriSpeech-960 para reconocimiento de fonemas en inglés mediante CTC con vocabulario ARPAbet. El modelo base parte de `facebook/hubert-base-ls960` de Meta y ha sido adaptado por el autor del repositorio para su despliegue en entornos con recursos limitados, con cuantización int8 dinámica.

El repositorio incluye dos ficheros ONNX de 116 MB cada uno. El primero, `hubert_phoneme_int8.onnx`, es un acústico de fonemas CTC actualizado en octubre de 2026 con un fine-tune speaker-disjoint sobre inglés L2 humano (dataset speechocean762). El segundo, `hubert_phoneme_emb.onnx`, expone los estados ocultos de las capas 6 y 11 para su uso como extractor de embeddings. Ambos están pensados para evaluación de pronunciación y aplicaciones móviles de reconocimiento fonémico.

La relevancia de este modelo radica en su tamaño reducido (95M parámetros), su licencia Apache-2.0 y su formato ONNX cuantizado, que permite ejecutarlo en runtimes móviles sin kernels especializados. Es una pieza útil para pipelines de evaluación de pronunciación y alineamiento fonético, aunque su alcance se limita al inglés y a la tarea concreta de clasificación de fonemas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HuBERT-base (transformer encoder CNN + attention) |
| Parámetros totales | 95M (modelo base HuBERT-base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de inferencia por frames de 20 ms) |
| Tipos de cuantización | int8 dinámica (pesos MatMul/Gemm); extractor convolucional en fp32 |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, IR 8) |
| Tamaño de fichero | 116 MB por fichero ONNX |
| Frecuencia de muestreo | 16 kHz mono, float, zero-mean/unit-variance |
| Vocabulario de salida | 39 tokens ARPAbet sin estrés + `[UNK]`/`[PAD]`/`<s>`/`</s>` (41 en total) |
| CTC blank | `[PAD]` (id 40) |
| Frames | 20 ms por frame |

## Arquitectura y entrenamiento

El modelo base es HuBERT-base de Meta, un transformer encoder que combina un extractor convolucional de características con 12 capas de atención. Sobre esa base, `Peacockery/hubert-base-phoneme-en` realizó un fine-tune CTC sobre LibriSpeech-960 para clasificación de fonemas ARPAbet. La conversión ONNX mantiene la arquitectura original y aplica cuantización int8 dinámica solo a los pesos de las capas MatMul/Gemm, dejando el extractor convolucional en fp32 para garantizar compatibilidad con runtimes móviles que no implementan `ConvInteger`.

El acústico `hubert_phoneme_int8.onnx` fue actualizado en octubre de 2026 con un fine-tune speaker-disjoint sobre inglés L2 humano del dataset speechocean762 (Apache-2.0). El entrenamiento usó 180 hablantes de train, 20 de dev y 50 de test, con 1.200 utterances de train y 200 de dev, 2 épocas, AdamW con lr 1e-5, batch 4 con acumulación de gradiente 2, sobre MPS. El resultado en el conjunto held-out mejoró el PER de test del 35,32% al 20,71% y redujo la pérdida CTC de 1,5584 a 0,7991. El PER de dev fue del 20,46%.

El fichero `hubert_phoneme_emb.onnx` es la exportación int8 de los pesos originales del modelo fuente, sin reentrenamiento, con un nodo `Identity` añadido y dos salidas extra: `hidden_states` (tensor de la capa 11 tras final-layer-norm, 768 valores float por frame de 20 ms) y `hidden_mid` (equivalente de la capa 6). Sus logits coinciden con la exportación anterior sobre tomas reales.

## Capacidades

- Reconocimiento de fonemas en inglés mediante CTC con vocabulario ARPAbet de 39 tokens sin estrés.
- Evaluación de pronunciación: comparación de secuencias fonémicas predichas frente a referencia para detectar errores de pronunciación.
- Extracción de embeddings acústicos: el fichero `hubert_phoneme_emb.onnx` expone estados ocultos de las capas 6 y 11 (768 dimensiones por frame de 20 ms).
- Procesamiento de audio a 16 kHz mono con normalización zero-mean/unit-variance.
- Inferencia en runtimes móviles ONNX sin necesidad de kernel `ConvInteger`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión, audio generativo ni otras modalidades más allá de la entrada de audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Evaluación automática de pronunciación en apps de aprendizaje de inglés: el modelo predice la secuencia de fonemas ARPAbet de una utterance y permite compararla con la transcripción esperada para calcular tasas de error fonémico (PER) y señalar fonemas mal pronunciados.
- Detección de errores de pronunciación en hablantes L2: el fine-tune speaker-disjoint sobre speechocean762 (inglés L2 humano) está específicamente orientado a este escenario, con un PER de test del 20,71%.
- Alineamiento fonético forzado: los posteriores por frame (20 ms) permiten alinear audio con transcripciones fonémicas para tareas de segmentación y análisis acústico.
- Extracción de características para modelos downstream: los embeddings de las capas 6 y 11 (768 dimensiones) pueden alimentar clasificadores de acento, inteligibilidad o calidad de habla.
- Despliegue en dispositivos móviles o edge: el formato ONNX int8 de 116 MB y la ausencia de dependencia de `ConvInteger` permiten ejecución en runtimes ONNX reducidos sin GPU.
- Investigación en fonética computacional: análisis de confusión entre fonemas ARPAbet, estudios de variabilidad entre hablantes y evaluación de sistemas de síntesis de voz.
- Preprocesado en pipelines de reconocimiento de voz: la secuencia fonémica puede usarse como representación intermedia para sistemas de ASR o de corrección de pronunciación.

## Benchmarks y rendimiento

| Métrica | Antes del fine-tune | Después del fine-tune |
|---|---|---|
| PER de test (held-out, speaker-disjoint) | 35,32% | 20,71% |
| Pérdida CTC de test | 1,5584 | 0,7991 |
| PER de dev | no disponible | 20,46% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que la tarea del modelo es reconocimiento fonémico y no generación de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en int8 (modelo de 95M parámetros, fichero de 116 MB); en fp32 sería aproximadamente 380 MB de pesos más activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU y en aceleradores móviles.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de memoria; también en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, CoreML, NNAPI, etc.), onnxruntime-mobile, y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| `ron-jo/hubert-base-phoneme-en-onnx` | 95M | no disponible (frames de 20 ms) | Fonemas ARPAbet CTC | Apache-2.0 | ONNX int8 |
| `Peacockery/hubert-base-phoneme-en` | 95M | no disponible | Fonemas ARPAbet CTC | Apache-2.0 | PyTorch |
| `facebook/hubert-base-ls960` | 95M | no disponible | Representaciones de habla | Apache-2.0 | PyTorch |
| `facebook/wav2vec2-base-960h` | 95M | no disponible | ASR (caracteres) | Apache-2.0 | PyTorch |

La comparativa se limita a modelos de la misma familia HuBERT/wav2vec2 de 95M parámetros. No se dispone de datos de rendimiento comparables para otros modelos de reconocimiento fonémico en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no está entrenado para otros idiomas.
- La tarea es reconocimiento fonémico, no generación de texto ni razonamiento; no debe usarse como modelo de lenguaje.
- El vocabulario de salida es ARPAbet sin marcas de estrés (39 tokens), lo que limita la granularidad fonética.
- El fine-tune sobre speechocean762 es de solo 2 épocas y 1.200 utterances de train; el PER de test del 20,71% indica un margen de error considerable en producción.
- Riesgo de degradación en hablantes con acentos no representados en speechocean762 o en condiciones acústicas distintas.
- El extractor convolucional permanece en fp32, por lo que la cuantización int8 no reduce el tamaño del grafo completo de forma proporcional.
- Licencia Apache-2.0 permite uso comercial, pero se hereda de los modelos base y del dataset; conviene verificar las condiciones de speechocean762 y de HuBERT-base.
- No se han publicado métricas de latencia ni throughput, por lo que el rendimiento en producción debe medirse empíricamente.
- El repositorio no tiene descargas ni likes, lo que sugiere poca validación comunitaria.

## Enlaces

- [Hugging Face: ron-jo/hubert-base-phoneme-en-onnx](https://huggingface.co/ron-jo/hubert-base-phoneme-en-onnx)
- [Modelo base: Peacockery/hubert-base-phoneme-en](https://huggingface.co/Peacockery/hubert-base-phoneme-en)
- [Base original: facebook/hubert-base-ls960](https://huggingface.co/facebook/hubert-base-ls960)
- [Dataset de fine-tune: speechocean762 (Apache-2.0)](https://huggingface.co/datasets/speechocean762)
