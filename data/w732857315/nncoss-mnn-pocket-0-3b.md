# w732857315/nncoss-MNN-Pocket-0.3B

## Resumen

nncoss-MNN-Pocket-0.3B es una conversión del modelo MNN-Pocket-0.3B de taobao-mnn al formato propietario `.nncossllm` del motor de inferencia nncoss, desarrollado por el usuario w732857315. No se trata de un modelo entrenado desde cero, sino de una redistribución de pesos: los tres ficheros publicados derivan del GGUF oficial con cuantización QAT (quantization-aware training) del modelo original. El objetivo declarado es servir como banco de pruebas para comparaciones de velocidad "mismas pesos" frente a llama.cpp y ncnn-MoE-Runtime.

El modelo subyacente sigue la arquitectura Qwen3 con 28 capas, dimensión oculta de 896, 14 cabezas de atención (2 grupos KV), head_dim de 64, FFN de 2560, vocabulario de 65.536 tokens y embeddings compartidos con la cabeza de salida. Con aproximadamente 0,3 mil millones de parámetros, está pensado para ejecución en CPU y entornos con recursos muy limitados, no para cargas de producción de alta capacidad.

La relevancia de esta ficha es acotada: el artefacto solo carga en el motor nncoss, tiene cero descargas y cero likes en el momento de la consulta, y su valor principal es documental y de benchmarking. Los idiomas declarados son chino e inglés, y la licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (28 capas, hidden 896, 14/2 cabezas de atención, head_dim 64, FFN 2560, embeddings y LM head compartidos) |
| Parametros totales | Aproximadamente 0,3 mil millones (0.3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f32 (descuantizado desde Q4_1), 4-bit simétrico nncoss (aprox. 4,25 bits por peso), Q8_0 (INT8 por bloques de 32 elementos, también en embeddings y LM head) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.nncossllm` (exclusivo del motor nncoss); no compatible con safetensors, GGUF ni otros runtimes |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base taobao-mnn/MNN-Pocket-0.3B, que sigue el diseño Qwen3: 28 capas transformer con atención de 14 cabezas de consulta y 2 grupos de clave-valor (GQA), dimensión de cabeza 64, FFN de 2560 y vocabulario de 65.536 tokens con pesos de embedding compartidos con la proyección de salida. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación de esta publicación no está en el entrenamiento sino en el proceso de conversión. El fichero f32 reproduce tensor a tensor los pesos del GGUF oficial Q4_1 (resultado de QAT), de modo que la dequantización es exacta y sirve como referencia de fidelidad. El fichero Q4 re-cuantiza esos mismos pesos al formato simétrico de 4 bits de nncoss, y el fichero Q8_0 es una conversión byte a byte del GGUF Q8_0 oficial: los códigos int8 se preservan literalmente y los coeficientes f16 se expanden sin pérdida a f32. El motor nncoss emplea decodificación especulativa, que puede desactivarse en los benchmarks para aislar el rendimiento del núcleo.

## Capacidades

- Generación de texto autoregresiva en chino e inglés, heredada del modelo base Qwen3 de 0,3B.
- Razonamiento básico y respuesta a instrucciones, presumiblemente con el formato conversacional del modelo Instruct original.
- Capacidad de código y matemáticas limitada por el tamaño (0,3B); no se han publicado evaluaciones específicas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo de texto.
- Modo thinking explícito: no disponible en la información proporcionada.
- Ejecución nativa y en WASM con salida de texto idéntica entre ambos objetivos, según la model card.

## Casos de uso

- Benchmarking de motores de inferencia en CPU: el propósito declarado de esta publicación es comparar nncoss frente a llama.cpp y ncnn-MoE-Runtime con pesos idénticos, lo que permite aislar el rendimiento del runtime del de la cuantización. Es adecuado porque los tres ficheros derivan del mismo GGUF oficial.
- Validación de fidelidad de conversión: el fichero f32 permite verificar que la dequantización desde Q4_1 es exacta y comparar la salida token a token con la implementación de referencia, como ya se hizo en las pruebas documentadas.
- Pruebas de integración del motor nncoss: desarrolladores que trabajen en el motor pueden usar este modelo pequeño para validar el cargador `.nncossllm`, la decodificación especulativa y las rutas WASM sin necesidad de GPU.
- Prototipado de asistentes conversacionales ligeros en chino o inglés: con 0,3B parámetros y cuantización de 4 bits (162 MB), puede ejecutarse en dispositivos de bajos recursos para demos de chat de un solo turno o turnos cortos.
- Evaluación de despliegue en entornos sin acelerador: el formato Q8_0 (340 MB) y el Q4 (162 MB) caben en memoria de sistemas embebidos o portátiles modestos, útiles para pruebas de latencia en CPU.
- Investigación sobre cuantización: comparar la calidad de salida entre el f32 exacto, el 4-bit nncoss y el Q8_0 sobre las mismas entradas permite estudiar la degradación introducida por cada esquema.
- Educación y experimentación con modelos Qwen3 pequeños: sirve para estudiar el comportamiento de la arquitectura Qwen3 en un tamaño manejable, aunque con la limitación de requerir el motor nncoss.

## Benchmarks y rendimiento

Los datos publicados son de velocidad de inferencia en CPU (Intel Core i7-9750H, 6 núcleos, AVX2, macOS 15), no de calidad. Prompt de 256 tokens, generación greedy de 64 tokens, en tokens por segundo:

| Framework | prefill 6 hilos | decode 6 hilos | prefill 1 hilo | decode 1 hilo |
|---|---|---|---|---|
| nncoss (Q8_0) | 465,7 / 444,5 | 78,9 / 80,1 | 156,0 / 157,3 | 57,8 / 58,2 |
| llama.cpp (8e23278) | 290,4 / 309,3 | 72,2 / 68,7 | 122,4 / 117,3 | 29,7 |
| ncnn-MoE-Runtime + PR #28 | 73,8 / 71,0 | 36,9 / 37,3 | 23,1 / 19,2 | 12,9 / 13,3 |
| ncnn-MoE-Runtime original | 74,0 / 73,8 | 9,6 / 9,2 | 23,1 / 23,2 | 2,4 |

En la comparación Q4_1 en un solo hilo (medición anterior), nncoss Q4 alcanzó 103,3 / 50,0 tokens/s (prefill/decode) con prompt de 18 tokens, 96,3 / 40,1 con 512 y 83,6 / 32,1 con 1024, frente a 18,5 / 3,41, 22,5 / 3,17 y 18,4 / 2,78 de ncnn-MoE-Runtime. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo es de 0,3B; en Q4 ocupa 162 MB de pesos, en Q8_0 340 MB y en f32 1,21 GB. La memoria de trabajo adicional para el KV cache depende del contexto, no especificado.
- GPU recomendadas: no se han documentado requisitos de GPU; las mediciones publicadas son exclusivamente en CPU.
- Cabe en GPU de consumo: sí, cualquier GPU con 2 GB o más podría alojar los pesos, aunque el motor nncoss está orientado a CPU y WASM según la documentación.
- Opciones de despliegue: exclusivamente el motor nncoss (compilación con `cargo build --release` y ejecución mediante `nncoss-llm`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la CPU de referencia, 78,9–80,1 tokens/s de decode con 6 hilos en Q8_0 y 109–133 tokens/s en Q4 con 6 hilos; en un solo hilo, 57,8–58,2 tokens/s en Q8_0. El fichero Q8_0 requiere nncoss en el commit `a57947d` o posterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| nncoss-MNN-Pocket-0.3B (esta ficha) | 0,3B | No disponible | Apache 2.0 | `.nncossllm`, solo nncoss | Conversión de pesos, sin entrenamiento propio |
| taobao-mnn/MNN-Pocket-0.3B | 0,3B | No disponible | Apache 2.0 | MNN / GGUF | Modelo base original con QAT |
| taobao-mnn/MNN-Pocket-0.3B-GGUF | 0,3B | No disponible | Apache 2.0 | GGUF (Q4_1, Q8_0) | Fuente de la conversión; usable en llama.cpp |
| Qwen3-0.6B | 0,6B | No disponible | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar del linaje Qwen3 |

La comparación de rendimiento entre motores ya se recoge en la sección de benchmarks; no se dispone de datos de calidad comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo carga en el motor nncoss; no es utilizable con llama.cpp, Ollama, vLLM, TGI ni transformers, lo que limita drásticamente su adopción.
- No es un modelo entrenado ni afinado por el autor de la publicación: es una conversión de pesos del modelo base, con los mismos sesgos y limitaciones que este.
- Con 0,3B parámetros, la capacidad de razonamiento, código y matemáticas es muy limitada; no es adecuado para tareas complejas ni para producción de alta exigencia.
- Riesgo de alucinación elevado, como en todos los modelos pequeños, y sin evaluaciones publicadas que lo cuantifiquen.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Longitud de contexto no especificada; no se puede planificar su uso en conversaciones largas sin verificación empírica.
- Las mediciones de velocidad proceden de una única máquina (i7-9750H, macOS) con otros procesos en ejecución y variaciones de hasta el 15% entre rondas; no son extrapolables a otras plataformas.
- El fichero Q8_0 exige una versión concreta del motor (commit `a57947d` o posterior), lo que añade fragilidad en la reproducibilidad.
- La licencia Apache 2.0 permite uso comercial, pero la obligación de usar el motor nncoss y la ausencia de garantías del autor de la conversión deben tenerse en cuenta en cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w732857315/nncoss-MNN-Pocket-0.3B
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- GGUF del modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-GGUF
- Repositorio del motor nncoss: https://github.com/732857315/nncoss
- Documentación de modelos de nncoss: https://github.com/732857315/nncoss/blob/main/docs/models.md
- Benchmarks de nncoss: https://github.com/732857315/nncoss/blob/main/docs/benchmarks.md
- Pull request #28 de ncnn-MoE-Runtime: https://github.com/crafcat7/ncnn-MoE-Runtime/pull/28
