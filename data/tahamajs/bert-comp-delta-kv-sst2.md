# tahamajs/bert-comp-delta-kv-sst2

## Resumen

`bert-comp-delta-kv-sst2` es un checkpoint de BERT-Base comprimido físicamente y "sanado" mediante LoRA, publicado por el autor `tahamajs` dentro del proyecto NeuralOps Compressor Zoo. Parte de `google-bert/bert-base-uncased` afinado en GLUE SST-2 (análisis de sentimiento binario en inglés) y aplica el compresor `delta_kv` del framework NeuralOps, que opera sobre la caché KV del transformer para reducir el número de parámetros almacenados.

El modelo resultante tiene 45.782.786 parámetros frente a los 109.483.778 del BERT-Base original, lo que supone una reducción del 58,18 % y una ratio de compresión física de 2,391x. El checkpoint serializado corresponde al rango `k=128`, seleccionado como punto de Pareto tras evaluar los rangos 256, 128, 64 y 32 sobre el split de validación de SST-2 (872 muestras).

Su relevancia es fundamentalmente metodológica: demuestra el flujo completo de compresión agresiva más recuperación con adaptadores LoRA de bajo rango (r=8, 50 pasos, lr=2e-4) sobre un modelo de clasificación estándar. El resultado, sin embargo, queda lejos del profesor original: 76,26 % de accuracy frente al 91,63 % del BERT-Base afinado, una pérdida de 15,37 puntos. Es un artefacto de investigación reproducible, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), 12 capas, dimensión oculta D=768 |
| Parámetros totales | 45.782.786 (comprimido); 109.483.778 en el modelo base original |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-Base admite 512 tokens, pero la model card no lo declara explícitamente) |
| Tipos de cuantización | No disponible; el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y buffers del compresor `delta_kv` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`); requiere reconstrucción de la topología con NeuralOps antes de cargar el `state_dict` |
| Compresor aplicado | `delta_kv` (`delta_kv_factory`, familia `kv_cache`) |
| Rango de compresión | k=128 |
| Ratio de compresión física | 2,391x (-58,18 % de parámetros) |
| Recuperación LoRA | Sí (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) |
| Tarea | Clasificación de texto (sentimiento binario) |
| Dataset de evaluación | GLUE SST-2, split de validación (872 muestras) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-Base uncased: un transformer encoder de 12 capas con 768 dimensiones ocultas y 109.483.778 parámetros, preentrenado por Google y posteriormente afinado en GLUE SST-2. Sobre ese checkpoint, NeuralOps aplica el compresor `delta_kv`, que pertenece a la familia de compresión de caché KV. La compresión es física: el `state_dict` serializado contiene únicamente 45.782.786 parámetros, con los factores de bajo rango y los buffers del compresor integrados en el checkpoint.

El proceso de recuperación se activa cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x. En ese caso se aplica LoRA healing con rango r=8 durante 50 pasos a lr=2e-4, con un presupuesto de 45 segundos. Los resultados multi-rango muestran un comportamiento no monotónico: k=128 es el único punto donde el healing funciona bien (de 52,41 % zero-shot a 76,26 %), mientras que k=256 empeora tras LoRA (50,92 %) y k=64 apenas recupera (51,15 %). No se documentan en la información disponible los datos de preentrenamiento, el número de tokens ni si hubo RLHF o DPO; el ajuste se limita al fine-tuning supervisado sobre SST-2.

## Capacidades

- Clasificación de sentimiento binario en inglés (positivo/negativo) sobre texto de una sola frase, típicamente reseñas.
- Generación de logits de dos clases mediante `BertForSequenceClassification` con `num_labels=2`.
- Inferencia en CPU y GPU una vez reconstruida la topología con `compress_model` y cargado el `state_dict` con `strict=False`.
- Carga directa desde el Hub mediante la API `load_surgeried_model` de NeuralOps.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés; el tokenizador es `bert-base-uncased`.

## Casos de uso

- **Clasificación de reseñas de producto a escala con restricciones de memoria**: el checkpoint de 45,8 M de parámetros ocupa aproximadamente 89,6 MB en disco, lo que permite desplegarlo en entornos con presupuesto de RAM muy ajustado, como funciones serverless o contenedores pequeños, a cambio de aceptar una accuracy del 76,26 %.
- **Prototipado de pipelines de compresión**: sirve como referencia reproducible para validar el flujo `compress_model` + LoRA healing de NeuralOps antes de aplicarlo a modelos mayores o a otras tareas de clasificación.
- **Investigación sobre compresión de caché KV**: el artefacto `compression_summary.json` incluye telemetría de los rangos 256, 128, 64 y 32, útil para estudiar la relación entre ratio de compresión y degradación downstream en arquitecturas encoder.
- **Filtrado preliminar de opiniones en inglés**: en un pipeline de dos etapas, este modelo puede actuar como primer filtro barato para descartar reseñas claramente negativas antes de pasar el resto a un modelo mayor, siempre que se tolere su tasa de error.
- **Docencia y demostraciones de LoRA healing**: el par zero-shot (52,41 %) frente a healed (76,26 %) en k=128 es un ejemplo concreto y medible del efecto de los adaptadores de bajo rango sobre un modelo comprimido.
- **Evaluación comparativa de compresores**: al estar publicado junto a otros checkpoints del Compressor Zoo, permite comparar `delta_kv` con otros métodos sobre la misma base y el mismo dataset bajo condiciones controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card (no verificados de forma independiente):

| Modelo / configuración | Ratio físico | Parámetros | Accuracy SST-2 (val) | Diferencia vs profesor |
|---|---|---|---|---|
| BERT-Base profesor (referencia) | 1,00x | 109.483.778 | 91,63 % | — |
| `delta_kv` k=256 + LoRA | 1,63x | 67.016.450 | 50,92 % | -40,71 % |
| `delta_kv` k=128 + LoRA (checkpoint publicado) | 2,39x | 45.782.786 | 76,26 % | -15,37 % |
| `delta_kv` k=64 + LoRA | 3,11x | 35.165.954 | 51,15 % | -40,48 % |
| `delta_kv` k=32 + LoRA | 3,67x | 29.857.538 | 65,71 % | -25,92 % |
| `delta_kv` k=128 zero-shot | 2,39x | 45.782.786 | 52,41 % | -39,22 % |

Evaluación realizada sobre el split de validación de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo solo está ajustado para clasificación de sentimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (45,8 M de parámetros ocupan unos 183 MB); en la práctica, el cuello de botella es la RAM del proceso, no la GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluó en una RTX 3090, pero el modelo cabe holgadamente en GTX 1650, RTX 3050 o incluso en CPU.
- Cabe en cualquier GPU de consumo actual y en la mayoría de entornos integrados.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El único camino documentado es PyTorch con `transformers` más la librería `neuralops` para reconstruir la topología comprimida y cargar el `state_dict`.
- Latencia y throughput: no disponibles en la información proporcionada. Dado el tamaño reducido, se espera un throughput alto en clasificación por lotes, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-delta-kv-sst2` | 45,8 M (comprimido) | No disponible | 76,26 % | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 tokens | 91,63 % (afinado SST-2) | Apache 2.0 | Hugging Face, transformers estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | ~91 % (referencia habitual, no verificada aquí) | Apache 2.0 | Hugging Face, transformers estándar |

La comparación relevante es que un DistilBERT estándar ofrece un tamaño similar (66,9 M) con una accuracy muy superior y sin necesidad de una librería adicional para cargarlo. El interés de este checkpoint es el método de compresión, no la relación calidad/tamaño en términos absolutos.

## Limitaciones y advertencias

- Pérdida de 15,37 puntos de accuracy frente al profesor (76,26 % vs 91,63 %): inaceptable para la mayoría de aplicaciones de producción que requieran precisión.
- El comportamiento multi-rango es errático: k=256 empeora tras LoRA y k=64 apenas recupera, lo que sugiere que la receta de healing no es estable fuera del punto k=128.
- Solo inglés y solo clasificación binaria de sentimiento; no es un modelo de propósito general.
- Riesgo de sesgos heredados de BERT-Base uncased y de las reseñas de SST-2, con posible degradación adicional por la compresión.
- La carga requiere reconstruir la topología con `compress_model` y usar `strict=False`; un `load_state_dict` convencional fallará o cargará pesos de forma incorrecta.
- Dependencia de la librería `neuralops`, cuyo mantenimiento y compatibilidad con versiones futuras de `transformers` no están garantizados.
- Licencia MIT, lo que permite uso comercial, pero el modelo base BERT-Base es Apache 2.0 y conviene revisar la cadena de licencias.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No apto para tool calling, agentes, generación de texto libre ni tareas multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-delta-kv-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor `delta_kv`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/delta_kv.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
