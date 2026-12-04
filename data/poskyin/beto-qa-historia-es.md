# poskyin/beto-qa-historia-es

## Resumen

BETO ajustado para preguntas de historia es un modelo de question answering extractivo en español, desarrollado por Gabriel Tarcaya Moreno (usuario poskyin) como proyecto final de la microcredencial «Más allá de ChatGPT» de la UC3M. Se trata de un fine-tuning completo de BETO (`dccuchile/bert-base-spanish-wwm-cased`), un transformer encoder de arquitectura BERT-base con unos 109 millones de parámetros, sobre el conjunto SQAC de preguntas y respuestas en español.

El modelo no genera texto: dada una pregunta y un contexto, devuelve el fragmento literal del contexto que contiene la respuesta. Esta restricción elimina estructuralmente la posibilidad de alucinación, ya que toda respuesta es un span extraído del texto de entrada. Es relevante para aplicaciones de búsqueda documental, apoyo a la lectura y localización de datos concretos (fechas, personas, lugares, cifras) en textos históricos, donde la trazabilidad de la respuesta es un requisito.

El ajuste se realizó sobre las 15 036 preguntas del conjunto de entrenamiento de SQAC con una sola GPU T4 y apenas 12,6 minutos de cómputo, lo que demuestra que un modelo pequeño y un dataset moderado pueden superar a LLMs de propósito general de mayor tamaño en tareas extractivas especializadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), atención bidireccional, con cabeza lineal de predicción de inicio y fin de span |
| Parametros totales | 109.261.826 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens por ventana, con stride de 128 para contextos largos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Español (es) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de BETO, un BERT-base entrenado con whole word masking sobre un corpus en español. Sobre el encoder se añade una cabeza de question answering que produce dos logits por token: uno de inicio y otro de fin del span de respuesta. El ajuste fue completo (todos los pesos actualizados), no un entrenamiento de adaptadores.

El entrenamiento se realizó sobre SQAC en su versión `avacaondata/sqac_fixed`, con las 15 036 preguntas del split de entrenamiento. SQAC contiene preguntas escritas por personas sobre párrafos de Wikipedia, Wikinoticias y el corpus AnCora. El preprocesado concatena pregunta y contexto en una sola secuencia, con ventanas de 384 tokens y solapamiento de 128 para contextos largos. Hiperparámetros: learning rate 3e-5, batch de 16, 2 épocas, weight decay 0,01, warmup del 10 %, precisión fp16 y semilla 42. El entrenamiento se ejecutó en una NVIDIA Tesla T4 durante 12,6 minutos. No se aplicó RLHF ni DPO, ya que es un modelo extractivo, no generativo.

## Capacidades

- Question answering extractivo en español: localiza el span literal del contexto que responde a la pregunta.
- Extracción de entidades y datos concretos: fechas, personas, lugares, cifras y eventos históricos.
- Manejo de contextos largos mediante ventanas solapadas de 384 tokens con stride de 128.
- Respuestas con trazabilidad total: al ser un span literal, no puede reformular ni inventar contenido.
- No soporta tool calling ni function calling (no es un modelo generativo).
- No soporta razonamiento multi-paso ni agentes: no combina información de varios párrafos.
- Capacidad multilingüe limitada al español.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda documental en archivos históricos: dado un corpus de textos digitalizados y una pregunta del usuario, el modelo devuelve el fragmento exacto que contiene la respuesta, lo que permite citar la fuente con precisión y verificar el resultado.
- Apoyo a la lectura de apuntes y manuales: un estudiante formula una pregunta sobre un texto y obtiene el pasaje relevante resaltado, sin riesgo de respuestas inventadas.
- Extracción de datos estructurados desde prosa: localizar fechas, nombres de personajes o cifras en artículos de Wikipedia o Wikinoticias para alimentar una base de datos o un índice.
- Asistente de consulta en portales de patrimonio cultural: responder preguntas sobre monumentos, dinastías o batallas a partir de las fichas descriptivas del portal, citando el texto original.
- Generación de preguntas y respuestas para materiales educativos: verificar que un pasaje contiene efectivamente la respuesta a una pregunta de examen antes de publicarla.
- Filtrado y anotación de datasets de QA: usar el modelo para preanotar spans de respuesta en corpus nuevos y reducir el trabajo manual de anotadores humanos.
- Componente de un pipeline RAG con verificación: combinar un recuperador de documentos con este extractor para producir respuestas ancladas al texto recuperado, sin generación libre.

## Benchmarks y rendimiento

| Modelo | Conjunto | EM | F1 | n |
|---|---|---|---|---|
| Este modelo (todo SQAC) | SQAC test (todo) | 63,5 | 79,3 | 1.910 |
| Este modelo (todo SQAC) | SQAC test (historia) | 59,0 | 79,7 | 166 |
| Este modelo (todo SQAC) | Historia propia | 74,2 | 89,6 | 31 |
| BETO ajustado con 2.000 ejemplos | SQAC test (todo) | 46,8 | 65,8 | 1.910 |
| BETO ajustado con 2.000 ejemplos | SQAC test (historia) | 47,6 | 67,5 | 166 |
| BETO ajustado con 2.000 ejemplos | Historia propia | 48,4 | 79,4 | 31 |
| Qwen2.5-1.5B-Instruct (prompt, sin ajustar) | SQAC test (todo) | 18,0 | 48,7 | 300 (muestra) |
| Qwen2.5-1.5B-Instruct (prompt, sin ajustar) | SQAC test (historia) | 21,1 | 49,0 | 166 |
| Qwen2.5-1.5B-Instruct (prompt, sin ajustar) | Historia propia | 32,3 | 63,7 | 31 |

No se compara con BETO sin ajustar porque el modelo base carece de cabeza de QA preentrenada y sus predicciones serían aleatorias. El modelo supera a Qwen2.5-1.5B-Instruct en unos 30 puntos de F1 pese a ser aproximadamente 14 veces más pequeño.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB para los pesos (109 M de parámetros), más el overhead de activaciones para secuencias de 384 tokens.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090 y similares; también funciona en CPU con latencia aceptable para volúmenes moderados.
- GPU recomendadas para producción de alto throughput: T4, L4, A10G o A100, aunque el modelo está sobredimensionado para estas tarjetas en términos de cómputo.
- Despliegue mediante `transformers` con `AutoModelForQuestionAnswering`; el pipeline clásico `question-answering` ya no existe en transformers 5.x, por lo que la extracción de spans debe implementarse manualmente como muestra la model card.
- También compatible con ONNX Runtime y con servidores de inferencia que soporten modelos BERT (por ejemplo, TorchServe o Triton).
- Latencia estimada: del orden de milisegundos por consulta en GPU y decenas de milisegundos en CPU para contextos de 384 tokens; el throughput en GPU moderna permite cientos de consultas por segundo con batching.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Rendimiento en QA español |
|---|---|---|---|---|---|
| poskyin/beto-qa-historia-es | 109 M | 384 tokens por ventana | QA extractivo | CC BY-SA 4.0 | EM 63,5 / F1 79,3 en SQAC test |
| BETO base (`dccuchile/bert-base-spanish-wwm-cased`) | 110 M | 512 tokens | Encoder sin cabeza QA | CC BY 4.0 | No aplica sin ajuste previo |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens | LLM generativo | Apache 2.0 | EM 18,0 / F1 48,7 en muestra de SQAC |
| Modelos QA extractivos multilingües (mBERT, XLM-R base) | 178 M / 278 M | 512 tokens | QA extractivo | Apache 2.0 / MIT | No disponible en la información proporcionada |

La comparación con Qwen2.5-1.5B-Instruct es la más directa en la información disponible: el modelo de 109 M supera al LLM de 1.500 M en más de 30 puntos de F1 en la tarea extractiva, a costa de no poder generar texto libre ni razonar sobre múltiples pasajes.

## Limitaciones y advertencias

- El modelo no sabe historia: solo localiza fragmentos en el texto que recibe. Sin contexto de apoyo no puede responder.
- No combina información de varios párrafos ni realiza razonamiento multi-paso.
- No responde preguntas de opinión, interpretación o inferencia que exijan conocimiento externo al contexto.
- La ventana efectiva es de 384 tokens por pasada; contextos más largos requieren ventaneo con solapamiento, lo que puede fragmentar respuestas que cruzan límites de ventana.
- Riesgo de sesgo heredado de SQAC y de los corpus de Wikipedia, Wikinoticias y AnCora con los que se entrenó.
- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir bajo la misma licencia las obras derivadas y exige atribución, lo que puede ser restrictivo para integración en productos propietarios.
- El filtro de «historia» usado en la evaluación es aproximado (palabras clave), por lo que las métricas en el subconjunto histórico deben interpretarse con cautela.
- El conjunto de evaluación propio es muy pequeño (31 preguntas), lo que limita la significación estadística de esos resultados.
- No debe usarse en escenarios donde un error tenga consecuencias críticas, según advierte el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/poskyin/beto-qa-historia-es
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Dataset SQAC (PlanTL-GOB-ES): https://huggingface.co/datasets/PlanTL-GOB-ES/SQAC
- Dataset SQAC versión usada (`avacaondata/sqac_fixed`): https://huggingface.co/datasets/avacaondata/sqac_fixed
- Cuaderno de entrenamiento en Google Colab: https://colab.research.google.com/drive/1weemr0-JTxjsGIjwNuAQh8E6x7FawDtQ#scrollTo=zZICqYFfnvPI
