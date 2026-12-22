# zzzmahesh/BERT-Mini-WSP-Routes-v3-multiform-experimental

## Resumen

BERT-Mini-WSP-Routes-v3-multiform-experimental es un checkpoint de investigación publicado por el usuario zzzmahesh que aplica weight-space programming (edición directa de pesos) sobre el modelo base google/bert_uncased_L-4_H-256_A-4. El objetivo declarado es el enrutamiento de intenciones en ocho clases del conjunto Banking77, evaluado mediante fill-mask sobre una plantilla fija que añade "The topic is [MASK]." a la pregunta.

El checkpoint modifica un único peso feed-forward interno a partir de ejemplos etiquetados y de la respuesta medida de la puntuación, sin hooks de inferencia ni código remoto. Los resultados publicados por el autor son modestos: el modelo editado obtiene 58/320 frente a 47/320 del base sin modificar en la evaluación principal, y 10/320 frente a 3/320 del base cuando se evalúan simultáneamente seis formas de prompt. El propio autor indica que la reparación no alcanzó su objetivo exploratorio.

Se trata, por tanto, de un artefacto de investigación sobre edición de modelos y no de un modelo listo para producción. Su relevancia es metodológica: documenta cambios de pesos verificables con sumas de comprobación (wsp.json) y demuestra lo difícil que resulta transferir una edición de pesos a variantes de prompt no vistas durante el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, uncased, L-4 H-256 A-4) |
| Parametros totales | 11.201.594 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el base BERT-Mini usa 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precisión original) |
| Idiomas soportados | no disponibles (modelo base uncased en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/bert_uncased_L-4_H-256_A-4, un BERT pequeño de 4 capas, 256 dimensiones de ocultación y 4 cabezas de atención, con 11,2 millones de parámetros. Sobre ese base se aplica una edición de un único peso feed-forward interno mediante weight-space programming: se usan ejemplos etiquetados de Banking77 y la respuesta medida de la puntuación para calcular el cambio de peso. El autor documenta los cambios y las sumas de comprobación de tensores en wsp.json, y afirma que el modelo guardado reproduce las 320 predicciones de opción fija registradas tras recargarlo.

No se indica número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO; el procedimiento es una edición supervisada de pesos, no un reentrenamiento. La evaluación se realiza en modo evaluación y precisión original, sin hooks adicionales. El autor señala que se emplearon tres plantillas de soporte y que, al evaluar simultáneamente seis formas de prompt, el base, una edición anterior y esta versión obtuvieron 3, 47 y 10 aciertos de 320 respectivamente.

## Capacidades

- Relleno de máscara (fill-mask) sobre texto en inglés no case-sensitive.
- Clasificación de intención restringida a ocho etiquetas de Banking77 mediante comparación de logits en la posición [MASK] para las palabras apple, cancel, pin, country, phone, close, identity y visa, que corresponden a los índices de etiqueta [2, 8, 21, 24, 42, 55, 69, 73].
- Edición de pesos documentada y verificable (weight-space programming) con sumas de comprobación.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo thinking.
- Capacidad multilingüe no disponible (modelo base en inglés).

## Casos de uso

- Investigación en edición de pesos: usar el checkpoint como caso de estudio reproducible para medir cómo un cambio en un peso feed-forward afecta a las predicciones de fill-mask y comparar con el base sin modificar.
- Evaluación de robustez a variantes de prompt: el autor compara seis formas de prompt, por lo que el modelo sirve para estudiar la transferencia de ediciones de pesos entre plantillas distintas.
- Enrutamiento de intenciones en prototipos de bajo coste: con 11,2 millones de parámetros y una ventana de contexto corta, puede ejecutarse en CPU para clasificar preguntas de atención al cliente en ocho categorías dentro de un entorno de laboratorio.
- Verificación de integridad de checkpoints: el archivo wsp.json y las sumas de comprobación permiten auditar que los pesos cargados coinciden con los publicados.
- Línea base para experimentos de model editing: sirve como referencia negativa o positiva frente a métodos como ROME, MEMIT o fine-tuning completo en tareas de clasificación restringida.
- Docencia y divulgación: ejemplo práctico de cómo una edición puntual de pesos puede mejorar una métrica local (47/320 a 58/320) sin generalizar a todas las variantes de entrada.

## Benchmarks y rendimiento

| Evaluación | Base sin modificar | Edición anterior | Esta versión |
|---|---|---|---|
| Evaluación principal (320 ejemplos) | 47/320 | no disponible | 58/320 |
| Prompt original (320 ejemplos) | no disponible | 271/320 | no disponible |
| Seis formas de prompt simultáneas (320) | 3/320 | 47/320 | 10/320 |
| Clasificador de caracteres (referencia) | no disponible | no disponible | 301/320 |
| KL media (nats) | no disponible | no disponible | 0,00055 |
| Cambio del ganador en vocabulario completo (96 prompts) | no disponible | no disponible | 2/96 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones locales del autor bajo reglas de puntuación declaradas y con preguntas reutilizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en precisión original (11,2 millones de parámetros, aproximadamente 45 MB en fp32).
- GPU recomendadas: cualquier GPU consumer, incluso integradas; también es viable en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, etc.) y en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: transformers (AutoModelForMaskedLM), endpoints compatibles según los tags del Hub; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BERT-Mini-WSP-Routes-v3-multiform-experimental | 11,2 M | no disponible | fill-mask / enrutamiento restringido | Apache 2.0 | Hugging Face |
| google/bert_uncased_L-4_H-256_A-4 | 11,2 M | 512 tokens | fill-mask general | Apache 2.0 | Hugging Face |
| DistilBERT base uncased | 66 M | 512 tokens | fill-mask / clasificación | Apache 2.0 | Hugging Face |
| MiniLM-L6-H384 | 22,7 M | 512 tokens | fill-mask / embeddings | MIT | Hugging Face |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada. El checkpoint editado solo publica métricas sobre su tarea restringida de ocho clases de Banking77, no sobre benchmarks generales.

## Limitaciones y advertencias

- El propio autor declara que la reparación falló su objetivo exploratorio: 10/320 en seis formas de prompt frente a 47/320 de la edición anterior.
- Las preguntas de evaluación fueron reutilizadas, por lo que las métricas no reflejan generalización a datos nuevos.
- El modelo solo compara logits de ocho palabras concretas; cualquier uso fuera de ese conjunto de etiquetas no está soportado.
- El modelo base es uncased y en inglés; el comportamiento en otros idiomas no está documentado.
- Riesgo de alucinación y sesgos del base BERT-Mini no evaluados en la model card.
- La edición de pesos puede degradar capacidades generales del modelo base; el autor recomienda conservar el checkpoint original para rollback.
- No se recomienda su uso en producción ni para decisiones sobre clientes; la model card indica explícitamente que no se automatizan decisiones de clientes.
- La modificación es independiente y no implica respaldo de los autores originales de BERT.
- Los datos de Banking77 se adaptaron desde PolyAI bajo CC BY 4.0 con filtrado de clases, eliminación de duplicados y selección de subconjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/BERT-Mini-WSP-Routes-v3-multiform-experimental
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4/tree/387825ce42dbb39b87911cdf8e383ee3b25184f8
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Licencia Apache 2.0: https://huggingface.co/zzzmahesh/BERT-Mini-WSP-Routes-v3-multiform-experimental/blob/main/LICENSE
- Archivo de cambios y sumas de comprobación: https://huggingface.co/zzzmahesh/BERT-Mini-WSP-Routes-v3-multiform-experimental/blob/main/wsp.json
