# SLM-Records/HuggingFaceTB__SmolLM-135M

## Resumen
SmolLM-135M es el miembro más pequeno de la familia SmolLM, una serie de modelos de lenguaje de 135M, 360M y 1.7B parámetros desarrollada por Hugging Face (equipo de Loubna Ben Allal, Anton Lozhkov, Elie Bakouch, Leandro von Werra y Thomas Wolf). Resuelve el problema de disponer de un modelo de generacion de texto de calidad razonable en entornos con recursos muy limitados, como CPU, navegador o dispositivos de borde, manteniendo un coste de inferencia minimo.

El modelo se ha entrenado sobre Cosmo-Corpus, un dataset curado de aproximadamente 252.000 millones de tokens compuesto por Cosmopedia v2 (28B tokens sinteticos generado con Mixtral), Python-Edu (4B tokens de codigo Python educativo de The Stack) y FineWeb-Edu (220B tokens deduplicados de contenido web educativo). Con 134.515.008 parámetros, bfloat16 en entrenamiento y 600.000 pasos sobre 600.000 millones de tokens, es un ejemplo de modelo pequeno pero entrenado con un presupuesto de computo muy superior al tipico para su tamano (64 GPU H100).

Su relevancia actual reside en que demuestra que un modelo de 135M entrenado con datos de alta calidad compite con modelos mas grandes de su categoria en razonamiento comun y conocimiento del mundo, y ademas se distribuye con licencia Apache 2.0, sin restricciones de uso comercial y en formatos ligeros (safetensors y ONNX) aptos para despliegue en el navegador o en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo Llama) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16, float16, int8 y int4 (bitsandbytes) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
SmolLM-135M es un transformer decoder-only con arquitectura de la familia Llama, implementado en el framework Nanotron de Hugging Face. El entrenamiento se realizo en precision bfloat16 durante 600.000 pasos, procesando un total de 600.000 millones de tokens, sobre 64 GPU H100. El tokenizador empleado es HuggingFaceTB/cosmo2-tokenizer.

Los datos de entrenamiento proceden de Cosmo-Corpus, con tres componentes principales: Cosmopedia v2 (28B tokens de libros de texto e historias sinteticas generadas con Mixtral), Python-Edu (4B tokens de muestras educativas de Python extraidas de The Stack) y FineWeb-Edu (220B tokens de paginas web educativas deduplicadas). La model card no detalla si hubo fases de RLHF o DPO, por lo que no se puede confirmar; la informacion disponible solo cubre el preentrenamiento.

Un caveat importante documentado por el propio autor: el repositorio contiene una version convertida del modelo original entrenado en Nanotron, y el equipo ha observado una pequena diferencia de rendimiento entre el checkpoint convertido (transformers) y el original (nanotron), que estan trabajando en resolver.

## Capacidades
- Generacion de texto autoregresiva en ingles.
- Completado de codigo, especialmente Python, gracias a los 4B tokens de Python-Edu en el entrenamiento.
- Razonamiento basico de sentido comun y conocimiento del mundo, segun la model card.
- Capacidad de responder en formato de pregunta-respuesta y seguir instrucciones simples, aunque el modelo es un modelo base preentrenado, no un modelo ajustado para chat.
- No se documenta soporte de tool calling, function calling, agentes, decodificacion especulativa ni modo de razonamiento extendido.
- Soporte multilingue: limitado al ingles segun los metadatos; no se declaran otros idiomas.
- Despliegue en transformers, text-generation-inference y ONNX Runtime, segun las etiquetas del repositorio.

## Casos de uso
- Completado de codigo en el editor: el modelo puede autocompletar funciones y snippets de Python con baja latencia gracias a sus 135M parametros y a los 4B tokens de codigo educativo en el entrenamiento, integrándose en Extensiones de editor o herramientas de autocompletado en local.
- Generacion de texto en CPU o dispositivos sin GPU: con un peso en bfloat16 de unos 269 MB (y unos 109 MB en int4 segun la model card), puede ejecutarse en portatiles, Raspberry Pi o contenedores pequenos para tareas de generacion de texto y resumen.
- Prototipado rapido de pipelines NLP: util como modelo de referencia para validar una pipeline de transformers antes de escalar a un modelo mayor, ya que el coste de carga e inferencia es minimo.
- Generacion de texto en el navegador: el repositorio incluye pesos ONNX y la licencia Apache 2.0 permite incrustarlo en aplicaciones web con ONNX Runtime Web para tareas de autocompletado o generacion de texto sin servidor.
- Filtrado y clasificacion de contenido educativo: al haber sido entrenado sobre FineWeb-Edu y Cosmopedia, puede utilizarse como generador de ejemplos sinteticos o para puntuar textos educativos en pipelines de curacion de datasets.
- Aplicaciones de borde y embebidos: con la cuantizacion a 4 bits el footprint baja a unos 110 MB, lo que permite ejecutar inferencia en dispositivos con poca memoria para tareas de generacion corta (respuestas cortas, continuacion de texto, titulares).
- Educacion y demos de transformers: por su tamano reducido y su licencia permisiva, es un modelo adecuado para tutoriales, ejercicios de fine-tuning y demos de despliegue con TGI o ONNX.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de SmolLM para los detalles de evaluacion, pero no incluye tablas con puntuaciones concretas (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 269 MB en bfloat16 (según la model card el footprint con torch_dtype bfloat16 es de 269,03 MB), 162,87 MB en int8 y 109,78 MB en int4; el peso completo en precision total es de unos 12,6 GB (footprint reportado en la model card), lo que refleja la carga en fp32.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para inferencia en precision reducida; funcionan H100, A100, RTX 4090, RTX 3060 o T4 sin problema.
- Cabe en cualquier GPU consumer, e incluso en CPU e iGPU, porque el footprint en bfloat16 es de aproximadamente 269 MB.
- Opciones de despliegue: transformers (AutoModelForCausalLM), text-generation-inference (etiqueta text-generation-inference), ONNX Runtime (pesos ONNX incluidos en el repo), y frameworks compatibles con safetensors; la model card no menciona llama.cpp, Ollama ni vLLM, aunque cabria esperar compatibilidad por la arquitectura Llama, no confirmada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| SmolLM-135M | 134,5M | no disponible | en | Apache 2.0 | safetensors, ONNX | Hugging Face |
| SmolLM-360M | 360M (familia SmolLM) | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face |
| SmolLM-1.7B | 1,7B (familia SmolLM) | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face |
| Alternativas de 100-200M | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo confirma los tres tamanos de la familia SmolLM (135M, 360M y 1.7B); no se proporcionan datos comparativos de benchmarks frente a otros modelos de la misma categoria.

## Limitaciones y advertencias
- El modelo es de tipo base preentrenado: no esta ajustado para conversacion ni para seguir instrucciones complejas, por lo que no debe usarse como asistente sin fine-tuning adicional.
- Idioma: entiende y genera principalmente en ingles; el comportamiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Riesgo de alucinacion: la model card advierte de que el contenido generado puede no ser factualmente preciso, logicamente consistente ni estar libre de sesgos presentes en los datos de entrenamiento.
- Sesgos: provienen de Cosmo-Corpus (web educativo, textos sinteticos de Mixtral y codigo Python); no se documenta un análisis especifico de sesgos.
- Diferencia de rendimiento documentada: el checkpoint convertido de transformers rinde ligeramente peor que el modelo original entrenado en Nanotron, segun el propio autor.
- Licencia Apache 2.0: permite uso comercial sin restricciones de atribucion mas alla de las habituales; no se imponen clausulas de uso adicionales en la informacion disponible.
- Para produccion: dado su tamano, la calidad y coherencia de respuestas largas es limitada; debe usarse como herramienta auxiliar y verificar la salida, tal como recomienda la model card.
- La longitud de contexto no esta documentada; no asumir ventanas largas sin validar.

## Enlaces
- Repositorio del modelo: https://huggingface.co/SLM-Records/HuggingFaceTB__SmolLM-135M
- Repositorio original: https://huggingface.co/HuggingFaceTB/SmolLM-135M
- Blog de SmolLM: https://huggingface.co/blog/smollm
- Tokenizador: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Framework de entrenamiento Nanotron: https://github.com/huggingface/nanotron/tree/main
- Dataset: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Imagen de portada: https://huggingface.co/datasets/HuggingFaceTB/images/resolve/main/banner_smol.png
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
