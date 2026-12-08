# philbert440/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una colección de cuantizaciones GGUF del modelo multimodal Qwen4-35B-A3B, publicada por el usuario philbert440. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 55.518.065.792 parámetros totales según los pesos en safetensors y una nomenclatura que indica 35B de parámetros y 3B activos por token. El repositorio incluye los proyectores de visión (`mmproj`) y pesos auxiliares de decodificación especulativa MTP, lo que permite desplegar tanto texto como imagen-texto en llama.cpp.

La relevancia de esta ficha radica en que ofrece cuantizaciones calibradas con imatrix y con métricas de calidad publicadas (perplejidad en WikiText-2, divergencia KL frente a BF16 y acuerdo top-1), algo poco habitual en repositorios de cuantización. Además, preserva la ventana de contexto nativa de 1.048.576 tokens y protege tensores sensibles (gates de hiperconexión, parámetros `alpha`/`beta` de GDN y convoluciones PLE) fuera de 4 bits, lo que reduce la degradación en arquitecturas híbridas.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y está pensado para desarrolladores que necesitan ejecutar un MoE multimodal de gran contexto en hardware de consumo o en servidores con GPU de gama alta usando llama.cpp.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atención híbrida (referencias a GDN, shortconv y gates de hiperconexión); multimodal con proyector de visión |
| Parametros totales | 55.518.065.792 |
| Parametros activos | 3B (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | 1.048.576 tokens (nativa, `rope_type: default`, `rope_theta: 10000000`, sin escalado YaRN) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, MTP-Q8_0 (auxiliar), mmproj BF16 y F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 55.518.065.792 parámetros totales y aproximadamente 3B activos por token, según la nomenclatura del repositorio. La model card menciona componentes propios de arquitecturas híbridas modernas: gates de hiperconexión, parámetros `alpha`/`beta` de GDN (probablemente Gated DeltaNet u operador similar), convoluciones `shortconv`, tensores `exp_gate` y pesos PLE. También incorpora un proyector de visión separado (`mmproj`) para entrada image-text-to-text y pesos MTP (Multi-Token Prediction) para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF, DPO u otras técnicas de alineamiento, ya que la model card del repositorio de cuantización no los detalla. La innovación técnica destacable de esta publicación es la calibración con imatrix de 100 chunks mixtos y la protección de tensores sensibles en F32/BF16 dentro de las cuantizaciones de 4 bits, con verificación mediante KLD y acuerdo top-1 frente a la referencia BF16 sobre 8.160 tokens fijos.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline `image-text-to-text` y etiqueta `conversational`.
- Procesamiento de imágenes: el repositorio incluye proyectores de visión `mmproj-BF16.gguf` y `mmproj-F16.gguf` para entrada multimodal.
- Razonamiento y código: la calibración imatrix incluye un conjunto mixto de WikiText-2 y Code/Reasoning, lo que sugiere soporte para tareas de código y razonamiento.
- Decodificación especulativa mediante pesos MTP (`Qwen4-35B-A3B-MTP-Q8_0.gguf`), que acelera la generación en llama.cpp.
- Contexto largo: ventana nativa de 1.048.576 tokens sin escalado RoPE, adecuada para documentos extensos y conversaciones prolongadas.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integración en servicios tipo API.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto nativo, el modelo puede ingerir libros completos, expedientes legales o bases de código y responder preguntas sobre ellos sin truncar el contenido.
- Asistencia multimodal en soporte técnico: usando el proyector de visión, el modelo puede interpretar capturas de pantalla, diagramas o fotos de errores enviadas por usuarios y generar respuestas contextualizadas en conversaciones multi-turno.
- Generación de código en pipelines de CI/CD: la cuantización Q5_K_M o Q6_K ofrece un equilibrio entre calidad y tamaño para autocompletar, revisar y documentar código en servidores con GPU de 24-48 GB.
- Despliegue en hardware de consumo: la variante IQ4_XS (31,73 GB) permite ejecutar un MoE de 55B en configuraciones con 32-48 GB de VRAM o con offloading parcial a RAM, manteniendo un KLD medio de 0,0587 frente a BF16.
- Razonamiento y análisis con contexto largo en local: la variante Q8_0 (59,08 GB) ofrece la mayor fidelidad (KLD 0,0173, top-1 95,686 %) para tareas de razonamiento que requieren precisión, ejecutable en estaciones con 64-80 GB de VRAM.
- Servicios de API self-hosted: gracias a la compatibilidad con endpoints y a llama-server, se puede desplegar como backend compatible con clientes OpenAI en infraestructura propia, con decodificación especulativa MTP para reducir latencia.
- Investigación en cuantización: las métricas publicadas (PPL, KLD, top-1) permiten comparar el impacto de distintas cuantizaciones en arquitecturas MoE híbridas y reproducir experimentos con los checksums SHA256 incluidos.

## Benchmarks y rendimiento

La model card publica métricas de calidad de cuantización medidas con `llama-perplexity` sobre WikiText-2 (64 chunks, `c=512`) y KLD frente a BF16 sobre 8.160 tokens fijos (4.080 WikiText-2 + 4.080 Code/Reasoning):

| Fichero | Tamano | PPL WikiText-2 | KLD media | KLD mediana / p99 | Top-1 agree | Ref top-1 en top-5 |
|---|---:|---:|---:|---:|---:|---:|
| IQ4_XS | 31,73 GB | 7,4421 ± 0,15757 | 0,058736 | 0,009218 / 0,8989 | 92,745 % | 99,645 % |
| Q4_K_M | 34,12 GB | 7,4413 ± 0,15781 | 0,050277 | 0,007853 / 0,7956 | 93,419 % | 99,755 % |
| Q5_K_M | 40,03 GB | 7,3443 ± 0,15496 | 0,028123 | 0,004590 / 0,3921 | 94,522 % | 99,877 % |
| Q6_K | 51,28 GB | 7,3588 ± 0,15541 | 0,019736 | 0,003252 / 0,2580 | 95,368 % | 99,902 % |
| Q8_0 | 59,08 GB | 7,3617 ± 0,15580 | 0,017330 | 0,002920 / 0,2198 | 95,686 % | 99,914 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye pesos; el contexto KV adicional depende de la longitud usada):
  - IQ4_XS: ~32 GB.
  - Q4_K_M: ~34 GB.
  - Q5_K_M: ~40 GB.
  - Q6_K: ~51 GB.
  - Q8_0: ~59 GB.
  - Proyector de visión: ~0,9 GB adicional.
  - MTP auxiliar: ~2 GB adicional.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX 6000 Ada 48 GB, RTX 4090 24 GB (con offloading parcial o cuantizaciones IQ4_XS/Q4_K_M y contexto reducido).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 24 GB solo con offloading parcial a RAM o reduciendo contexto; en GPUs de 48 GB (RTX 6000 Ada) caben Q5_K_M y Q6_K.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-perplexity`), y por compatibilidad de formato GGUF también otras herramientas que lo soporten (Ollama, LM Studio); vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP puede reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 55,5B totales / ~3B activos | 1.048.576 | Apache 2.0 | safetensors | Modelo original de Qwen; referencia BF16 |
| Qwen4-35B-A3B-GGUF (este) | 55,5B totales / ~3B activos | 1.048.576 | Apache 2.0 | GGUF | Cuantizaciones imatrix con MTP y mmproj |
| Qwen4-35B-A3B-AWQ | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | AWQ (W4A16) | Misma familia, orientada a GPUs con vLLM |
| Qwen4-35B-A3B-NVFP4A16 | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | NVFP4A16 | Orientada a V100 según el autor |
| Qwen4-35B-A3B-MLX-4bit / 6bit | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | MLX | Para Apple Silicon |

No se dispone de datos de rendimiento comparativo en tareas entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo base de Qwen, hereda los sesgos de sus datos de entrenamiento, no detallados.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en contextos muy largos.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero el uso práctico a esa longitud depende de la VRAM para la caché KV; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y de los pesos MTP y mmproj por separado.
- Caveat de producción: las cuantizaciones de 4 bits introducen degradación medible (KLD media 0,050-0,059, top-1 ~92-93 %); para tareas sensibles a la fidelidad se recomienda Q6_K o Q8_0.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; es una publicación de un tercero, no oficial de Qwen, por lo que la reproducibilidad depende de los checksums SHA256 incluidos.
- El uso de MTP requiere soporte específico en la versión de llama.cpp; versiones antiguas pueden no cargarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/philbert440/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4A16: https://huggingface.co/philbert440/Qwen4-35B-A3B-NVFP4A16
- Variante AWQ: https://huggingface.co/philbert440/Qwen4-35B-A3B-AWQ
- Variante MLX 4-bit: https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-6bit
- Motor y recetas para V100: https://github.com/philbert440/qwen4-v100
