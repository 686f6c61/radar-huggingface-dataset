# netprojects/Ternary-Bonsai-2.5-27B-mlx-1.75bit

## Resumen

Ternary-Bonsai-2.5-27B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) del modelo prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit, publicado por el usuario netprojects. El modelo original es un transformer ternario de 27B parámetros de PrismML, donde cada peso empaquetado toma valores -1, 0 o +1 multiplicados por una escala por grupo. Esta versión reorganiza los códigos de 2 bits del original en un formato de 5 pesos por byte (1,75 bits por peso incluyendo la escala fp16 de grupo), reduciendo el tamaño de los ficheros de pesos de 8,60 GB a 7,00 GB.

La relevancia de este reempaquetado es práctica: permite ejecutar un modelo de 27B parámetros en Apple Silicon con un 20% menos de almacenamiento y menor huella de memoria en el modo `small`, sin recuantizar nada. El autor verifica que los primeros 32 tokens greedy coinciden con el modelo original en ambos modos, por lo que las métricas de calidad del modelo base se mantienen sin cambios. El pipeline declarado es image-text-to-text, con torre de visión intacta y soporte de conversación multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (base: Ternary-Bonsai-2.5-27B) |
| Parametros totales | 27B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria empaquetada a 1,75 bits por peso (5 pesos/byte + escala fp16 por grupo); modo `fast` desempaqueta a 2 bits MLX estándar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de empaquetado `mlx-ternary-pack`, 401 capas empaquetadas) |

## Arquitectura y entrenamiento

El modelo base es un transformer ternario de 27B parámetros desarrollado por PrismML. En un modelo ternario, cada peso se restringe a tres valores (-1, 0, +1) multiplicados por una escala por grupo, lo que reduce drásticamente el coste de almacenamiento y de cómputo en hardware adecuado. El build original de MLX almacena esos pesos como códigos de 2 bits; este reempaquetado los reorganiza en 5 pesos por byte (1,75 bits por peso con la escala fp16 de grupo), logrando un 20% de reducción en el tamaño de los ficheros.

No se ha recuantizado nada: los pesos empaquetados son exactamente los originales. El autor comprobó que los primeros 32 tokens greedy coinciden con el modelo original en ambos modos de ejecución (`small` y `fast`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La torre de visión se mantiene sin cambios respecto al original, lo que habilita el pipeline image-text-to-text.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de visión heredada del modelo base.
- Ejecución en dos modos: `small` (pesos empaquetados en memoria, menor consumo) y `fast` (desempaquetado a 2 bits MLX estándar al cargar, velocidad estándar).
- Servidor compatible con la API de OpenAI mediante `mlx-ternary-pack server`.
- Integración con `mlx-lm` y `mlx-vlm` mediante el parche `mlx_ternary_pack.patch_mlx_lm()`.
- Capacidades de razonamiento, código o tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en Macs con memoria unificada suficiente (los pesos ocupan 7 GB en disco), lo que permite ejecutar un modelo de 27B parámetros en un portátil o Mac Studio sin GPU dedicada.
- Aplicaciones multimodales en local: gracias a la torre de visión, se puede usar para describir imágenes, responder preguntas sobre capturas o documentos escaneados mediante `mlx-ternary-pack vlm-generate`.
- Servidor local compatible con OpenAI: el subcomando `server` expone una API compatible con OpenAI en un puerto local, útil para prototipos de aplicaciones que ya hablan con la API de OpenAI y quieren sustituir el backend por un modelo local.
- Evaluación de modelos ternarios: investigadores que estudian cuantización extrema pueden usar este reempaquetado para comparar el comportamiento de un modelo ternario de 27B frente a sus equivalentes de mayor precisión.
- Despliegue con restricciones de memoria: el modo `small` mantiene los pesos empaquetados en memoria, lo que reduce la huella y permite ejecutar el modelo en equipos con menos RAM unificada que los necesarios para el build de 2 bits.
- Prototipado de asistentes conversacionales: el modo `chat` ofrece una interfaz de conversación directa para pruebas de diálogo multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor únicamente reporta que los primeros 32 tokens greedy coinciden con el modelo original en ambos modos, y que el modo `small` decodifica a aproximadamente el 90-95% de la velocidad del build 2-bit estándar.

## Requisitos de hardware

- VRAM/RAM unificada estimada: los pesos ocupan 7,00 GB en disco; en modo `small` la memoria necesaria se aproxima a ese tamaño más los buffers de inferencia. En modo `fast` se desempaqueta a 2 bits MLX estándar, con el consumo de memoria correspondiente al build original de 2 bits.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente. No está pensado para GPUs NVIDIA o AMD, ya que depende de MLX.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere Apple Silicon. En Macs con 16 GB de memoria unificada o más debería ser viable en modo `small`.
- Opciones de despliegue: `mlx-ternary-pack` (CLI `generate`, `chat`, `server`, `vlm-generate`), o `mlx-lm`/`mlx-vlm` con el parche `mlx_ternary_pack.patch_mlx_lm()`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que el modo `small` alcanza aproximadamente el 90-95% de la velocidad del build 2-bit estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-2.5-27B-mlx-1.75bit | 27B (no verificado) | no disponible | 1,75 bits ternaria empaquetada | Apache 2.0 | Hugging Face (MLX) |
| prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit | 27B (no verificado) | no disponible | 2 bits ternaria | Apache 2.0 | Hugging Face (MLX) |
| Otros modelos de 27B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable en la información disponible es el modelo base del que deriva este reempaquetado: mismo modelo, misma licencia, misma calidad, pero con 8,60 GB de pesos frente a 7,00 GB.

## Limitaciones y advertencias

- Requiere `mlx-ternary-pack`: `mlx-lm` y `mlx-vlm` estándar no pueden cargar esta carpeta por sí solos.
- Exclusivo de Apple Silicon: depende de MLX, por lo que no se puede desplegar en GPUs NVIDIA, AMD ni en CPU convencional.
- El modo `fast` desempaqueta a 2 bits al cargar, perdiendo la ventaja de memoria del reempaquetado (aunque mantiene la ventaja de almacenamiento en disco).
- El modo `small` decodifica a aproximadamente el 90-95% de la velocidad del build 2-bit estándar, por lo que hay una pequeña penalización de latencia.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto del modelo base.
- El recuento de parámetros (27B) proviene del nombre del modelo y no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación muy reciente o poco adoptada; conviene validar su comportamiento en producción.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los ficheros de licencia y aviso originales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2.5-27B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Repositorio de la herramienta de empaquetado: https://github.com/internet-projects/mlx-ternary-pack
- Sitio del autor: https://netprojects.com
- Paper, blog o demo: no disponibles en la información proporcionada.
