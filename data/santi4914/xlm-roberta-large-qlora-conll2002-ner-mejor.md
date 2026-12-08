# Santi4914/xlm-roberta-large-qlora-conll2002-ner-mejor

## Resumen

xlm-roberta-large-qlora-conll2002-ner-mejor es un adaptador LoRA (entrenado con QLoRA en 4 bits NF4) sobre el modelo base FacebookAI/xlm-roberta-large, ajustado para reconocimiento de entidades nombradas (NER) sobre el corpus CoNLL2002. Lo desarrolla el usuario Santi4914 en el marco del Taller 2 de la asignatura de Procesamiento de Lenguaje Natural de la Universidad del Valle, y se publica como un adaptador PEFT que debe combinarse con el modelo base para su uso.

El modelo resuelve una tarea concreta y acotada: la clasificación de tokens para etiquetar entidades en textos, con resultados de test de precisión 0,8729, recall 0,8881 y F1 0,8804. Su relevancia es fundamentalmente didáctica y de reproducibilidad: documenta una comparativa de tamaños de batch (8, 16 y 32) y muestra el flujo QLoRA sobre un encoder multilingüe de gran tamaño (xlm-roberta-large, unos 560 millones de parámetros).

No se trata de un modelo generativo ni de un modelo de propósito general: es un checkpoint de token classification especializado, sin información publicada sobre licencia, idiomas soportados ni pipeline declarado en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con adaptador LoRA; clasificación de tokens |
| Parametros totales | Aproximadamente 560 millones (modelo base xlm-roberta-large); el adaptador LoRA añade una fracción no especificada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de xlm-roberta-large; no confirmado en la model card) |
| Tipos de cuantizacion | Base cargado en 4 bits NF4 (QLoRA); el adaptador se publica en safetensors |
| Idiomas soportados | No disponible (el modelo base es multilingüe, pero la model card no lo declara) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre xlm-roberta-large, un transformer encoder de tipo RoBERTa con tokenizador SentencePiece y 560 millones de parámetros, preentrenado de forma multilingüe. El ajuste se realizó con QLoRA: el modelo base se carga cuantizado en 4 bits con formato NF4 y solo se entrenan los pesos de bajo rango del adaptador, lo que reduce drásticamente los requisitos de memoria frente a un fine-tuning completo.

El entrenamiento se llevó a cabo sobre CoNLL2002 durante 6 épocas, con la mejor época en la sexta. Se compararon tamaños de batch de 8, 16 y 32, seleccionándose batch 32 por el mejor F1 de validación. La model card no detalla la composición del dataset más allá de su procedencia, ni si se aplicaron técnicas de regularización adicionales, búsqueda de hiperparámetros del rango LoRA, alpha o dropout. Tampoco se especifica el número de tokens de entrenamiento ni la estrategia de decodificación (por ejemplo, esquema BIO o BILOU).

## Capacidades

- Reconocimiento de entidades nombradas (NER) por clasificación de tokens sobre textos de CoNLL2002.
- Etiquetado de secuencias con esquema de entidades (personas, organizaciones, localizaciones y miscelánea, según el estándar de CoNLL2002; no detallado en la model card).
- Aprovechamiento del multilingüismo del modelo base, aunque no se documenta el rendimiento por idioma.
- No soporta generación de texto, tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- No se declaran capacidades especiales adicionales.

## Casos de uso

- Extracción de entidades en pipelines de NLP académicos: el adaptador sirve como referencia reproducible para comparar configuraciones de QLoRA y tamaños de batch en tareas de etiquetado, gracias a los resultados documentados en `desempeno_batches.json`.
- Anonimización previa a la publicación de textos: detectar nombres de personas y organizaciones para sustituirlos por marcadores, aprovechando el F1 de 0,8804 en test.
- Enriquecimiento de bases documentales: etiquetar entidades en corpus de noticias o documentos para construir índices de búsqueda por entidad.
- Prototipado rápido en entornos con poca GPU: al cargar el base en 4 bits NF4, el adaptador permite experimentar con un encoder de 560 millones de parámetros en hardware modesto.
- Investigación educativa: base para talleres y trabajos de asignatura sobre PEFT, QLoRA y evaluación de NER, con métricas de precisión, recall y F1 ya publicadas.
- Evaluación comparativa de adaptadores: sirve como punto de partida para medir el impacto de distintos hiperparámetros LoRA sobre CoNLL2002 en un entorno controlado.

## Benchmarks y rendimiento

| Metrica | Valor (test) |
|---|---|
| Precisión | 0,8729 |
| Recall | 0,8881 |
| F1 | 0,8804 |

La model card indica que el batch 32 fue el mejor de las configuraciones probadas (8, 16 y 32) según el F1 de validación, con la mejor época en la sexta. No se publican resultados desglosados por tipo de entidad ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits NF4 ocupa aproximadamente 1,5-2 GB; en fp16, unos 1,1 GB por cada 1.000 millones de parámetros, es decir, en torno a 1,2 GB para 560 millones de parámetros, más el adaptador y el overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para la configuración en 4 bits; A100, H100 o RTX 4090 para mayor throughput en lote.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, incluso con cuantización de 4 bits.
- Opciones de despliegue: carga mediante transformers y PEFT (`PeftModel.from_pretrained`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no están orientados a token classification con adaptadores PEFT de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlm-roberta-large-qlora-conll2002-ner-mejor | ~560 M (base) + LoRA | 512 (base) | NER CoNLL2002 | No disponible | Hugging Face |
| xlm-roberta-large (base) | ~560 M | 512 | Representaciones multilingües | MIT (según el modelo original) | Hugging Face |
| Modelos NER especializados en CoNLL2002 | No disponible | No disponible | NER | No disponible | No disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada; la comparación se limita a la arquitectura y la tarea.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base `FacebookAI/xlm-roberta-large` en 4 bits NF4 con `PeftModel.from_pretrained`.
- Especializado exclusivamente en NER sobre CoNLL2002; su generalización a otros dominios o esquemas de etiquetado no está documentada.
- No se declara licencia, lo que impide confirmar si el uso comercial está permitido.
- No se documentan sesgos conocidos, pero al derivar de un encoder multilingüe preentrenado puede heredar sesgos de sus datos de preentrenamiento.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de errores de etiquetado en entidades ambiguas o fuera de dominio.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que sugiere que el adaptador podría no estar completamente subido o que el contenido es mínimo; conviene verificar la integridad de los archivos antes de usarlo.
- No se especifican los idiomas cubiertos ni el rendimiento por idioma, a pesar de que el modelo base es multilingüe.
- La fecha de creación indicada (2026-12-08) es futura respecto a la información habitual del Hub, lo que puede indicar un error de metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/Santi4914/xlm-roberta-large-qlora-conll2002-ner-mejor
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Dataset CoNLL2002: no disponible en la información proporcionada
- Paper de XLM-R: no disponible en la información proporcionada
- Repositorio o demo: no disponible en la información proporcionada
