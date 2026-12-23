# V3sr/Ornith-1.5-35B-A3B-chonk-GGUF

## Resumen

Ornith-1.5-35B-A3B-chonk-GGUF es un repositorio de cuantizaciones GGUF calibradas del modelo ornith-ai/Ornith-1.5-35B-A3B, publicado por el usuario V3sr. El modelo base es un MoE de 35.505.251.456 parámetros totales con 3B activos, arquitectura denominada `qwen35moe` que combina atención lineal (SSM) con atención completa y una capa MTP (multi-token prediction) integrada. La cuantización está pensada para ejecución local en GPU de consumo de 16 GB y 24 GB mediante llama.cpp o chonk.cpp.

El interés de este repositorio no es el modelo en sí, sino el método de cuantización: el autor aplica una puerta estricta de divergencia KL (KLD medio <= 0,050 frente a BF16 sobre WikiText 2) y protege en F16 o Q8_0 las proyecciones sensibles (SSM, atención, shared experts, embeddings, LM head y la proyección `nextn`), que una cuantización Q4_K_M estándar degrada. Se ofrecen cuatro variantes entre 22,00 GiB y 29,91 GiB, con checksums SHA-256 y recibos de calibración publicados.

Es relevante ahora porque demuestra que un MoE de 35B puede caber íntegro en una GPU de 24 GB con contexto de 16K y una pérdida de calidad acotada y medida, algo que normalmente exige 48 GB o más de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE `qwen35moe` con atención lineal (SSM), atención completa y capa MTP integrada |
| Parametros totales | 35.505.251.456 |
| Parametros activos | 3B (según el nombre del modelo y la model card) |
| Longitud de contexto | No disponible en la información proporcionada (los ejemplos de despliegue usan 16384 tokens) |
| Tipos de cuantizacion | Q4_K_M-Q8p, Q4_K_M-F16p, Q5_K_M-F16p, Q6_K-F16p (con imatrix de WikiText 2) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp, LM Studio, Ollama y chonk.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 35,5B parámetros totales y 3B activos, identificada en las etiquetas como `qwen35moe`. Mezcla capas de atención lineal del tipo SSM con capas de atención completa, e incorpora una capa MTP (multi-token prediction) que permite decodificación especulativa interna. La model card del repositorio cuantizado no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación destacable de esta ficha es el proceso de cuantización. El autor midió que un Q4_K_M estándar produce un KLD de 0,058 frente a BF16, por encima de su umbral de 0,050, y atribuye la degradación a las proyecciones SSM, la atención completa y los shared experts. Las variantes `F16p` mantienen en F16 todas las proyecciones SSM, las proyecciones de atención, los shared experts, la proyección `nextn`, los embeddings y el LM head, con los routers en FP32. La variante `Q4_K_M-Q8p` (22,00 GiB) mantiene en F16 las puertas de SSM/atención lineal y `nextn.eh_proj`, en Q8_0 la atención completa, shared experts, embeddings y LM head, y calibra los expertos enrutados con una importance matrix de WikiText 2. Todas las variantes pasaron la puerta de KLD <= 0,050.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas: capacidad esperable en un MoE de 35B, aunque no hay benchmarks publicados en la información disponible que la cuantifiquen.
- Generación de código: no hay datos de HumanEval ni similares en la información proporcionada.
- Capacidades multimodales: la model card indica que para entradas de imagen se empareje cualquier archivo del repositorio con el `mmproj-Ornith-1.5-35B-BF16.gguf` oficial de ornith-ai/Ornith-1.5-35B-A3B-GGUF, por lo que el modelo base soporta visión.
- Decodificación especulativa mediante la capa MTP integrada (`nextn`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de 24 GB: la variante `Q4_K_M-Q8p` (22,00 GiB) está diseñada para caber íntegra en una RTX 4090 o similar con 16K de contexto usando caché dinámica de expertos, lo que permite ejecutar un MoE de 35B en hardware de consumo sin offload a CPU.
- Servidor de chat con `llama-server`: el repositorio incluye un comando de lanzamiento directo con `-fa on`, KV cache en q8_0 y `--jinja`, adecuado para exponer una API local compatible con clientes de chat.
- Despliegue en 16 GB de VRAM: la etiqueta `16gb-gpu` y el soporte de chonk.cpp v2.0 para `qwen35moe` (caché dinámica de expertos y préstamo de buffers de cómputo) permiten usar estas cuantizaciones en GPUs de 16 GB con parte de los expertos en CPU.
- Evaluación de calidad de cuantizaciones: los recibos de KLD, perplejidad y coincidencia top-1 (`ornith15_receipt.json`) permiten a un equipo comparar el coste de precisión de cada variante antes de elegir una para producción.
- Flujos multimodales con imagen: emparejando el GGUF con el `mmproj` oficial se puede construir un asistente local que describa o analice imágenes junto con texto.
- Pipelines de generación de texto por lotes: el soporte de continuous batching en chonk.cpp v2.0 hace viable atender varias peticiones concurrentes en una sola GPU de 24 GB.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de calidad de cuantización medidas sobre WikiText 2 test (8 x 512 tokens) frente a `Ornith-1.5-35B-BF16.gguf`. No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

| Archivo | Tamano | KLD medio vs BF16 | PPL WikiText 2 | Same Top 1 | Objetivo recomendado |
|---|---:|---:|---:|---:|---|
| `Ornith-1.5-35B-A3B-Q4_K_M-Q8p.gguf` | 22,00 GiB | 0,043806 +/- 0,002584 | 7,5588 (base 7,4591) | 90,73% | GPU completa de 24 GB + KV 16K |
| `Ornith-1.5-35B-A3B-Q4_K_M-F16p.gguf` | 24,63 GiB | 0,039918 +/- 0,002468 | 7,5156 (base 7,5397) | 91,08% | 24 GB con chonk cached o 32 GB completos |
| `Ornith-1.5-35B-A3B-Q5_K_M-F16p.gguf` | 26,52 GiB | 0,028103 +/- 0,001635 | 7,4863 (base 7,5397) | 93,48% | 32 GB completos o 24 GB con chonk cached |
| `Ornith-1.5-35B-A3B-Q6_K-F16p.gguf` | 29,91 GiB | 0,023866 +/- 0,001739 | 7,5554 (base 7,5397) | 93,97% | Casi sin pérdida, 48 GB+ o 24 GB con chonk cached |

## Requisitos de hardware

- VRAM estimada: 22,00 GiB para `Q4_K_M-Q8p`, 24,63 GiB para `Q4_K_M-F16p`, 26,52 GiB para `Q5_K_M-F16p` y 29,91 GiB para `Q6_K-F16p`, más el espacio del KV cache (16K con `q8_0` en K y V).
- GPU recomendadas: RTX 4090 o similar de 24 GB para `Q4_K_M-Q8p` y `Q4_K_M-F16p` (con chonk cached); RTX 5090, A6000 o PRO 6000 de 32 GB o más para ejecución completamente residente en VRAM; 48 GB o más para `Q6_K-F16p` sin caché.
- Cabe en GPU de consumo: sí, en 24 GB con `Q4_K_M-Q8p` y en 16 GB mediante caché dinámica de expertos de chonk.cpp v2.0 con parte de los expertos en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama y chonk.cpp v2.0 (sustituto directo de llama.cpp con releases CUDA para Linux y Windows).
- Latencia y throughput: no disponibles en la información proporcionada.
- Comando de referencia para 24 GB: `llama-server -m Ornith-1.5-35B-A3B-Q4_K_M-Q8p.gguf -c 16384 -ngl 99 -cmoe --moe-cache-mib 12288 -fa on -ctk q8_0 -ctv q8_0 --jinja`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B (GGUF chonk) | 35,5B totales / 3B activos | No disponible | MIT | Hugging Face (V3sr) |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35,5B totales / 3B activos | No disponible | MIT | Hugging Face (ornith-ai) |
| ornith-ai/Ornith-1.5-35B-A3B-GGUF (oficial) | 35,5B totales / 3B activos | No disponible | MIT | Hugging Face (ornith-ai) |
| NemoChonk-Nano-95B-A7B (otro pack de V3sr) | 95B totales / 7B activos | No disponible | No disponible | Hugging Face (V3sr) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; no hay evaluaciones de fidelidad en la información disponible.
- Limitaciones de contexto o idioma: el contexto máximo del modelo base no se indica; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: licencia MIT tanto en el modelo base como en la cuantización y en el runtime chonk.cpp, por lo que el uso comercial está permitido.
- La variante `Q4_K_M-Q8p` presenta un KLD de 0,0438 y un 90,73% de coincidencia top-1, el peor de las cuatro; si la precisión es crítica, conviene subir a `Q5_K_M-F16p` o `Q6_K-F16p`.
- Los archivos `F16p` de 24,63 GiB y superiores no caben en una GPU de 24 GB sin caché de expertos; en ese caso el rendimiento depende de chonk.cpp y de la memoria del sistema.
- El repositorio tiene 220 descargas y 0 likes, y fue creado en diciembre de 2026; es un proyecto de un solo autor sin validación externa publicada.
- La cuantización está calibrada con WikiText 2, un corpus en inglés; el impacto en otros idiomas no está medido.
- Para visión es obligatorio descargar aparte el `mmproj` oficial; sin él, el modelo solo procesa texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/V3sr/Ornith-1.5-35B-A3B-chonk-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- GGUF oficial del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Runtime chonk.cpp: https://github.com/V3sr/chonk.cpp
- Releases de chonk.cpp: https://github.com/V3sr/chonk.cpp/releases
- Licencia de chonk.cpp: https://github.com/V3sr/chonk.cpp/blob/main/LICENSE
- Catálogo de cuantizaciones de V3sr: https://huggingface.co/V3sr
- Pack NemoChonk 95B: https://huggingface.co/V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF
- Pack Cascade 3 30B: https://huggingface.co/V3sr/Nemotron-Labs-Cascade-3-30B-A3B-chonk-GGUF
