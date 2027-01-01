# SLM-Records/BananaMind__MiniBananaMind-v2-9M

## Resumen

MiniBananaMind-v2-9M es un modelo de lenguaje causal de enfoque educativo, entrenado desde cero por el usuario SLM-Records (con referencias internas a la familia BananaMind) sobre el subconjunto `sample-10BT` del dataset FineWeb-Edu. Con aproximadamente 8,9 millones de parámetros, se posiciona en la categoría de los "small language models" (SLM), pensados para experimentación, investigación sobre arquitecturas personalizadas y despliegue en entornos con recursos muy limitados.

Emplea una arquitectura decodificadora de estilo Llama implementada con código propio (`custom_code`), con 9 capas, dimensión oculta de 256 y 8 cabezas de atención con 2 cabezas KV (GQA). El vocabulario es un tokenizador BPE a nivel de byte de 8.192 tokens, y la ventana de contexto alcanza los 2.048 tokens. El entrenamiento se realizó en precisión BF16 y consumió aproximadamente 3.54B de tokens tras retokenizar el corpus.

Su relevancia radica en ser un ejemplo reproducible y ligero de entrenamiento "from scratch" completado en hardware de consumo (una RTX 5070 Ti en 4 horas y 34 minutos) y publicado bajo licencia Apache 2.0. No obstante, sus resultados en benchmarks (media del 32,41% en cinco tareas) lo sitúan muy por debajo de modelos de tamaño similar mejor entrenados, lo que debe tenerse en cuenta antes de considerarlo para aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador causal de estilo Llama (custom Llama-style decoder) |
| Parametros totales | 8.884.992 (~8,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se documenta BF16 en entrenamiento y ejemplo de uso en float16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura: 9 capas, hidden size 256, intermediate size 768, 8 cabezas de atencion, 2 cabezas KV (GQA), vocabulario de 8.192 tokens con tokenizador BPE a nivel de byte. Checkpoint publicado: `checkpoint-6755` (tambien denominado `leaf-alpha`).

## Arquitectura y entrenamiento

El modelo es un transformer decodificador causal de 9 capas con una disposicion de estilo Llama: dimension oculta de 256, capa intermedia de 768, 8 cabezas de atencion y 2 cabezas KV, lo que implica attention grouped-query (GQA) con una proporcion de 4:1. No incorpora atencion lineal, SSM ni componentes hibridos; es una pila transformer convencional con implementacion propia cargada mediante `trust_remote_code=True`.

El entrenamiento se realizo desde cero sobre el subconjunto `sample-10BT` de `HuggingFaceFW/fineweb-edu`, texto web de dominio educativo, tras retokenizar con el tokenizador BPE de 8.192 tokens. Se procesaron aproximadamente 3.54 mil millones de tokens en precision BF16. La model card indica que no se usaron conjuntos de benchmarks durante el entrenamiento, pero no documenta etapas de RLHF, DPO ni SFT, ni ninguna innovacion tecnica destacable mas alla del propio entrenamiento from scratch con arquitectura personalizada.

## Capacidades

- Generacion de texto autoregresiva en ingles, con decodificacion greedy o por muestreo (`temperature`, `top_p`).
- Modelado de lenguaje causal para continuacion de prompts cortos y medios, dentro de una ventana de 2.048 tokens.
- Razonamiento aritmetico basico limitado: la tarea ArithMark-2 reporta un 25,32% de acierto.
- Capacidad de responder a tareas de sentido comun simples, con resultados bajos (HellaSwag 27,04%, ARC-Easy 33,92%, PIQA 55,06%).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre arquitecturas personalizadas: el modelo sirve como referencia reproducible de un transformer causal de ~9M entrenado desde cero con codigo propio, util para validar implementaciones de GQA, tokenizadores BPE pequenos y pipelines de entrenamiento en una sola GPU.
- Experimentacion en entornos academicos con presupuesto minimo: al entrenarse en una RTX 5070 Ti en menos de 5 horas y ocupar decenas de megabytes, permite ciclos rapidos de modificacion y reentrenamiento para estudiantes que quieran estudiar el efecto de cambios en capas, heads o datos.
- Pruebas de infraestructura de inferencia: adecuado para validar despliegues con `trust_remote_code`, transformers, o conversiones a GGUF en llama.cpp, comprobando el funcionamiento de pipelines antes de escalar a modelos mayores.
- Demostraciones educativas del funcionamiento de los modelos de lenguaje: sirve para ilustrar de forma practica conceptos como tokenizacion BPE a nivel de byte, perplexidad o el impacto del volumen de datos en el rendimiento.
- Generacion de texto de baja latencia en dispositivos muy limitados (CPU, Raspberry Pi o moviles), siempre que la calidad exigida sea muy baja, ya que el modelo cabe en memoria sin cuantizacion significativa.
- Generacion de completados de texto dentro de un dominio educativo en ingles para tareas de exploracion o prototipado, dado su entrenamiento sobre FineWeb-Edu.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---:|
| HellaSwag | acc_norm | 27,04% |
| ARC-Easy | acc_norm | 33,92% |
| ARC-Challenge | acc_norm | 20,73% |
| PIQA | acc | 55,06% |
| ArithMark-2 | acc | 25,32% |
| Media de las 5 tareas | - | 32,41% |

No se proporcionan comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en BF16 (8,9M parametros), y alrededor de 20-40 MB en cuantizacion de 4-8 bits (estimacion a partir del numero de parametros; no hay datos de cuantizacion publicados).
- GPU recomendadas: cualquier GPU con mas de 1 GB de VRAM es suficiente; incluso CPUs y dispositivos embebidos pueden ejecutarlo.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 5070 Ti, GTX 1650, aspirantes integradas) y en Apple Silicon.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unico metodo documentado). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo de 9M podria convertirse a GGUF.
- Latencia y throughput estimados: no disponible. El autor indica que el entrenamiento completo se realizo en una RTX 5070 Ti en 4 horas y 34 minutos, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia de categoria, los SLM de ~10M entrenados sobre corpus web de escala comparable suelen presentar rendimientos en HellaSwag y ARC superiores al 27-34% obtenido aqui, aunque no hay datos especificos para contrastar.

## Limitaciones y advertencias

- Rendimiento muy bajo en tareas de sentido comun y aritmetica: HellaSwag 27,04% y ARC-Challenge 20,73% estan cerca del azar en tareas de opcion multiple (~25%), lo que indica que la calidad del texto generado sera pobre y propensa a incoherencias.
- Riesgo elevado de alucinacion y texto sin sentido, dado el tamano tan reducido y el escaso numero de tokens de entrenamiento (~3.54B).
- Solo ingles; no soporta otros idiomas.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de incluir aviso de licencia y atribucion; sin embargo, el modelo se distribuye con codigo personalizado (`trust_remote_code`), lo que exige revisar y confiar en ese codigo antes de ejecutarlo.
- No dispone de etapas de alineacion (RLHF/SFT/DPO) documentadas, por lo que no es seguro ni esta optimizado para instrucciones.
- No apto para produccion en tareas que requieran contenido fiable sin revision; debe tratarse como un objeto de investigacion.
- Checkpoint especifico (`checkpoint-6755`) sin informacion sobre la curva de entrenamiento completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/BananaMind__MiniBananaMind-v2-9M
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
