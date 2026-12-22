# zzzmahesh/BERT-Tiny-WSP-Routes-v3-multiform

## Resumen

BERT-Tiny-WSP-Routes-v3-multiform es un checkpoint de investigación derivado de `google/bert_uncased_L-2_H-128_A-2` (BERT-Tiny), publicado por el usuario zzzmahesh. Se trata de un modelo encoder enmascarado de 4.416.698 parámetros orientado a la tarea de clasificación de intenciones en ocho clases del conjunto Banking77, mediante la comparación de logits en una posición `[MASK]` añadida al final de la pregunta.

La particularidad del modelo es que no se ha reentrenado de forma convencional: se ha editado un único peso interno de la capa feed-forward mediante weight-space programming, usando ejemplos etiquetados de soporte y una respuesta de puntuación medida. El autor documenta las modificaciones y checksums en `wsp.json`, y el modelo se carga con Transformers estándar en precisión original y modo evaluación, sin hooks ni código remoto.

Es relevante como ejemplo reproducible de edición de pesos en modelos pequeños: el autor reporta mejoras locales en las métricas de routing (de 87/320 a 120/320 en la evaluación principal, y de 37 a 51 sobre 320 en las seis formas de prompt simultáneas), aunque con alcance estrictamente de investigación y sin garantías de generalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, uncased, 2 capas, hidden 128) |
| Parametros totales | 4.416.698 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por BERT-Tiny base, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo base uncased en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/bert_uncased_L-2_H-128_A-2`, un BERT-Tiny con 2 capas de encoder, dimensión oculta de 128 y atención con 2 cabezas, diseñado para tareas de masked language modeling. Sobre esa base, el autor aplica una edición de un único peso interno de la capa feed-forward, guiada por ejemplos etiquetados de soporte y una medición de la respuesta de puntuación (weight-space programming). No se indica un proceso de preentrenamiento adicional ni de fine-tuning completo; el cambio es localizado y supervisado.

El procedimiento de inferencia previsto consiste en añadir la plantilla ` The topic is [MASK].` al final de la pregunta y comparar únicamente los logits en la posición enmascarada para ocho palabras en un orden fijo (`apple`, `cancel`, `pin`, `country`, `phone`, `close`, `identity`, `visa`), que corresponden a los índices de etiqueta de Banking77 `[2, 8, 21, 24, 42, 55, 69, 73]`. El autor verifica que el modelo guardado reproduce las 320 predicciones de opción fija registradas tras recargarlo.

## Capacidades

- Clasificación de intenciones en ocho clases del conjunto Banking77 mediante comparación de logits en una posición `[MASK]`.
- Rellenado de máscaras (pipeline `fill-mask`) con vocabulario completo de BERT-Tiny.
- Evaluación con múltiples plantillas de prompt (el autor reporta tres plantillas de soporte y seis formas de prompt).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el modelo base es uncased en inglés.
- No dispone de modo de pensamiento, visión ni audio.

## Casos de uso

- Enrutado de intenciones en prototipos de atención al cliente: el modelo permite asignar una consulta bancaria a una de ocho categorías comparando los logits de ocho palabras candidatas en la posición `[MASK]`, con un coste de inferencia muy bajo por su tamaño.
- Investigación en edición de pesos: sirve como caso reproducible de weight-space programming sobre un modelo pequeño, con checksums y cambios documentados en `wsp.json` para validar metodologías de edición.
- Evaluación de robustez a plantillas: el autor compara seis formas de prompt, por lo que el checkpoint es útil para estudiar la sensibilidad de clasificadores enmascarados a variaciones de plantilla.
- Prototipado en entornos con recursos mínimos: con 4,4 millones de parámetros, puede ejecutarse en CPU y en GPUs de gama baja para pruebas rápidas de clasificación.
- Docencia y experimentación con Transformers: el ejemplo de carga y comparación de logits en la model card sirve como plantilla didáctica de uso de `AutoModelForMaskedLM`.
- Línea base en estudios comparativos: el autor lo compara con un clasificador de caracteres (301/320), por lo que puede usarse como referencia de un enfoque de MLM frente a clasificadores clásicos.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Routing ocho clases, encoder sin editar | 87/320 |
| Routing ocho clases, versión editada (release) | 120/320 |
| Cambio del ganador de vocabulario completo en prompts no relacionados | 5/96 |
| KL media | 0,00556 nats |
| Seis formas de prompt simultáneas: base / edición anterior / release | 37 / 46 / 51 sobre 320 |
| Edición anterior en el prompt original | 239/320 |
| Clasificador de caracteres (referencia del autor) | 301/320 |

Los datos provienen de mediciones locales de investigación bajo las reglas de puntuación descritas por el autor; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (4,4 millones de parámetros); cabe holgadamente en CPU.
- GPU recomendadas: cualquier GPU consumer moderna o incluso integrada; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX, RTX, Apple Silicon, etc.).
- Opciones de despliegue: Transformers con `AutoModelForMaskedLM` y `AutoTokenizer`; compatible con endpoints del Hub (`endpoints_compatible`). No se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BERT-Tiny-WSP-Routes-v3-multiform | 4.416.698 | no disponible | 120/320 en routing de ocho clases (medición local) | Apache 2.0 | Hugging Face |
| google/bert_uncased_L-2_H-128_A-2 | ~4,4 M | no disponible | 87/320 en la misma evaluación del autor | Apache 2.0 | Hugging Face |
| Clasificador de caracteres (referencia del autor) | no disponible | no disponible | 301/320 en la misma evaluación | no disponible | no disponible |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los resultados son mediciones locales de investigación bajo reglas de puntuación específicas; no establecen capacidad general de codificación, fiabilidad financiera ni preservación en otras cargas de trabajo.
- El modelo está especializado en ocho clases de Banking77 y en una plantilla concreta (` The topic is [MASK].`); su uso fuera de ese esquema no está validado.
- El autor advierte de que las preguntas utilizadas se reutilizaron y que el cambio de ganador en vocabulario completo afectó a 5/96 prompts no relacionados, lo que sugiere posible interferencia en el resto del vocabulario.
- Riesgo de alucinación y sesgos: no documentados; al ser un modelo de 4,4 M de parámetros, la fiabilidad fuera del dominio es limitada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor indica que la modificación independiente no implica respaldo de los autores originales.
- Los ejemplos de Banking77 se adaptaron de PolyAI Banking77 (CC BY 4.0) con filtrado de clases, eliminación de duplicados, selección de subconjunto y etiquetas cortas; no se automatizan decisiones sobre clientes.
- Se recomienda conservar el checkpoint original para rollback y probar con entradas propias antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/BERT-Tiny-WSP-Routes-v3-multiform
- Modelo base: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2
- Revisión del modelo base citada: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2/tree/30b0a37ccaaa32f332884b96992754e246e48c5f
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Documento de cambios y checksums: `wsp.json` (incluido en el repositorio del modelo)
