# Vivek-Reddy18/mdeberta-v3-base-llm-attribution-tweets

## Resumen

mdeberta-v3-base-llm-attribution-tweets es un modelo de clasificación de texto obtenido por fine-tuning de microsoft/mdeberta-v3-base (278 millones de parámetros) para dos tareas relacionadas con la atribución de autoría de textos generados por LLM en tuits cortos en inglés: una clasificación multiclase de 10 categorías (humano más nueve LLM concretos) y una detección binaria humano frente a IA. Lo desarrolla Vivekananda Reddy Tippireddy (Vivek-Reddy18) como parte de un estudio empírico que compara arquitecturas transformer ajustadas con detectores estadísticos zero-shot sobre los benchmarks Tweets, Ghostbuster, MGTBench y Oliveira (portugués).

El modelo aborda un problema práctico: identificar no solo si un texto breve ha sido generado por una máquina, sino qué familia y tamaño de LLM lo produjo (Qwen3 en 4B, 8B y 14B; Llama 3 en 1B, 3B y 8B; Mistral 7B en tres versiones). Está entrenado sobre un corpus de aproximadamente 23 palabras por tuit, con 33.302 ejemplos de entrenamiento, 3.693 de validación y 6.330 de test, tras un proceso de deduplicación y eliminación estricta de fugas entre particiones.

Es relevante por su especialización en texto social corto, un régimen donde las señales estilísticas son escasas y los detectores genéricos rinden peor. Con 0,6144 de Macro F1 en la tarea de 10 clases y 0,9047 de exactitud en la binaria, el autor lo sitúa como el segundo mejor Macro F1 de atribución entre 14 modelos evaluados. La licencia MIT y el formato safetensors facilitan su integración en pipelines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, base), fine-tuning para clasificación |
| Parametros totales | 278.127.370 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncación habilitada en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | microsoft/mdeberta-v3-base |
| Tarea (pipeline) | text-classification |
| Etiquetas de salida | 10 clases: human, qwen3_4b, qwen3_8b, qwen3_14b, llama3_1b, llama3_3b, llama3_8b, mistral7b_v1, mistral7b_v2, mistral7b_v3 |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de mdeberta-v3-base, un encoder transformer con atención desacoplada y embeddings de posición relativos, y añade una cabeza de clasificación sobre la representación del token de contexto para producir las 10 clases. El ajuste se realizó con el optimizador Adafactor (scale_parameter=True, relative_step=True, warmup_init=True), tamaño de lote efectivo de 64 (batch de 16 con 4 pasos de acumulación), longitud máxima de secuencia de 512 tokens con truncación, weight decay de 0,01, precisión FP32 con gradient checkpointing y semilla fija 42. Se entrenaron hasta 10 épocas con parada temprana de paciencia 5 y selección del mejor checkpoint por Macro F1 de validación.

El corpus de entrenamiento consta de tuits en inglés de aproximadamente 23 palabras de media, con normalización de espacios, eliminación de plantillas de rechazo de los LLM, deduplicación intra e interclase y eliminación estricta de solapamiento entre train y test. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de las clases, ni si se aplicaron técnicas de RLHF o DPO (no procede en un encoder de clasificación). Tampoco se describen innovaciones arquitectónicas adicionales más allá del fine-tuning estándar.

## Capacidades

- Clasificación multiclase de autoría: asigna un texto corto a una de 10 clases (humano o uno de los nueve LLM del conjunto).
- Detección binaria humano frente a IA: la etiqueta multiclase se puede colapsar a "human" o "ai" según el ejemplo de la model card.
- Especialización en texto social corto en inglés (aproximadamente 20-30 palabras por muestra).
- Salida con etiqueta y puntuación de confianza mediante el pipeline text-classification de transformers.
- Compatible con text-embeddings-inference y endpoints según los tags del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el ajuste y la evaluación se han hecho solo en inglés.

## Casos de uso

- Moderación de contenido en redes sociales: clasificar tuits sospechosos de ser generados por LLM y estimar la familia de modelo, útil para etiquetar campañas de spam automatizado en plataformas con alto volumen de texto corto.
- Investigación sobre procedencia de contenido: analizar corpus de tuits recopilados para estudios de desinformación y determinar la proporción de autoría humana frente a modelos concretos.
- Evaluación de benchmarks de detección: servir como línea base ajustada en estudios comparativos de detectores de texto máquina, gracias a sus métricas publicadas y su licencia permisiva.
- Detección de granjas de bots: integrar el clasificador en un pipeline que, tras filtrar cuentas sospechosas, estime si el texto sigue patrones de Qwen3, Llama 3 o Mistral 7B.
- Análisis forense de autoría en periodismo: apoyo a redacciones para señalar textos breves potencialmente generados por IA antes de una revisión humana, nunca como evidencia única.
- Docencia y formación: herramienta educativa para mostrar a estudiantes cómo funcionan los detectores de texto generado y sus límites en textos de 20-30 palabras.
- Investigación en atribución cross-family: experimentar con el colapso de la salida multiclase a binaria para medir la degradación de precisión al reducir la granularidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el split de test limpio de 6.330 tuits:

| Modo de evaluacion | Precision ponderada | Recall ponderado | F1 ponderado | Macro F1 | Accuracy |
|---|---:|---:|---:|---:|---:|
| Atribucion 10 clases (humano + 9 LLM) | 0,6259 | 0,6188 | 0,6155 | 0,6144 | 0,6188 |
| Deteccion binaria (humano vs. IA) | 0,9277 | 0,9047 | 0,9128 | 0,7869 | 0,9047 |

El autor indica que el Macro F1 de 0,6144 en atribución es el segundo más alto entre 14 modelos evaluados (7 transformers ajustados y 7 baselines estadísticos). No se proporcionan en la información disponible los resultados desglosados por clase ni las cifras de los modelos comparados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP32 (278 millones de parámetros), alrededor de 0,55 GB en FP16 y menos de 0,3 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 sobran para este modelo y permiten lotes grandes.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline text-classification), Text Embeddings Inference (tag endpoints_compatible), ONNX Runtime y despliegues propios con PyTorch. No se publican pesos GGUF, por lo que llama.cpp y Ollama no están soportados de forma nativa.
- Latencia y throughput: no disponible en la información proporcionada; con secuencias de 512 tokens y un encoder de 278 millones de parámetros se espera un throughput alto en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mdeberta-v3-base-llm-attribution-tweets | 278 M | 512 tokens | Clasificación 10 clases + binaria en tuits | MIT | Hugging Face |
| microsoft/mdeberta-v3-base | 278 M | 512 tokens | Modelo base multilingüe sin ajuste de atribución | MIT | Hugging Face |
| Detectores estadísticos zero-shot (baselines del estudio) | no aplica | no aplica | Detección binaria sin entrenamiento | variable | según implementación |
| Ghostbuster | no disponible | no disponible | Detección de texto generado | no disponible | investigación |

La información disponible no incluye una comparación numérica directa con alternativas concretas de la misma categoría; el autor solo menciona que su modelo ocupa el segundo puesto de Macro F1 entre 14 sistemas evaluados en su estudio, sin detallar las cifras de los demás.

## Limitaciones y advertencias

- El propio autor advierte que los textos de 20-30 palabras contienen señal estilística limitada y que la detección binaria mejora de forma significativa en pasajes más largos.
- No debe usarse como evidencia única en decisiones de integridad académica, moderación o disciplinarias.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación, especialmente con LLM no representados en las 10 clases.
- El modelo solo se ha entrenado y evaluado en inglés; su uso en otros idiomas no está validado aunque el modelo base sea multilingüe.
- La ventana de 512 tokens trunca textos largos, por lo que no es adecuado para documentos extensos sin un troceado previo.
- Posibles sesgos derivados del corpus de tuits: dominio, temática y distribución de autores concretos pueden no representar otras plataformas o registros.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías y las métricas no han sido verificadas de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vivek-Reddy18/mdeberta-v3-base-llm-attribution-tweets
- Perfil del autor: https://huggingface.co/Vivek-Reddy18
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Paper de DeBERTa-v3: https://arxiv.org/abs/2111.09543
- Paper de DeBERTa: https://arxiv.org/abs/2006.03654
