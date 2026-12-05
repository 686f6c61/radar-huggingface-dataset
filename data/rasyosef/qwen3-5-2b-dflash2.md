# rasyosef/Qwen3.5-2B-DFlash2

## Resumen

Qwen3.5-2B-DFlash2 es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por el usuario rasyosef y publicado en Hugging Face. No es un modelo generativo autonomo: se acopla a Qwen/Qwen3.5-2B, que actua como verificador, para acelerar la inferencia sin alterar la salida. Con un tamano de bloque de 8, el borrador propone 7 tokens por paso y el verificador los valida en un unico forward pass, de modo que el resultado es identico al de ejecutar solo el verificador: una aceleracion sin perdida.

El modelo se entrena con la libreria `speculators` del proyecto vLLM y esta pensado para desplegarse directamente en vLLM, que carga el verificador automaticamente desde la configuracion. Su interes practico esta en reducir la latencia de decodificacion de Qwen3.5-2B en produccion, especialmente en cargas con alta previsibilidad del siguiente token, como razonamiento matematico o generacion de codigo.

Arquitectonicamente es un transformer compacto de 4 capas y unos 354 millones de parametros, con atencion de ventana deslizante en las tres primeras capas y atencion completa en la ultima. La licencia Apache 2.0 se hereda del verificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 4 capas (modelo borrador para decodificacion especulativa) |
| Parametros totales | 354.243.584 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como valor propio; ventana deslizante de 2048 tokens en las tres primeras capas y atencion completa en la cuarta; entrenamiento con longitud de secuencia 4096 |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible (entrenado sobre Open PerfectBlend, predominantemente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con codigo personalizado y soporte vLLM) |

## Arquitectura y entrenamiento

El borrador replica parte de la estructura del verificador: 4 capas Qwen3 con hidden size 2048, intermediate size 6144, 16 cabezas de atencion sobre 4 cabezas KV y dimension de cabeza 128. Las tres primeras capas usan atencion de ventana deslizante de 2048 tokens y la ultima atencion completa. Emplea estados ocultos auxiliares de las capas 1, 5, 9, 13, 17 y 21 del verificador y opera en bfloat16.

El entrenamiento se realizo durante 4 epocas con AdamW, learning rate 4e-4 y schedule coseno con 4 por ciento de warmup, sobre 100.000 prompts filtrados de Open PerfectBlend con respuestas regeneradas por el propio verificador (split 96/4). Se uso una funcion de perdida combinada `{"ce": 0.1, "tv": 0.9}`, muestras preparadas a 1024 tokens, longitud de secuencia de entrenamiento 4096 y hasta 512 anclas por muestra. Los estados ocultos del verificador se obtenian bajo demanda desde un servidor vLLM en ejecucion y se eliminaban tras su uso. La innovacion principal es el esquema de verificacion por bloques de tamano 8 con aceptacion sin perdida.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa acoplada a Qwen3.5-2B.
- Aceleracion sin perdida: la salida final es identica a la del verificador en solitario.
- Aceptacion media de 3,49 tokens por paso de verificacion a temperatura 0, con maximo de 5,07 en math_reasoning.
- Mayor rendimiento en cargas predecibles: razonamiento matematico, HumanEval y RAG.
- Integracion nativa con vLLM mediante endpoint compatible con OpenAI.
- No soporta tool calling, agentes ni razonamiento multi-paso por si mismo; hereda las capacidades del verificador.
- Capacidades multilingues y de vision no evaluadas en el borrador (el verificador es vision-lenguaje, pero el borrador se entreno solo con texto).

## Casos de uso

- Aceleracion de inferencia de Qwen3.5-2B en produccion: desplegado con `vllm serve`, reduce la latencia de decodificacion manteniendo exactamente la misma salida que el verificador.
- Razonamiento matematico interactivo: es el subconjunto con mayor aceptacion (5,07 tokens por paso), por lo que resulta idoneo para asistentes de resolucion de problemas paso a paso.
- Generacion de codigo y autocompletado: en HumanEval la aceptacion es de 4,36 y se mantiene por encima del 20 por ciento hasta la posicion 6, adecuado para entornos de desarrollo con muchas peticiones cortas.
- Pipelines de RAG: con aceptacion de 3,78, acelera la generacion de respuestas basadas en contexto recuperado en sistemas de busqueda aumentada.
- Chatbots de preguntas y respuestas: en el rango de 2,8 a 3,2 tokens por paso, mejora el throughput en atencion conversacional de dominio general.
- Servicio de resumenes y traduccion: aunque la aceptacion cae a 2,43 y 2,26 respectivamente, sigue aportando cierta aceleracion en cargas de texto largo con el verificador.
- Despliegue con memoria limitada: al ser un borrador de 354 millones de parametros, puede alojarse junto al verificador en una sola GPU con `--gpu-memory-utilization 0.8`.

## Benchmarks y rendimiento

Resultados de `evaluate.py throughput` sobre los nueve subconjuntos de RedHatAI/speculator_benchmarks a temperatura 0 (decodificacion greedy). `acceptance_length` es la media de tokens confirmados por paso de verificacion, incluyendo el token bonus (suelo 1,0, techo 8,0).

| Subconjunto | acceptance_length | pos_0 | pos_4 | pos_6 |
|---|---|---|---|---|
| math_reasoning | 5,069 | 88,3% | 47,3% | 34,6% |
| HumanEval | 4,361 | 82,3% | 36,3% | 22,8% |
| rag | 3,778 | 79,4% | 27,4% | 12,0% |
| qa | 3,217 | 65,5% | 21,6% | 16,7% |
| tool_call | 3,077 | 67,5% | 17,8% | 9,6% |
| writing | 2,977 | 66,2% | 16,6% | 10,4% |
| question | 2,811 | 64,9% | 13,6% | 7,3% |
| summarization | 2,432 | 64,7% | 6,1% | 1,7% |
| translation | 2,265 | 65,8% | 2,5% | 0,3% |

Media ponderada global a temperatura 0: 3,488 sobre 127.690 pasos de verificacion. El 35,5 por ciento de los tokens propuestos son aceptados (317.702 de 893.830). No se han publicado resultados de throughput para este checkpoint.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,7 GB en bfloat16 (354 millones de parametros), mas el espacio del verificador Qwen3.5-2B.
- GPU recomendadas: cualquier GPU con suficiente memoria para alojar el verificador; el borrador anade una huella pequena.
- Cabe en GPU de consumo: si, siempre que el verificador Qwen3.5-2B quepa junto al borrador; una RTX 4090 o superior es suficiente en la mayoria de configuraciones.
- Despliegue: vLLM es la opcion documentada (`vllm serve rasyosef/Qwen3.5-2B-DFlash2 --port 8000 --gpu-memory-utilization 0.8 --override-generation-config '{"temperature": 0}'`). No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos para este checkpoint; la ganancia real depende del hardware y de la mezcla de trafico.

## Comparativa con modelos similares

No se dispone de informacion sobre otros borradores DFlash2 o modelos de decodificacion especulativa comparables en la documentacion proporcionada. La comparativa con alternativas como EAGLE, Medusa o borradores nativos de vLLM no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-2B-DFlash2 | 354 M | ventana deslizante 2048 (3 capas) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo funciona con Qwen3.5-2B; no es utilizable como modelo autonomo.
- El verificador es vision-lenguaje, pero el borrador se entreno solo con texto y no se evaluo con entradas de imagen; la aceptacion en vision es desconocida.
- La aceptacion decae con la posicion: cerca del 64 por ciento de los tokens propuestos se rechazan en global, y en resumen y traduccion menos del 7 por ciento sobrevive hasta pos_4, por lo que la cola del bloque de 7 tokens se desperdicia en ese trafico.
- Las cifras de aceptacion corresponden a temperatura 0; el comportamiento a temperaturas mayores no esta documentado.
- El throughput real no se ha medido para este checkpoint.
- Al ser una verificacion sin perdida, el borrador hereda los sesgos y el comportamiento del verificador sin modificarlos.
- El subconjunto de traduccion es el mas pequeno (917 pasos), por lo que su resultado debe tratarse como ruidoso.
- Licencia Apache 2.0 heredada del verificador; el codigo de entrenamiento `speculators` tambien es Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/Qwen3.5-2B-DFlash2
- Modelo verificador: https://huggingface.co/Qwen/Qwen3.5-2B
- Codigo de entrenamiento: https://github.com/rasyosef/train-dspark-draft-models
- Libreria speculators: https://github.com/vllm-project/speculators
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Benchmarks: https://huggingface.co/datasets/RedHatAI/speculator_benchmarks
