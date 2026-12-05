# philbert440/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la familia de cuantizaciones GGUF del modelo multimodal Qwen4-35B-A3B, publicada por el usuario philbert440. El modelo base lo desarrolla el equipo Qwen (Alibaba) y emplea una arquitectura Mixture of Experts con atención híbrida, segun se deduce de las notas tecnicas de la model card (menciona capas de atención, DeltaNet/GDN, router, expertos compartidos e hyper-connections). El repositorio incluye tanto los pesos cuantizados del modelo de lenguaje como los proyectores de visión (`mmproj`) y los pesos auxiliares de decodificación especulativa MTP.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo multimodal de gran tamano en hardware de consumo mediante llama.cpp, con cuantizaciones calibradas por imatrix que preservan a mayor precisión las capas críticas (atención, router, expertos compartidos, embeddings y cabeza de salida). El autor publica ademas mediciones de perplejidad sobre WikiText-2 para cada cuantización, lo que permite comparar la degradación entre variantes.

El contexto nativo declarado es de 1.048.576 tokens, con `rope_theta` de 10.000.000 y sin escalado RoPE (ni YaRN). La licencia es Apache 2.0 y el pipeline es image-text-to-text, lo que confirma el caracter multimodal del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención híbrida (atención + DeltaNet/GDN), router, expertos compartidos e hyper-connections (segun notas de la model card) |
| Parametros totales | 55.518.065.792 (dato real de safetensors del modelo base) |
| Parametros activos | 35B-A3B implica ~3B activos (no confirmado numericamente en la informacion disponible) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; MTP-Q8_0 auxiliar; mmproj en BF16 y F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture of Experts con atención híbrida. Las notas del cuantizador mencionan explicitamente tensores de atención, DeltaNet/GDN, router, experto compartido, hyper-connection y embedding/head, lo que indica una arquitectura que combina mecanismos de atención con capas de estado (DeltaNet/GDN) y conexiones residuales especiales. El nombre 35B-A3B sugiere aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque el dato real de safetensors del modelo base registra 55.518.065.792 parametros totales, probablemente incluyendo el proyector de visión y otros componentes.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF/DPO. La innovacion tecnica destacable en esta publicacion es la calibracion por imatrix con proteccion selectiva de tensores criticos, que evita la degradacion uniforme de las capas sensibles, y la inclusion de pesos MTP (Multi-Token Prediction) para decodificacion especulativa, lo que permite acelerar la inferencia manteniendo la calidad.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante los proyectores `mmproj` en BF16 o F16.
- Decodificacion especulativa mediante pesos MTP-Q8_0, que actua como modelo borrador auxiliar.
- Contexto muy largo de hasta 1.048.576 tokens nativos, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagen: gracias al contexto de 1.048.576 tokens, el modelo puede ingerir manuales tecnicos completos con diagramas y responder preguntas que cruzan informacion entre texto e imagenes, usando `mmproj-F16.gguf` junto con la cuantizacion Q4_K_M.
- Asistente de atención al cliente multimodal: un servicio que recibe capturas de pantalla o fotos de productos y mantiene conversaciones multi-turno con historial largo, desplegado en llama.cpp con `-c 131072` y `-ngl 99` para descargar todas las capas en GPU.
- Procesamiento de facturas y formularios escaneados: pipeline de extraccion de datos que combina OCR implicito del proyector de vision con generacion de texto estructurado, ejecutable en una sola GPU de consumo con la cuantizacion IQ4_XS (31,73 GB).
- Resumen de reuniones con soporte visual: transcripcion y analisis de presentaciones o pizarras capturadas como imagen, aprovechando la ventana de contexto para mantener el hilo de toda la sesion.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la variante IQ4_XS (31,73 GB) requiere descarga parcial de capas a CPU, pero permite ejecutar un modelo multimodal de ~55.000 millones de parametros totales en hardware de gama alta de consumo.
- Aceleracion de inferencia en produccion: el uso de MTP-Q8_0 como borrador de decodificacion especulativa en llama.cpp reduce la latencia en generacion autoregresiva, adecuado para servicios interactivos con requisitos de tiempo real.
- Evaluacion comparativa de cuantizaciones: los datos de perplejidad publicados (7,4421 para IQ4_XS frente a 7,3443 para Q5_K_M) permiten seleccionar la variante con mejor relacion calidad/tamano para un presupuesto de VRAM concreto.

## Benchmarks y rendimiento

La model card solo publica perplejidad sobre WikiText-2 (64 chunks, `c=512`) medida con `llama-perplexity`:

| Cuantizacion | Tamano | WikiText-2 PPL |
|---|---:|---:|
| IQ4_XS | 31,73 GB | 7,4421 ± 0,15757 |
| Q4_K_M | 34,12 GB | 7,4413 ± 0,15781 |
| Q5_K_M | 40,03 GB | 7,3443 ± 0,15496 |
| Q6_K | 51,28 GB | 7,3588 ± 0,15541 |
| Q8_0 | 59,08 GB | 7,3617 ± 0,15580 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~32 GB (IQ4_XS) y ~59 GB (Q8_0) solo para los pesos; sumar ~0,9 GB del proyector `mmproj` si se usa vision y ~2 GB del MTP si se activa decodificacion especulativa.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y Q6_K con contexto completo; RTX 4090 (24 GB) o RTX 3090 (24 GB) solo admiten cuantizaciones parciales con descarga de capas a CPU (`-ngl` ajustado) o IQ4_XS con offload parcial.
- Cabe en consumer GPU: IQ4_XS (31,73 GB) no cabe integro en 24 GB, pero si con offload parcial; en GPUs de 48 GB (RTX 6000 Ada, A6000) caben Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y por compatibilidad de formato GGUF tambien Ollama y otros runners basados en llama.cpp. No se menciona soporte de vLLM ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa con MTP-Q8_0 esta pensada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (este) | 55.518.065.792 | 1.048.576 | Apache 2.0 | GGUF | Multimodal, MTP, imatrix |
| Qwen/Qwen4-35B-A3B (base) | 55.518.065.792 | 1.048.576 | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| philbert440/Qwen4-35B-A3B-AWQ | no disponible | 1.048.576 (heredado) | Apache 2.0 | AWQ | Cuantizacion W4A16-AWQ |
| philbert440/Qwen4-35B-A3B-MLX-4bit | no disponible | 1.048.576 (heredado) | Apache 2.0 | MLX | Orientado a Apple Silicon |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base puede heredar sesgos de sus datos de entrenamiento, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la model card; la perplejidad de WikiText-2 no mide fidelidad factual.
- Limitaciones de contexto o idioma: aunque el contexto nativo es de 1.048.576 tokens, ejecutarlo completo requiere VRAM muy elevada; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-05), por lo que no hay validacion de la comunidad; el autor recomienda verificar los checksums en `SHA256SUMS`.
- La cuantizacion IQ4_XS y Q4_K_M presentan perplejidades casi identicas (7,4421 frente a 7,4413), lo que sugiere que IQ4_XS es la opcion mas eficiente en tamano sin perdida medible en esta metrica.
- El uso de vision requiere cargar el `mmproj` correspondiente; sin el, el modelo funciona solo como text-to-text.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/philbert440/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion NVFP4A16: https://huggingface.co/philbert440/Qwen4-35B-A3B-NVFP4A16
- Cuantizacion W4A16-AWQ: https://huggingface.co/philbert440/Qwen4-35B-A3B-AWQ
- Cuantizacion MLX 4-bit: https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-4bit
- Cuantizacion MLX 6-bit: https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-6bit
- Repositorio V100 Engine & Recipes: https://github.com/philbert440/qwen4-v100
