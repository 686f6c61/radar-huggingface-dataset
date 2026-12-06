# tahamajs/bert-comp-rotational-slicegpt-int4-sst2

## Resumen

`bert-comp-rotational-slicegpt-int4-sst2` es un checkpoint comprimido y "curado" con LoRA de `google-bert/bert-base-uncased`, afinado para clasificación de sentimiento en GLUE SST-2 y comprimido con el motor `RotationalSliceGPTINT4Compressor` de la librería NeuralOps, desarrollada por tahamajs. Combina dos técnicas de compresión: la rotación y slicing de SliceGPT (que reduce las dimensiones ocultas eliminando componentes redundantes mediante rotaciones ortogonales) y cuantización a int4, aplicadas sobre el encoder BERT de 12 capas y dimensión oculta 768.

El modelo pasa de 109.483.778 parámetros a 24.549.122, una reducción del 77,58 % y un ratio de compresión físico de 4,46x. Tras la compresión se aplicó un "healing" con LoRA (r=8, 50 pasos, lr=2e-4) para recuperar parte de la precisión perdida. El resultado es un checkpoint de 108,3 MB orientado a entornos con restricciones de memoria o latencia, no a máxima precisión.

Es relevante como ejemplo reproducible de pipeline de compresión agresiva sobre un modelo clásico, con telemetría multi-rank publicada. El coste en calidad es notable: la precisión en SST-2 cae del 91,63 % del modelo profesor al 56,08 % tras el healing (50,92 % en zero-shot), lo que sitúa el modelo cerca del azar en una tarea binaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), 12 capas, dimensión oculta 768; compresión Rotational-SliceGPT-INT4 |
| Parametros totales | 24.549.122 (comprimido; original 109.483.778) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de bert-base-uncased, típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | INT4 con rotación y slicing (rank k=256); factores de bajo rango y buffers de cuantización empaquetados |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstrucción de topología NeuralOps para cargar |

## Arquitectura y entrenamiento

La base es `google-bert/bert-base-uncased`, un transformer encoder de 12 capas, 768 dimensiones ocultas y 109.483.778 parámetros, preentrenado de forma estándar y afinado para clasificación binaria en GLUE SST-2. Sobre este modelo se aplica el compresor `RotationalSliceGPTINT4Compressor`, que combina la eliminación de componentes mediante rotaciones ortogonales (familia SliceGPT) con cuantización a 4 bits, seleccionando el rank k=256 como punto de la frontera de Pareto evaluada (k=256, 128, 64 y 32).

Tras la compresión se aplica un proceso de "healing" con LoRA cuando la pérdida de precisión supera el 2 % con una reducción mayor de 1,10x: adaptadores de rango r=8, 50 pasos de entrenamiento, learning rate 2e-4 y un presupuesto de 45 segundos. Los adaptadores y buffers quedan integrados en el state dict serializado. No se detalla en la información disponible el volumen de tokens de preentrenamiento ni la composición del dataset más allá de GLUE SST-2 para el ajuste.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, tarea para la que fue afinado (SST-2).
- Codificación de texto mediante BERT-base, reutilizable potencialmente para otras tareas de clasificación o extracción de representaciones, aunque sin garantías de calidad tras la compresión.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- Capacidades multilingües limitadas al inglés (vocabulario uncased de BERT).
- No dispone de modo de razonamiento, visión ni audio.
- Inferencia estándar de clasificación: devuelve logits sobre 2 etiquetas.

## Casos de uso

- Clasificación de sentimiento a gran escala en entornos con memoria limitada: el checkpoint de 108,3 MB y 24,5 M de parámetros permite desplegar un clasificador binario en dispositivos con pocos recursos, aceptando la pérdida de precisión a cambio de huella mínima.
- Filtrado preliminar de reseñas o comentarios: usar el modelo como primera etapa de triaje para descartar casos claros, derivando el resto a un modelo mayor; su bajo coste por inferencia lo hace adecuado para volúmenes altos.
- Experimentación académica en compresión de modelos: sirve como referencia reproducible de un pipeline Rotational-SliceGPT-INT4 con telemetría multi-rank, útil para comparar técnicas de compresión sobre BERT.
- Despliegue en edge o CPU: al reducir parámetros un 77,6 %, puede ejecutarse en CPU o dispositivos embebidos donde bert-base completo no cabría, para tareas de sentimiento no críticas.
- Docencia y demostraciones de cuantización: ejemplo práctico de cuantización int4 con rotación y healing LoRA, con artefactos de configuración y resumen de compresión incluidos.
- Pruebas de integración con la librería NeuralOps: validar el flujo `load_surgeried_model` y la reconstrucción de topología comprimida en pipelines propios.
- No recomendado para producción con requisitos de precisión: con 56,08 % de accuracy en una tarea binaria, su uso en decisiones automatizadas sensibles no es aconsejable.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Modelo / configuración | GLUE SST-2 (validación) | Parámetros | Ratio |
|---|---|---|---|
| bert-base-uncased (profesor) | 91,63 % | 109.483.778 | 1x |
| rotational_slicegpt_int4, k=256 (zero-shot) | 50,92 % | 24.549.122 | 4,46x |
| rotational_slicegpt_int4, k=256 (con LoRA) | 56,08 % | 24.549.122 | 4,46x |
| rotational_slicegpt_int4, k=128 (con LoRA) | 50,92 % | 24.549.122 | 4,46x |
| rotational_slicegpt_int4, k=64 (con LoRA) | 50,92 % | 24.549.122 | 4,46x |
| rotational_slicegpt_int4, k=32 (con LoRA) | 50,92 % | 24.549.122 | 4,46x |

Evaluación física sobre NVIDIA GeForce RTX 3090 (24 GB), split de validación de SST-2 con 872 muestras. La diferencia respecto al profesor es de -35,55 puntos porcentuales en el checkpoint empaquetado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 24,5 M de parámetros y pesos int4, el checkpoint ocupa 108,3 MB, por lo que cabría en menos de 1 GB de VRAM incluyendo activaciones y tokenizer.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor evaluó en RTX 3090, pero el modelo es sobredimensionado para ese hardware. A100/H100 no aportan ventaja significativa.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, e incluso GPUs de gama baja) y en CPU.
- Opciones de despliegue: requiere la librería NeuralOps para reconstruir la topología comprimida y cargar el state dict; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (acc) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-rotational-slicegpt-int4-sst2 | 24,5 M (comprimido) | No disponible | 56,08 % | MIT | Hugging Face (NeuralOps) |
| google-bert/bert-base-uncased (profesor) | 109,5 M | 512 | 91,63 % (tras fine-tuning SST-2) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased | 66 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada; la comparación de precisión con DistilBERT no puede realizarse con rigor sin cifras verificadas.

## Limitaciones y advertencias

- Pérdida de precisión severa: 56,08 % frente al 91,63 % del profesor, una caída de 35,55 puntos; en una tarea binaria esto está próximo al rendimiento aleatorio.
- Los ranks k=128, 64 y 32 reportan idéntico recuento de parámetros y precisión que k=256, lo que sugiere que la selección de rank no produce diferencias efectivas en el pipeline o que la telemetría es incompleta.
- Riesgo elevado de clasificaciones erróneas y de comportamiento inconsistente en entradas fuera de distribución.
- Sesgos heredados de bert-base-uncased y del corpus SST-2, sin evaluación de sesgo publicada.
- Solo inglés; no apto para otros idiomas.
- La carga requiere reconstruir la topología con NeuralOps y usar `strict=False` al cargar el state dict, lo que puede enmascarar pesos no cargados correctamente.
- Aunque la licencia es MIT, conviene verificar la licencia del modelo base (Apache 2.0) y las condiciones de uso de los datos de SST-2.
- No apto para producción con requisitos de precisión, decisiones automatizadas sensibles ni moderación de contenido crítica.
- El repositorio tiene 96 descargas y 0 likes, sin validación independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-rotational-slicegpt-int4-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/rotational_slicegpt_int4.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
