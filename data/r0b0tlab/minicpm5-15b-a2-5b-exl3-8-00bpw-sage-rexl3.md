# r0b0tlab/MiniCPM5-15B-A2.5B-EXL3-8.00bpw-SAGE-REXL3

## Resumen

MiniCPM5-15B-A2.5B-EXL3-8.00bpw-SAGE-REXL3 es una cuantización en formato EXL3 del modelo openbmb/MiniCPM5-15B-A2.5B, desarrollado por OpenBMB. La ficha corresponde al pack publicado por el usuario r0b0tlab, que aplica su propio cuantizador REXL3 con el método de precisión mixta SAGE (no publicado) a 8,00 bits por peso sobre las capas lineales. El objetivo es servir el modelo en un único NVIDIA DGX Spark (GB10) con el runtime REXL3, manteniendo una divergencia medida frente al modelo original en fp32.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 15B parámetros totales y 2,5B activos, orientado a generación de texto, razonamiento con modo thinking y tool calling. Esta versión cuantizada ocupa 14,3 GiB en disco (15,4 GB en el repositorio) y conserva en bf16 los embeddings, los pesos de RMSNorm y los pesos del router, mientras que las proyecciones de atención, el MLP denso de la capa 0, los expertos enrutados y compartidos de las capas 1-27 y la cabeza de salida se cuantizan a 8 bits.

La relevancia de esta ficha es práctica: permite ejecutar un MoE de 15B con 524.288 tokens de contexto en hardware de una sola GPU de consumo profesional, con decodificación especulativa mediante un drafter separado del mismo autor. Es una opción interesante para evaluación local de modelos grandes con contexto muy largo, aunque su licencia Apache-2.0 y la falta de publicación del método SAGE limitan la reproducibilidad formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe) |
| Parametros totales | 7.673.592.032 (dato de safetensors del pack) |
| Parametros activos | 2,5B (según nombre del modelo base) |
| Longitud de contexto | 524.288 tokens (max_position_embeddings, sin RoPE scaling) |
| Tipos de cuantizacion | EXL3 a 8,00 bpw (codebook mul1); bf16 en embeddings, RMSNorm y router; fp32 en router bias |
| Idiomas soportados | en, zh (y multilingüe en calibración) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3 trellis), manifiesto rexl3-pack.json |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 15B parámetros totales y 2,5B activos por token, con atención estándar (sdpa en la referencia) y una capa 0 con MLP denso seguida de capas 1-27 con expertos enrutados y compartidos. El contexto nativo es de 524.288 tokens sin escalado RoPE. La model card del pack no detalla la composición del dataset de preentrenamiento ni si hubo RLHF o DPO; esa información corresponde a la model card del modelo base openbmb/MiniCPM5-15B-A2.5B, no incluida en la información proporcionada.

La innovación de este pack es la cuantización: REXL3 aplica el formato EXL3 (trellis con codebook mul1) a 8 bits por peso en todas las lineales cuantizables, con calibración sobre 524.288 tokens (256 filas de 2.048) de texto enciclopédico en inglés, chino y otros idiomas, libros, código, texto estructurado y conversaciones de chat y tool calls renderizadas con la plantilla del propio modelo. Los pesos no se han reentrenado: el pack aproxima los pesos originales y la divergencia se mide explícitamente. El autor declara que el método SAGE es propio y no está publicado, lo que impide auditar su funcionamiento más allá de las métricas reportadas.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 524.288 tokens.
- Modo thinking activado por defecto mediante la plantilla de chat (etiquetas think); se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling y function calling, con calibración específica sobre conversaciones de tool calls.
- Razonamiento multi-paso en modo thinking.
- Capacidades multilingües: inglés y chino declarados, con calibración adicional en otros idiomas.
- Decodificación especulativa mediante el drafter r0b0tlab/MiniCPM5-15B-A2.5B-DSpark-EXL3-8.00bpw-SAGE-REXL3.
- No se declaran capacidades de visión ni audio en la información disponible.

## Casos de uso

- Evaluación local de un MoE de 15B en una sola GPU: el pack de 14,3 GiB permite probar el modelo en un DGX Spark (GB10) con el runtime REXL3, sin necesidad de clúster multi-GPU.
- Procesamiento de documentos largos: con 524.288 tokens de contexto se pueden ingerir libros completos, expedientes o bases de código y hacer preguntas sobre ellos en una sola pasada.
- Asistentes de código con contexto de repositorio: la calibración incluye código y texto estructurado, y el modelo soporta tool calling para integrarse en pipelines de CI/CD o agentes de edición.
- Atención al cliente automatizada: conversaciones multi-turno con historial extenso, con el modo thinking desactivable para reducir latencia en producción.
- Agentes con razonamiento multi-paso: el modo thinking y el tool calling permiten cadenas de llamadas a herramientas con planificación intermedia.
- Generación de documentación técnica bilingüe inglés-chino: el modelo declara ambos idiomas y la calibración cubre enciclopedias en los dos.
- Experimentación con cuantización EXL3: útil para comparar la divergencia KL y la tasa de acuerdo top-1 frente al modelo fp32 en distintos tipos de texto y diálogo.

## Benchmarks y rendimiento

La model card no publica benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.). Publica métricas de divergencia frente al modelo base en fp32, calculadas sobre 32 filas de 2.048 tokens (65.536 posiciones) no usadas en calibración:

| Filas held-out | Posiciones | KL media | KL p50 | KL p95 | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|
| Todas (32 filas) | 65536 | 0,0183 | 0,00044 | 0,0188 | 97,39% |
| Texto | 49152 | 0,0017 | | | 98,26% |
| Diálogo | 16384 | 0,0682 | | | 94,78% |
| Enciclopedia, inglés | 8192 | 0,0021 | 0,00063 | 0,0081 | 98,14% |
| Enciclopedia, chino | 8192 | 0,0017 | 0,00059 | 0,0063 | 97,92% |
| Enciclopedia, otros idiomas | 8192 | 0,0011 | 0,00034 | 0,0044 | 98,56% |
| Libros | 8192 | 0,0029 | 0,00067 | 0,0108 | 98,01% |
| Código | 8192 | 0,0015 | 0,00011 | 0,0065 | 98,83% |
| Texto estructurado | 8192 | 0,0008 | 0,00006 | 0,0036 | 98,10% |
| Chat (con thinking) | 8192 | 0,0090 | 0,00059 | 0,0232 | 97,25% |
| Tool calls | 8192 | 0,1273 | 0,00164 | 0,4775 | 92,30% |

La divergencia es baja en texto y código, y notablemente mayor en tool calls (KL media 0,1273, acuerdo top-1 92,30%), el punto débil del pack. El método de medición es el decodificador REXL3 a fp32 con transformers 5.25.1, no una ejecución servida.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 14,3 GiB en disco; en inferencia se necesita margen adicional para KV cache y activaciones, por lo que se recomienda al menos 24-32 GB de VRAM para contexto moderado.
- GPU recomendadas: NVIDIA DGX Spark (GB10), que es el hardware objetivo declarado por el autor; GPU profesionales con 24 GB o más (A100, H100) son válidas.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) para contextos moderados; contextos de 524.288 tokens requieren mucha más memoria por la KV cache.
- Despliegue: exclusivamente con el runtime REXL3 (rama de desarrollo, soporte MiniCPM5 aún no en versión publicada), con el drafter pasado como `--draft`. El pack no se ha probado con otros runtimes EXL3.
- Latencia y throughput: no disponibles; el autor no publica medidas de serving.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Este pack (MiniCPM5-15B-A2.5B EXL3 8bpw) | 7,67B (pack) / 2,5B activos | 524.288 | Apache-2.0 | EXL3 safetensors |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B / 2,5B activos | 524.288 | Apache-2.0 | safetensors bf16 |
| r0b0tlab/MiniCPM5-15B-A2.5B-DSpark-EXL3-8.00bpw-SAGE-REXL3 (drafter) | no disponible | no disponible | Apache-2.0 | EXL3 safetensors |

No se dispone de datos de benchmarks de tarea para comparar rendimiento con alternativas de la misma categoría; la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- El método de cuantización SAGE es propio del autor y no está publicado; no es posible auditar su funcionamiento ni reproducir el pack con herramientas públicas.
- El pack solo se ha probado con el runtime REXL3, en su rama de desarrollo y sin versión publicada que soporte MiniCPM5; no hay garantía de compatibilidad con otros runtimes EXL3.
- REXL3 rechaza un `presence_penalty` distinto de cero; hay que omitirlo al servir, lo que impide usar los ajustes de generación no-thinking recomendados (presence_penalty 1,5).
- La divergencia frente al modelo base es mayor en tool calls (KL media 0,1273, acuerdo top-1 92,30%), por lo que no es recomendable para producción crítica de agentes sin validación adicional.
- Los sesgos del modelo base no se documentan en la información disponible; la model card del pack remite a las limitaciones y el descargo del modelo original.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas declarados: inglés y chino; el rendimiento en castellano no está evaluado.
- La licencia Apache-2.0 permite uso comercial, pero el pack es una versión modificada del modelo base y debe conservarse la atribución a OpenBMB conforme a la sección 4(b) de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/r0b0tlab/MiniCPM5-15B-A2.5B-EXL3-8.00bpw-SAGE-REXL3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Drafter especulativo: https://huggingface.co/r0b0tlab/MiniCPM5-15B-A2.5B-DSpark-EXL3-8.00bpw-SAGE-REXL3
- Runtime REXL3: https://github.com/REXL3/REXL3
- ExLlamaV3 (formato EXL3): https://github.com/turboderp-org/exllamav3
- Paper MiniCPM4 (arXiv:2506.07900): https://arxiv.org/abs/2506.07900
