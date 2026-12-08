# vwdubb/Swift-Qwen3.8-27b-FP8

## Resumen

Swift-Qwen3.8-27b-FP8 es una cuantización en FP8 del modelo Swift-Qwen3.8-27B, publicado por el usuario vwdubb en Hugging Face. El modelo base, desarrollado por UkisAI, es un derivado de Qwen3.8-27B optimizado para razonamiento eficiente: según la model card, genera un 58,3 % menos de tokens de pensamiento manteniendo una pérdida de rendimiento inferior al 1 %, lo que se traduce en una aceleración de hasta 1,95x en varias tareas. Esta versión concreta aplica cuantización FP8 mediante compressed-tensors sobre los pesos del modelo base, reduciendo el tamaño del repositorio a 66,8 GB para facilitar el despliegue en infraestructura con memoria limitada.

El modelo se presenta como un pipeline image-text-to-text con arquitectura basada en Qwen3.5 (tag qwen3_5), 27.781.427.952 parámetros totales según los safetensors, y capacidades multimodales de entrada imagen-texto. Incorpora un adaptador LoRA y una componente de transferencia derivada de ThinkingCap-Qwen3.6-27B de BottleCap AI. Está pensado para cargas de trabajo de razonamiento donde el coste por token de salida es determinante, como agentes autónomos o pipelines de código en producción.

La relevancia actual del modelo radica en su enfoque en la eficiencia de tokens de razonamiento: en lugar de aumentar el tamaño del modelo, reduce la verbosidad del proceso de pensamiento. Los benchmarks publicados muestran reducciones de tokens medios de entre el 41 % y el 58,3 % en GPQA-Diamond, con caídas de precisión de apenas décimas. La licencia es swift-open-license-1.0, con acceso restringido (gated), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (tag qwen3_5), con adaptador LoRA y componente de transferencia de ThinkingCap |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); el modelo base dispone de version GGUF |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (acceso restringido, gated) |
| Formato de pesos | safetensors (FP8, compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de la familia Qwen3.5, con pipeline image-text-to-text, lo que indica capacidad de procesar entradas de imagen y texto. Sobre el modelo base Qwen3.8-27B, UkisAI aplicó un proceso de fine-tuning que penaliza el uso de tokens marcadores de razonamiento identificados como desencadenantes de sobrepensamiento (overthinking) en los rollouts de razonamiento de Qwen. El resultado son trazas de pensamiento más cortas y, según la model card, menos errores de sobrepensamiento. Adicionalmente, el entrenamiento incorpora una componente de transferencia derivada de ThinkingCap-Qwen3.6-27B de BottleCap AI. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Esta versión FP8 aplica cuantización de pesos de 8 bits mediante la librería compressed-tensors, lo que reduce el tamaño del repositorio a 66,8 GB. No se detalla si la cuantización afecta a activaciones, ni la configuración exacta de escalas. El modelo conserva el adaptador LoRA del modelo base y las etiquetas think propias del formato de razonamiento de Qwen.

## Capacidades

- Generación de texto y razonamiento multi-paso con trazas de pensamiento reducidas (etiquetas think).
- Razonamiento eficiente en tokens: reducción media de tokens de pensamiento de hasta el 58,3 % en GPQA-Diamond según la model card.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text).
- Capacidades de instrucción y seguimiento de formato evaluadas en IFBench.
- Razonamiento en dominios científicos y de conocimiento general (GPQA-Diamond, MMLU-Pro).
- Razonamiento en chino evaluado en C-Eval.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y multi-step reasoning: no confirmado explícitamente, aunque el formato de razonamiento con etiquetas think es compatible con flujos agénticos.
- Capacidades multilingües: no disponibles; C-Eval sugiere competencia en chino, pero no se detalla la lista de idiomas.

## Casos de uso

- Razonamiento científico asistido: el modelo puede resolver preguntas de nivel experto en física, química y biología, con una puntuación de 88,28 % en GPQA-Diamond y un coste de tokens un 41 % inferior al base, adecuado para herramientas de investigación que necesitan respuestas razonadas con presupuesto de tokens ajustado.
- Generación y revisión de código en producción: la model card incluye una demostración con un prompt de LiveCodeBench v6, lo que sugiere uso en tareas de código; la reducción de tokens de pensamiento disminuye la latencia y el coste por consulta en pipelines de CI/CD.
- Evaluación de conocimiento general en inglés y chino: con 84,95 % en MMLU-Pro y 90,62 % en C-Eval, es adecuado para sistemas de preguntas y respuestas multilingües (inglés-chino) en entornos educativos o de soporte interno.
- Seguimiento de instrucciones complejas: con 71,80 % en IFBench, puede emplearse en sistemas que requieren cumplir restricciones de formato y contenido en prompts largos, como generación de informes estructurados.
- Asistentes con entrada multimodal: al ser un pipeline image-text-to-text, puede integrarse en herramientas que reciben capturas, diagramas o documentos escaneados junto con instrucciones textuales, por ejemplo en soporte técnico o análisis de documentación.
- Despliegue en infraestructura con VRAM limitada: la cuantización FP8 reduce el peso a 66,8 GB, lo que permite servir el modelo en nodos con una o dos GPU de 80 GB, abaratando el coste de inferencia frente a la versión BF16.
- Agentes de razonamiento con presupuesto de tokens: la reducción de tokens de pensamiento (hasta 58,3 % en mediana en GPQA-Diamond) lo hace adecuado para bucles agénticos donde cada paso consume tokens y el coste acumulado es crítico.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo base Qwen3.8-27B en BF16 con el mismo modelo más el adaptador Swift (no se especifica si la evaluación se realizó sobre la versión FP8):

| Benchmark | Base | Swift | Tokens medios base | Tokens medios Swift | Reduccion media | Reduccion mediana |
|---|---|---|---|---|---|---|
| GPQA-Diamond | 88,38 % | 88,28 % | 15.014 | 8.855 | 41,0 % | 58,3 % |
| MMLU-Pro | 85,47 % | 84,95 % | 2.980 | 1.603 | 46,2 % | 28,3 % |
| C-Eval | 90,00 % | 90,62 % | 1.492 | 804 | 46,1 % | 19,3 % |
| IFBench | 73,53 % | 71,80 % | 8.052 | 4.657 | 42,2 % | 50,5 % |

La model card indica que la tabla está truncada en la información proporcionada y que la evaluación se limita a la comparación base frente a base más adaptador. No se han publicado resultados de benchmarks específicos para la versión FP8 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 66,8 GB en FP8, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: una GPU de 80 GB (A100 80GB, H100 80GB) permite cargar el modelo con margen; dos GPU de 48 GB (L40S, A6000) o dos de 40 GB podrían ser suficientes con paralelismo de tensor, aunque no se confirma en la información disponible.
- GPU de consumo: no cabe en GPU de consumo de 24 GB (RTX 4090) ni de 32 GB en FP8 sin offloading a CPU o paralelismo multi-GPU; no se dispone de datos de rendimiento con offloading.
- Opciones de despliegue: transformers (librería declarada), con soporte de compressed-tensors; endpoints_compatible según los tags. No se confirma soporte de vLLM, TGI, llama.cpp u Ollama para esta versión FP8; el modelo base dispone de versión GGUF.
- Latencia y throughput: no disponibles. La model card menciona una aceleración de 1,95x atribuida a la reducción de tokens de pensamiento, no a la cuantización FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen3.8-27b-FP8 (este) | 27,78 B | no disponible | GPQA-Diamond 88,28 %; MMLU-Pro 84,95 % | swift-open-license-1.0 (gated) | Hugging Face, FP8 |
| Qwen3.8-27B (base) | 27 B (aproximado) | no disponible | GPQA-Diamond 88,38 %; MMLU-Pro 85,47 % | no disponible | Hugging Face, BF16 y GGUF |
| ThinkingCap-Qwen3.6-27B | 27 B (aproximado) | no disponible | no disponible | no disponible | Hugging Face |

El modelo base Qwen3.8-27B obtiene puntuaciones ligeramente superiores en GPQA-Diamond, MMLU-Pro e IFBench, pero consume entre un 41 % y un 46 % más de tokens medios. ThinkingCap-Qwen3.6-27B es la fuente de la componente de transferencia del entrenamiento de Swift, pero no se dispone de sus resultados para una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia swift-open-license-1.0 con acceso restringido (gated): es necesario solicitar acceso y revisar los términos antes de cualquier uso comercial; la licencia no es de código abierto estándar.
- La model card indica que los benchmarks comparan el modelo base BF16 con el adaptador Swift; no hay datos de rendimiento específicos de la cuantización FP8, por lo que puede existir una degradación adicional no documentada.
- Riesgo de alucinación inherente a los modelos de razonamiento; la reducción de tokens de pensamiento podría aumentar el riesgo en tareas que requieren cadenas de razonamiento largas, aunque la model card afirma que se observan menos errores de sobrepensamiento.
- Idiomas soportados no documentados; la evaluación en C-Eval sugiere competencia en chino, pero no se garantiza cobertura multilingüe amplia.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- El repositorio tiene 28 descargas y 0 likes, lo que indica una validación comunitaria muy limitada; no se dispone de informes independientes de calidad.
- El tag gated: true implica que el acceso puede requerir aprobación manual, con posibles demoras en producción.
- Soporte de tool calling y despliegue en servidores de inferencia de alto rendimiento (vLLM, TGI) no confirmado para esta versión FP8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vwdubb/Swift-Qwen3.8-27b-FP8
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Licencia: https://huggingface.co/ukisai/Swift-Qwen3.8-27b/blob/main/LICENSE
- Web de UkisAI: https://ukisai.com
- Página de producto Swift: https://ukisai.com/products/swift
- Versión GGUF del modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-27B-GGUF
- ThinkingCap-Qwen3.6-27B (BottleCap AI): https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.6-27B
