# Tamarillo/prompt-compressor-small

## Resumen

Tamarillo/prompt-compressor-small es un modelo encoder de 140,6 millones de parámetros, derivado de jhu-clsp/mmBERT-small, especializado en compresión extractiva de prompts y contexto. Su tarea es la clasificación de tokens: asigna a cada token de un texto una probabilidad de ser conservado, de modo que un lector (LLM) pueda responder correctamente con una fracción reducida del contexto original. El autor es Tamarillo y la licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo resuelve el coste de contexto en pipelines RAG, problemas matemáticos extensos y trazas de agentes, reduciendo el número de tokens en torno a un 50 % (factor 2×) con una latencia de 89,0 ms en CPU FP32 para 256 tokens. Está multilingüe (inglés, alemán, español, chino, árabe e hindi) y se distribuye en safetensors y ONNX, con una variante cuantizada INT8 de 255,9 MB para despliegue sin PyTorch.

Es relevante ahora porque la compresión de contexto se ha convertido en una palanca directa de coste y latencia en aplicaciones con ventanas largas, y este modelo ofrece una alternativa ligera (140,6M) y ejecutable en CPU frente a enfoques basados en LLM compresores mucho más pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3584 tokens (max_length usado en el ejemplo de inferencia de la model card) |
| Tipos de cuantizacion | INT8 (onnx/model_quantized.onnx, 255,9 MB); FP32 (onnx/model.onnx y safetensors) |
| Idiomas soportados | en, de, es, zh, ar, hi (la model card declara cobertura en más de 20 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8); compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 140,6M de parámetros, afinado desde jhu-clsp/mmBERT-small para una cabeza de clasificación de tokens binaria (conservar o descartar). La inferencia produce logits por token; la probabilidad de conservación se obtiene con una sigmoide sobre la diferencia entre las dos clases, se agrega por palabra mediante el offset mapping y se selecciona el top-k correspondiente a la tasa objetivo (por ejemplo, 0,50 o 0,65). No es un modelo generativo: no reescribe el texto, solo selecciona un subconjunto de tokens del original.

Los datos de entrenamiento declarados incluyen Tamarillo/prompt-compression-corpus-2026, microsoft/orca-math-word-problems-200k, qiaojin/PubMedQA, abisee/cnn_dailymail, OpenAssistant/oasst2 y CohereLabs/aya_dataset, lo que cubre RAG, matemáticas, biomedicina, resumen, conversación y multilingüismo. No se indica el número total de tokens de entrenamiento ni si se emplearon RLHF o DPO; al ser un modelo de clasificación de tokens, esas técnicas no son de aplicación directa. La model card menciona compatibilidad con el esquema de retorno de `compress_prompt()` de LLMLingua y la ausencia de truncamiento a 512 tokens.

## Capacidades

- Compresión extractiva de contexto: selecciona tokens o palabras del prompt original según una tasa objetivo (por ejemplo, 0,50 o 0,65), sin generar texto nuevo.
- Clasificación de tokens por palabra con offset mapping, con agregación de puntuaciones a nivel de palabra.
- Procesamiento multilingüe en inglés, alemán, español, chino, árabe e hindi, con cobertura declarada de más de 20 idiomas.
- Manejo de pasajes RAG, problemas matemáticos (GSM8K envuelto), documentación biomédica, noticias y conversación.
- Preservación de cadenas JSON y de trazas de agentes mediante la opción `force_reserve_digit=True`, orientada a observabilidad de agentes.
- Ejecución sin PyTorch mediante ONNX Runtime y vía Transformers.js en navegador (WASM).
- Compatibilidad con el pipeline `token-classification` de Transformers.
- No dispone de generación de texto, visión, audio ni tool calling propios: es un componente auxiliar de preprocesado.

## Casos de uso

- Compresión de contexto en pipelines RAG: antes de enviar los pasajes recuperados al LLM lector, el modelo reduce el contexto a la mitad y conserva las oraciones relevantes, con lo que se disminuye el coste por consulta y se alarga la ventana efectiva.
- Atención al cliente automatizada: se comprime el historial de conversaciones multi-turno y la documentación de soporte a una tasa del 50 % antes de la llamada al LLM, manteniendo el contexto dentro de los límites del modelo servido.
- Observabilidad de agentes: se comprimen trazas JSON y logs de incidentes (por ejemplo, salida de Kubernetes con identificadores y códigos de error) reservando dígitos y estructuras JSON, de modo que el agente diagnosticador recibe solo la información operativa relevante.
- Procesamiento de problemas matemáticos: los enunciados de GSM8K y similares se comprimen a la mitad sin perder las cifras ni las preguntas, lo que reduce tokens de entrada en pipelines de razonamiento matemático.
- Preprocesado en entornos sin GPU: al ejecutarse en CPU en 89,0 ms para 256 tokens (FP32), sirve para servicios de compresión en contenedores sin acelerador o en el navegador mediante Transformers.js.
- Reducción de coste en pipelines de código y CI/CD: comprime descripciones de errores, diffs y contextos de repositorio antes de pasarlos a un modelo revisor, manteniendo los identificadores y las rutas de archivo.
- Análisis de literatura biomédica: sobre pasajes de PubMedQA, reduce el texto de entrada a los modelos de extracción de respuestas, con una media de 4 suites públicas de 0,6608 a tasa 0,50.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados). La evaluación usa un lector Phi-4-mini-instruct sobre HotpotQA, SQuAD-v2, GSM8K envuelto, XQuAD (n=490 público) y 100 casos de Agent JSON.

| Metrica | Valor |
|---|---|
| 3-Public-EN Mean incl. GSM8K (wrapped) @ rate=0,50 | 0,7090 |
| 4-Public-Suite Mean incl. GSM8K (wrapped) @ rate=0,50 | 0,6608 |
| 5-Suite Mean incl. GSM8K (wrapped) y Agent JSON @ rate=0,50 | 0,7287 |
| 4-Public-Suite Mean incl. GSM8K (wrapped) @ rate=0,65 | 0,6922 |
| XQuAD 5 idiomas | 0,5164 / 0,5836 (citado como "#1" por el autor) |
| Latencia CPU (256 tokens FP32) | 89,0 ms |
| Latencia CPU (256 tokens INT8) | 90,1 ms |

No se han publicado resultados de MMLU, HumanEval ni de otras tareas de comprensión en la información disponible.

## Requisitos de hardware

- VRAM para FP32: aproximadamente 560 MB solo de pesos (140,6M × 4 bytes) más activaciones; cabe en cualquier GPU con 4 GB o más.
- Memoria para ONNX INT8: el archivo cuantizado pesa 255,9 MB, utilizable en CPU sin GPU dedicada.
- Cabe en GPU de consumo: cualquier RTX 30xx/40xx e incluso tarjetas de gama baja; también en Apple Silicon.
- GPU de datacenter recomendadas (A100, H100): innecesarias para el tamaño del modelo; la inferencia es viable en CPU a 89,0 ms por 256 tokens.
- Despliegue: Transformers (PyTorch, `attn_implementation="eager"`), ONNX Runtime, `tamarillo-guardrails[onnx]` (SDK Python sin PyTorch), Transformers.js en navegador; no se menciona soporte de vLLM, llama.cpp o TGI.
- Throughput estimado: no disponible; solo se publica la latencia por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/prompt-compressor-small | 140,6M | 3584 | Clasificación de tokens (extractiva) | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| LLMLingua (Microsoft) | Basado en LLaMA-7B y modelos auxiliares | no disponible | Compresión extractiva y basada en perplejidad | no disponible | Hugging Face |
| LLMLingua-2 (Microsoft) | Basado en mBERT/XLM-R (aprox. 100-300M) | no disponible | Clasificación de tokens para compresión | MIT (según repositorio público) | Hugging Face |
| LongLLMLingua | Basado en LLaMA-7B | no disponible | Compresión con reordenación para contexto largo | no disponible | Hugging Face |

El modelo de Tamarillo se diferencia por su tamaño reducido, licencia Apache-2.0, soporte ONNX INT8 y ejecución en navegador; frente a LLMLingua, que depende de un modelo grande como compresor. Los datos de rendimiento de los comparadores no se incluyen en la información disponible, por lo que no se comparan puntuaciones.

## Limitaciones y advertencias

- Compresión extractiva: puede eliminar información necesaria en tareas que exigen preservar detalles que el modelo no considera relevantes, por lo que la calidad depende de la tasa configurada.
- Los benchmarks del model-index están declarados como no verificados; deben reproducirse antes de usarse como referencia en producción.
- Riesgo de pérdida de contexto en idiomas distintos de inglés: la puntuación XQuAD (0,5164 / 0,5836) es inferior a las medias en inglés.
- La model card usa truncamiento a 3584 tokens; textos más largos requieren segmentación previa.
- No es un modelo generativo: no reformula ni resume, solo selecciona tokens del original.
- La latencia y los resultados se midieron con un lector concreto (Phi-4-mini-instruct); con otros lectores el rendimiento puede variar.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (OpenAssistant, Aya, PubMedQA) si se requiere trazabilidad completa.
- El repositorio ocupa 3,4 GB por incluir múltiples formatos (safetensors, ONNX FP32 e INT8); en despliegue conviene descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/prompt-compressor-small
- Demo WASM: https://huggingface.co/spaces/Tamarillo/prompt-compressor-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de compresión: https://huggingface.co/datasets/Tamarillo/prompt-compression-corpus-2026
- Resultados de la búsqueda web: no hay enlaces relevantes; los resultados encontrados corresponden al fruto tamarillo y no guardan relación con el modelo.
