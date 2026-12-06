# neuronalbrasil/Olmo-2-1b-kzq

## Resumen

Olmo-2-1b-kzq es un artefacto publicado en Hugging Face por el usuario neuronalbrasil (Armando Soares) que toma como base el modelo OLMo-2-0425-1B de AllenAI y lo empaqueta en el formato propietario KZQ (Kaz Quantization), un contenedor binario con mapeo de memoria cero copia disenado para el runtime nativo Kaz, escrito en el lenguaje de sistemas Kaz con vectorizacion SIMD AVX2/FMA en x86-64. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión y cuantizacion del checkpoint base de AllenAI para su ejecución sin dependencias de Python, PyTorch, ONNX o llama.cpp.

El modelo subyacente OLMo-2-0425-1B es un transformer denso de 16 capas, dimension 2048, 16 cabezas de atencion, intermediate size 8192, activaciones SwiGLU, RMSNorm con pesos entrenables y normalizacion Q/K, RoPE con theta 500000 y un vocabulario de 100352 tokens. Cuenta con 1.484.965.888 parametros totales y fue publicado originalmente como pesos FP32 en safetensors fragmentados (5.939.687.552 bytes). La model card del artefacto se centra en la evaluacion comparativa del motor Kaz frente a llama.cpp (build b9562) en tareas de paridad de tokens, retencion de precision tras cuantizacion y throughput de decodificacion en CPU.

La relevancia de esta ficha es limitada pero ilustrativa: documenta un ejercicio de ingenieria de runtime alternativo (Kaz/KZQ) sobre un modelo abierto pequeno, con mediciones de paridad y cuantizacion. El repositorio tiene 78 descargas y 0 likes, el pipeline no esta declarado y la model card esta truncada en la informacion disponible, por lo que muchos datos tecnicos (benchmarks completos, tabla de tamanos, resultados de McNemar) no pueden verificarse aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (OLMo-2), 16 capas, dim 2048, 16 cabezas, SwiGLU, RMSNorm, RoPE theta 500000 |
| Parametros totales | 1.484.965.888 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | KZQ (familia de formatos de cuantizacion por bloques alineados a SIMD, definida por el autor); referencia GGUF F32, F16, Q4_K_M, Q4_0, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .kzm (Kaz Model format, contenedor binario con mmap cero copia); base en safetensors FP32 |

## Arquitectura y entrenamiento

El modelo subyacente es OLMo-2-0425-1B de AllenAI, un transformer denso de 16 capas con dimension 2048, intermediate size 8192, 16 cabezas de atencion, activaciones SwiGLU, RMSNorm con pesos entrenables (post-attention y post-feedforward) y normalizacion Q/K adicional (q_norm, k_norm), RoPE con theta 500000 y vocabulario de 100352 tokens. El checkpoint original se distribuye en dos fragmentos safetensors FP32 que suman 5.939.687.552 bytes. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

La contribucion del artefacto no es el entrenamiento sino el empaquetado y la evaluacion: el autor convierte los pesos FP32 a formato KZQ mediante su propio pipeline en el lenguaje Kaz, con contenedor .kzm de mapeo de memoria cero copia y cabeceras de cuantizacion, y compara la salida contra GGUF generado con llama.cpp. La model card menciona verificacion de paridad a nivel de token entre Kaz FP32 y GGUF F32, retencion de precision de cada formato cuantizado frente a su propia linea base sin cuantizar, contabilidad de bitrate por archivo completo (bpw), divulgacion de la precision exacta por tensor (atencion, feed-forward, embeddings, lm_head), intervalos de confianza de Wilson al 95% y test de McNemar con N=100. Se cita un hito de 13,7 tokens de throughput coincidiendo con llama.cpp en CPU, aunque la informacion disponible esta truncada y no permite verificar la tabla completa de resultados.

## Capacidades

- Generacion de texto autoregresiva a partir del checkpoint base OLMo-2-0425-1B (modelo base, no instruct).
- Razonamiento y conocimiento general heredados del modelo base de AllenAI.
- Inferencia en CPU nativa x86-64 con SIMD AVX2/FMA, sin dependencias de Python, PyTorch, ONNX ni llama.cpp.
- Ejecucion con pesos cuantizados en formato KZQ y contenedor .kzm con mapeo de memoria cero copia.
- Comparabilidad de salida con GGUF F32/F16/Q4_K_M/Q4_0/Q3_K_M segun la evaluacion del autor.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles (el vocabulario de 100352 tokens del modelo base sugiere cobertura amplia, pero no se detalla).

## Casos de uso

- Evaluacion de runtimes alternativos: usar el artefacto para reproducir la comparacion de paridad y throughput entre Kaz/KZQ y llama.cpp/GGUF sobre el mismo checkpoint OLMo-2-1B, verificando que la salida a nivel de token coincide en FP32.
- Investigacion en cuantizacion de bajo bitwidth: analizar la retencion de precision de los formatos KZQ frente a la linea base FP32 con intervalos de Wilson y test de McNemar, como material de estudio para diseno de esquemas de cuantizacion alineados a SIMD.
- Despliegue en entornos sin Python: ejecutar el modelo en sistemas donde no se permite instalar PyTorch u ONNX, aprovechando el runtime nativo Kaz y el contenedor .kzm con mmap.
- Prototipado de inferencia en CPU commodity: probar decodificacion en x86-64 con AVX2 en maquinas sin GPU, comparando el rendimiento reportado (13,7 tokens) con llama.cpp en el mismo hardware.
- Docencia y divulgacion sobre formatos de pesos: ilustrar las diferencias entre safetensors, GGUF y .kzm en terminos de bitrate por archivo, cabeceras y precision por tensor.
- Auditoria de reproducibilidad: verificar checksums SHA-256 de los artefactos GGUF y del payload de safetensors citados en la model card para validar la cadena de procedencia.
- Fine-tuning posterior sobre el modelo base: partir de OLMo-2-0425-1B (licencia Apache 2.0) para tareas especificas, aunque el artefacto KZQ en si no esta pensado para entrenamiento.

## Benchmarks y rendimiento

La model card describe una metodologia de evaluacion (paridad de tokens, retencion de precision, bitrate por archivo, intervalos de Wilson al 95%, McNemar con N=100, throughput con protocolo llama-bench -p 0 -n 64 y 5 repeticiones), pero la informacion proporcionada esta truncada justo en la tabla de tamanos y bitrates, por lo que no se pueden presentar resultados numericos verificables.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Throughput de decodificacion (CPU AVX2) | 13,7 tokens citados por el autor, sin tabla completa verificable |
| Paridad Kaz FP32 vs GGUF F32 | metodologia descrita, resultados no disponibles |
| Retencion de precision KZQ vs GGUF | metodologia descrita, resultados no disponibles |

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente, el artefacto esta orientado a ejecucion en CPU; el checkpoint FP32 ocupa 5.664,5 MiB en disco y las variantes GGUF de referencia van de 742,9 MiB (Q3_K_M) a 2.835,9 MiB (F16).
- GPU recomendadas: no disponible; el runtime Kaz descrito es x86-64 con SIMD AVX2/FMA, sin soporte GPU documentado.
- Cabe en consumer GPU: no se documenta soporte CUDA/ROCm; en CPU cabe en cualquier equipo con suficiente RAM (el repo pesa 8,2 GB).
- Opciones de despliegue: runtime nativo Kaz (formato .kzm/KZQ); para el modelo base, llama.cpp, Ollama, vLLM o TGI con los pesos safetensors o GGUF de AllenAI.
- Latencia y throughput estimados: 13,7 tokens de decodificacion en CPU AVX2 segun el autor, en paridad con llama.cpp b9562; sin datos de latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| neuronalbrasil/Olmo-2-1b-kzq | 1.484.965.888 | no disponible | Apache 2.0 | .kzm (KZQ) | Conversion del base OLMo-2-1B para runtime Kaz; evaluacion comparativa con GGUF |
| allenai/OLMo-2-0425-1B | 1.484.965.888 | no disponible | Apache 2.0 | safetensors FP32 | Modelo base original de AllenAI, referencia de procedencia |
| allenai/OLMo-2-0425-1B-GGUF | 1.484.965.888 | no disponible | Apache 2.0 | GGUF F16, Q4_K_M, Q4_0, Q3_K_M | Variantes cuantizadas oficiales para llama.cpp, usadas como referencia en la evaluacion |
| Llama 3.2 1B | ~1.200 millones | 128k (segun familia) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar; licencia mas restrictiva que Apache 2.0 |

## Limitaciones y advertencias

- Es un modelo base, no ajustado con instrucciones: no cabe esperar comportamiento de asistente ni seguimiento fiable de instrucciones sin fine-tuning posterior.
- La model card esta truncada en la informacion disponible; faltan la tabla completa de tamanos y bitrates, los resultados de retencion de precision y los tests de significancia, por lo que las afirmaciones del autor no son verificables aqui.
- El formato .kzm y la cuantizacion KZQ son propietarios del runtime Kaz; no hay soporte documentado en ecosistemas estandar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- El runtime Kaz se describe como dependiente de x86-64 con AVX2/FMA; no se documenta soporte ARM, GPU ni otros aceleradores.
- Riesgo de alucinacion y sesgos: inherentes al modelo base OLMo-2-0425-1B; no se detallan evaluaciones de sesgo en la informacion proporcionada.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado para este artefacto.
- Repositorio con 78 descargas y 0 likes: baja validacion comunitaria; conviene auditar checksums y procedencia antes de uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor del artefacto no ofrece garantias sobre el empaquetado KZQ ni sobre la paridad funcional con el modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neuronalbrasil/Olmo-2-1b-kzq
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
- GGUF oficial de referencia: https://huggingface.co/allenai/OLMo-2-0425-1B-GGUF
- llama.cpp (build b9562 citado): https://github.com/ggml-org/llama.cpp
- Repositorio del lenguaje Kaz: no disponible en la informacion proporcionada
- Paper o blog del runtime Kaz/KZQ: no disponible en la informacion proporcionada
