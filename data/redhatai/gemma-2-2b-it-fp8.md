# RedHatAI/gemma-2-2b-it-FP8

## Resumen

RedHatAI/gemma-2-2b-it-FP8 es una version cuantizada a FP8 del modelo google/gemma-2-2b-it, desarrollada por Neural Magic (publicada bajo la organizacion RedHatAI en Hugging Face). Se trata de un transformer decoder-only de 2.000 millones de parametros (3.204.165.888 parametros reales contando embeddings y cabezas) optimizado para inferencia con vLLM mediante cuantizacion de pesos y activaciones a 8 bits en coma flotante.

El modelo resuelve un problema practico de despliegue: reducir aproximadamente un 50% el espacio en disco y la memoria de GPU necesarios frente a la version original en BF16, manteniendo una calidad muy cercana a la del modelo base. Segun la model card, obtiene una puntuacion media de 58,41 en OpenLLM v1 frente a los 58,80 del modelo sin cuantizar, lo que supone una degradacion inferior a medio punto.

Es relevante porque demuestra que la cuantizacion FP8 W8A8 con calibracion estatica (via LLM Compressor) permite servir modelos de chat de forma mas economica en hardware Hopper (H100) sin reentrenamiento. El modelo esta pensado para uso conversacional tipo asistente en ingles, con la misma licencia Gemma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), cuantizado a FP8 W8A8 |
| Parametros totales | 3.204.165.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion se realizo con max_model_len de 4096) |
| Tipos de cuantizacion | FP8 (pesos y activaciones), simetrica per-tensor, estatica |
| Idiomas soportados | Ingles (uso previsto segun la model card; otros idiomas fuera de alcance) |
| Licencia | Gemma (terminos de Google) |
| Formato de pesos | safetensors con compressed-tensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint google/gemma-2-2b-it, un transformer decoder-only de la familia Gemma 2 de Google. No se ha reentrenado: la model card no detalla la composicion del dataset de preentrenamiento ni el proceso de RLHF/DPO del modelo base, solo indica que el modelo original es de tipo instruct y esta orientado a chat tipo asistente.

La innovacion tecnica esta en el proceso de cuantizacion, realizado con LLM Compressor. Se cuantizan a FP8 unicamente los pesos y activaciones de los operadores lineales dentro de los bloques transformer, dejando fuera la cabeza lm_head. Se aplica cuantizacion simetrica per-tensor, con una unica escala lineal que mapea las representaciones FP8 de pesos y activaciones, usando 512 secuencias de UltraChat (split train_sft, longitud maxima 4096) como conjunto de calibracion. El resultado son pesos en formato compressed-tensors listos para vLLM.

## Capacidades

- Generacion de texto conversacional tipo asistente (chat multi-turno), segun el uso previsto de la model card.
- Razonamiento y respuesta a instrucciones heredados del modelo base gemma-2-2b-it.
- Capacidades de codigo y matematicas heredadas del modelo base, aunque no se documentan resultados especificos en la informacion disponible.
- Soporte de plantilla de chat mediante apply_chat_template del tokenizer.
- Capacidades multilingues limitadas: la model card declara explicitamente que el uso en idiomas distintos del ingles queda fuera de alcance.
- No se documenta tool calling, function calling, modo thinking ni capacidades de vision o audio en la informacion proporcionada.

## Casos de uso

- Asistente conversacional ligero en produccion: el modelo puede servir chat multi-turno en ingles con un consumo de memoria reducido a la mitad frente al BF16, lo que abarata el coste por instancia en despliegues con vLLM.
- Prototipado y evaluacion de pipelines RAG: su tamano de 2B permite iterar rapido sobre recuperacion y generacion en entornos con GPU limitada, manteniendo calidad cercana al modelo original.
- Servicio de chat con API compatible OpenAI: vLLM expone un endpoint compatible con OpenAI, de modo que el modelo puede integrarse en aplicaciones existentes sin cambios de codigo en el cliente.
- Generacion de respuestas cortas y resumenes en ingles: con SamplingParams ajustados (por ejemplo temperature 0.6, top_p 0.9, max_tokens 256) encaja en tareas de baja latencia donde no se requiere contexto muy largo.
- Base para experimentos de cuantizacion: sirve como referencia reproducible de un flujo LLM Compressor con receta FP8 W8A8 para comparar calidad frente al modelo sin cuantizar.
- Despliegue en nodos Hopper con vLLM: la reduccion de memoria permite cargar y evaluar el modelo en una sola GPU H100 en lugar de requerir reparto entre varios nodos, simplificando la infraestructura.
- Entornos educativos y de investigacion: al ser un modelo pequeno y abierto bajo licencia Gemma, es adecuado para ensenar tecnicas de cuantizacion y servir con vLLM en laboratorios con recursos modestos.

## Benchmarks y rendimiento

| Benchmark | gemma-2-2b-it-FP8 | gemma-2-2b-it (BF16) |
|---|---|---|
| OpenLLM v1 (media) | 58,41 | 58,80 |

No se han publicado en la informacion disponible resultados desglosados por tarea (MMLU, HumanEval, GSM8K, etc.) para este checkpoint cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente la mitad que el modelo BF16; el repo pesa 4,4 GB, por lo que la carga en FP8 ronda los 3-4 GB de pesos mas overhead de activaciones y cache KV.
- GPU recomendadas: H100 (la model card menciona explicitamente ejecucion en nodos de 8xH100); el soporte FP8 nativo de vLLM esta optimizado para arquitecturas Hopper.
- Cabe en GPU consumer: si, en tarjetas con suficiente VRAM (por ejemplo RTX 4090 de 24 GB), aunque el rendimiento FP8 puede no aprovecharse igual que en Hopper.
- Opciones de despliegue: vLLM (soporte principal, incluido servidor compatible OpenAI); llama.cpp, Ollama y TGI no se documentan para este checkpoint FP8 con compressed-tensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OpenLLM v1 | Licencia | Formato |
|---|---|---|---|---|---|
| RedHatAI/gemma-2-2b-it-FP8 | 3,2B | no disponible | 58,41 | Gemma | safetensors FP8 |
| google/gemma-2-2b-it | 3,2B | no disponible | 58,80 | Gemma | safetensors BF16 |
| Otros modelos de ~2-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base sin cuantizar: la diferencia de calidad es de 0,39 puntos en la media de OpenLLM v1, a cambio de reducir a la mitad el tamano en disco y la memoria de GPU.

## Limitaciones y advertencias

- La model card restringe el uso previsto al ingles; el uso en otros idiomas queda explicitamente fuera de alcance.
- Riesgo de alucinacion inherente a un modelo de 2B: la capacidad de razonamiento y el conocimiento factual son limitados frente a modelos mayores.
- La cuantizacion FP8 introduce una degradacion pequena pero medible (58,41 frente a 58,80 en OpenLLM v1); en tareas sensibles a precision puede ampliarse la diferencia.
- Solo se cuantizan los operadores lineales de los bloques transformer; la cabeza lm_head se mantiene sin cuantizar, lo que debe tenerse en cuenta al estimar memoria.
- El soporte esta orientado a vLLM; otros motores de inferencia (llama.cpp, TGI, Ollama) no estan documentados para este formato compressed-tensors.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google (ai.google.dev/gemma/terms), que incluyen restricciones de uso y obligaciones de atribucion; conviene revisarlos antes de desplegar en produccion.
- Uso prohibido en cualquier forma que viole leyes o regulaciones aplicables, incluidas las normas de cumplimiento comercial.
- No se documentan sesgos especificos del checkpoint cuantizado; los sesgos del modelo base no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/gemma-2-2b-it-FP8
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Ejemplo de calibracion W8A8: https://github.com/vllm-project/llm-compressor/blob/sa/big_model_support/examples/big_model_offloading/big_model_w8a8_calibrate.py
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness/tree/383bbd54bc621086e05aa1b030d8d4d5635b25e6
