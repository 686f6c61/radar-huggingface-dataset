# rasyosef/gemma-4-E2B-it-dflash2

## Resumen

DFlash2 es un modelo borrador (draft model) para decodificación especulativa sobre el verificador `google/gemma-4-E2B-it`. Lo desarrolla el usuario rasyosef, no Google, y se distribuye con licencia Apache 2.0. Su función no es generar respuestas de forma autónoma, sino proponer bloques de 7 tokens que el verificador valida en una única pasada forward. Al aceptarse solo los tokens que el verificador habría generado, la salida es idéntica a la del modelo base: se trata de una aceleración sin pérdida (lossless).

El modelo tiene 323.042.560 parámetros en bfloat16 y una arquitectura decoder de estilo Qwen3 con 5 capas de borrador. Se entrenó con la librería `speculators` del proyecto vLLM sobre 100.000 muestras filtradas de Open PerfectBlend, con las respuestas regeneradas por el propio verificador. Su relevancia práctica es directa: reduce el coste de servir Gemma-4-E2B-it en producción sin tocar la calidad de las respuestas.

La ganancia media de aceptación es de 3,179 tokens comprometidos por paso de verificación, con picos de 5,602 en razonamiento matemático. En throughput sobre una A100, el speedup medio es de 2,10× frente al verificador sin decodificación especulativa, con máximos de 3,74× en math_reasoning y 3,13× en HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer de estilo Qwen3, 5 capas de borrador, hidden size 1536, MLP 6144, GQA con 12 query heads sobre 4 KV heads (head dim 128); las cuatro primeras capas usan sliding-window attention de ventana 2048 y la última atención completa |
| Parametros totales | 323.042.560 (aprox. 0,32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Prompts preparados a 2048 tokens; longitud de secuencia de entrenamiento 8192; ventana de atención deslizante de 2048 en 4 de 5 capas |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con código personalizado (`custom_code`) y librería transformers |

## Arquitectura y entrenamiento

El borrador es un decoder de 5 capas que recibe estados ocultos auxiliares del verificador extraídos de las capas 3, 13, 23 y 33, lo que le da acceso a representaciones intermedias del modelo grande sin replicar su profundidad. El vocabulario del borrador es el completo del verificador, 262.144 tokens, sin reducción, y el tamaño de bloque es 8, es decir, 7 tokens propuestos por paso más el token de bonificación. La atención combina ventana deslizante en las cuatro primeras capas con atención completa en la última.

El entrenamiento consistió en 4 épocas con AdamW, learning rate 4e-4 y schedule coseno con 4 % de warmup, sobre 100.000 prompts filtrados de Open PerfectBlend cuyas respuestas fueron regeneradas por el propio verificador. El split train/validation es 96/4, con prompts de 2048 tokens y hasta 512 anclas por muestra. Los estados ocultos del verificador se obtenían bajo demanda desde un servidor vLLM en ejecución y se eliminaban tras su uso, sin almacenamiento previo en disco. El código de entrenamiento está publicado en el repositorio `rasyosef/train-dspark-draft-models`.

## Capacidades

- Aceleración de inferencia por decodificación especulativa: propone 7 tokens por paso y el verificador los valida en una sola pasada, con salida idéntica a la del modelo base.
- Aceptación media de 3,179 tokens por paso de verificación sobre 105.194 pasos medidos en nueve subsets.
- Mayor rendimiento en dominios predecibles: 5,602 de aceptación en math_reasoning y 4,270 en HumanEval.
- Integración con vLLM: el servidor carga el verificador automáticamente desde la configuración del borrador.
- Compatibilidad con endpoints OpenAI a través de vLLM.
- No es un modelo de propósito general: no genera respuestas por sí solo ni debe usarse sin el verificador `google/gemma-4-E2B-it`.

## Casos de uso

- Servicio de razonamiento matemático en producción: con aceptación de 5,602 tokens por paso y un speedup de 3,74× sobre una A100, es el escenario donde el borrador aporta más; útil en pipelines de resolución de problemas paso a paso donde el verificador genera secuencias largas y predecibles.
- Generación de código en asistentes IDE: HumanEval alcanza 3,13× de speedup y 4,270 de aceptación, lo que reduce la latencia percibida en autocompletado y generación de funciones completas.
- Atención al cliente automatizada: los subsets de question (1,65×) y qa (1,60×) muestran ganancias moderadas pero positivas, suficientes para abaratar conversaciones multi-turno servidas con Gemma-4-E2B-it.
- Traducción automática por lotes: speedup de 2,08× en el subset de translation, adecuado para procesos batch donde el coste por token es el factor dominante.
- Generación de documentación y resúmenes: aunque summarization es el subset con menor ganancia (1,38×), el borrador sigue reduciendo el coste de tareas de escritura larga (writing, 1,62×).
- Pipelines RAG: con 1,59× en el subset rag, permite servir recuperación aumentada con menor latencia por consulta, siempre que el verificador sea Gemma-4-E2B-it.
- Despliegue en una sola A100: el modelo está evaluado con vLLM 0.31.0 en una A100 y `--gpu-memory-utilization 0.8`, lo que facilita montar un endpoint compatible con OpenAI sin infraestructura adicional.

## Benchmarks y rendimiento

Aceptación por posición (media de tokens comprometidos por paso de verificación, suelo 1,0 y techo 8,0 con block size 8):

| Subset | acceptance_length | pos_0 | pos_1 | pos_2 | pos_3 | pos_4 | pos_5 | pos_6 |
|---|---|---|---|---|---|---|---|---|
| math_reasoning | 5,602 | 90,1 % | 80,8 % | 72,6 % | 64,4 % | 57,1 % | 50,6 % | 44,6 % |
| HumanEval | 4,270 | 79,9 % | 64,3 % | 51,8 % | 42,8 % | 35,5 % | 29,2 % | 23,6 % |
| tool_call | 2,943 | 65,7 % | 43,5 % | 30,0 % | 21,4 % | 15,7 % | 10,6 % | 7,3 % |
| translation | 2,926 | 66,4 % | 45,1 % | 31,4 % | 20,9 % | 14,0 % | 9,3 % | 5,5 % |
| rag | 2,821 | 68,2 % | 45,6 % | 28,1 % | 17,9 % | 11,8 % | 6,7 % | 3,9 % |
| writing | 2,726 | 61,4 % | 37,5 % | 25,0 % | 17,9 % | 13,3 % | 10,0 % | 7,5 % |
| question | 2,696 | 60,7 % | 37,1 % | 24,3 % | 17,4 % | 13,0 % | 9,8 % | 7,4 % |
| qa | 2,305 | 56,1 % | 31,6 % | 18,2 % | 11,4 % | 6,8 % | 4,1 % | 2,2 % |
| summarization | 2,126 | 56,3 % | 28,8 % | 14,6 % | 7,2 % | 3,4 % | 1,6 % | 0,8 % |

Media ponderada global: 3,179 sobre 105.194 pasos de verificación.

Throughput en tokens/s sobre una A100, concurrencia máxima 1, temperatura 1,0, top_p 0,95, top_k 64:

| Subset | Baseline (sin drafter) | MTP | DSpark | DFlash2 | Speedup DFlash2 |
|---|---|---|---|---|---|
| math_reasoning | 167,6 | 520,2 | 709,1 | 626,8 | 3,74× |
| HumanEval | 164,9 | 478,5 | 607,1 | 515,5 | 3,13× |
| tool_call | 155,3 | 346,7 | 369,1 | 321,8 | 2,07× |
| translation | 168,2 | 417,4 | 355,2 | 350,1 | 2,08× |
| rag | 153,3 | 270,8 | 268,3 | 243,6 | 1,59× |
| question | 167,3 | 266,8 | 323,9 | 276,8 | 1,65× |
| writing | 166,7 | 265,2 | 333,1 | 270,2 | 1,62× |
| qa | 166,2 | 257,9 | 309,4 | 265,8 | 1,60× |
| summarization | 159,9 | 237,0 | 240,8 | 220,4 | 1,38× |
| Media de speedup | 1,00× | 2,08× | 2,38× | 2,10× | 2,10× |

DFlash2 queda por detrás de DSpark en los nueve subsets y ligeramente por delante de MTP en la media (2,10× frente a 2,08×), con ventaja sobre MTP en math_reasoning, HumanEval, question, writing y qa, y desventaja en tool_call, translation, rag y summarization.

## Requisitos de hardware

- VRAM estimada: los pesos del borrador suman unos 0,65 GB en bfloat16 (323 M de parámetros); el repositorio ocupa 6,2 GB por los estados auxiliares y artefactos adicionales. A esto hay que sumar la memoria del verificador Gemma-4-E2B-it, que es el grueso del consumo.
- GPU recomendadas: A100 para reproducir las cifras publicadas; también cabe en H100 y en GPUs consumer de gama alta con suficiente VRAM para el verificador.
- Despliegue: vLLM 0.31.0 es la opción documentada; el servidor carga el verificador automáticamente desde la configuración, por lo que no debe pasarse por separado. Ejemplo: `vllm serve rasyosef/gemma-4-E2B-it-dflash2 --port 8000 --gpu-memory-utilization 0.8`.
- Endpoint: compatible con la API de OpenAI en `http://localhost:8000/v1`.
- Throughput estimado: entre 220,4 y 626,8 tokens/s según subset en una A100 a concurrencia 1; el baseline sin borrador se sitúa entre 153,3 y 168,2 tokens/s.
- No se documentan opciones de despliegue con llama.cpp, Ollama o TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Aceptación media | Speedup medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlash2 (este modelo) | 0,32B | Draft DFlash2, block size 8 | 3,179 | 2,10× | Apache 2.0 | Hugging Face |
| DSpark | No disponible | Draft DSpark | No disponible en la ficha | 2,38× | No disponible | Hugging Face (`rasyosef/gemma-4-E2B-it-dspark`) |
| MTP (Gemma assistant) | No disponible | Multi-token prediction de Google | No disponible en la ficha | 2,08× | No disponible | Hugging Face (`google/gemma-4-E2B-it-assistant`) |

DSpark supera a DFlash2 en los nueve subsets evaluados; MTP queda muy cerca en la media pero con un perfil distinto por dominio. La ventaja de DFlash2 frente a MTP se concentra en math_reasoning y HumanEval.

## Limitaciones y advertencias

- Solo funciona acoplado al verificador `google/gemma-4-E2B-it`; no es un modelo autónomo y no puede usarse para generar texto por sí solo.
- El rendimiento depende fuertemente del dominio: la aceptación cae de 5,602 en math_reasoning a 2,126 en summarization, de modo que el speedup en tareas de resumen es de solo 1,38×.
- DSpark es más rápido en todos los subsets medidos, por lo que DFlash2 no es la mejor opción disponible ni siquiera dentro del mismo autor.
- Las cifras publicadas corresponden a una única A100, vLLM 0.31.0 y concurrencia 1; el comportamiento con mayor concurrencia, otras GPUs u otras versiones de vLLM no está documentado.
- No se especifican idiomas soportados ni sesgos conocidos; al heredar el comportamiento del verificador, cualquier sesgo de Gemma-4-E2B-it se traslada a la salida.
- El riesgo de alucinación es el del verificador, no el del borrador: la decodificación especulativa es sin pérdida y no altera la distribución de salida.
- El modelo tiene 167 descargas y 0 likes en el momento de la consulta, con historial limitado de validación por terceros.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del verificador Gemma-4-E2B-it, que se rige por su propia licencia.
- Requiere código personalizado (`custom_code`), lo que puede complicar la integración fuera de transformers y vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/gemma-4-E2B-it-dflash2
- Modelo base (verificador): https://huggingface.co/google/gemma-4-E2B-it
- Borrador DSpark del mismo autor: https://huggingface.co/rasyosef/gemma-4-E2B-it-dspark
- Borrador MTP de Google: https://huggingface.co/google/gemma-4-E2B-it-assistant
- Código de entrenamiento: https://github.com/rasyosef/train-dspark-draft-models
- Librería speculators (vLLM): https://github.com/vllm-project/speculators
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Benchmarks de referencia: https://huggingface.co/datasets/RedHatAI/speculator_benchmarks
