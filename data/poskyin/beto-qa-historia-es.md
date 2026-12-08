# poskyin/beto-qa-historia-es

## Resumen

BETO ajustado para preguntas de historia es un modelo de question answering extractiva en español, desarrollado por Gabriel Tarcaya Moreno (usuario de Hugging Face `poskyin`) como proyecto final de la microcredencial «Más allá de ChatGPT: crea, ajusta y entrena tus propios modelos de lenguaje» de la UC3M (2026). Se trata de un fine-tuning completo de BETO (`dccuchile/bert-base-spanish-wwm-cased`), un encoder BERT-base de aproximadamente 109 millones de parámetros, sobre el conjunto SQAC de preguntas y respuestas en español.

El modelo resuelve una tarea muy concreta: dado un texto y una pregunta, devuelve el fragmento literal del texto que contiene la respuesta. No genera texto libre, por lo que no puede inventar datos: toda respuesta es un subcadena exacta del contexto de entrada. Esta restricción lo hace especialmente adecuado para localizar fechas, nombres, lugares y cifras en documentos históricos, apuntes o artículos, donde la trazabilidad de la respuesta es crítica.

Su relevancia actual radica en que ofrece una alternativa ligera (0,4 GB en fp32, ~4 veces menos en ONNX int8) y determinista frente a los LLM generativos para tareas de extracción de información en español. Con 46 descargas y sin likes, es un modelo de nicho, académico y de propósito muy acotado, pero con métricas publicadas sólidas en su dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con cabeza lineal de question answering (predicción de token de inicio y fin) |
| Parametros totales | 109.261.826 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens por ventana, con stride de 128 para contextos largos |
| Tipos de cuantizacion | fp32 (original); ONNX int8 disponible en `poskyin/beto-qa-historia-es-onnx-int8` |
| Idiomas soportados | español (es) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors; ONNX int8 en el repo cuantizado |

## Arquitectura y entrenamiento

El modelo es un BERT-base (atención bidireccional, 12 capas, 768 dimensiones ocultas) sobre el que se añade una cabeza lineal que predice dos logits por token: probabilidad de ser inicio de respuesta y probabilidad de ser fin. Es un ajuste completo de todos los pesos (full fine-tuning), no un adaptador ni LoRA. El preprocesado concatena pregunta y contexto en una única secuencia, con ventanas de 384 tokens y solapamiento de 128 para contextos que exceden la ventana.

El entrenamiento se realizó sobre la totalidad del conjunto de entrenamiento de SQAC (15.036 preguntas), en su versión `avacaondata/sqac_fixed`. Los hiperparámetros fueron: learning rate 3e-5, batch 16, 2 épocas, weight decay 0,01, warmup del 10 %, precisión fp16 y semilla 42. Se ejecutó en una única GPU NVIDIA Tesla T4 (Google Colab) durante 12,6 minutos. No se menciona RLHF, DPO ni ninguna innovación arquitectónica adicional; es un fine-tuning estándar de QA extractiva.

## Capacidades

- Question answering extractiva: localiza el fragmento literal del contexto que responde a una pregunta.
- Extracción de entidades y datos concretos: fechas, personas, lugares y cifras en textos en español.
- Manejo de contextos largos mediante ventanas de 384 tokens con solapamiento de 128.
- No genera texto libre: la respuesta siempre es una subcadena del contexto de entrada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No tiene modo thinking, visión ni audio.
- Capacidad multilingüe limitada al español.

## Casos de uso

- Apoyo a la lectura de textos históricos: el usuario pega un artículo o apunte y formula preguntas concretas («¿En qué año…?», «¿Quién firmó…?»); el modelo devuelve el fragmento exacto, lo que permite verificar la respuesta en el propio texto.
- Búsqueda en apuntes y documentación interna: integrado en un buscador sobre corpus de historia, extrae la respuesta literal de cada párrafo candidato y la presenta con su contexto, reduciendo el riesgo de alucinación frente a un LLM generativo.
- Extracción estructurada de datos históricos: en pipelines de digitalización de archivos, se usa para localizar fechas y nombres en párrafos de transcripciones y alimentar bases de datos, con revisión humana posterior.
- Enriquecimiento de artículos de Wikipedia o Wikinoticias: al estar entrenado sobre SQAC (cuyos contextos provienen de esas fuentes), encaja de forma natural en tareas de anotación y control de calidad de contenidos enciclopédicos.
- Despliegue en CPU y entornos con recursos limitados: la versión ONNX int8 (unas 4 veces más pequeña) permite ejecutarlo en portátiles o servidores sin GPU, con latencia baja para una sola consulta.
- Filtro de candidatos en sistemas RAG: dado un conjunto de fragmentos recuperados, el modelo señala si alguno contiene la respuesta y cuál es el span exacto, actuando como verificador extractivo antes de pasar la respuesta a un generador.
- Docencia y experimentación: por su tamaño reducido y su entrenamiento en 12,6 minutos en una T4, sirve como caso práctico reproducible de fine-tuning de QA en español.

## Benchmarks y rendimiento

| Modelo | Conjunto | EM | F1 | n |
|---|---|---|---|---|
| Este modelo (todo SQAC) | SQAC test (todo) | 63,5 | 79,3 | 1.910 |
| Este modelo (todo SQAC) | SQAC test (historia) | 59,0 | 79,7 | 166 |
| Este modelo (todo SQAC) | Historia propia | 75,4 | 90,4 | 114 |
| BETO ajustado con 2.000 ejemplos | SQAC test (todo) | 46,8 | 65,8 | 1.910 |
| BETO ajustado con 2.000 ejemplos | SQAC test (historia) | 47,6 | 67,5 | 166 |
| BETO ajustado con 2.000 ejemplos | Historia propia | 48,4 | 79,4 | 31 |
| Qwen2.5-1.5B-Instruct (prompt, sin ajustar) | SQAC test (todo) | 18,0 | 48,7 | 300 |
| Qwen2.5-1.5B-Instruct (prompt, sin ajustar) | SQAC test (historia) | 21,1 | 49,0 | 166 |
| Qwen2.5-1.5B-Instruct (prompt, sin ajustar) | Historia propia | 36,8 | 68,0 | 114 |

Métricas: Exact Match (EM) y F1 por palabras. El conjunto «Historia propia» consta de 114 preguntas (31 sobre 10 párrafos escritos para el proyecto y 83 sobre la introducción de 25 artículos de historia de Wikipedia en español). No se compara con BETO sin ajustar porque carece de cabeza de QA preentrenada y sus predicciones serían ruido.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB en fp32 para pesos e inferencia básica; menos de 0,2 GB en ONNX int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se hizo en una Tesla T4.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX con 2 GB o más; también funciona en CPU con la versión ONNX int8.
- Opciones de despliegue: `transformers` (carga manual con `AutoModelForQuestionAnswering`), ONNX Runtime para la versión int8, y servidores de inferencia compatibles con modelos tipo BERT (por ejemplo, TorchServe o FastAPI con ONNX). El pipeline `question-answering` de `transformers` ya no existe en la versión 5.x, por lo que la extracción debe implementarse a mano.
- Latencia y throughput: no se han publicado datos concretos; por el tamaño del modelo, se espera latencia de milisegundos por consulta en GPU y de decenas de milisegundos en CPU con ONNX int8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poskyin/beto-qa-historia-es | 109 M | 384 tokens (ventana con stride 128) | QA extractiva en español | CC BY-SA 4.0 | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | 110 M | 512 tokens | Modelo base sin cabeza de QA | CC BY 4.0 | Hugging Face |
| PlanTL-GOB-ES/bsc-beto-sqac | ~110 M | 512 tokens | QA extractiva en español sobre SQAC | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens | LLM generativo multilingüe | Apache 2.0 | Hugging Face |

La comparación directa con BETO sin ajustar no es posible en QA porque su cabeza se inicializa aleatoriamente. Frente a un LLM generativo como Qwen2.5-1.5B-Instruct, este modelo es mucho más pequeño y determinista, pero no puede responder sin contexto ni combinar información de varios párrafos.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre SQAC, hereda los sesgos de sus fuentes (Wikipedia, Wikinoticias y AnCora); no se han documentado evaluaciones específicas de sesgo.
- Riesgo de alucinación: nulo por diseño, ya que la respuesta es siempre una subcadena del contexto; el riesgo es de respuesta incorrecta o span mal delimitado, no de invención.
- Limitaciones de contexto: ventana de 384 tokens con solapamiento de 128; no puede combinar información de varios párrafos ni responder sin texto de apoyo.
- Limitaciones de idioma: solo español.
- Restricciones de licencia: CC BY-SA 4.0, heredada de SQAC; exige atribución y compartir igual. BETO se distribuye con CC BY 4.0. Para uso comercial conviene revisar la compatibilidad de la licencia ShareAlike con el producto.
- Caveats para producción: el modelo no sabe historia, solo busca en el texto recibido; no debe usarse en escenarios donde un error tenga consecuencias; requiere revisión humana en extracción de datos críticos; y la API de `transformers` 5.x obliga a implementar la extracción manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/poskyin/beto-qa-historia-es
- Versión ONNX int8: https://huggingface.co/poskyin/beto-qa-historia-es-onnx-int8
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Dataset SQAC: https://huggingface.co/datasets/PlanTL-GOB-ES/SQAC
- Dataset utilizado: https://huggingface.co/datasets/avacaondata/sqac_fixed
- Cuaderno de entrenamiento: https://colab.research.google.com/drive/1weemr0-JTxjsGIjwNuAQh8E6x7FawDtQ#scrollTo=zZICqYFfnvPI
