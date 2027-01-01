# SmallAICreator/TinyDerpBot-38M

## Resumen

TinyDerpBot-38M es un modelo de lenguaje de 38,3 millones de parametros desarrollado por SmallAICreator (UltraLabs) y entrenado desde cero con arquitectura estilo Llama. Su objetivo es demostrar que un modelo conversacional razonable se puede entrenar en hardware gratuito (2x NVIDIA T4 de Kaggle) en una tarde: 3,25 horas de preentrenamiento sobre 0,88B tokens y 20 minutos de ajuste conversacional.

El modelo esta disenado para experimentacion, aprendizaje y demostraciones educativas, no para produccion. Pese a su tamano, alcanza una media de 36,69 en la suite de seis tareas de lm-eval 0.4.13 en modo 0-shot, practicamente identico a un modelo de 22M del mismo autor entrenado con 36B tokens (40 veces mas datos).

Es relevante ahora como referencia de eficiencia de datos en el regimen sub-100M: muestra que con una mezcla de datos curada (FineWeb-Edu, Cosmopedia, Wikipedia simple, matematicas escolares) y un modelo de 11 capas con GQA y embeddings atados se obtiene fluidez conversacional en ingles con un presupuesto de computo minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama: RMSNorm, SwiGLU, RoPE, grouped-query attention (GQA) |
| Parametros totales | 38.317.568 (38,3M); 29,9M sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 para los pesos |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: 11 capas, dimension oculta 512, FFN 1344, 8 cabezas de query y 2 de key/value con dimension de cabeza 64, vocabulario de 16.384 tokens con BPE a nivel de byte y embeddings atados. Tamano del repositorio: 0,3 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama clasica con normalizacion RMSNorm, activacion SwiGLU, codificacion posicional rotatoria (RoPE) y atencion con query y key/value agrupadas (8 cabezas de query, 2 de key/value, dimension 64). El vocabulario es de 16.384 tokens con BPE a nivel de byte y embeddings atados entre entrada y salida. No es un modelo MoE ni hibrido; es un transformer denso de 11 capas.

Entrenamiento completamente desde cero, sin modelo profesor ni pesos heredados de terceros. Preentrenamiento de 3.355 pasos sobre aproximadamente 0,88B tokens (23 tokens por parametro), con perdida de validacion final de 2,59, usando el optimizador Muon junto a AdamW y un esquema warmup-stable-decay. En la fase de decay se desplaza la mezcla hacia libros de texto infantiles, Wikipedia simple y matematicas. La mezcla de datos incluye FineWeb-Edu, Cosmopedia v2 (subconjuntos infantiles, de libros de texto, historias y estilo Khan Academy), Wikipedia en ingles y en ingles simple, matematicas de escuela primaria (subconjunto auto_math_text y problemas tipo GSM8K de OpenMathInstruct-2), aritmetica generada y una fraccion menor de DailyDialog. El ajuste conversacional se realizo en 20 minutos sobre smol-smoltalk, DailyDialog y breves conversaciones de identidad, calculando la perdida solo sobre las respuestas del asistente. Todo el entrenamiento se ejecuto en 2x NVIDIA T4 de Kaggle en unas 4 horas totales.

## Capacidades

- Generacion de texto en ingles con fluidez gramatical y tono conversacional.
- Modo chat con plantilla integrada de tipo `<|user|>` / `<|assistant|>` y token `<|end|>`.
- Razonamiento elemental y preguntas de conocimiento general simple; aciertos parciales en tareas de ciencia escolar.
- Aritmetica basica de un solo paso; pierde coherencia en cadenas de varios pasos.
- Capacidad narrativa breve, aunque las historias pueden truncarse o desviarse.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fiable.
- Sin vision, audio ni modo de razonamiento extendido (etiquetas think no disponibles).
- Multilingue limitado al ingles; no hay soporte declarado para castellano.

## Casos de uso

- Experimentacion didactica con entrenamiento desde cero: el modelo y su receta (0,88B tokens, 4 horas en 2 T4) sirven como base reproducible para ensenar preentrenamiento, ajuste conversacional y evaluacion con lm-eval en un solo dia.
- Demos de laboratorio en inferencia y cuantizacion: con 38M de parametros es adecuado para probar pipelines de transformers, plantillas de chat, generacion con sampling (temperatura 0,7, top_k 40, penalizacion de repeticion 1,1) y comparar variantes base y chat (directorio `base/`).
- Investigacion sobre eficiencia de datos en regimen sub-100M: su curva de tokens/parametro frente a MiniGPT3-22M (36B tokens) permite estudiar el impacto de la mezcla de datos y del optimizador Muon con presupuestos de computo minimos.
- Evaluacion comparativa de small language models: el autor mantiene una suite comun de seis tareas 0-shot, por lo que el modelo sirve como referencia reproducible frente a otros SLM de su rango.
- Prototipos conversacionales de bajo coste o empaquetados en entornos de recursos muy limitados (CPU, contenedores pequenos, notebooks): el peso de 0,3 GB en safetensors permite cargarlo en memoria sin GPU dedicada.
- Pruebas de formatos conversacionales y tokenizacion BPE a nivel de byte: permite validar plantillas de chat, tokens especiales y comportamiento de embeddings atados con un vocabulario de 16.384 entradas.

## Benchmarks y rendimiento

Resultados declarados por el autor (lm-eval 0.4.13, 0-shot, fp32, batch 8, longitud maxima 1024). La media de seis tareas es ARC-Easy (acc_norm), ARC-Challenge (acc_norm), HellaSwag (acc_norm), LAMBADA-OpenAI (acc), PIQA (acc_norm) y Winogrande (acc).

| Tarea | Base | Chat (root) |
|---|---|---|
| ARC-Easy (acc_norm) | 39,0 | 39,0 |
| ARC-Easy (acc) | 42,6 | 41,7 |
| ARC-Challenge (acc_norm) | 23,0 | 23,5 |
| HellaSwag (acc_norm) | 27,7 | 27,8 |
| LAMBADA-OpenAI (acc) | 20,6 | 21,9 |
| PIQA (acc_norm) | 57,2 | 56,4 |
| Winogrande (acc) | 52,6 | 50,1 |
| Media de seis tareas | 36,69 | 36,48 |
| SciQ (acc) | 62,4 | 62,7 |
| BLiMP (acc) | 73,5 | 71,1 |
| LAMBADA-standard (acc) | 12,6 | 14,6 |
| Wikitext (bits per byte, menor es mejor) | 1,176 | 1,224 |

Comparativa en la misma suite y ajustes:

| Modelo | Parametros | Tokens de entrenamiento | Media de seis tareas |
|---|---|---|---|
| TinyDerpBot-38M (base) | 38M | 0,88B | 36,69 |
| MiniGPT3-22M | 22M | 36B | 36,80 |
| TRM-LM-10M-v3 | 10M | no disponible | 35,69 |

Los resultados estan marcados como no verificados en el model-index del autor.

## Requisitos de hardware

- Version fp32 de 38,3M de parametros: unos 153 MB solo de pesos; el repo completo ocupa 0,3 GB (incluye base y chat). En fp16/bf16 el peso se reduce a unos 77 MB.
- Cabe en cualquier GPU de consumo: desde GTX 1060 o RTX 3050 hasta RTX 4090, e incluso en CPU o Apple Silicon sin problemas de memoria.
- Fue entrenado en 2x NVIDIA T4 de Kaggle; para inferencia no requiere GPU dedicada.
- Opciones de despliegue: transformers, text-generation-inference (tag en el Hub), endpoints compatibles y llama.cpp/Ollama en el caso de convertirlo a GGUF con el script del propio llama.cpp (formato GGUF no publicado por el autor).
- Latencia y throughput estimados: no disponibles. Dado el tamano, cabria esperar generacion en tiempo real en CPU, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Media 6 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TinyDerpBot-38M | 38M | 1.024 | 0,88B | 36,69 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| MiniGPT3-22M | 22M | no disponible | 36B | 36,80 | no disponible | mismo autor |
| TRM-LM-10M-v3 | 10M | no disponible | no disponible | 35,69 | no disponible | mismo autor |
| SmolLM-135M (referencia externa) | 135M | 2.048 (segun version) | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa con smol-smoltalk y SmolLM solo es a titulo de categoria; no hay datos de la misma suite para modelos externos en la informacion disponible.

## Limitaciones y advertencias

- 38M de parametros es una capacidad muy limitada: el modelo es fluido pero comete errores factuales frecuentes ("the sky is an emerald blue").
- Pierde coherencia en matematicas multi-paso (el autor documenta 4 + 3 = 7 seguido de continuaciones erroneas).
- Las historias generadas pueden ser muy cortas ("A cat.") o desviarse del tema.
- Solo ingles; no tiene soporte ni evaluacion en castellano.
- Ventana de contexto de 1.024 tokens, insuficiente para documentos, RAG o conversaciones largas.
- No soporta tool calling, agentes ni vision; comportamiento no fiable en tareas que requieran exactitud.
- Sesgos: entrenado sobre subconjuntos filtrados de contenido educativo, pero no hay evaluacion publicada de sesgos; el autor no reporta analisis de toxicidad.
- Licencia: los pesos son Apache-2.0, pero los datos de entrenamiento tienen licencias propias (Wikipedia CC BY-SA, DailyDialog CC BY-NC-SA), lo que puede condicionar el uso comercial de los derivados; hay que revisar cada fuente antes de un uso en produccion.
- No apto para produccion ni para aplicaciones que necesiten respuestas correctas, segun el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/SmallAICreator/TinyDerpBot-38M
- Repositorio de pesos chat (raiz del repo) y pesos base en la carpeta `base/` del mismo repositorio de Hugging Face.
- Datasets citados en la model card: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus, https://huggingface.co/datasets/HuggingFaceTB/cosmopedia, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/nvidia/OpenMathInstruct-2, https://huggingface.co/datasets/li2017dailydialog/daily_dialog, https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Paper, blog y demo adicionales: no disponibles en la informacion proporcionada.
