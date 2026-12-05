# sduhoulab/ProtSolo-BERT-BFD

## Resumen

ProtSolo-BERT-BFD es un modelo de clasificación de tokens (token-classification) especializado en la predicción de interacciones proteína-proteína (PPI) a nivel de residuo. Lo desarrolla el grupo sduhoulab y se obtiene por fine-tuning del modelo base Rostlab/prot_bert_bfd, un BERT entrenado sobre secuencias de proteínas con la base de datos BFD (Big Fantastic Database). El modelo resuelve un problema concreto de biología computacional: dado un residuo dentro de una secuencia proteica, predecir si participa o no en una interfaz de interacción con otra proteína.

La tarea se formula como una clasificación binaria por residuo con dos clases: 0 para residuo no implicado en PPI y 1 para residuo implicado en PPI. El modelo devuelve logits por posición que, tras aplicar softmax, se interpretan como probabilidad de pertenencia a la interfaz. Es relevante para pipelines de anotación funcional, priorización de experimentos de mutagénesis y análisis estructural a gran escala, donde la predicción por residuo permite localizar con precisión los puntos calientes de la interfaz en lugar de dar una etiqueta global a la proteína.

Con 418.883.586 parámetros, el modelo es un BERT de tamaño grande (arquitectura tipo BERT-large) adaptado al dominio proteico. El repositorio ocupa 1,7 GB y los pesos están en safetensors, lo que facilita su carga con la librería transformers. No se ha publicado información sobre licencia, idiomas ni datos de entrenamiento más allá del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) para clasificación de tokens, fine-tuning de Rostlab/prot_bert_bfd |
| Parametros totales | 418.883.586 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por el modelo base prot_bert_bfd; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de secuencias de proteínas, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Clases de salida | 0 = non-PPI, 1 = PPI (por residuo) |
| Modelo base | Rostlab/prot_bert_bfd |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT con cabeza de clasificación de tokens (`AutoModelForTokenClassification`). El modelo base, Rostlab/prot_bert_bfd, es un BERT entrenado de forma auto-supervisada (masked language modeling) sobre la base de datos BFD, una colección masiva de secuencias proteicas. El fine-tuning añade una capa de clasificación por posición que asigna a cada residuo una de las dos clases (non-PPI o PPI).

No se dispone de información en la model card sobre el dataset de fine-tuning, el número de secuencias utilizadas, la composición de positivos y negativos, ni sobre si se aplicó algún tipo de regularización, balanceo de clases o validación cruzada. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; se trata de un fine-tuning estándar de token classification sobre un encoder BERT. El tokenizador debe cargarse con `do_lower_case=False`, coherente con el tratamiento de secuencias de aminoácidos en mayúscula.

## Capacidades

- Predicción de interacción proteína-proteína a nivel de residuo: para cada posición de la secuencia devuelve un logit y, tras softmax, una probabilidad de pertenecer a la interfaz PPI.
- Clasificación binaria por token con orden de clases fijo (0 = non-PPI, 1 = PPI).
- Procesamiento de secuencias de aminoácidos en mayúscula mediante tokenizador con `do_lower_case=False`.
- Integración directa con transformers mediante `AutoModelForTokenClassification` y `AutoTokenizer`.
- Compatible con endpoints (tag `endpoints_compatible`), lo que permite desplegarlo como servicio de inferencia gestionado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo, ya que el modelo opera sobre secuencias proteicas y no sobre lenguaje natural.

## Casos de uso

- Anotación de interfaces PPI a gran escala: dado un proteoma, ejecutar el modelo sobre cada secuencia para obtener una máscara de residuos candidatos a interfaz, priorizando pares proteína-proteína para validación experimental.
- Priorización de mutagénesis dirigida: identificar residuos con alta probabilidad de PPI para diseñar mutantes que alteren la unión y validar la predicción in vitro.
- Análisis de puntos calientes en complejos conocidos: comparar las predicciones por residuo con estructuras cristalográficas para localizar regiones de unión no evidentes en la secuencia.
- Filtrado previo en pipelines de docking proteína-proteína: usar las máscaras de residuos PPI para restringir el espacio de búsqueda conformacional y reducir el coste computacional del docking.
- Enriquecimiento de bases de datos de anotación funcional: añadir etiquetas por residuo a registros de UniProt o bases internas, complementando anotaciones de dominio y motivos.
- Investigación en biología estructural computacional: generar hipótesis sobre interfaces en proteínas sin estructura resuelta, alimentando modelos posteriores de predicción de estructura o de complejos.
- Detección de falsos positivos en interacciones de alto rendimiento: re-puntuar candidatos de experimentos de yeast two-hybrid o co-IP mediante la probabilidad media de PPI en la región de contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB solo de pesos, más overhead de activaciones y tokenizador; en la práctica, entre 2 y 3 GB para secuencias de longitud moderada.
- VRAM estimada en fp16/bf16: en torno a 0,9-1,2 GB de pesos, con margen para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32 en lotes pequeños; A100, H100, L4 o RTX 4090 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores; también en GPUs de 8 GB con lotes pequeños.
- Opciones de despliegue: transformers con PyTorch (ruta documentada en la model card), endpoints compatibles de Hugging Face, y servidores de inferencia estándar para modelos transformers (TGI, vLLM) siempre que se configure el pipeline de token classification; no se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; dependen de la longitud de la secuencia, el lote y el hardware. Al ser un BERT de ~419 M de parámetros, la inferencia es del orden de milisegundos por secuencia en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sduhoulab/ProtSolo-BERT-BFD | 418.883.586 | no disponible | PPI por residuo | no disponible | Hugging Face |
| Rostlab/prot_bert_bfd | ~420 M (BERT-large) | 512 tokens (BERT estándar) | MLM de proteínas (base) | no disponible en la información | Hugging Face |
| Modelos PPI por residuo alternativos | no disponible | no disponible | PPI por residuo | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento (métricas como precision, recall, F1 o AUC) con alternativas de la misma categoría. La comparación se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- No se documenta la licencia, por lo que el uso comercial queda sin garantías jurídicas hasta que el autor la especifique.
- No se publican métricas de evaluación (F1, precision, recall, AUC), lo que impide estimar la fiabilidad real del modelo en producción.
- No se describe el dataset de fine-tuning ni el balance de clases; el desequilibrio típico de las interfaces PPI (pocos residuos positivos por proteína) puede sesgar las predicciones hacia la clase mayoritaria.
- Riesgo de alucinación en el sentido de asignar alta probabilidad de PPI a residuos sin evidencia estructural; las predicciones deben validarse experimentalmente.
- El modelo se limita a secuencias de aminoácidos y no procesa lenguaje natural; no debe usarse como modelo de texto general.
- La longitud de contexto efectiva depende del modelo base BERT (habitualmente 512 tokens) y no se especifica en la model card; secuencias más largas requerirán truncamiento o segmentación.
- El tokenizador debe cargarse con `do_lower_case=False`; un uso incorrecto altera la tokenización de las secuencias.
- No se documentan variantes cuantizadas ni formatos alternativos de pesos, lo que limita el despliegue en entornos sin PyTorch o sin soporte de safetensors.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni reportes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sduhoulab/ProtSolo-BERT-BFD
- Modelo base: https://huggingface.co/Rostlab/prot_bert_bfd
- Repositorio de transformers: https://github.com/huggingface/transformers
