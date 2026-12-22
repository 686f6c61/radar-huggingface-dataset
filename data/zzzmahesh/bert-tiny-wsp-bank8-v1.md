# zzzmahesh/BERT-Tiny-WSP-Bank8-v1

## Resumen

BERT-Tiny-WSP-Bank8-v1 es un checkpoint de investigación derivado de google/bert_uncased_L-2_H-128_A-2, un encoder BERT de 2 capas y dimensión oculta 128 con aproximadamente 4,4 millones de parámetros. El autor, zzzmahesh, aplica una técnica de edición de modelos denominada weight-space programming (WSP) para modificar un único peso feed-forward interno y orientar la salida de la máscara hacia ocho etiquetas de intención del dataset Banking77.

El modelo resuelve una tarea concreta de enrutamiento de intenciones bancarias en formato de elección fija: se añade la plantilla "The topic is [MASK]." a la pregunta y se comparan las puntuaciones del token enmascarado para ocho palabras candidatas (start, age, delivery, exchange, lost, pin, return, twice), que se corresponden con las clases activate, age, delivery, exchange, lost, PIN, refund y duplicate charge. El checkpoint se publica como material de investigación sobre edición de pesos, no como un clasificador listo para producción.

Su relevancia es metodológica: documenta de forma reproducible cómo una modificación supervisada de un solo tensor altera el comportamiento del modelo (de 41/320 a 114/320 aciertos en la tarea de elección fija) manteniendo una divergencia KL media de 0,00548 nats respecto al modelo original en el vocabulario completo. El tamaño reducido (repo de 0,0 GB, pesos safetensors) permite inspeccionar y replicar el experimento en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional), 2 capas, dimensión oculta 128, 2 cabezas de atención |
| Parametros totales | 4.416.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-Tiny usa 512 tokens) |
| Tipos de cuantizacion | no disponible (el autor indica cargar en precisión original) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de google/bert_uncased_L-2_H-128_A-2: un encoder BERT de dos capas con dimensión oculta 128 y vocabulario uncased en inglés, con cabeza de masked language modeling (pipeline fill-mask). El checkpoint no se ha reentrenado desde cero; parte de los pesos del modelo base (revisión 30b0a37ccaaa32f332884b96992754e246e48c5f) y aplica una edición supervisada sobre un único peso feed-forward interno.

El procedimiento de edición, documentado en wsp.json junto con las sumas de comprobación de los tensores, utiliza ejemplos etiquetados de Banking77 (adaptados de PolyAI Banking77, CC BY 4.0) y una respuesta de puntuación medida para calcular el cambio de peso. Tras recargar el checkpoint, el autor verificó que se reproducían las 320 predicciones de elección fija registradas. No se mencionan datos de RLHF, DPO ni fases de preentrenamiento adicionales; la evaluación se limita a mediciones locales bajo reglas de puntuación fijas.

## Capacidades

- Relleno de máscara (fill-mask) sobre texto en inglés no case-sensitive, heredado del modelo base BERT-Tiny.
- Enrutamiento de intenciones bancarias en un conjunto cerrado de ocho clases mediante comparación de logits en la posición [MASK] con ocho palabras candidatas.
- Evaluación de edición de pesos: permite comparar el comportamiento del modelo editado frente al original en el mismo prompt.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multimodales.
- No hay soporte multilingüe documentado; el vocabulario del modelo base es inglés uncased.
- No se documentan capacidades de generación libre de texto más allá del relleno de máscara propio de la cabeza MLM.

## Casos de uso

- Investigación en edición de modelos: replicar el experimento de weight-space programming cargando el checkpoint y comparando los logits en la posición [MASK] frente al modelo base google/bert_uncased_L-2_H-128_A-2, usando wsp.json para verificar los tensores modificados.
- Estudio de sensibilidad de clasificadores de intención: analizar cómo un cambio en un solo peso feed-forward desplaza las puntuaciones relativas entre ocho etiquetas candidatas, con la métrica de 41/320 a 114/320 como referencia.
- Prototipado de enrutamiento de tickets bancarios en entornos de laboratorio: usar la plantilla "The topic is [MASK]." y el mapeo de palabras candidatas a clases para clasificar consultas de ejemplo de Banking77, siempre con validación manual posterior.
- Docencia sobre modelos de lenguaje enmascarados: ilustrar el funcionamiento de la cabeza MLM y la comparación de logits en la posición de máscara con un modelo de 4,4 millones de parámetros que cabe en CPU.
- Evaluación de robustez frente al modelo original: medir la divergencia KL en el vocabulario completo (0,00548 nats de media en el experimento del autor) y el cambio de token ganador no restringido (4/96 prompts) para estudiar efectos colaterales de la edición.
- Banco de pruebas para pipelines de transformers: verificar carga en precisión original, modo eval y ausencia de código remoto o hooks adicionales antes de integrar checkpoints editados en flujos de investigación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Aciertos en elección fija (modelo sin editar) | 41/320 |
| Aciertos en elección fija (modelo editado) | 114/320 |
| Cambio del ganador en vocabulario completo | 4/96 prompts |
| Divergencia KL media | 0,00548 nats |
| Coincidencia del token ganador no restringido con la etiqueta verbal | 0/320 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, HumanEval, etc.) en la información disponible. El propio autor advierte que la precisión absoluta en la tarea de elección fija es baja y que las mediciones son locales, bajo reglas de puntuación declaradas, y no establecen capacidad general de programación, fiabilidad financiera ni preservación en otras cargas de trabajo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para 4,4 millones de parámetros; el repo ocupa 0,0 GB según los metadatos del Hub.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente y queda sobredimensionada.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: transformers (AutoModelForMaskedLM y AutoTokenizer), según el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors no es directamente compatible con llama.cpp sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BERT-Tiny-WSP-Bank8-v1 | 4.416.698 | no disponible | Fill-mask con edición WSP para 8 clases de Banking77 | Apache 2.0 | Hugging Face (12 descargas) |
| google/bert_uncased_L-2_H-128_A-2 | 4,4 millones aprox. | 512 tokens (modelo base) | Fill-mask general en inglés | Apache 2.0 | Hugging Face, ampliamente usado |
| DistilBERT base uncased | 66 millones | 512 tokens | Fill-mask y clasificación en inglés | Apache 2.0 | Hugging Face |
| BERT-base uncased | 110 millones | 512 tokens | Fill-mask y clasificación en inglés | Apache 2.0 | Hugging Face |

Frente al modelo base, este checkpoint introduce una modificación supervisada de un peso feed-forward que mejora la tarea de elección fija de 41/320 a 114/320, a costa de una divergencia KL media de 0,00548 nats. DistilBERT y BERT-base son alternativas mucho mayores y de propósito general, sin edición específica para Banking77; no hay datos comparativos de rendimiento entre ellos y este checkpoint en la información disponible.

## Limitaciones y advertencias

- Precisión absoluta baja: 114/320 aciertos en la tarea de elección fija, según el propio autor.
- El token ganador sin restricción de vocabulario no coincide con la etiqueta verbal en 0/320 casos, lo que indica que la señal útil solo aparece al restringir la comparación a las ocho palabras candidatas.
- Las mediciones son locales y bajo reglas de puntuación declaradas; no establecen capacidad general de programación, fiabilidad financiera ni preservación en otras cargas de trabajo.
- Riesgo de alucinación y de comportamiento impredecible fuera de la plantilla y el conjunto de clases documentados; el autor recomienda probar con entradas propias antes de desplegar.
- El modelo base es uncased y de vocabulario inglés; no hay idiomas adicionales documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificación independiente no implica respaldo de los autores originales de BERT-Tiny; los ejemplos de Banking77 provienen de PolyAI bajo CC BY 4.0 y requieren atribución.
- No se automatizan decisiones sobre clientes; el checkpoint es material de investigación, no un clasificador de producción.
- Se recomienda conservar el checkpoint original para poder revertir la edición.
- Cargar en precisión original y modo eval; no se han validado cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/zzzmahesh/BERT-Tiny-WSP-Bank8-v1
- Modelo base: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2/tree/30b0a37ccaaa32f332884b96992754e246e48c5f
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0 (datos de Banking77): https://creativecommons.org/licenses/by/4.0/
- Documentación de la edición (wsp.json): disponible en el repositorio del modelo en Hugging Face
