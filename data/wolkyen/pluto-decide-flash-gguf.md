# Wolkyen/Pluto-Decide-Flash-GGUF

## Resumen

Pluto Decide Flash es una familia de cuantizaciones GGUF ultracompactas de un modelo de decisión por selección, desarrollada por Wolkyen y publicada bajo el identificador `Wolkyen/Pluto-Decide-Flash-GGUF`. Se trata de un ajuste fino (finetune) del modelo base `LiquidAI/LFM3-1.7B`, orientado a tareas de clasificación y decisión entre 2 y 5 opciones (etiquetadas de `A` a `E`), con un pipeline declarado de `text-classification`. El modelo no genera texto libre: lee el logit del token de respuesta en una pasada única y devuelve una única etiqueta de forma determinista.

La propuesta de valor es el tamaño y la velocidad: con 1.728.801.600 parámetros totales en el modelo base, las cuantizaciones Flash ocupan entre 0,71 y 1,0 GiB y requieren del orden de 0,9 a 1,1 GB de RAM o VRAM, lo que permite ejecutarlas en hardware muy modesto. La model card reporta velocidades de prefill de hasta 8.181 tok/s y de decodificación de hasta 237 tok/s en una RTX 3060, con una precisión global que va del 59,17 % al 87,50 % según el nivel de cuantización.

Es relevante ahora porque cubre un nicho concreto: clasificación y enrutamiento de decisiones de latencia ultrabaja y coste mínimo, compatible con el ecosistema `pplx-decider` y con la infraestructura de llama.cpp/llama-server. Este repositorio aloja únicamente las tres variantes Flash (IQ3_XS, IQ2_XS e IQ1_M); las cinco variantes Main se publican en un repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (finetune del modelo base LiquidAI/LFM3-1.7B; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como especificacion formal; en la evaluacion se usa `-c 1024` y se menciona un rango de `-c 512` a `-c 2048` |
| Tipos de cuantizacion | IQ3_XS, IQ2_XS, IQ1_M (en este repositorio); Q8_0, Q4_K_M, Q4_0, IQ3_M, IQ3_XS en el repositorio Main |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (etiquetada como `other` con `license_name: lfm1.0`) |
| Formato de pesos | GGUF (con matriz de importancia compartida `Pluto-Decide.imatrix`) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion proporcionada. El modelo es un finetune del base `LiquidAI/LFM3-1.7B`, con relacion declarada `base_model_relation: finetune`, y el pipeline asignado es `text-classification`. La model card no describe el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable no está en la arquitectura sino en el modo de inferencia: el modelo funciona como un "decider" compatible con `pplx-decider`, resolviendo tareas `choice`, `noul` y `score` mediante lectura del logit del código de respuesta (`A`–`E`) en una pasada única, con generación determinista de un solo token. Las cuantizaciones se generan con una matriz de importancia compartida (`Pluto-Decide.imatrix`, 3.641.056 bytes, SHA-256 `e0a75c0e61389c64a803103052b10ad542078f82a6f0bf72263b95e2c3ed49f9`), lo que sugiere un proceso de cuantización tipo imatrix. No se detalla si el modelo base emplea atención lineal u otra variante.

## Capacidades

- Decisión entre 2 y 5 opciones (`choice`) con lectura de logit del código de respuesta `A`–`E`.
- Tareas `noul` y `score` dentro del esquema `pplx-decider`.
- Clasificación de texto: la model card reporta resultados específicos en clasificación de temas (dbpedia_14) y en QA de conocimiento (ARC-Challenge) y sentido común (commonsense_qa).
- Generación determinista de un solo token (sin decodificación libre de texto).
- Inferencia en una sola pasada, sin razonamiento multi-step ni cadena de pensamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al inglés (`en`).

## Casos de uso

- Enrutamiento de decisiones en pipelines: dado un conjunto de 2 a 5 opciones predefinidas, el modelo selecciona una etiqueta en una sola pasada, lo que lo hace adecuado para clasificadores de intención o selectores de rama con latencia mínima.
- Clasificación de temas y categorización de documentos: la model card reporta un 100 % en clasificación de temas con IQ3_XS e IQ2_XS, por lo que encaja en el etiquetado de contenidos con vocabulario cerrado.
- Filtrado y triaje de consultas: con ~1 GB de VRAM puede desplegarse junto a otros servicios para decidir si una consulta va a un modelo grande, a un humano o a una cola, reduciendo coste frente a un LLM generativo.
- Evaluación automática de respuestas de opción múltiple: útil para validar benchmarks tipo ARC o commonsense_qa en entornos con recursos limitados, leyendo directamente el código de respuesta.
- Despliegue en el borde o en contenedores pequeños: al requerir ~0,9–1,1 GB de RAM/VRAM, puede ejecutarse en instancias de bajo coste o en dispositivos con GPU integrada para decisiones locales.
- Prototipado rápido de clasificadores: sirve como baseline determinista y reproducible (sin muestreo) para comparar con clasificadores entrenados específicamente antes de invertir en ellos.
- Moderación o scoring binario/multiclase: el soporte de tareas `score` permite asignar puntuaciones a pares de entrada y opción en flujos de ranking sencillos.

## Benchmarks y rendimiento

Resultados de precisión reportados en la model card sobre 120 preguntas retenidas (seed=42, reparto equilibrado de slots A–E; 3 temas × 4 recuentos de opciones × 10 preguntas):

| Modelo | Global (120) | Sentido comun (40) | QA ciencia (40) | Clasif. temas (40) | 2 opciones (30) | 3 opciones (30) | 4 opciones (30) | 5 opciones (30) |
|---|---|---|---|---|---|---|---|---|
| Pluto-Decide-Flash_IQ3_XS | 87,50 % | 87,50 % | 75,00 % | 100,00 % | 96,67 % | 93,33 % | 86,67 % | 73,33 % |
| Pluto-Decide-Flash_IQ2_XS | 76,67 % | 67,50 % | 62,50 % | 100,00 % | 83,33 % | 76,67 % | 83,33 % | 63,33 % |
| Pluto-Decide-Flash_IQ1_M | 59,17 % | 55,00 % | 37,50 % | 85,00 % | 66,67 % | 66,67 % | 56,67 % | 46,67 % |
| Pluto-Decide-Q8_0 | 87,50 % | 77,50 % | 85,00 % | 100,00 % | 93,33 % | 90,00 % | 80,00 % | 86,67 % |
| Pluto-Decide-Q4_K_M | 87,50 % | 77,50 % | 85,00 % | 100,00 % | 93,33 % | 93,33 % | 80,00 % | 83,33 % |
| Pluto-Decide-Q4_0 | 87,50 % | 80,00 % | 82,50 % | 100,00 % | 96,67 % | 90,00 % | 80,00 % | 83,33 % |
| Pluto-Decide-IQ3_M | 87,50 % | 85,00 % | 77,50 % | 100,00 % | 93,33 % | 93,33 % | 86,67 % | 76,67 % |
| Pluto-Decide-IQ3_XS | 89,17 % | 87,50 % | 80,00 % | 100,00 % | 96,67 % | 93,33 % | 86,67 % | 80,00 % |

Velocidad medida en NVIDIA GeForce RTX 3060 (12 GB), con `llama-bench -p 512,128 -n 128,32 -ngl 99 -fa on -ctk q8_0 -ctv q8_0 -r 3`:

| Modelo | Prefill pp512 (tok/s) | Prefill pp128 (tok/s) | Generacion tg128 (tok/s) | Generacion tg32 (tok/s) |
|---|---|---|---|---|
| Pluto-Decide-Flash_IQ3_XS | 8181,23 | 6484,06 | 212,72 | 208,86 |
| Pluto-Decide-Flash_IQ2_XS | 6961,58 | 5489,16 | 200,67 | 197,24 |
| Pluto-Decide-Flash_IQ1_M | 6902,32 | 4000,41 | 237,75 | 232,56 |
| Pluto-Decide-Q8_0 | 9070,97 | 6589,12 | 153,96 | 151,78 |
| Pluto-Decide-Q4_K_M | 8271,76 | 6113,13 | 222,59 | 218,35 |
| Pluto-Decide-Q4_0 | 8518,36 | 6736,90 | 241,67 | 236,79 |
| Pluto-Decide-IQ3_M | 7959,34 | 6297,06 | 202,70 | 199,58 |
| Pluto-Decide-IQ3_XS | 8093,95 | 6400,67 | 204,35 | 201,12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son los reportados por el autor en la model card.

## Requisitos de hardware

- VRAM/RAM mínima estimada igual a la del fichero cuantizado más ~0,4–0,5 GB de caché KV y buffers de runtime a `-c 512`–`2048`.
- Pluto-Decide-Flash_IQ3_XS: 758.047.648 bytes (0,71 GiB / 0,76 GB), ~1,1 GB mínimos de RAM/VRAM.
- Pluto-Decide-Flash_IQ2_XS: ~1,0 GB de RAM/VRAM.
- Pluto-Decide-Flash_IQ1_M: ~0,9 GB de RAM/VRAM.
- Cabe holgadamente en cualquier GPU de consumo actual, incluidas GTX/RTX de gama baja y GPUs integradas; las pruebas se realizaron en una RTX 3060 de 12 GB.
- Despliegue mediante llama.cpp / llama-server (`-ngl 99 -fa on -ctk q8_0 -ctv q8_0 -c 1024`) y ecosistema GGUF; no se documentan otras opciones como vLLM, TGI u Ollama.
- Rendimiento medido en RTX 3060: hasta 8.181 tok/s de prefill y 237,75 tok/s de generación (IQ1_M); IQ3_XS rinde 8.181,23 tok/s de prefill y 212,72 tok/s de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision global reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pluto-Decide-Flash_IQ3_XS | 1,73 B (base) | no disponible | 87,50 % | lfm1.0 | GGUF en este repo |
| Pluto-Decide-IQ3_XS (Main) | 1,73 B (base) | no disponible | 89,17 % | lfm1.0 | GGUF en repo hermano |
| Pluto-Decide-Q4_K_M (Main) | 1,73 B (base) | no disponible | 87,50 % | lfm1.0 | GGUF en repo hermano |
| LiquidAI/LFM3-1.7B | 1,73 B | no disponible | no disponible | no disponible en la informacion | modelo base en Hugging Face |

La comparativa se limita a variantes del mismo modelo base y su modelo origen, ya que la informacion proporcionada no incluye datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta capacidad multilingüe.
- Está especializado en decisión entre 2 y 5 opciones; no es un generador de texto libre y no debe usarse como tal.
- La precisión cae de forma notable al bajar de cuantización: del 87,50 % (IQ3_XS) al 59,17 % (IQ1_M) global, y hasta un 37,50 % en QA de ciencia con IQ1_M.
- El rendimiento en 5 opciones es el más bajo de todos los recuentos (73,33 % en IQ3_XS), por lo que conviene limitar el número de opciones cuando sea posible.
- La licencia `lfm1.0` (etiquetada como `other`) impone condiciones que deben revisarse antes de uso comercial; no se detalla su contenido en la informacion disponible.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un clasificador determinista, el riesgo de alucinación es bajo, pero puede fallar en preguntas ambiguas o fuera de distribución.
- Los benchmarks son los reportados por el autor, sobre 120 preguntas y con una configuración concreta de llama-server; no hay validación independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de adopción verificable.
- No se detalla la longitud de contexto máxima soportada; las pruebas usan `-c 1024` y se menciona hasta `-c 2048`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wolkyen/Pluto-Decide-Flash-GGUF
- Repositorio hermano (Main): https://huggingface.co/Wolkyen/Pluto-Decide-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Sitio del autor: https://wolkyen.grok.me
