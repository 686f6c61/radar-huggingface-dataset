# ronke21/HEntailment-alephbert-base

## Resumen

HEntailment-alephbert-base es un modelo de clasificación de texto en hebreo para inferencia de lenguaje natural (NLI) de tres clases: implicación (entailment), contradicción y neutral. Lo desarrolla Ron Keinan (usuario ronke21) como parte de un trabajo de investigación con Reut Tsarfaty, presentado en EACL 2027 bajo el título "Lost in Translation, Found in Other Benchmarks: Cross-Task Transfer for Natural Language Inference". El modelo es un fine-tuning completo de onlplab/alephbert-base, un encoder BERT preentrenado específicamente para hebreo.

El problema que aborda es la evaluación de NLI en hebreo, un idioma con recursos limitados en comparación con el inglés. El modelo se entrena sobre HEntailment, un conjunto que agrega cinco fuentes de datos y equilibra las clases, con 15.000 filas en total. La relevancia actual radica en que proporciona un punto de referencia reproducible para NLI en hebreo y permite analizar cómo se transfieren las capacidades de NLI entre tareas y dominios, incluyendo el rendimiento en conjuntos traducidos automáticamente.

Arquitectónicamente es un transformer encoder tipo BERT con 125.978.883 parámetros (aproximadamente 126 millones), una cabeza de clasificación de tres etiquetas y una longitud de contexto heredada del modelo base. El repositorio ocupa 0,5 GB y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (alephbert-base) con cabeza de clasificación de secuencia |
| Parametros totales | 125.978.883 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de onlplab/alephbert-base; no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16 según el checkpoint; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Hebreo (he) |
| Licencia | Apache 2.0 (aplica también la licencia del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de onlplab/alephbert-base, un encoder BERT entrenado para hebreo, y se somete a un fine-tuning completo con una cabeza de clasificación para tres etiquetas. La entrada es un par (premisa, hipótesis) codificado como par de frases, y la salida es una de tres clases: 0 implicación, 1 contradicción, 2 neutral. No se trata de un modelo generativo ni de un modelo MoE; es un clasificador discriminativo.

El entrenamiento se realizó sobre el conjunto HEntailment, que agrega las cinco fuentes y equilibra las clases, con 15.000 filas. Los hiperparámetros documentados son: learning rate 2e-5, batch size 32, hasta 20 épocas, selección del mejor checkpoint por macro-F1 en desarrollo y semilla 42. No se documentan técnicas de RLHF, DPO ni innovaciones arquitectónicas adicionales; el interés técnico está en el protocolo de evaluación y en el análisis de transferencia entre tareas del paper asociado.

## Capacidades

- Clasificación de pares de frases en hebreo en tres clases de NLI: implicación, contradicción y neutral.
- Detección de relación semántica entre premisa e hipótesis, útil para verificación de afirmaciones y consistencia textual.
- Evaluación de transferencia entre tareas: el paper analiza el rendimiento en conjuntos traducidos y en dominios distintos.
- No soporta generación de texto, tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking ni de capacidades de visión o audio.
- Capacidad multilingüe limitada al hebreo; no se documenta soporte para otros idiomas.
- No es un modelo de agentes ni de conversación multi-turno.

## Casos de uso

- Verificación de afirmaciones en hebreo: dado un texto fuente (premisa) y una afirmación (hipótesis), el modelo clasifica si la afirmación se sigue del texto, lo contradice o es neutral. Adecuado por su entrenamiento específico en NLI hebreo.
- Detección de contradicciones en documentación: comparar pares de frases extraídas de contratos, informes o artículos para señalar inconsistencias semánticas.
- Filtrado de pares de paráfrasis y no paráfrasis: usar la clase de implicación como señal para deduplicar o agrupar contenidos en hebreo.
- Evaluación de sistemas de resumen: comparar resúmenes generados con el texto original mediante pares (resumen, frase fuente) y medir implicación, en línea con los conjuntos HeSum y HebSummaries del benchmark.
- Análisis de consistencia en bases de conocimiento: validar si una tripleta o frase derivada se sostiene respecto a una fuente textual en hebreo.
- Investigación en NLI y evaluación de modelos: servir como referencia reproducible (semilla 42) para comparar configuraciones y estudiar transferencia entre dominios, incluidos conjuntos traducidos.
- Moderación de contenido basada en relación semántica: clasificar si una respuesta contradice una política o fuente oficial en hebreo.

## Benchmarks y rendimiento

Resultados de macro-F1 en test según la model card. La columna "este modelo" corresponde al checkpoint con semilla 42; la columna "paper" es la media ± desviación estándar sobre las semillas 42/43/44.

| Conjunto de test | Este modelo (semilla 42) | Paper (media ± SD) |
|---|---:|---:|
| HeQ | 0,911 | 0,912 ± 0,006 |
| QASem | 0,834 | 0,835 ± 0,022 |
| HeSum | 0,756 | 0,777 ± 0,005 |
| HebSummaries | 0,753 | 0,767 ± 0,002 |
| Hebrew-Paraphrase | 0,859 | 0,868 ± 0,005 |
| HebNLI (traducido) | 0,341 | 0,356 ± 0,006 |
| LCHAIM (traducido) | 0,302 | 0,328 ± 0,015 |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los 126 millones de parámetros, más el overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son más que suficientes. También funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), ONNX Runtime, TorchScript, y servidores de inferencia compatibles con modelos de clasificación. No se documentan pesos GGUF para llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU y moderado en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEntailment-alephbert-base | 125,98 M | No disponible | NLI hebreo (3 clases) | Apache 2.0 | Hugging Face |
| onlplab/alephbert-base | No disponible en la información | No disponible | Encoder base hebreo (preentrenamiento) | No disponible en la información | Hugging Face |
| Modelos NLI multilingües tipo XLM-R fine-tuned | No disponible en la información | No disponible | NLI multilingüe | Varía según checkpoint | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- Rendimiento bajo en conjuntos traducidos: macro-F1 de 0,341 en HebNLI y 0,302 en LCHAIM, lo que indica poca robustez ante texto traducido automáticamente.
- Rendimiento moderado en tareas de resumen (0,756 en HeSum y 0,753 en HebSummaries), inferior al de otras fuentes.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en pares ambiguos o con negación compleja.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre un conjunto agregado y equilibrado, puede heredar sesgos de las cinco fuentes originales.
- Limitación de idioma: solo hebreo; no se ha validado para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe respetar también la licencia del modelo base onlplab/alephbert-base, que no se detalla en la información proporcionada.
- En producción, conviene validar el modelo en el dominio concreto, dado el bajo rendimiento observado en conjuntos traducidos y la variabilidad entre fuentes.
- No es adecuado para generación de texto, agentes ni tareas multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/HEntailment-alephbert-base
- Modelo base: https://huggingface.co/onlplab/alephbert-base
- Dataset HEntailment: https://huggingface.co/datasets/ronke21/HEntailment
- Paper (arXiv): https://arxiv.org/abs/2611.37176
