# rasyosef/Qwen3.5-2B-DSpark

## Resumen

Qwen3.5-2B-DSpark es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por el usuario rasyosef y entrenado con la libreria `speculators` del proyecto vLLM. Su funcion no es generar texto de forma autonoma, sino proponer tokens que un modelo verificador de mayor tamano valida en una sola pasada forward. El verificador asociado es Qwen/Qwen3.5-2B, y el resultado es una aceleracion sin perdida de calidad: la salida es identica a la del verificador ejecutado en solitario.

El modelo emplea una arquitectura derivada de Qwen3 con 5 capas transformer (hidden size 2048, intermediate size 6144, 16 cabezas de atencion sobre 8 KV heads, head dim 128) y atencion de ventana deslizante de 2048 tokens en todas las capas. Con 451.726.161 parametros reales en safetensors (aproximadamente 0,5B), en bfloat16, propone bloques de 8 tokens por paso de verificacion.

Su relevancia es practica: en las nueve subsets de `RedHatAI/speculator_benchmarks` alcanza una longitud media de aceptacion de 3,892 tokens por paso a temperatura 0, con un incremento de throughput medio de 2,00x frente al verificador sin decodificacion especulativa, y supera al drafter MTP nativo del verificador en ocho de las nueve subsets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3, 5 capas con sliding-window attention (ventana 2048) |
| Parametros totales | 451.726.161 (~0,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de atencion de 2048 tokens por capa) |
| Tipos de cuantizacion | bfloat16 en pesos originales; existe variante GGUF Q8_0 (`rasyosef/Qwen3.5-2B-DSpark-GGUF`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |
| Modelo base / verificador | Qwen/Qwen3.5-2B |
| Tamano de bloque (draft) | 8 tokens |
| Vocabulario del draft | 50.000 tokens (reducido desde 248.320 del verificador) |
| Capas auxiliares de hidden state | 1, 6, 11, 16, 21 |
| Cabeza de confianza | Markov (vanilla, rank 256) |
| Tamano del repo | 6,5 GB |

## Arquitectura y entrenamiento

El modelo es un drafter de 5 capas Qwen3 con atencion de ventana deslizante de 2048 tokens en todas las capas. Incorpora una cabeza de confianza basada en Markov (variante vanilla, rank 256) y consume hidden states auxiliares de las capas 1, 6, 11, 16 y 21 del verificador. El vocabulario de salida se reduce de 248.320 a 50.000 tokens seleccionados por frecuencia sobre los datos de entrenamiento, lo que reduce el coste de la cabeza de prediccion. El block size es de 8 tokens.

El entrenamiento se realizo durante 4 epocas con learning rate 4e-4 (AdamW, schedule coseno con 4% de warmup) sobre 100.000 prompts filtrados de Open PerfectBlend, con respuestas regeneradas por el propio verificador y split 96/4 entre train y validacion. La funcion de perdida combina `{"ce": 0.1, "tv": 0.9}`. Las muestras se prepararon a 2048 tokens, la longitud de secuencia de entrenamiento fue 8192 y se usaron hasta 1024 anchors por muestra. Los hidden states del verificador se obtenian bajo demanda desde un servidor vLLM en ejecucion y se eliminaban tras su uso, sin almacenamiento previo en disco. El codigo de entrenamiento esta publicado en `rasyosef/train-dspark-draft-models`.

## Capacidades

- Decodificacion especulativa: propone 8 tokens por bloque que el verificador Qwen3.5-2B valida en una unica pasada forward.
- Aceleracion sin perdida: la salida greedy es identica a la del verificador en solitario, ya que cada token propuesto se verifica.
- Prediccion de confianza por token mediante cabeza Markov, que modula la aceptacion de propuestas.
- Mejora especialmente marcada en tareas de razonamiento matematico y generacion de codigo.
- Compatible con vLLM (carga automatica del verificador desde la configuracion).
- Compatible con llama.cpp mediante `--spec-type draft-dspark` y metadatos sidecar para el block size.
- No soporta generacion autonoma, tool calling, vision ni agentes por si mismo: hereda las capacidades del verificador, no las propias.
- Idiomas: no disponibles de forma explicita; dependen del verificador.

## Casos de uso

- Servicio de inferencia de Qwen3.5-2B con mayor throughput: desplegar el par drafter-verificador en vLLM para atender peticiones OpenAI-compatibles con una aceleracion media de 2,00x y sin degradar la calidad de salida.
- Razonamiento matematico en produccion: la subset math_reasoning alcanza 671,8 tokens/s frente a 233,4 del baseline (2,88x), lo que lo hace adecuado para pipelines de resolucion de problemas paso a paso donde la latencia importa.
- Generacion de codigo asistida: con 612,2 tokens/s en HumanEval (2,62x) y una longitud de aceptacion de 4,766, encaja en asistentes de autocompletado y generacion de funciones en IDE o CI/CD.
- Agentes con tool calling: la subset tool_call logra 560,4 tokens/s (2,50x), util en orquestadores que encadenan llamadas a herramientas y necesitan respuestas rapidas en cada turno.
- Sistemas RAG de baja latencia: 499,5 tokens/s en la subset rag (2,26x), apropiado para respuestas extractivas sobre documentacion recuperada.
- Despliegue en llama.cpp sobre hardware de consumo: la variante GGUF Q8_0 permite ejecutar el par drafter-verificador con `-ngl 99` y cuantizacion Q8_0, manteniendo la decodificacion exacta.
- Reduccion de coste en serving: al duplicar aproximadamente el throughput con el mismo hardware, permite atender mas peticiones por GPU en cargas de trabajo de texto general, QA y escritura.

## Benchmarks y rendimiento

Resultados a temperatura 0 (greedy) sobre las nueve subsets de `RedHatAI/speculator_benchmarks`. `acceptance_length` es la media de tokens confirmados por paso de verificacion (suelo 1,0, techo 9,0 con block size 8).

| Subset | acceptance_length | pos_0 | pos_3 | pos_7 |
|---|---|---|---|---|
| math_reasoning | 5,405 | 87,4% | 56,1% | 30,3% |
| HumanEval | 4,766 | 84,1% | 47,6% | 20,3% |
| qa | 4,074 | 73,2% | 35,5% | 20,9% |
| rag | 3,986 | 80,1% | 37,4% | 9,2% |
| tool_call | 3,619 | 73,5% | 30,0% | 10,0% |
| question | 3,299 | 69,4% | 24,4% | 10,0% |
| writing | 3,107 | 69,3% | 21,4% | 7,0% |
| summarization | 2,548 | 65,9% | 13,3% | 0,9% |
| translation | 2,527 | 68,2% | 11,0% | 0,7% |

Media ponderada global: 3,892 sobre 120.525 pasos de verificacion.

Throughput en tokens/s con una peticion concurrente en una A100:

| Subset | Baseline (sin drafter) | MTP (4 tokens) | MTP (8 tokens) | DSpark | Speedup DSpark |
|---|---|---|---|---|---|
| math_reasoning | 233,4 | 410,1 | 357,0 | 671,8 | 2,88x |
| HumanEval | 233,5 | 412,8 | 376,4 | 612,2 | 2,62x |
| qa | 228,7 | 386,7 | 311,4 | 472,9 | 2,07x |
| rag | 221,5 | 401,2 | 373,3 | 499,5 | 2,26x |
| tool_call | 224,5 | 360,5 | 376,2 | 560,4 | 2,50x |
| question | 231,6 | 345,4 | 229,3 | 359,7 | 1,55x |
| writing | 233,0 | 345,1 | 229,4 | 365,3 | 1,57x |
| summarization | 219,5 | 293,8 | 220,5 | 316,6 | 1,44x |
| translation | 168,4 | 196,6 | 152,9 | 188,1 | 1,12x |
| Media | 1,00x | 1,57x | 1,31x | 2,00x | 2,00x |

DSpark es la configuracion mas rapida en ocho de las nueve subsets; solo pierde frente a MTP con 4 tokens en translation (188,1 frente a 196,6), la subset mas pequena con menos de 900 pasos de verificacion.

## Requisitos de hardware

- VRAM estimada: el drafter en bfloat16 ocupa aproximadamente 0,9 GB (451,7M parametros); debe sumarse la del verificador Qwen3.5-2B, que domina el consumo total.
- GPU de referencia en la evaluacion: una A100, con una unica peticion concurrente.
- GPU recomendadas: A100 o H100 para maxima concurrencia; el par drafter-verificador es lo bastante pequeno para GPUs de consumo con suficiente VRAM, aunque no se publican mediciones en esas tarjetas.
- Cabe en GPU de consumo: si, en principio, al tratarse de un drafter de ~0,5B junto a un verificador de 2B; no hay cifras oficiales de VRAM total.
- Opciones de despliegue: vLLM (`vllm serve rasyosef/Qwen3.5-2B-DSpark`, con `--gpu-memory-utilization 0.8` y temperatura 0) y llama.cpp (`llama-server` con `--spec-type draft-dspark --spec-draft-n-max 8 --spec-draft-n-min 0 -fa on -ngl 99`).
- Latencia y throughput: 2,00x de media frente al baseline; 2,88x en math_reasoning y 1,12x en translation, segun la tabla anterior.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Block size | Speedup medio | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-2B-DSpark | Drafter DSpark | ~0,5B | 8 | 2,00x | Apache 2.0 |
| MTP nativo de Qwen3.5-2B (4 tokens) | Drafter MTP | no disponible | 4 | 1,57x | la del verificador |
| MTP nativo de Qwen3.5-2B (8 tokens) | Drafter MTP | no disponible | 8 | 1,31x | la del verificador |
| Qwen3.5-2B sin drafter | Verificador solo | 2B (clase) | no aplica | 1,00x | Apache 2.0 |

La comparacion directa disponible es contra el MTP nativo del verificador: DSpark lo supera en media (2,00x frente a 1,57x y 1,31x) y en ocho de las nueve subsets. No se dispone de datos frente a otros drafters de terceros.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere siempre el verificador Qwen3.5-2B; no puede usarse para generar texto por si solo.
- Las ganancias dependen de la tarea: en translation (1,12x) y summarization (1,44x) la aceleracion es marginal, y en translation el MTP con 4 tokens es mas rapido.
- La aceptacion cae rapidamente en posiciones altas: en summarization y translation baja del 1% en pos_7, lo que limita el beneficio del block size 8 en esos dominios.
- Entrenado solo con 100.000 prompts de Open PerfectBlend con respuestas del verificador: puede no cubrir dominios especializados, multilingues o de formato estricto.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el comportamiento del verificador, los sesgos de este se trasladan a la salida.
- Riesgo de alucinacion: la decodificacion es exacta respecto al verificador, por lo que el drafter no introduce alucinaciones adicionales, pero tampoco las corrige.
- Idiomas soportados: no disponibles de forma explicita; dependen del verificador.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial; conviene verificar igualmente la licencia del verificador.
- El block size se lee de los metadatos sidecar en llama.cpp y `n-max` se recorta a ese valor; configuraciones incorrectas pueden degradar el rendimiento.
- Las mediciones de throughput se hicieron con una sola peticion concurrente en A100; el comportamiento con alta concurrencia no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/Qwen3.5-2B-DSpark
- Verificador Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Codigo de entrenamiento: https://github.com/rasyosef/train-dspark-draft-models
- Libreria speculators: https://github.com/vllm-project/speculators
- Dataset de benchmarks: https://huggingface.co/datasets/RedHatAI/speculator_benchmarks
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Variante GGUF del drafter: https://huggingface.co/rasyosef/Qwen3.5-2B-DSpark-GGUF
- GGUF del verificador: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
