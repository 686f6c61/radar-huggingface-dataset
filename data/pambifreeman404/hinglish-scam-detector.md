# pambifreeman404/hinglish-scam-detector

## Resumen

Hinglish scam detector es un modelo de clasificación de texto obtenido mediante fine-tuning de HingBERT (l3cube-pune/hing-bert) sobre el conjunto de datos sidzzz07/scamshield-dataset. Lo desarrolla el usuario pambifreeman404 y su tarea consiste en etiquetar mensajes cortos de estilo SMS, escritos en inglés o en hinglish con alfabeto latino, como "no deseados" (estafa o spam promocional) o "legítimos". Se trata de una demo de investigación, no de un producto de seguridad.

El modelo parte de una arquitectura BERT con 109.483.778 parámetros totales y un repositorio de 0,4 GB en formato safetensors, lo que lo sitúa en la categoría de modelos encoder pequeños aptos para inferencia de baja latencia. Su relevancia radica en abordar el texto code-mixed hindi-inglés, un escenario poco cubierto por los clasificadores de spam convencionales, que suelen asumir texto monolingüe en inglés.

La model card es explícita sobre las limitaciones: los datos públicos de hinglish son en gran medida sintéticos o generados por plantillas, el conjunto de evaluación "gold" está asistido por un LLM y el rendimiento en casos humanos difíciles cae de forma notable. Por tanto, debe evaluarse como un punto de partida metodológico más que como un filtro listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base: HingBERT) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantizacion no documentada por el autor) |
| Idiomas soportados | inglés (en) e hindi en alfabeto latino o hinglish (hi) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT fine-tuneado para clasificación binaria de secuencias. Se inicializa desde HingBERT, el modelo BERT preentrenado sobre el corpus code-mixed L3Cube-HingCorpus (Nayak y Joshi, 2022). La cabeza de clasificación produce una etiqueta binaria donde 1 corresponde a estafa o promoción y 0 a mensaje legítimo. Antes de la inferencia se aplica un normalizador simple que deshace letras espaciadas, patrones del tipo `a_b_c` y leetspeak.

El entrenamiento combina mensajes en inglés y hinglish de conjuntos públicos de spam SMS recopilados en sidzzz07/scamshield-dataset, con las filas de hinglish mayoritariamente sintéticas o generadas por plantillas (la fuente de plantillas se limitó a 3 mensajes por frase subyacente). Se añadieron 222 ejemplos dirigidos escritos con un LLM y repetidos 5 veces, cubriendo alertas legítimas con enlaces, avisos de estafa y enlaces señuelo. La partición mantiene juntos los grupos de casi duplicados para evitar fuga de información entre entrenamiento y evaluación. No se documenta el uso de RLHF ni DPO, algo esperable en un encoder de clasificación.

## Capacidades

- Clasificación binaria de mensajes cortos estilo SMS en inglés y hinglish: no deseado (estafa o spam promocional) frente a legítimo.
- Normalización previa de texto ofuscado: letras espaciadas, separadores con guion bajo y leetspeak.
- Manejo de texto code-mixed hindi-inglés en alfabeto latino, que es el núcleo del modelo base HingBERT.
- Inferencia de baja latencia por su tamaño de encoder (unos 109 millones de parámetros).
- Compatibilidad con Text Embeddings Inference y endpoints de Hugging Face, según las etiquetas del repositorio.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento; es un clasificador puro.
- No distingue entre promoción y estafa: ambas se agrupan en la clase positiva.

## Casos de uso

- Filtrado previo en un pipeline de moderación de SMS: el modelo puede actuar como primera etapa de triaje sobre mensajes entrantes y derivar los positivos a revisión humana, aprovechando su baja latencia y su capacidad para texto hinglish.
- Investigación sobre detección de spam code-mixed: sirve como línea base reproducible para comparar con clasificadores multilingües o modelos generativos en tareas de spam en hinglish.
- Etiquetado asistido de corpus: puede preanotar grandes volúmenes de mensajes SMS en inglés e hinglish para que anotadores humanos corrijan, reduciendo el coste de construcción de datasets.
- Análisis de campañas de smishing en estudios académicos: permite medir la prevalencia de mensajes sospechosos en un corpus histórico, siempre con validación manual de los resultados.
- Demo educativa de fine-tuning de BERT sobre datos code-mixed: ilustra el flujo completo de normalización, entrenamiento con grupos de casi duplicados y evaluación con conjuntos difíciles.
- Prototipado de asistentes de seguridad para el usuario final: podría integrarse en una aplicación que advierta al usuario, nunca que bloquee automáticamente, dado el elevado índice de falsos positivos en mensajes legítimos que parecen oficiales.

## Benchmarks y rendimiento

Los datos de la model card corresponden al modelo con semilla 42 y normalización aplicada. La etiqueta positiva es 1 (no deseado).

| Conjunto | Mensajes | Recall | Tasa de falsa alarma | Exactitud balanceada |
|---|---|---|---|---|
| Test público (familias de plantilla limitadas) | no disponible | 0,971 | 0,052 | 0,960 |
| Gold v1 (asistido por LLM, deliberadamente difícil) | 326 | 0,814 | 0,161 | 0,827 |
| dev_hard (60 casos difíciles escritos por humanos) | 60 | 0,875 | 0,556 | 0,660 |

Promediado sobre 3 semillas, la exactitud balanceada fue de aproximadamente 0,82 en gold y 0,63 en dev_hard. Los intervalos de confianza en gold son de aproximadamente ±0,05; dev_hard solo contiene 60 mensajes, por lo que debe interpretarse como indicativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 109 millones de parámetros, y en torno a 0,3-0,5 GB con cuantización a int8; no hay cifras oficiales del autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU para lotes pequeños.
- Cabe holgadamente en GPU consumer e incluso en entornos sin GPU para volúmenes moderados.
- Opciones de despliegue: transformers con pipeline de text-classification, Text Embeddings Inference (etiqueta del repositorio), ONNX Runtime o TorchScript para optimización; vLLM y llama.cpp no están orientados a encoders de clasificación de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por mensaje en GPU y throughput alto en batching.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hinglish-scam-detector | 109,5 M | no disponible | Clasificación binaria spam/legítimo en hinglish | CC BY 4.0 | Hugging Face |
| l3cube-pune/hing-bert | no disponible | no disponible | Encoder base preentrenado en hinglish | CC BY 4.0 | Hugging Face |
| BERT multilingüe (bert-base-multilingual-cased) | 178 M | 512 tokens | Encoder multilingüe genérico, requiere fine-tuning para spam | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Los mensajes legítimos que parecen oficiales (alertas bancarias, enlaces, recordatorios urgentes) se marcan con frecuencia como no deseados: en el conjunto de casos difíciles escritos por humanos, más de la mitad de los legítimos fueron flaggeados (tasa de falsa alarma del 55,6 %).
- Los datos públicos de hinglish son mayoritariamente sintéticos y el conjunto gold está asistido por un LLM, por lo que el rendimiento real probablemente sea inferior al 0,827 de exactitud balanceada en gold.
- Promoción y estafa comparten una única clase; el modelo no las distingue.
- No maneja caracteres Unicode de aspecto similar, caracteres ocultos ni texto incrustado en imágenes.
- El conjunto de entrenamiento contiene mensajes mal etiquetados (citas reenviadas, saludos marcados como spam).
- La licencia CC BY 4.0 cubre los pesos, pero el dataset ScamShield redistribuye fuentes upstream (por ejemplo, UCI SMS Spam Collection y un dataset público de smishing) cuyos términos no aparecen listados; conviene revisarlos antes de reutilizar los datos de entrenamiento.
- El autor declara explícitamente que no es un producto de seguridad y que no debe usarse para bloquear mensajes automáticamente ni para decisiones legales o de seguridad.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea con alta confianza; no se documenta calibración de probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pambifreeman404/hinglish-scam-detector
- Modelo base HingBERT: https://huggingface.co/l3cube-pune/hing-bert
- Dataset de entrenamiento: https://huggingface.co/datasets/sidzzz07/scamshield-dataset
- Paper de HingBERT y L3Cube-HingCorpus: https://aclanthology.org/2022.wildre-1.2
- Código de normalización: el autor referencia un enlace a src/normalize.py en su repositorio de GitHub, pero la URL no está disponible en la información proporcionada.
