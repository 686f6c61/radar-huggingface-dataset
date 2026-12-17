# shukla14/qwen3.5-0.8b-hindi-ner-lora

## Resumen

`shukla14/qwen3.5-0.8b-hindi-ner-lora` es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3.5-0.8B (763.215.680 parámetros en el modelo de texto) especializado en reconocimiento de entidades nombradas (NER) en hindi. Extrae entidades de tipo PER (persona), ORG (organización) y LOC (localización) de una frase en hindi y devuelve la respuesta en JSON estricto con el formato `{"entities":[{"text":"...","type":"PER"}]}`.

El adaptador se entrenó con LoRA de rango 16 sobre todos los módulos lineales (10.822.656 parámetros entrenables), usando el split `train_20k` del dataset `shukla14/naamapadam-hi-ner-json-cleaned`, derivado de `ai4bharat/naamapadam`. El checkpoint seleccionado (checkpoint-625) alcanza un micro-F1 de 76,13 en el conjunto de test de naamapadam hindi (867 frases anotadas manualmente), frente a 37,01 del modelo base en configuración 3-shot.

Su relevancia radica en que demuestra que un modelo generativo de menos de 1.000 millones de parámetros puede superar ampliamente a su versión base en una tarea estructurada de extracción de información en un idioma de recursos medios como el hindi, con una tasa de salida JSON inválida del 0,58 %. Es un caso de estudio útil para quienes evalúan adaptadores LoRA pequeños en tareas de IE estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5-0.8B: transformer híbrido con Gated DeltaNet (atención lineal) y atención completa, 24 capas, hidden 1024, vocabulario 248.320, embeddings atados |
| Parametros totales | 763.215.680 (modelo base de texto); 10.822.656 parámetros entrenables en el adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 512 tokens) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida que combina capas de atención lineal Gated DeltaNet con capas de atención completa, 24 capas, dimensión oculta de 1024, vocabulario de 248.320 tokens y embeddings atados. El adaptador LoRA se aplica sobre todos los módulos lineales (`all-linear`) con rango r=16, alpha=32 y dropout de 0,05, lo que da 10.822.656 parámetros entrenables. La pérdida se calcula únicamente sobre los tokens de la respuesta (answer tokens), no sobre el prompt.

El entrenamiento se realizó durante 1 época con tasa de aprendizaje 2e-4, schedule coseno, warmup de 0,03, weight decay de 0,01, batch efectivo de 32, longitud máxima de 512 tokens, semilla 42 y precisión mixta fp16, sobre una Tesla T4 durante 12.437,4 segundos. Los datos provienen del split `train_20k` de `shukla14/naamapadam-hi-ner-json-cleaned`, un dataset derivado de `ai4bharat/naamapadam` con etiquetas proyectadas automáticamente. La selección del checkpoint-625 se hizo por micro-F1 de validación (70,24), sin usar el conjunto de test.

## Capacidades

- Extracción de entidades nombradas en hindi con tres tipos: PER (persona), ORG (organización) y LOC (localización).
- Generación de salida estructurada en JSON estricto con el esquema `{"entities":[{"text":"...","type":"PER"}]}`.
- Procesamiento de frases en hindi de estilo periodístico (dominio de entrenamiento).
- Inferencia en modo generativo con plantilla de chat de Qwen y `enable_thinking=False`; decodificación greedy recomendada.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma nativa: es un adaptador de tarea única.
- Capacidad multilingüe limitada al hindi; no se ha evaluado en otros idiomas.
- No dispone de modo de visión, audio ni thinking mode.

## Casos de uso

- Extracción de entidades en titulares y cuerpos de noticias en hindi: el adaptador devuelve directamente un JSON con personas, organizaciones y localizaciones, listo para indexar en un motor de búsqueda o en una base de datos de entidades. Es adecuado porque el modelo se entrenó sobre naamapadam, un corpus de estilo periodístico.
- Enriquecimiento de bases de conocimiento: procesar lotes de frases hindi para poblar un grafo de entidades con nodos PER/ORG/LOC, validando la salida con el parser JSON del repositorio para descartar el 0,58 % de salidas inválidas.
- Anonimización o redacción selectiva de documentos: detectar nombres de personas y organizaciones en textos hindi antes de compartirlos con terceros, usando la salida JSON para localizar los spans a sustituir.
- Clasificación y etiquetado asistido para anotadores humanos: preanotar corpus hindi con entidades candidatas y revisar manualmente, reduciendo el coste de anotación frente a anotar desde cero.
- Monitorización de medios y alertas: extraer organizaciones y localizaciones de flujos de noticias hindi para disparar alertas por entidad, aprovechando la salida estructurada para filtrar por tipo.
- Investigación sobre NER generativo en modelos pequeños: servir como línea base reproducible (checkpoint, hiperparámetros y script de evaluación publicados) para comparar adaptadores LoRA de menos de 1.000 millones de parámetros en tareas de IE.
- Evaluación de pipelines de extracción estructurada: integrar el adaptador en un banco de pruebas para medir latencia, tasa de JSON válido y F1 por tipo de entidad antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test de naamapadam hindi (867 frases anotadas manualmente), con coincidencia exacta de texto y tipo y política JSON estricta (una salida inválida cuenta como cero predicciones):

| Sistema | P | R | F1 | PER F1 | ORG F1 | LOC F1 | JSON inválido % |
|---|---|---|---|---|---|---|---|
| Fine-tuned (este adaptador) | 74,61 | 77,71 | 76,13 | 79,03 | 68,94 | 78,88 | 0,58 |
| Modelo base, 3-shot | 29,64 | 49,25 | 37,01 | 41,50 | 33,78 | 35,05 | 5,31 |

Intervalo de confianza bootstrap al 95 % para el micro-F1 (1.000 remuestreos de frases): 73,57 - 78,52. Micro-F1 de validación en el checkpoint seleccionado (checkpoint-625): 70,24.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 763 millones de parámetros; en fp16 ocupa aproximadamente 1,5 GB de pesos, más overhead de activaciones y KV cache. Con cuantización de 4 bits el modelo base rondaría los 0,5 GB, aunque el adaptador en sí es de precisión completa salvo que se cuantice conjuntamente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en longitudes de 512 tokens; Tesla T4 (la usada en entrenamiento), RTX 3060, RTX 4090, A100 y H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida si se cuantiza el modelo base.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM con adaptadores LoRA, TGI con soporte de adaptadores, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo sobre 20.000 ejemplos en una Tesla T4 tardó 12.437,4 segundos, dato que no equivale a latencia de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores NER en hindi en la información disponible. Como referencia interna, el propio modelo base Qwen/Qwen3.5-0.8B en 3-shot obtiene F1 37,01 frente a 76,13 del adaptador, y una tasa de JSON inválido de 5,31 % frente a 0,58 %. No hay datos disponibles sobre alternativas como adaptadores NER sobre modelos hindi específicos (por ejemplo, basados en IndicBERT o MuRIL) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos heredados de las etiquetas: el entrenamiento usa etiquetas proyectadas automáticamente desde naamapadam, por lo que el adaptador reproduce sus convenciones y errores, como el tratamiento inconsistente de títulos, organismos gubernamentales y nacionalidades adjetivales.
- Cobertura de entidades limitada: solo detecta PER, ORG y LOC; no extrae fechas, cantidades, ubicaciones geográficas finas ni otras categorías.
- Dominio restringido: no se ha evaluado fuera de hindi de estilo periodístico; el rendimiento en texto coloquial, técnico, legal o de redes sociales es desconocido.
- Riesgo de alucinación: al ser un modelo generativo, puede inventar entidades o texto que no aparece en la frase; la model card recomienda validar las salidas con el parser JSON del repositorio.
- Tasa de fallo de formato: un 0,58 % de salidas JSON inválidas en test; en producción conviene aplicar reintentos o filtros.
- Dependencia del prompt: requiere la plantilla de chat de Qwen con `enable_thinking=False` y el system prompt definido en `src/utils/prompts.py` del repositorio; desviarse de ese formato puede degradar el rendimiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B también es Apache 2.0 según la model card, por lo que no hay restricciones adicionales conocidas.
- Longitud máxima de entrenamiento de 512 tokens: frases o documentos más largos deben trocearse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/shukla14/qwen3.5-0.8b-hindi-ner-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/shukla14/naamapadam-hi-ner-json-cleaned
- Dataset original: https://huggingface.co/datasets/ai4bharat/naamapadam
- Repositorio de código y análisis: https://github.com/&lt;user&gt;/hindi-ner-research (el usuario aparece sin especificar en la model card)
