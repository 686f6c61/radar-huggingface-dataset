# solitude6060/mmqa-qwen3.5-9b-zh-tw-lora

## Resumen

El modelo `solitude6060/mmqa-qwen3.5-9b-zh-tw-lora` es un adaptador LoRA de rango 16 entrenado sobre el checkpoint base Qwen/Qwen3.5-9B. Su propósito es responder preguntas en chino tradicional a partir de un documento de Wikipedia suministrado por el usuario, ya sea usando únicamente el texto, únicamente la imagen o ambos. El adaptador fue desarrollado por el usuario de Hugging Face solitude6060 y publicado el 14 de diciembre de 2026.

El problema que resuelve es el de question answering anclado a documento (document-grounded QA) con abstención explícita: cuando la respuesta no figura en el material proporcionado, el modelo debe rechazar responder en lugar de recurrir a conocimiento paramétrico. Esta capacidad de rechazo es relevante en producción porque reduce el riesgo de alucinación en sistemas de recuperación aumentada (RAG) sobre corpus enciclopédicos.

Técnicamente se trata de un adaptador PEFT (QLoRA, rango 16, alpha 32) sobre un modelo multimodal de 9.000 millones de parámetros con entrada image-text-to-text. El adaptador pesa aproximadamente 0,2 GB y se distribuye en formato safetensors. La selección del checkpoint se hizo por pérdida mínima de desarrollo en el paso 1095 de optimizador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer multimodal Qwen3.5-9B |
| Parámetros totales | 9.000 millones (modelo base); adaptador de rango 16 sobre proyecciones de lenguaje |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de presupuesto de entrada en entrenamiento; contexto nativo del base no disponible |
| Tipos de cuantización | Base en 4-bit NormalFloat con doble cuantización (entrenamiento); adaptador en safetensors BF16 |
| Idiomas soportados | Chino tradicional (zh); prompt de sistema en chino tradicional |
| Licencia | CC-BY-SA-4.0 (adaptador); Apache-2.0 (modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un modelo multimodal que acepta entradas de imagen y texto y produce texto. El adaptador es de rango 16 con alpha 32, dropout 0, e incide sobre las proyecciones de lenguaje listadas en `adapter_config.json` (no se detalla la lista exacta en la información disponible). El entrenamiento usó QLoRA: pesos base en 4-bit NormalFloat con doble cuantización, cómputo en BF16, carga con Unsloth y Transformers Trainer.

Los datos de ajuste son 8.752 filas del split oficial de entrenamiento del dataset `ysh1257/multimodal-ir-zh-tw-qa`; 989 filas de 178 documentos apartados forman el conjunto de desarrollo (split a nivel de documento, semilla 42). Se realizaron 2 épocas y 2.188 actualizaciones de optimizador, con 8 ejemplos por actualización por acumulación de gradiente, tasa de aprendizaje pico de 1e-4, calentamiento lineal de 219 pasos y decaimiento coseno. La pérdida se calcula solo sobre tokens de respuesta y fin de turno. Las imágenes se redimensionan a un máximo de 280 tokens visuales y el presupuesto de contexto de entrada es de 4.096 tokens. Todo el entrenamiento se ejecutó en una única NVIDIA RTX 4090. El modo de razonamiento (etiquetas think) se desactivó en la plantilla de chat.

## Capacidades

- Question answering en chino tradicional anclado a un documento de texto suministrado.
- Question answering sobre la imagen del documento (preguntas image-only).
- Question answering combinando texto e imagen del mismo documento.
- Abstención explícita ante preguntas no respondibles: el modelo emite una frase de rechazo del tipo «提供的資料沒有提到……» y describe qué información falta.
- Generación de respuestas cortas y largas (hasta 512 tokens nuevos en evaluación).
- Procesamiento multimodal de entrada (imagen + texto) heredado del modelo base.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documenta capacidad multilingüe más allá del chino tradicional.

## Casos de uso

- Atención al cliente sobre base enciclopédica: el adaptador responde consultas en chino tradicional citando solo el documento recuperado, con abstención cuando el artículo no cubre la pregunta, lo que encaja en un pipeline RAG con recuperador previo.
- Verificación de respuestas en sistemas de FAQ: dado un artículo y una pregunta del usuario, el modelo genera una respuesta corta y, si no hay evidencia, rechaza, lo que permite marcar casos para revisión humana.
- Extracción de respuestas desde imágenes de documentos: preguntas sobre figuras, tablas o capturas de un artículo de Wikipedia usando la entrada de imagen del modelo.
- Asistencia a la edición de Wikipedia en chino tradicional: comprobación de si un artículo contiene la información necesaria para responder una consulta concreta antes de publicar una respuesta.
- Evaluación de recuperadores en RAG: el adaptador sirve como generador de referencia para medir si el documento recuperado basta para responder, comparando la tasa de rechazo frente a la de acierto.
- Moderación de contenido generado: al estar entrenado para no usar conocimiento externo, puede usarse como filtro que detecta respuestas no sustentadas por la fuente en un corpus controlado.
- Docencia y divulgación: responder preguntas sobre un artículo concreto garantizando que la respuesta se limita al material entregado, útil en entornos donde se exige trazabilidad de la fuente.

## Benchmarks y rendimiento

Resultados publicados por el autor, con el documento gold suministrado, decodificación greedy y máximo de 512 tokens nuevos. Cada fila compara el mismo checkpoint base con el adaptador desactivado y activado.

| Split | Versión | Token F1 | Character F1 | Short-answer token F1 | LLM judge: correcto | LLM judge: incorrecto | Refusal F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Desarrollo (989 preguntas) | base, adaptador off | 0,541 | 0,543 | 0,269 | 0,701 | 0,077 | 0,906 |
| Desarrollo (989 preguntas) | este adaptador | 0,671 | 0,674 | 0,346 | 0,740 | 0,028 | 0,990 |
| Test oficial (734 preguntas) | base, adaptador off | 0,592 | 0,598 | 0,302 | 0,782 | 0,029 | 0,981 |
| Test oficial (734 preguntas) | este adaptador | 0,726 | 0,733 | 0,343 | 0,815 | 0,020 | 0,997 |
| Held_out oficial (1.000 preguntas) | base, adaptador off | 0,532 | 0,537 | 0,270 | 0,683 | 0,058 | 0,888 |
| Held_out oficial (1.000 preguntas) | este adaptador | 0,673 | 0,678 | 0,336 | 0,704 | 0,028 | 0,987 |

Métricas: Token F1 con segmentación mixta tipo CMRC 2018 (cada carácter Han es un token, cada secuencia latina o de dígitos es un token); Character F1 por solapamiento de caracteres; Short-answer token F1 contra el campo `answer_short` (excluye preguntas no respondibles); Refusal F1 sobre la decisión de rechazo en preguntas no respondibles.

## Requisitos de hardware

- El adaptador en sí ocupa unos 0,2 GB en safetensors; el grueso del requisito corresponde al modelo base de 9.000 millones de parámetros.
- Inferencia en BF16 del base: aproximadamente 18 GB de VRAM solo para pesos, más caché KV y activaciones; en la práctica se recomienda 24 GB o más.
- Inferencia en 4-bit (NF4, como en entrenamiento): aproximadamente 6-7 GB para pesos, viable en GPUs consumer de 12-16 GB.
- GPU recomendadas: RTX 4090 (24 GB) para BF16 o 4-bit con margen; A100 40/80 GB y H100 para mayor throughput y lotes grandes.
- Cabe en GPUs consumer: sí, en RTX 4090 en BF16 y en GPUs de 12-16 GB con cuantización 4-bit.
- Despliegue: el adaptador es PEFT y se carga con `PeftModel` sobre Transformers; para servir en producción conviene fusionar el adaptador con el base y exportar a vLLM o TGI. llama.cpp y Ollama requieren convertir previamente el adaptador a GGUF y fusionarlo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| solitude6060/mmqa-qwen3.5-9b-zh-tw-lora | 9.000 M (base) + LoRA r16 | 4.096 en entrenamiento | Adaptador QA multimodal zh-tw | CC-BY-SA-4.0 (adaptador) | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9.000 M | no disponible | Modelo multimodal image-text-to-text | Apache-2.0 | Hugging Face |
| Alternativas comparables de QA zh-tw | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye otros adaptadores o modelos de QA en chino tradicional comparables; la única comparación directa disponible es contra el propio modelo base, cuyos resultados figuran en la tabla de benchmarks.

## Limitaciones y advertencias

- Todas las métricas se obtuvieron con el documento gold suministrado; no se evaluó el rendimiento sobre documentos recuperados por un buscador, por lo que el comportamiento en un RAG real puede degradarse.
- Un solo seed de entrenamiento y sin intervalos de confianza; la robustez estadística de las diferencias no está cuantificada.
- Las preguntas y respuestas de referencia fueron generadas y filtradas por modelos de lenguaje sobre documentos de Wikipedia; las métricas miden acuerdo con esas referencias, no corrección factual absoluta.
- El adaptador está especializado en chino tradicional y en el formato de prompt de entrenamiento (mensaje de sistema más bloque de texto con título, cuerpo y pregunta); desviarse de ese formato puede degradar la calidad.
- El modo de razonamiento (etiquetas think) se desactivó durante el entrenamiento; activarlo en inferencia no fue evaluado.
- El entrenamiento cargó el base en 4-bit NF4; la carga en BF16 no se evaluó por separado, por lo que puede haber diferencias de comportamiento.
- Licencia CC-BY-SA-4.0 en el adaptador: impone compartir bajo la misma licencia las obras derivadas y requiere atribución; el texto e imágenes de Wikipedia del dataset tienen sus propios términos de atribución.
- Riesgo de alucinación residual: aunque el Refusal F1 es alto (0,987-0,997), el LLM judge marca entre un 2,0 % y un 2,8 % de respuestas incorrectas en los splits evaluados.
- El tamaño del repo (0,2 GB) corresponde solo al adaptador; el despliegue requiere descargar aparte el modelo base.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/solitude6060/mmqa-qwen3.5-9b-zh-tw-lora
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Dataset de entrenamiento: https://huggingface.co/datasets/ysh1257/multimodal-ir-zh-tw-qa/tree/37dc3a69f2daab2f2b2fecebf5a9f97080f7ba5a
- Repositorio PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
