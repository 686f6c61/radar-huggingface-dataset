# superbolt-labs/Qwen3.5-4B-GGUF

## Resumen

Qwen3.5-4B-GGUF es la colección de cuantizaciones publicada por superbolt-labs sobre el modelo base Qwen/Qwen3.5-4B de Alibaba Qwen. El modelo original es un transformer denso de 4.326 M de parámetros con arquitectura híbrida de atención (32 capas, de las cuales 24 son lineales/SSM y 8 usan atención completa con GQA) y capacidades nativas de visión-lenguaje mediante un proyector multimodal aparte (`Qwen3.5-4B-mmproj-BF16.gguf`).

El paquete resuelve el problema de desplegar un modelo de 4B multimodal en hardware limitado con calidad verificada: cada nivel de cuantización incluye una medida de divergencia KL en FP64 frente a la referencia BF16, una matriz de importancia calibrada con un imatrix de 5 dominios disjunto (matemáticas, código, uso de herramientas y otros) y comprobaciones de SHA256. La ruta dinámica `SuperBolt Dynamic` asigna bits según sensibilidad del tensor en lugar de aplicar un esquema uniforme.

Su relevancia inmediata es práctica: el modelo cabe en GPU de consumo con una ventana de contexto muy grande (hasta 256K tokens nativos en una sola petición), y la familia ofrece ocho niveles desde 2,74 GiB (Q2_K_XL) hasta 4,85 GiB (Q8_0), con umbral de calidad explícito (KLD ≤ 0,20 nats) que excluye por debajo de IQ3_XXS. La licencia Apache 2.0 permite uso comercial con cumplimiento de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 32 capas (24 lineales/SSM + 8 de atención completa GQA) |
| Parametros totales | 4.326.350.848 (4,33 B) según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativos por petición (ampliable en pool mediante cómputo concurrente) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL (esquema SuperBolt Dynamic con imatrix) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp); proyector multimodal BF16 GGUF; imatrix GGUF; recibos KLD JSON y SHA256SUMS |

Detalle de la escalera de cuantización:

| GGUF | Tamano | Mean KLD | Top-1% | Math KLD | Coding KLD | Tool-Use KLD | KV disponible (8G / 24G · Q8_0) |
|---|---:|---:|---:|---:|---:|---:|---|
| SB-Q8_0 | 4,85 GiB | 0,0061 | 99,16 % | 0,0004 | 0,0190 | 0,0092 | 2,4G (141K) / 17,7G (1,09M) |
| SB-Q6_K_XL | 4,40 GiB | 0,0068 | 98,69 % | 0,0007 | 0,0074 | 0,0231 | 2,8G (168K) / 18,1G (1,12M) |
| SB-Q5_K_XL | 3,82 GiB | 0,0136 | 97,48 % | 0,0022 | 0,0245 | 0,0339 | 3,4G (203K) / 18,7G (1,15M) |
| SB-Q4_K_XL | 3,56 GiB | 0,0193 | 96,37 % | 0,0046 | 0,0305 | 0,0391 | 3,6G (219K) / 18,9G (1,17M) |
| SB-IQ4_XS | 3,40 GiB | 0,0353 | 95,55 % | 0,0079 | 0,0572 | 0,0755 | 3,8G (228K) / 19,1G (1,18M) |
| SB-Q3_K_XL | 3,14 GiB | 0,0626 | 93,33 % | 0,0172 | 0,1067 | 0,1097 | 4,1G (244K) / 19,4G (1,19M) |
| SB-IQ3_XXS | 2,98 GiB | 0,1043 | 91,24 % | 0,0352 | 0,1597 | 0,1801 | 4,2G (254K) / 19,5G (1,20M) |
| SB-Q2_K_XL | 2,74 GiB | 0,1675 | 87,71 % | 0,0686 | 0,2444 | 0,2577 | 4,5G (268K) / 19,8G (1,22M) |

## Arquitectura y entrenamiento

El modelo original Qwen3.5-4B emplea una arquitectura híbrida de 32 capas en la que 24 son capas lineales con estado recurrente fijo (tipo SSM) y 8 son capas de atención completa con GQA (Grouped-Query Attention). Esta mezcla permite mantener el coste de memoria del KV cache muy bajo: según la model card, solo las 8 capas de atención completa acumulan cache, con 17,00 KiB/token en Q8_0, 32,00 KiB/token en BF16 y 9,00 KiB/token en Q4_0. El contexto nativo por petición es de 256K tokens.

La variante publicada por superbolt-labs no reentrena el modelo: produce cuantizaciones GGUF guiadas por sensibilidad ("SuperBolt Dynamic") calibradas con una matriz de importancia (imatrix) de 5 dominios disjuntos y verificadas con divergencia KL calculada en FP64 frente a la referencia BF16. El umbral de calidad declarado es KLD ≤ 0,20 nats; dos niveles más agresivos (SB-IQ2_XXS con 0,3497 nats y SB-IQ1_M con 0,5705 nats) se retuvieron fuera de la publicación por superar ese límite. Se acompaña un proyector multimodal en BF16 (`Qwen3.5-4B-mmproj-BF16.gguf`) para convertir el modelo técnicamente textual en multimodal.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en una sola pasada, con soporte de prompt a través de plantilla Jinja (`--jinja` en llama.cpp).
- Capacidad multimodal nativa imagen-texto mediante el proyector `mmproj-BF16` incluido en el repositorio.
- Razonamiento de varios pasos en el mismo contexto largo (hasta 256K tokens por petición), gracias al modelado híbrido lineal + atención completa.
- Uso de herramientas (tool/function calling) compatible con los chats de llama.cpp con plantilla Jinja; la model card reporta métricas específicas de KLD de tool-use en cada cuantización.
- Razonamiento matemático y generación de código evaluados por separado en la matriz de KLD del paquete de cuantización.
- Soporte de endpoints compatibles (tag `endpoints_compatible`), orientado a despliegue como API HTTP de llama.cpp.
- Capacidad de mantener memoria de estado recurrente fija en las capas SSM, útil para flujos我来 de agente multi-turno sin crecimiento de KV.

## Casos de uso

- Despliegue local en estación de trabajo con GPU consumer: con SB-Q4_K_XL (3,56 GiB) o SB-IQ4_XS (3,40 GiB) y `-ngl 99`, el modelo cabe entero en una RTX 4090 o incluso en GPU de 8 GB, manteniendo 200K+ tokens de ventana en Q8_0 KV.
- Asistente multimodal de文档 técnico: se levanta `llama-server` con `--mmproj Qwen3.5-4B-mmproj-BF16.gguf` y se envían capturas de diagramas o tablas de datos; el modelo responde en texto, útil para revisión de manuales en entornos de desarrollo.
- Automatización de atención al cliente con contexto largo: la ventana de 256K permite concatenar historial completo más documentos de conocimiento sin resumir, con coste de KV muy reducido por la arquitectura híbrida.
- Copiloto de código integrado en CI/CD: mediante tool calling sobre la plantilla Jinja y endpoints HTTP compatibles, sirve como backend de agentes que ejecutan linters o tests y devuelven resultados.
- Extracción estructurada de información desde documentos: las métricas de KLD por dominio (Math/Coding/Tool-Use) sugieren fiabilidad controlada en tareas de razonamiento y parsing de esquemas JSON.
- Prototipado de agentes multi-paso en investigación: al liberar KV cache por las capas SSM, se pueden mantener varias sesiones concurrentes en una sola GPU de 8 GB (hasta 141K tokens agregados según la tabla).
- Evaluación de cuantización en entornos académicos: sirve como caso de estudio reproducible con recibos KLD en JSON, SHA256SUMS y umbral público de calidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El paquete sí publica, en cambio, métricas internas de fidelidad frente a la referencia BF16 (divergencia KL en FP64 y Top-1% de coincidencia):

| Metrica | SB-Q8_0 | SB-Q4_K_XL | SB-IQ3_XXS | SB-Q2_K_XL |
|---|---:|---:|---:|---:|
| Mean KLD | 0,0061 | 0,0193 | 0,1043 | 0,1675 |
| Top-1% | 99,16 % | 96,37 % | 91,24 % | 87,71 % |
| Math KLD | 0,0004 | 0,0046 | 0,0352 | 0,0686 |
| Coding KLD | 0,0190 | 0,0305 | 0,1597 | 0,2444 |
| Tool-Use KLD | 0,0092 | 0,0391 | 0,1801 | 0,2577 |

No se han publicado resultados de benchmarks generales en la información disponible. La model card indica que los niveles SB-IQ2_XXS (0,3497 nats) y SB-IQ1_M (0,5705 nats) se excluyeron por superar el umbral de 0,20 nats.

## Requisitos de hardware

- VRAM de pesos según cuantización: entre 2,74 GiB (Q2_K_XL) y 4,85 GiB (Q8_0); añadir el proyector `mmproj-BF16` (aprox. 1 GB estimado, no indicado en la ficha) si se usa modo multimodal.
- VRAM total de inferencia: con la configuración recomendada (Q4_K_XL + Q8_0 KV + `-fa 1 -ngl 99`), la tabla apunta a cargas de trabajo de 8 GB con 219K tokens de contexto agregado por sesión, y hasta 1,17M tokens agregados en una GPU de 24 GB.
- GPU recomendadas: por el tamaño, funcionan en cualquier GPU con ≥ 6-8 GB de VRAM: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, A100, H100, L4, A10. Para contextos muy largos y concurrencia alta conviene usar GPUs de 24 GB o más (RTX 4090, A100 40/80, H100).
- Cabe en GPU de consumo: sí en Q4_K_XL/IQ4_XS/Q5_K_XL (≤ 3,8 GiB más KV), incluidas tarjetas de 8 GB con contextos moderados.
- Opciones de despliegue: llama.cpp (`llama-server`/`llama-cli`) con `-ngl 99 -fa 1 --jinja`, y `--mmproj` para multimodal; Ollama y LM Studio pueden consumir el GGUF, aunque el modo multimodal depende de la versión de llama.cpp de fondo.
- Latencia y throughput: no disponibles en la información proporcionada; no hay mediciones publicadas de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B (base, BF16) | 4,33 B | 256K nativos | Apache 2.0 | safetensors (según repo Qwen) | Referencia de calidad; requiere más VRAM (≈8,7 GiB en BF16) |
| SuperBolt Qwen3.5-4B-GGUF (esta ficha) | 4,33 B | 256K nativos | Apache 2.0 | GGUF (8 niveles) + mmproj BF16 | Verificación KLD en FP64 con recibos y umbral de calidad |
| Otras cuantizaciones GGUF comunitarias de Qwen3.5-4B | 4,33 B | 256K | Apache 2.0 | GGUF | Sin recibos KLD en FP64 publicados en la información disponible |

No se dispone de información sobre modelo comparables en la misma categoría (mismo tamaño o misma tarea) más allá del propio base Qwen3.5-4B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el paquete no documenta evaluación de sesgos.
- Riesgo de alucinación: no se publican mediciones de factualidad; el KLD frente a BF16 solo mide fidelidad a la referencia, no corrección factual.
- Idiomas: la ficha del autor no detalla la lista de idiomas soportados; conviene validar en el idioma de destino antes de usar en producción.
- Calidad de cuantización: los niveles IQ3_XXS, Q3_K_XL y Q2_K_XL tienen KLD de 0,06 a 0,17 nats, con degradación notable en tool-use y código; no aconsejables para pipelines sensibles de código o agentes.
- Contexto: 256K tokens son el límite nativo por petición; los valores mayores en la tabla (hasta 1,20M) corresponden a capacidad agregada de KV en cómputo concurrente, no a una sola petición.
- Licencia: Apache 2.0 permite uso comercial con atribución, pero conviene revisar términos de llama.cpp y del proyector multimodal antes de redistribuir en producto.
- Multimodal: la parte visual depende de llama.cpp con soporte `--mmproj`; fuera de ese cliente no todas las herramientas consumen el proyector.
- Soporte: el repositorio tiene 0 descargas y 0 likes en la información proporcionada, y fue creado el 30-12-2026; no cuenta con trayectoria de mantenimiento.
- Se recomienda validar las cuantizaciones bajas con `gguf_5domain_kld.json` y `SHA256SUMS.txt` antes de integrarlas en CI.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Colección SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/qwen35-4b-6b35884eb06923894874a995
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Archivos auxiliares referenciados en la model card: `Qwen3.5-4B-mmproj-BF16.gguf`, `model.imatrix.gguf`, `gguf_5domain_kld.json`, `SHA256SUMS.txt` (en el repositorio de Hugging Face)
