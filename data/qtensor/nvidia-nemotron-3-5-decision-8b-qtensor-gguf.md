# Qtensor/NVIDIA-Nemotron-3.5-Decision-8B-qtensor-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-qtensor-GGUF es una compilación GGUF cuantizada mediante post-training quantization (PTQ) del modelo `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, publicada por Qtensor (Trent Ian Parsons, Australia). No es un modelo de chat generativo: es un modelo de decisión tipado (`NemotronForDecision`) con atención bidireccional de 34 capas y unos 8.489 millones de parámetros, servido a través del endpoint específico `POST /v1/systemone` de `llama.cpp`, no mediante `/v1/chat/completions`.

El problema que resuelve es ejecutar un modelo de decisión de NVIDIA en hardware de consumo con una degradación mínima de la estabilidad de decisión. Para ello, Qtensor aplica su asignador Role-Constrained Fisher-MILP, que mantiene la cabeza de decisión (`output.weight`) y las 69 normalizaciones en BF16/F32 sin pérdida, protege las claves y valores de atención (`attn_k`, `attn_v`) y las capas de borde (L00–L02, L31–L33) a Q8_0 o Q6_K o superior, y comprime el resto. El resultado, `qtensor_balanced`, ocupa 6,09 GiB (6,54 GB) frente a los 15,82 GiB del BF16 de referencia.

Es relevante porque, según la evaluación publicada por el autor sobre `LocalLLaMA/typed-decisions`, empata en exactitud con el BF16 (0,5915) y supera a un Q8_0 estándar 2,32 GiB más grande, con el menor KL, Brier y ECE de las cinco variantes probadas. El repositorio tiene 277 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`NemotronForDecision`) con atención bidireccional, 34 capas; modelo de decisión tipado no conversacional |
| Parametros totales | 8.489.553.920 (~8,49 B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de evaluación publicada (`--ctx-size 16384`); el modelo base requiere que todo el prompt quepa en un único `--ubatch-size` |
| Tipos de cuantizacion | Esquema mixto: cabeza de decisión en BF16/F32, todas las normalizaciones en BF16/F32, `attn_k`/`attn_v` y capas L00–L02 y L31–L33 en Q8_0 o ≥ Q6_K, capas internas cuantizadas con imatrix (el archivo distribuido es el tier `qtensor_balanced`); en la ablación se usaron `IQ3_XXS` para `ffn_gate`/`ffn_up` internos. Se compara con `stock_q8_0` y `stock_q4_k_m` |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | NVIDIA OpenMDW-1.1 (`license: other`, `license_name: open-mdw-1.1`) |
| Formato de pesos | GGUF (`llama.cpp >= b13263`), 6,09 GiB / 6,54 GB, SHA-256 `2efe36a8536212666b4ab65edc888237f19fff765f6d83d624fc5b1a9413ec1a` |

## Arquitectura y entrenamiento

El modelo subyacente es `NemotronForDecision`, una red de 34 capas con atención bidireccional en lugar de causal, pensada para recibir un estado (`state`) completo y un conjunto de preguntas tipadas (`questions`) y emitir decisiones con probabilidades. El pipeline declarado en el Hub es `text-classification` y el modelo no es conversacional: no genera texto libre ni se sirve por la ruta de chat. La atención bidireccional implica que todo el prompt debe procesarse en una sola operación, de ahí la recomendación de usar `--batch-size` y `--ubatch-size` iguales a la longitud de contexto.

Esta publicación no entrena ni ajusta nada: es una cuantización pura post-entrenamiento (PTQ) con asignación de precisión por rol (Role-Constrained Fisher-MILP) y una matriz de importancias (imatrix) para las capas comprimidas. El autor documenta dos variantes: `qtensor_balanced` (distribuida) y `qtensor_compact` (ablación no publicada de 4,79 GiB que fuerza 41 tensores internos `ffn_gate`/`ffn_up` a IQ3_XXS para financiar la cabeza en BF16, a costa de un peor flip rate). No se especifican en la información disponible los datos de entrenamiento originales de NVIDIA (número de tokens, composición del dataset ni si hubo RLHF/DPO); la información solo menciona avisos de atribución a los modelos upstream `NVIDIA-Nemotron-3.5-Decision-8B-BF16`, `Nemotron-Labs-Diffusion-8B` y `Ministral-3-8B-Instruct-2512`.

## Capacidades

- Decisión tipada a partir de un estado y un conjunto de preguntas: devuelve probabilidades por pregunta a través del endpoint `POST /v1/systemone`, compatible con endpoints de `llama.cpp`.
- Evaluación en modo "accurate" con varias preguntas por petición (en la evaluación publicada, 1 petición con `state` y 5 `questions`, 2.000 decisiones sobre 400 casos).
- Uso de atención bidireccional sobre todo el prompt, lo que permite razonamiento no causal sobre la totalidad del estado aportado.
- Ejecución nativa en `llama.cpp >= b13263`, sin forks de código ni cambios en tiempo de ejecución.
- Cuantización híbrida con preservación de precisión en la cabeza de decisión y las normalizaciones, y calibración realizada con una partición de entrenamiento disjunta de `LocalLLaMA/typed-decisions`.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling, agentes ni modo de razonamiento (etiquetas think); la información disponible no las menciona.

## Casos de uso

- Enrutado y clasificación de decisiones en producción: el modelo emite probabilidades para preguntas tipadas sobre un estado, por lo que puede integrarse como componente de decisión en un pipeline que use `POST /v1/systemone`, sin necesidad de mantener un modelo de 16 GiB en memoria.
- Ejecución en hardware de consumo: con 6,09 GiB de pesos, el `qtensor_balanced` cabe en GPUs de 12–16 GB, lo que permite evaluar o servir un modelo de decisión de 8B en estaciones de trabajo con RTX 4080/5080 o similares.
- Sistemas de evaluación y encuestas estructuradas: cada petición puede contener un estado y hasta 5 preguntas en modo "accurate", lo que reduce el número de llamadas y el overhead frente a consultar pregunta a pregunta.
- Triaje automatizado con probabilidades: al conservar el Brier (0,22134) y el ECE (0,09718) más bajos de las variantes probadas, es adecuado cuando el sistema consumidor necesita umbrales calibrados, aunque el propio autor advierte de que las probabilidades no están garantizadas como calibradas en todos los contextos.
- Despliegue en entornos con licencia OpenMDW-1.1: equipos que ya operan modelos NVIDIA bajo OpenMDW-1.1 y necesitan una versión cuantizada con atribución upstream conservada en `LICENSE` y `NOTICE`.
- Reducción de huella de memoria en servicios basados en `llama.cpp`: frente al `stock_q8_0` (8,41 GiB), `qtensor_balanced` ahorra 2,32 GiB con exactitud equivalente y menor KL, útil cuando el margen de VRAM está ajustado (12,67 GiB de pico en la prueba).
- Evaluación comparativa de esquemas de cuantización: disponible como referencia reproducible para medir flip rate y deriva de probabilidades entre tier de 4,79/4,84/6,09/8,41/15,82 GiB.

## Benchmarks y rendimiento

Evaluación publicada por el autor con `llama.cpp b13559`, `POST /v1/systemone`, sobre el split `all/test` de `LocalLLaMA/typed-decisions` (SHA `1820d0db672ae8e97b09812870415ab624bd18ec`, 400 casos / 2.000 decisiones), en NVIDIA RTX 5080 (16 GB), `--ctx-size 16384 --parallel 1 --batch-size 16384 --ubatch-size 16384`. Calibración con el split `train` (1.200 casos, sin solapamiento).

| Modelo / tier | Tamano | Acc dataset | KL vs. Gold | Brier | ECE 10 bin | Exact vs. BF16 | Flip rate | Desviacion media / maxima de prob. | Mediana ms/decisión | Pico VRAM |
|---|---|---|---|---|---|---|---|---|---|---|
| `bf16_ref` (`-ngl 22`) | 15,82 GiB / 16,99 GB | 0,5915 | 0,62891 | 0,22447 | 0,10270 | 100,0 % | 0,00 % | 0,0000 / 0,0000 | 609,37 | 15,49 GiB |
| `stock_q8_0` | 8,41 GiB / 9,03 GB | 0,5910 | 0,62865 | 0,22446 | 0,10481 | 99,40 % | 0,60 % | 0,0049 / 0,0681 | 57,32 | 14,79 GiB |
| **`qtensor_balanced` (publicado)** | **6,09 GiB / 6,54 GB** | **0,5915** | **0,62451** | **0,22134** | **0,09718** | 97,00 % | 3,00 % | 0,0209 / 0,2918 | 64,33 | **12,67 GiB** |
| `stock_q4_k_m` | 4,84 GiB / 5,20 GB | 0,5810 | 0,62773 | 0,22394 | 0,10839 | 95,75 % | 4,25 % | 0,0311 / 0,6054 | 61,89 | 11,44 GiB |
| `qtensor_compact` (ablación, no publicado) | 4,79 GiB / 5,14 GB | 0,5810 | 0,64646 | 0,22571 | 0,11206 | 92,75 % | 7,25 % | 0,0606 / 0,6892 | 62,72 | 11,47 GiB |

No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo es de decisión, no de generación.

## Requisitos de hardware

- Peso del archivo: 6,09 GiB (6,54 GB; 6.536.742.368 bytes), un único GGUF `Nemotron-3.5-Decision-8B-qtensor_balanced.gguf`.
- VRAM de pico medida en la evaluación: 12,67 GiB con contexto de 16.384 y atención completa (Flash Attention activada).
- GPU recomendada por el autor en la evaluación: NVIDIA RTX 5080 de 16 GB, con `-ngl 999 -fa on`. El BF16 de referencia (15,82 GiB) requirió descarga parcial con `-ngl 22` y alcanzó 15,49 GiB de pico.
- En GPU de consumo: los 6,09 GiB de pesos caben en tarjetas de 12–16 GB, aunque el pico con contexto completo alcanza 12,67 GiB, por lo que una tarjeta de 12 GB exactos queda en el límite; con contextos más cortos es viable en 12 GB.
- Opciones de despliegue: exclusivamente `llama.cpp >= b13263` mediante `llama-server` y `POST /v1/systemone`; no se documentan soporte de vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: mediana de 64,33 ms por decisión con 1 petición de 5 preguntas, en RTX 5080 con los parámetros indicados. No se publican cifras de throughput agregado.
- Restricción operativa: la atención bidireccional exige `--batch-size` y `--ubatch-size` iguales a la longitud máxima del prompt (16.384 en la configuración publicada), lo que impide procesar prompts más largos que ese valor sin reconfigurar.

## Comparativa con modelos similares

Comparativa con las variantes del mismo modelo base incluidas en la evaluación del autor; no hay modelos de terceros con benchmark comparable en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento en `typed-decisions` (Acc / KL / ECE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qtensor_balanced` (este repo) | 8,49 B | 16.384 | 0,5915 / 0,62451 / 0,09718 | OpenMDW-1.1 | GGUF, 6,09 GiB, publicado |
| `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` | 8,49 B | No disponible | 0,5915 / 0,62891 / 0,10270 | OpenMDW-1.1 | Pesos BF16 (referencia, 15,82 GiB en GGUF) |
| `stock_q8_0` (misma base) | 8,49 B | 16.384 | 0,5910 / 0,62865 / 0,10481 | OpenMDW-1.1 | GGUF, 8,41 GiB |
| `stock_q4_k_m` (misma base) | 8,49 B | 16.384 | 0,5810 / 0,62773 / 0,10839 | OpenMDW-1.1 | GGUF, 4,84 GiB |
| `qtensor_compact` (ablación) | 8,49 B | 16.384 | 0,5810 / 0,64646 / 0,11206 | OpenMDW-1.1 | No publicado |

## Limitaciones y advertencias

- No es un modelo de chat: la ruta `/v1/chat/completions` no aplica; debe usarse `POST /v1/systemone`. Integrarlo en pilas que asumen una API conversacional estándar requiere adaptador.
- La atención bidireccional obliga a procesar el prompt completo en una sola microbatch, lo que limita la longitud máxima a `--ubatch-size` y condiciona el uso de memoria al tamaño del estado más las preguntas.
- El autor advierte de que las probabilidades brutas del modelo upstream no están garantizadas como probabilidades calibradas de corrección en todos los contextos de uso; las métricas Brier y ECE publicadas corresponden a un único dataset.
- La exactitud en el test es 0,5915 (59,15 %), de modo que el modelo está lejos de ser fiable como decisor autónomo sin verificación humana o heurísticas adicionales.
- Flip rate del 3,00 % frente a BF16 y desviación máxima de probabilidad de 0,2918 implican que algunas decisiones cambian de categoría respecto al modelo sin cuantizar; para aplicaciones donde un flip es crítico conviene validar el tier con Q8_0 o BF16.
- Idiomas soportados no declarados; no se puede asumir multilingüismo.
- Restricciones de licencia: OpenMDW-1.1 con atribución obligatoria a NVIDIA y a los avisos de `Nemotron-Labs-Diffusion-8B` y `Ministral-3-8B-Instruct-2512` incluidos en `LICENSE` y `NOTICE`; deben conservarse en cualquier redistribución o servicio derivado.
- Requiere `llama.cpp >= b13263`; versiones anteriores no sirven la ruta `/v1/systemone` ni procesan correctamente la atención bidireccional.
- La cuantización se calibra con un conjunto de entrenamiento que, aunque disjunto del test, es específico del dataset `typed-decisions`; el comportamiento sobre otros dominios de decisión no está verificado.
- No se documentan datos de sesgo, entrenamiento ni composición del dataset del modelo base; cualquier requisito de cumplimiento que dependa de esas propiedades no se puede satisfacer con la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/NVIDIA-Nemotron-3.5-Decision-8B-qtensor-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Dataset de evaluación: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Sitio y tarifas de QTensor: https://qtensor.com.au/#pricing
- Toolkit de evaluación y WDDM: https://qtensor.com.au/toolkit/
- Contacto: consult@qtensor.com.au
