# RedHatAI/gemma-2-2b-it-quantized.w8a16

## Resumen

`RedHatAI/gemma-2-2b-it-quantized.w8a16` es una version cuantizada a INT8 del modelo `google/gemma-2-2b-it`, publicada originalmente por Neural Magic (ahora integrada en Red Hat) el 13 de agosto de 2024. El modelo conserva la arquitectura Gemma 2 de Google, un transformer decoder-only de 2.600 millones de parametros (3.204.165.888 tensores reales en safetensors, incluyendo embeddings y capas de salida) ajustado para chat mediante instrucciones. La cuantizacion reduce los pesos de 16 a 8 bits, disminuyendo el espacio en disco y la memoria GPU necesaria aproximadamente un 50% sin perdida apreciable de calidad.

La relevancia de esta ficha radica en que demuestra que la cuantizacion post-entrenamiento con GPTQ y esquema W8A16 (pesos INT8, activaciones FP16) permite desplegar un modelo de chat de 2B parametros en hardware consumer modesto manteniendo el rendimiento del original. Segun la model card, la puntuacion media en Open LLM Leaderboard v1 es de 59,05 frente a 59,01 del modelo sin cuantizar, es decir, una recuperacion del 100,1%. El modelo esta pensado para uso comercial y de investigacion en ingles, con una ventana de contexto de 8.192 tokens heredada de Gemma 2.

El modelo se distribuye bajo licencia Gemma de Google, que permite uso comercial con condiciones, y esta optimizado para el motor de inferencia vLLM, aunque al ser un checkpoint safetensors tambien puede convertirse a otros formatos. Es una opcion practica para prototipado rapido, asistentes conversacionales ligeros y despliegues en entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 2 (transformer decoder-only) |
| Parametros totales | 3.204.165.888 (segun safetensors; ~2,6B nominales) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Gemma 2; la evaluacion se hizo con max_model_len=4096) |
| Tipos de cuantizacion | INT8 en pesos (W8A16), cuantizacion simetrica per-channel; GPTQ |
| Idiomas soportados | ingles (la model card declara out-of-scope otros idiomas) |
| Licencia | Gemma (Google) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-2-2b-it` es un transformer decoder-only de la familia Gemma 2, que incorpora innovaciones como atencion con ventana deslizante alternada y atencion global, normalizacion RMSNorm y activaciones GeGLU. El modelo fue entrenado por Google sobre un corpus multilingue mayoritariamente ingles y posteriormente ajustado con instrucciones (SFT) y tecnicas de alineacion para uso conversacional. La model card de esta version cuantizada no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, por lo que esos datos se consideran no disponibles en la informacion proporcionada.

La cuantizacion se realizo con la libreria `llm-compressor` de vLLM aplicando el algoritmo GPTQ con un factor de damping del 1% y 256 secuencias de calibracion extraidas del dataset `neuralmagic/LLM_compression_calibration`, con una longitud maxima de secuencia de 8.192 tokens. Solo se cuantizaron los pesos de los operadores lineales dentro de los bloques transformer, excluyendo `lm_head`. El esquema W8A16 mantiene las activaciones en FP16, lo que preserva la precision numerica en inferencia y permite usar kernels INT8 optimizados en vLLM. No se aplico decodificacion especulativa ni otras tecnicas de aceleracion en el checkpoint en si, aunque vLLM puede habilitarlas a nivel de servidor.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat (roles user/assistant).
- Razonamiento basico y respuesta a preguntas de conocimiento general (MMLU 56,81).
- Razonamiento matematico de nivel escolar (GSM-8K 44,88 con strict-match).
- Comprension lectora y sentido comun (HellaSwag 71,34, Winogrande 69,46).
- Generacion de codigo y texto tecnico en ingles, aunque sin benchmarks especificos publicados en la informacion disponible.
- Soporte de plantilla de chat mediante `apply_chat_template` del tokenizer de Gemma 2.
- No se documenta soporte nativo de tool calling o function calling en la model card.
- No se documenta soporte de agentes multi-paso ni modo thinking explicito.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues limitadas: la model card declara explicitamente out-of-scope el uso en idiomas distintos del ingles.

## Casos de uso

- Asistente conversacional ligero en produccion: el modelo puede gestionar dialogos multi-turno en ingles con hasta 8.192 tokens de contexto, adecuado para chatbots de soporte de primer nivel donde el coste por inferencia es critico.
- Despliegue en edge o hardware consumer: al ocupar aproximadamente 2,2 GB en INT8, cabe en GPUs de 8 GB o incluso en CPU con llama.cpp tras conversion, permitiendo asistentes locales sin conexion.
- Prototipado rapido de aplicaciones de chat: la integracion directa con vLLM y su API compatible con OpenAI permite levantar un endpoint en minutos para validar productos antes de escalar a modelos mayores.
- Generacion de respuestas en ingles para formularios y correos: tareas de redaccion asistida de baja complejidad donde la latencia importa mas que la profundidad de razonamiento.
- Filtrado y clasificacion de texto: el modelo puede usarse para tareas de extraccion y etiquetado zero-shot o few-shot en ingles, con bajo coste computacional por peticion.
- Educacion y tutoria basica: explicaciones de conceptos de nivel escolar, especialmente en matematicas simples (GSM-8K ~45%), con supervision humana.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para medir la perdida de calidad de GPTQ W8A16 frente al modelo original en pipelines de investigacion.
- Backend de bajo coste para pruebas A/B: permite comparar respuestas de un modelo 2B cuantizado frente a alternativas mayores en experimentos de producto.

## Benchmarks y rendimiento

Resultados publicados en la model card (Open LLM Leaderboard v1, lm-evaluation-harness con vLLM):

| Benchmark | gemma-2-2b-it (FP16) | gemma-2-2b-it-quantized.w8a16 | Recuperacion |
|---|---|---|---|
| MMLU (5-shot) | 56,94 | 56,81 | 99,8% |
| ARC Challenge (25-shot) | 58,87 | 58,70 | 99,7% |
| GSM-8K (5-shot, strict-match) | 44,81 | 44,88 | 100,2% |
| HellaSwag (10-shot) | 71,41 | 71,34 | 99,9% |
| Winogrande (5-shot) | 68,82 | 69,46 | 100,9% |
| TruthfulQA (0-shot) | 53,22 | 53,13 | 99,8% |
| Media | 59,01 | 59,05 | 100,1% |

La cuantizacion INT8 practicamente no degrada el rendimiento y en algunos benchmarks (GSM-8K, Winogrande) incluso mejora ligeramente, probablemente por ruido estadistico. No se han publicado datos de latencia o throughput en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB solo para pesos en INT8; con cache KV y overhead de vLLM, entre 4 y 6 GB para contextos de 4.096 tokens.
- GPU recomendadas: NVIDIA A100, H100, L40S para produccion de alta concurrencia; RTX 4090, RTX 3090, A10G para despliegues medios.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070 y superiores; tambien en GPUs de 8 GB con contexto reducido.
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors INT8), TGI, y conversion a GGUF para llama.cpp u Ollama (requiere conversion manual, no se distribuye GGUF oficial).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y de la configuracion de vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/gemma-2-2b-it-quantized.w8a16 | ~2,6B (3,2B reales) | 8.192 | Gemma | INT8 W8A16 | Hugging Face |
| google/gemma-2-2b-it | ~2,6B | 8.192 | Gemma | FP16/BF16 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | FP16, GPTQ, AWQ, GGUF | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 | Llama 3.2 Community | FP16, GGUF | Hugging Face |

Frente al modelo base Gemma 2 2B IT, esta version ofrece la mitad de huella de memoria con calidad practicamente identica. Frente a Qwen2.5-1.5B-Instruct, este ultimo tiene contexto mucho mayor (32K) y licencia Apache 2.0 mas permisiva, aunque menor numero de parametros. Frente a Llama-3.2-1B-Instruct, la ventana de contexto de Llama es mucho mayor (128K) pero su tamano es menor. La eleccion depende del equilibrio entre contexto, licencia y calidad en ingles.

## Limitaciones y advertencias

- Sesgos conocidos: heredados del modelo base Gemma 2, que puede reflejar sesgos de genero, raza, religion y nacionalidad presentes en los datos de entrenamiento; no se documentan mitigaciones especificas en la model card.
- Riesgo de alucinacion: como todo LLM de 2B parametros, tiende a inventar hechos, citas y datos, especialmente en tareas de conocimiento especializado; TruthfulQA de 53,13 refleja esta limitacion.
- Limitaciones de contexto: aunque la arquitectura soporta 8.192 tokens, la evaluacion se realizo con 4.096 y el rendimiento puede degradarse en contextos largos.
- Limitaciones de idioma: la model card declara explicitamente out-of-scope el uso en idiomas distintos del ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia Gemma permite uso comercial pero impone condiciones (atribucion, restricciones de uso aceptable, obligaciones de redistribucion); revisar los terminos de Google antes de desplegar en produccion.
- Caveat de cuantizacion: el esquema W8A16 requiere kernels especificos (vLLM con compressed-tensors); en otros backends puede no funcionar directamente o requerir conversion.
- Fecha de publicacion: agosto de 2024, por lo que puede estar desactualizado frente a modelos mas recientes de la misma categoria.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/gemma-2-2b-it-quantized.w8a16
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
- Libreria llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset de calibracion: https://huggingface.co/datasets/neuralmagic/LLM_compression_calibration
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
