# RedHatAI/gemma-2-2b-quantized.w8a16

## Resumen

RedHatAI/gemma-2-2b-quantized.w8a16 es una version cuantizada a INT8 del modelo base google/gemma-2-2b, desarrollada originalmente por Neural Magic (ahora parte de Red Hat) y publicada en agosto de 2024. El objetivo es reducir a la mitad el espacio en disco y la memoria de GPU necesarios para servir el modelo, manteniendo practicamente intacta la calidad respecto al original: la media en Open LLM Leaderboard v1 cae solo de 52,16 a 52,03 (99,8 % de recuperacion).

El modelo conserva la arquitectura Gemma 2 de Google (transformer decoder-only con atencion alterna local/global y atencion con soft-capping), con 2.614 millones de parametros segun la model card y 3.204 millones segun los tensores del repositorio safetensors. Se distribuye bajo licencia Gemma y esta pensado para uso comercial e investigacion en ingles, tanto como modelo base para fine-tuning como para generacion de texto directa.

Su relevancia practica esta en el despliegue: al ser un checkpoint INT8 compatible con vLLM y el formato compressed-tensors, permite servir un modelo de la familia Gemma 2 en GPUs de consumo con un coste de memoria notablemente menor, sin tener que recurrir a cuantizaciones de 4 bits que degradan mas la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 2 (transformer decoder-only) |
| Parametros totales | 2.614 millones (model card); 3.204.165.888 segun safetensors |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion se hizo con max_model_len=4096) |
| Tipos de cuantizacion | INT8 solo pesos (W8A16); cuantizacion simetrica per-channel de las capas lineales |
| Idiomas soportados | ingles (unico idioma declarado en la model card) |
| Licencia | Gemma (terminos de Google) |
| Formato de pesos | safetensors con compressed-tensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint base google/gemma-2-2b, no un modelo entrenado desde cero. La arquitectura subyacente es la de Gemma 2: transformer decoder-only con normalizacion RMSNorm, activacion GeGLU, atencion multi-cabeza con query-key normalization y un patron de capas de atencion local y global alternadas que reduce el coste computacional en contextos largos. El modelo original fue entrenado por Google sobre datos web, codigo y matematicas, con etapas de ajuste supervisado y optimizacion por preferencias; la model card de esta version cuantizada no detalla la composicion exacta del dataset.

La cuantizacion se realizo con la libreria llm-compressor usando el algoritmo GPTQ (paper arXiv:2210.17323) con un factor de damping del 1 % y 256 secuencias de calibracion de 8192 tokens procedentes del dataset LLM_compression_calibration de Neural Magic. Solo se cuantizan los pesos de los operadores lineales dentro de los bloques transformer, con escalado simetrico por canal de salida; la lm_head queda excluida. El resultado es un checkpoint W8A16 (pesos INT8, activaciones en punto flotante) que reduce el numero de bits por parametro de 16 a 8.

## Capacidades

- Generacion de texto en ingles, incluyendo redaccion, resumen, parafrasis y respuesta a preguntas.
- Razonamiento basico y resolucion de problemas aritmeticos de varios pasos (GSM-8K evaluado en 23,81 con 5-shot).
- Conocimiento general y tareas de sentido comun (MMLU 52,86; Hellaswag 74,56).
- Comprension lectora y completado de frases con coherencia local y global (Winogrande 70,56).
- Uso como modelo base: al ser un checkpoint preentrenado (no instruct), esta pensado para fine-tuning en dominios especificos.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card; el uso en otros idiomas queda explicitamente fuera de alcance.

## Casos de uso

- Fine-tuning de dominio: al ser un modelo base cuantizado, se puede especializar en tareas concretas (clasificacion de textos, extraccion de entidades, generacion de respuestas) partiendo de un checkpoint mas ligero que el original en FP16.
- Generacion de texto a bajo coste en produccion: con 6,8 GB de repositorio y pesos INT8, se puede servir en una unica GPU de consumo para tareas de redaccion asistida o autocompletado en ingles.
- Prototipado e investigacion: permite experimentar con la familia Gemma 2 en entornos con VRAM limitada sin renunciar a la licencia Gemma ni a la compatibilidad con el ecosistema vLLM.
- Servicio de API compatible con OpenAI: vLLM expone un endpoint compatible con la API de OpenAI, lo que facilita integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de INT8 frente a FP16 en tareas del Open LLM Leaderboard (recuperacion del 99,8 %).
- Pipelines de generacion de datos sinteticos en ingles: el modelo puede generar textos de entrenamiento o aumentacion de datos donde no se requiera maxima calidad sino coste bajo.
- Educacion y demos: el tamano contenido permite desplegar demos interactivas en notebooks o entornos con una sola GPU.

## Benchmarks y rendimiento

Resultados en Open LLM Leaderboard v1, evaluados con lm-evaluation-harness y vLLM:

| Benchmark | gemma-2-2b (FP16) | gemma-2-2b-quantized.w8a16 | Recuperacion |
|---|---|---|---|
| MMLU (5-shot) | 53,01 | 52,86 | 99,7 % |
| ARC Challenge (25-shot) | 53,92 | 54,27 | 100,6 % |
| GSM-8K (5-shot, strict-match) | 24,03 | 23,81 | 99,1 % |
| Hellaswag (10-shot) | 74,74 | 74,56 | 99,8 % |
| Winogrande (5-shot) | 70,96 | 70,56 | 99,4 % |
| TruthfulQA (0-shot) | 36,29 | 36,15 | 99,6 % |
| Media | 52,16 | 52,03 | 99,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6-3,2 GB solo para pesos en INT8; con cache KV y overhead de vLLM, entre 5 y 7 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para servir con vLLM; A100, H100 o L40S para mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes.
- Opciones de despliegue: vLLM es el backend principal y recomendado (soporte nativo de compressed-tensors); llama.cpp y Ollama no estan garantizados para este formato INT8 especifico; TGI no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media Open LLM v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/gemma-2-2b-quantized.w8a16 | 2.614 M (3.204 M en safetensors) | no disponible | 52,03 | Gemma | Hugging Face |
| google/gemma-2-2b | 2.614 M | no disponible | 52,16 | Gemma | Hugging Face |
| Modelos de ~2-3B de otras familias (p. ej. Llama 3.2 1B/3B, Qwen2.5 1.5B/3B) | 1.000-3.000 M | variable | no disponible en la informacion | variable | Hugging Face |

La comparativa con otras familias no se puede completar con datos de la informacion proporcionada; los unicos datos verificables son los del modelo base original, frente al que esta version pierde un 0,2 % de media en Open LLM Leaderboard v1.

## Limitaciones y advertencias

- Solo ingles: la model card declara explicitamente que el uso en otros idiomas queda fuera de alcance.
- Es un modelo base, no instruct: no incluye un ajuste especifico para seguir instrucciones ni para conversacion, aunque el ejemplo de la model card use una plantilla de chat.
- Riesgo de alucinacion: como cualquier modelo de 2-3B, tiende a inventar hechos, especialmente en tareas de conocimiento factual (TruthfulQA 36,15).
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad en la informacion disponible; se heredan los sesgos del corpus de entrenamiento de Gemma 2.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial y de redistribucion; es necesario revisar los terminos de Google antes de desplegar en produccion.
- Cuantizacion INT8: aunque la recuperacion es alta, puede haber degradacion en tareas no cubiertas por el leaderboard (generacion larga, codigo, matematicas complejas).
- Compatibilidad: el formato compressed-tensors esta pensado para vLLM; otros runtimes pueden requerir conversion.
- Contexto: la longitud de contexto no se especifica en la informacion proporcionada; la evaluacion se realizo con max_model_len=4096, por lo que no se debe asumir un contexto mayor sin verificarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/gemma-2-2b-quantized.w8a16
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
- Libreria llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset de calibracion: https://huggingface.co/datasets/neuralmagic/LLM_compression_calibration
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
