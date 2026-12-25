# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B es un modelo de lenguaje de 4.116.202.816 parámetros (4B) desarrollado por NVIDIA, publicado el 22 de diciembre de 2026. Su rasgo diferencial es que emplea una arquitectura híbrida de "looped hybrid gated delta product (GDP)" con atención: un mismo bloque de capas compartido se aplica de forma recurrente k veces durante la inferencia (k de 1 a 4), de modo que el coste de cómputo por token puede ajustarse por petición sin cambiar de checkpoint ni reentrenar.

El modelo resuelve el problema de escalar la capacidad de razonamiento con un presupuesto fijo de parámetros: en lugar de añadir pesos, multiplica el cómputo por token reutilizando el bloque compartido. Según la model card, con cuatro bucles alcanza 94,6 en AIME25 frente a 74,8 con un solo bucle, y 65,5 en SWE-bench Verified frente a 47,1, con menos tokens generados. Soporta hasta 256K tokens de contexto y está entrenado solo en inglés.

Esta ficha corresponde a la versión GGUF en BF16, empaquetada para llama.cpp, lo que permite ejecutarlo en entornos locales y en GPUs de consumo. La licencia OpenMDW-1.1 autoriza uso comercial y no comercial. En el momento de la consulta acumula 58.433 descargas y 311 "likes" en Hugging Face.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) y atención; bloque recurrente compartido de 24 capas ejecutado k veces (k de 1 a 4) entre un bloque de entrada de 14 capas y un bloque de salida de 14 capas |
| Parámetros totales | 4.116.202.816 (4B) |
| Parámetros activos | No aplica (no es MoE); el cómputo efectivo varía con el número de bucles k |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | GGUF en BF16 (esta versión); el modelo también se publica en BF16 y NVFP4 en otros repositorios |
| Idiomas soportados | Inglés |
| Licencia | OpenMDW-1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (llama.cpp); repositorios hermanos en BF16 y NVFP4 |

## Arquitectura y entrenamiento

Dory2.0-4B es un transformer híbrido que combina capas de gated delta product (GDP) con capas de atención. La topología descrita en la model card es: embeddings de tokens, un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (k entre 1 y 4, elegido por petición), un bloque de salida de 14 capas y la cabeza LM. En cada bucle se suma de nuevo la salida del bloque de entrada (h^in) y se inyecta una condición de bucle c_i que codifica la posición del bucle y el presupuesto total. El entrenamiento usa "Elastic Latent Recurrence", que permite que un único checkpoint opere con distintos presupuestos de cómputo.

Los datasets citados en los metadatos son `nvidia/nemotron-pre-training-datasets` (preentrenamiento) y `nvidia/nemotron-post-training-v3` (postentrenamiento). Las fechas de corte (cutoff) de ambos conjuntos aparecen como "TODO" en la model card, es decir, no están publicadas. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Las innovaciones técnicas documentadas son: inferencia con cómputo elástico (ajuste de k), caché KV de "último bucle" que mantiene el consumo de memoria de atención igual al de un solo bucle independientemente de k, y decodificación autoespeculativa, en la que el propio checkpoint redacta tokens con un bucle y los verifica con más bucles sin modelo borrador adicional.

## Capacidades

- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento de propósito general con presupuesto de cómputo ajustable: 1 a 4 bucles por petición.
- Razonamiento matemático: AIME25, AIME26, IMO-AnswerBench.
- Ingeniería de software: SWE-bench Verified (resolución de tareas de repositorio).
- Evaluación de herramientas y agentes: τ³-Banking y AA-LCR.
- Razonamiento eficiente en tokens: el cómputo extra se invierte en "pensar" en espacio latente en lugar de generar salidas más largas.
- Decodificación autoespeculativa integrada para acelerar la generación.
- Soporte de caché KV reducida (último bucle) para ahorrar memoria en contextos largos.
- Compatible con endpoints y con la librería llama.cpp; dispone de `endpoints_compatible` según los tags del Hub.
- Multilingüe: no disponible; la model card solo declara inglés.
- Vision, audio y tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con hasta 256K tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentación adjunta sin truncar el contexto.
- Resolución de incidencias de código en integración continua: la mejora de 47,1 a 65,5 en SWE-bench Verified al pasar de uno a cuatro bucles permite fijar k=4 en tareas de parcheo y k=1 en tareas triviales para controlar el coste por petición.
- Razonamiento matemático en entornos educativos o de evaluación: con k=4 alcanza 94,6 en AIME25, adecuado para tutores automáticos y generación de soluciones verificadas.
- Agentes financieros o de cuenta bancaria: el buen resultado en τ³-Banking lo hace apto para flujos de atención con herramientas y decisiones multi-paso.
- Despliegue en estaciones de trabajo o portátiles con GPU de consumo: al ser GGUF de 4B en BF16 y compatible con llama.cpp, cabe en GPUs de gama media y permite inferencia local sin servicios en la nube.
- Servicio con presupuesto variable por cliente: un único checkpoint puede servir peticiones de baja latencia (k=1) y peticiones de mayor precisión (k=4) mediante enrutado por petición, sin desplegar modelos distintos.
- Generación con latencia optimizada: la decodificación autoespeculativa del propio checkpoint reduce el coste de decodificación sin necesidad de un modelo borrador separado.
- Procesamiento de documentos largos en inglés: resúmenes y extracción sobre entradas cercanas a 256K tokens aprovechando la caché KV de último bucle para limitar la memoria.

## Benchmarks y rendimiento

Datos extraídos de la model card (solo se han publicado los valores citados explícitamente en el texto; la tabla completa de la model card aparece truncada en la información disponible):

| Benchmark | Dory2.0-4B K=1 | Dory2.0-4B K=4 | Comparativa |
|---|---|---|---|
| AIME25 | 74,8 | 94,6 | El mayor salto al aumentar k |
| SWE-bench Verified | 47,1 | 65,5 | Mejora con el bucle |
| τ³-Banking | no disponible | mejor del grupo comparado | Frente a Qwen3.5 4B/9B, Gemma4 12B/26B-A4B, Qwen3.6 35B-A3B |
| AIME26 | no disponible | mejor del grupo comparado | Ídem |
| IMO-AnswerBench | no disponible | mejor del grupo comparado | Ídem |
| AA-LCR | no disponible | mejor del grupo comparado | Ídem |

La model card indica que, con cuatro bucles, Dory2.0-4B obtiene la puntuación más alta del grupo comparado en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluyendo modelos con muchos más parámetros. Los valores concretos de K=2, K=3 y de los modelos de referencia no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, unos 8,2 GB solo para pesos (4,116 × 2 bytes) más el estado de la caché KV; con cuantización de menor precisión (no incluida en esta versión GGUF, que es BF16) el requisito bajaría a la mitad o menos. El tamaño total del repositorio es de 16,5 GB, ya que puede contener varias variantes de fichero.
- GPU recomendadas: no hay datos específicos publicados en la información disponible. Por tamaño, una GPU de 24 GB (RTX 4090, L40S, A10) permite cargar el BF16 con margen para contexto; GPUs de 16 GB pueden requerir reducir el contexto o usar cuantización inferior.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en tarjetas de 16 GB o más en BF16; en tarjetas de 24 GB con mayor holgura. No hay cifras oficiales de consumo de memoria para cada configuración.
- Opciones de despliegue: llama.cpp (formato nativo de este repo, tag `llama.cpp`), servidores compatibles con endpoints; la versión NVFP4 está pensada para GPUs NVIDIA con aceleración FP4. vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. La model card indica que la decodificación autoespeculativa acelera la generación y que más bucles reducen el número de tokens generados, pero no publica cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Puntos destacados |
|---|---|---|---|---|
| Dory2.0-4B | 4B (cómputo elástico por k=1..4) | 256K | OpenMDW-1.1 | Mejor puntuación del grupo en AIME25, AIME26, IMO-AnswerBench, τ³-Banking y AA-LCR a K=4; GGUF compatible con llama.cpp |
| Qwen3.5 4B | 4B | no disponible | no disponible | Referencia de mismo tamaño en la tabla de la model card; superado en los benchmarks citados |
| Qwen3.5 9B | 9B | no disponible | no disponible | Referencia de tamaño superior; superado en los benchmarks citados |
| Gemma4 12B | 12B | no disponible | no disponible | Referencia de tamaño superior; superado en los benchmarks citados |
| Gemma4 26B-A4B | 26B totales / 4B activos (MoE) | no disponible | no disponible | Referencia MoE de mayor tamaño; superado en los benchmarks citados |
| Qwen3.6 35B-A3B | 35B totales / 3B activos (MoE) | no disponible | no disponible | Referencia MoE de mayor tamaño; superado en los benchmarks citados |

Solo están disponibles los nombres y tamaños de los modelos de comparación; sus datos de licencia, contexto y valores de benchmarks no figuran en la información proporcionada.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está validado.
- Licencia: OpenMDW-1.1 permite uso comercial y no comercial, pero los términos de descarga están gobernados por dicha licencia, por lo que conviene revisar el texto completo antes de implementarlo en producción.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Alucinación: no hay datos de evaluación de alucinación; el modelo es de propósito general en 4B, con el riesgo asociado al tamaño.
- Fechas de corte de los datos de entrenamiento: aparecen como "TODO" en la model card, por lo que se desconoce el conocimiento temporal del modelo.
- Coste de cómputo: aumentar k incrementa el cómputo por token; el equilibrio entre precisión y coste debe calibrarse por caso de uso. La model card afirma que con dos bucles baja el coste por tarea resuelta en la mayoría de los benchmarks frente a un bucle, sin cifras detalladas disponibles.
- Caché KV: la memoria de atención se mantiene en el nivel de un bucle solo si se activa la caché KV de último bucle; sin ella, el consumo crece con k.
- Versión GGUF en BF16: el tamaño de 16,5 GB del repositorio implica un requisito de almacenamiento y memoria mayor que otras cuantizaciones.
- No se ha publicado información sobre soporte de tool calling, visión, audio ni multilingüismo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Hugging Face (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/dory2.0/
- Paper (arXiv): https://arxiv.org/abs/2610.12582
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Página de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Datasets: `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3` (en Hugging Face)
