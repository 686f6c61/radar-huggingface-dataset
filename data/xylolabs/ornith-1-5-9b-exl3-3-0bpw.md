# Xylolabs/Ornith-1.5-9B-EXL3-3.0bpw

## Resumen

Ornith-1.5-9B-EXL3-3.0bpw es una cuantización de 3 bits por peso (3,0 bpw) del modelo ornith-ai/Ornith-1.5-9B, publicada por Xylolabs con el formato EXL3 de ExLlamaV3. El objetivo es reducir el peso del checkpoint original de BF16 a unos 6,1 GB manteniendo una divergencia KL media de 0,109828 frente al modelo sin cuantizar, lo que facilita su despliegue en GPUs de consumo y en servidores con VRAM limitada.

La ficha del repositorio indica el commit exacto del modelo base (489cb97981) y señala que las capas de visión elegibles se mantienen a 6 bpw, por lo que el checkpoint conserva capacidad multimodal parcial. El modelo se distribuye con licencia MIT y términos Apache-2.0 del base, lo que permite uso comercial sin restricciones adicionales conocidas.

Su relevancia actual radica en que permite ejecutar un modelo de la familia Qwen3.5 de aproximadamente 3.049 millones de parámetros en entornos donde el BF16 no cabe, mediante TabbyAPI y el motor ExLlamaV3 1.7.5 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia qwen3_5 (etiqueta `qwen3_5` en el Hub) |
| Parametros totales | 3.048.918.400 (metadatos del Hub; ~3,05B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bpw; capas de visión elegibles a 6 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT (con términos Apache-2.0 del modelo base) |
| Formato de pesos | safetensors, formato EXL3 (librería exllamav3) |
| Tamano del repositorio | 6,1 GB |
| Modelo base | ornith-ai/Ornith-1.5-9B (commit 489cb97981) |
| Biblioteca de inferencia | ExLlamaV3 / TabbyAPI |
| Pipeline | text-generation (conversacional) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización EXL3 de 3,0 bits por peso generada por Xylolabs sobre el modelo base Ornith-1.5-9B, cuya arquitectura corresponde a la familia Qwen3.5 según la etiqueta del Hub. El proceso de cuantización aplica 3,0 bpw de forma global y reserva 6 bpw para las capas de visión que el formato considera elegibles, de modo que la parte multimodal no se degrada al mismo nivel que el resto de la red. El resultado pesa 6,098083 GB en un único `model.safetensors`.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento. Tampoco consta información sobre innovaciones técnicas específicas del modelo base (atención lineal, decodificación especulativa u otras). La única métrica de calidad publicada corresponde a la cuantización: ExLlamaV3 1.7.5 sobre NVIDIA H200, con 80 ventanas de WikiText-2, 40 de chat y 40 de held-out, arroja una KL media de 0,109828 y una concordancia top-1 media del 86,4062 % frente al BF16.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad multimodal parcial: la model card menciona capas de visión elegibles cuantizadas a 6 bpw, lo que indica soporte de entrada visual en el modelo base.
- Razonamiento y código: no disponible como capacidad verificada en esta ficha; depende de lo que declare el modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Modos especiales de razonamiento (etiquetas think) o audio: no disponible.

## Casos de uso

- Despliegue en GPU de consumo: el checkpoint ocupa 6,1 GB, por lo que puede cargarse en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) mediante TabbyAPI y ExLlamaV3, permitiendo servir un modelo conversacional de ~3B con cuantización de 3 bits.
- Servidores de inferencia con VRAM ajustada: en entornos donde el BF16 del modelo base no cabe junto con la caché KV, la versión EXL3 de 3,0 bpw libera espacio suficiente para atender varios usuarios concurrentes.
- Prototipado de asistentes conversacionales: el formato EXL3 está integrado en TabbyAPI, lo que facilita levantar una API compatible con OpenAI en pocos minutos usando el comando de descarga y arranque documentado.
- Evaluación de impacto de cuantización: los datos publicados (KL media 0,1098, top-1 medio 86,4 %) permiten comparar el efecto de 3,0 bpw frente a otras cuantizaciones del mismo modelo base antes de fijar una configuración de producción.
- Aplicaciones con entrada visual de baja exigencia: las capas de visión a 6 bpw permiten usar el modelo en tareas de descripción o clasificación de imágenes cuando el modelo base exponga esa ruta, siempre que el cliente admita la arquitectura Qwen3.5.
- Investigación y benchmarking reproducible: el repositorio incluye los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv`, útiles para reproducir las mediciones de KL sobre WikiText-2 y chat con ExLlamaV3.

## Benchmarks y rendimiento

| Cuantizacion | Fichero | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 medio |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 3,0 bpw | `model.safetensors` | 6,098083 GB | 0,092032083 | 0,135873523 | 0,101578759 | 0,109828122 | 86,4062 % |

Mediciones realizadas con ExLlamaV3 1.7.5 sobre NVIDIA H200, con 80 ventanas de WikiText-2, 40 de chat y 40 de held-out, comparando frente al modelo base en BF16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 6,1 GB solo para pesos; con caché KV y overhead de ExLlamaV3, el consumo realista es de 7-9 GB según longitud de contexto.
- GPU recomendadas: NVIDIA H200 (usada para los benchmarks del autor), H100, A100 para entornos de servidor; RTX 4090, RTX 4080 y RTX 4070 para escritorio.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: TabbyAPI con ExLlamaV3 (método oficial documentado en la model card). Al ser formato EXL3, no es compatible con llama.cpp, Ollama ni vLLM sin reconversión a otro formato.
- Latencia y throughput estimados: no disponible (no se publican mediciones de tokens por segundo).
- Pasos de instalación: `hf download Xylolabs/Ornith-1.5-9B-EXL3-3.0bpw --local-dir models/Ornith-1.5-9B-EXL3-3.0bpw` y `./start.sh --model-name Ornith-1.5-9B-EXL3-3.0bpw` desde TabbyAPI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-9B-EXL3-3.0bpw | ~3,05B | no disponible | EXL3 3,0 bpw (6,1 GB) | MIT + Apache-2.0 base | Hugging Face |
| ornith-ai/Ornith-1.5-9B (base BF16) | ~3,05B | no disponible | BF16 | MIT (según la ficha) | Hugging Face |
| Otras cuantizaciones de Ornith-1.5-9B (EXL3, GGUF) | ~3,05B | no disponible | 4-8 bpw | dependiente del publicador | Hugging Face |

La comparativa con modelos de terceros de la misma categoría (por ejemplo, la familia Qwen3.5 de ~3B en otras cuantizaciones) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,0 bpw introduce degradación medible: una KL media de 0,1098 y un top-1 medio del 86,4 % frente al BF16 implican pérdida de fidelidad en la distribución de salida, más acusada en chat (KL 0,1359) que en WikiText-2 (KL 0,0920).
- Las capas de visión se mantienen a 6 bpw, pero el resto del modelo a 3,0 bpw puede degradar tareas que combinen visión y razonamiento; no hay mediciones específicas de ese escenario.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base no publica datos al respecto.
- Sesgos conocidos: no disponible.
- Idiomas soportados: el campo de idiomas del Hub está vacío, por lo que no se garantiza cobertura multilingüe; la evaluación se limita a WikiText-2 (inglés) y ventanas de chat.
- Restricciones de licencia: la licencia es MIT con términos Apache-2.0 del base; conviene revisar `LICENSE.base`, `LICENSE` y `NOTICE` antes de uso comercial.
- Compatibilidad de despliegue limitada: el formato EXL3 solo funciona con ExLlamaV3 y TabbyAPI; no se puede cargar directamente en llama.cpp, Ollama, vLLM ni TGI.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad sobre el checkpoint.
- Longitud de contexto no documentada: no se puede planificar el tamaño de la caché KV ni el máximo de tokens de entrada sin consultar la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de Xylolabs (recursos y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks (referenciado en la model card): `BENCHMARKS.md`, dentro del repositorio
- Datos de precisión por tamaño (referenciado en la model card): `accuracy-by-size.csv`, dentro del repositorio
- Licencia base (referenciada en la model card): `LICENSE.base`, dentro del repositorio
