# SLM-Records/joelhenwang__OdinNext-138M-Base

## Resumen

OdinNext-138M-Base es un modelo de lenguaje causal de 138 millones de parámetros publicado por el usuario SLM-Records (repositorio original `joelhenwang/OdinNext-138M-Base`). Sustituye la autoatención softmax convencional por una recurrencia lineal con compuertas de estilo HGRN2, de modo que el estado interno tiene tamaño fijo y el coste de decodificación por token es O(1) en lugar de crecer con la longitud de la secuencia.

Es un modelo base preentrenado desde cero sobre aproximadamente 101,6B de tokens del mix Dolmino, entrenado en dos equipos AMD Strix Halo (gfx1151) con ROCm. No ha recibido ajuste supervisado, DPO ni RLHF, por lo que completa y continúa texto, pero no sigue instrucciones ni mantiene formato de chat; existe una variante Instruct separada.

Su interés radica en demostrar que un preentrenamiento de más de 100B de tokens con una arquitectura recurrente lineal híbrida es viable en hardware de consumo con memoria unificada, y en ofrecer un modelo pequeño, con licencia Apache-2.0 y estado recurrente de apenas 3 MiB en fp16, adecuado para experimentación en inferencia de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal LM con recurrencia lineal con compuertas HGRN2, RoPE alternante y FFN SwiGLU² |
| Parametros totales | 138.449.696 (embeddings atados); 113.283.872 sin embeddings |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en el codigo de inferencia publicado |
| Tipos de cuantizacion | No disponible (checkpoint publicado en fp16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16), con codigo personalizado de Transformers (`custom_code`, requiere `trust_remote_code=True`) |

Datos adicionales de arquitectura: 16 capas, dimensión oculta 768, 6 cabezas, dimensión de estado por cabeza 128 × 128, tamaño interno de FFN 2.048 y vocabulario de 32.768 tokens BPE propio (tokenizador `odin-32k`).

## Arquitectura y entrenamiento

El modelo encadena 16 bloques idénticos con normalización previa. Cada bloque aplica una actualización residual con compuerta sigmoide sobre una recurrencia HGRN2 normalizada con ZCRMSNorm, seguida de otra actualización residual con compuerta sigmoide sobre una FFN SwiGLU². La recurrencia actualiza el estado por token como S_t = diag(exp(g_t)) S_{t-1} + k_t ⊗ v_t y produce la salida o_t = q_t S_t, con un estado por capa de forma [B, 6, 128, 128]. Las capas pares aplican RoPE a q y k con θ = 100.000 y las impares son independientes de la posición. Los embeddings están atados a la cabeza de salida y no hay sesgos lineales. El estado recurrente ocupa unos 3,0 MiB en fp16 por lote de tamaño 1, constante independientemente de la longitud generada (la implementación en PyTorch puro lo promueve a fp32, unos 6,0 MiB).

El preentrenamiento consumió unos 101,6B de tokens del mix Dolmino (`allenai/dolma3_dolmino_mix-100B-1025`), tras eliminar particiones sintéticas y ruidosas (trazas de razonamiento de Gemini, QwQ, R1, OpenThoughts2 y Llama-Nemotron, contenido para adultos y PDF científicos con OCR) y conservar texto web natural, código, matemáticas y texto de referencia. Se usó precisión fp16 con GradScaler, optimizador NorMuon para tensores 2D y AdamW para tensores 1D y embeddings, tasa de aprendizaje máxima 8e-4 con calentamiento y decaimiento coseno, z-loss de 1e-4, soft-cap de atención de 50 y EMA con decaimiento 0,999. El entrenamiento se ejecutó en dos AMD Ryzen AI MAX+ 395 (gfx1151, 128 GB de LPDDR5X unificada cada uno) con ROCm 7.13, DDP sobre gloo y enlace Thunderbolt 4. El currículo tuvo dos fases: la primera combinó Token Superposition Training (tamaño de bolsa 4, con anillado 4 → 2 → 1) y DiffusionBlocks con 4 bloques de 4 capas repartidos entre las dos máquinas, aproximadamente 24K pasos; la segunda recuperó el entrenamiento autorregresivo estándar de extremo a extremo. Los pesos publicados en `main` son los EMA de esa fase final.

## Capacidades

- Generación de texto y continuación de documentos en inglés, en modo base (sin instrucciones).
- Modelado de secuencias largas de hasta 2.048 tokens con estado recurrente de tamaño constante.
- Decodificación por token con coste O(1) respecto a la longitud generada, al no usar caché KV creciente.
- Capacidad de completado de código, dado que el corpus incluyó `stack-edu` y `cranecode` (con marcadores FIM eliminados durante la curación).
- Conocimiento matemático limitado al adquirido en el corpus de preentrenamiento.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Multilingüe: no; el modelo está declarado y entrenado solo en inglés.

## Casos de uso

- Experimentación con arquitecturas recurrentes lineales: el modelo sirve como referencia reproducible para comparar HGRN2 frente a atención softmax con el mismo presupuesto de parámetros y comprobar el comportamiento del estado recurrente frente a una caché KV creciente.
- Generación de texto en dispositivos con memoria limitada: con 138M de parámetros en fp16 (unos 0,28 GB de pesos) y un estado recurrente de 3 MiB, cabe en GPU integradas y sistemas con memoria unificada sin gestión de caché KV.
- Evaluación de protocolos de entrenamiento acelerado: al ser un checkpoint entrenado con Token Superposition Training y DiffusionBlocks, permite reproducir y analizar el efecto de esos objetivos en la calidad final de un modelo autorregresivo.
- Prototipado de interfaces de autocompletado en inglés: el modelo completa fragmentos de texto y código de forma coherente, útil como línea base antes de pasar a un modelo ajustado a instrucciones.
- Investigación sobre estabilización en modelos pequeños: la combinación de z-loss, soft-cap de atención y EMA con decaimiento 0,999 se puede ablacionar partiendo de estos pesos.
- Banchmarking de toolchains AMD/ROCm: el repositorio documenta el flujo completo en gfx1151 con ROCm 7.13 y fp16, por lo que sirve para validar despliegue y rendimiento en esa plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de resultados en evaluación zero-shot con lm-evaluation-harness (HellaSwag con acc_norm) y otras métricas, pero los valores no aparecen en la información proporcionada, por lo que no se reproducen números.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,3 GB y el checkpoint está en fp16, por lo que los pesos rondan los 0,28 GB; hay que sumar el estado recurrente (3 MiB en fp16 por lote y capa, unos 6 MiB en la implementación en PyTorch puro) y los buffers de activación.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; el autor ejecutó el entrenamiento en AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151) con ROCm 7.13, y el modelo es también ejecutable en H100, A100 o RTX 4090 sobredimensionadas para esta carga.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, RTX 4090), así como en memoria unificada de Apple Silicon o AMD Strix Halo.
- Opciones de despliegue: requiere el código personalizado del repositorio mediante `trust_remote_code=True` en Transformers; el autor no publica variantes GGUF, por lo que el uso con llama.cpp, Ollama o vLLM no está documentado. La integración con TGI u otros servidores depende de que soporten el código personalizado.
- Latencia y throughput: no disponibles. La model card solo afirma que la decodificación es O(1) por token frente a una caché KV creciente, sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Observaciones |
|---|---|---|---|---|---|
| OdinNext-138M-Base | 138M (113M sin embeddings) | 2.048 | Recurrencia lineal HGRN2 + RoPE alternante | Apache-2.0 | Estado recurrente fijo de 3 MiB en fp16; sin benchmarks publicados |
| GPT-2 124M | 124M | 1.024 | Transformer con atención softmax | MIT | Caché KV creciente; ampliamente conocido y soportado en llama.cpp y Ollama |
| SmolLM2-135M | 135M | 2.048 | Transformer con atención softmax | Apache-2.0 | Publica resultados de benchmarks; soportado en múltiples runners |
| Mamba-130M | 130M | Sin límite fijo por diseño | SSM selectivo | Apache-2.0 | Estado recurrente fijo; sin RoPE ni atención |

La comparación es a nivel de parámetros, contexto publicado y licencia; los datos de rendimiento de OdinNext-138M-Base no están disponibles para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un modelo base: no cumple instrucciones, no responde a preguntas de chat y no aplica plantilla de conversación. Para diálogo hay que usar la variante Instruct.
- Solo entrenado en inglés; su calidad en castellano u otros idiomas no está documentada y previsiblemente será muy inferior.
- Riesgo de alucinación elevado: con 138M de parámetros y 101,6B de tokens de entrenamiento, la fidelidad factual es limitada y debe verificarse en cualquier uso sensible.
- Sesgos heredados del corpus Dolmino, que procede sobre todo de texto web y código; el autor excluyó contenido para adultos y particiones sintéticas, pero no publica análisis de sesgos ni de toxicidad.
- Contexto efectivo limitado a 2.048 tokens en el código de inferencia publicado; no hay evaluaciones de degradación con la longitud.
- Requiere `trust_remote_code=True`, lo que ejecuta código Python del repositorio; conviene revisar los archivos o fijar un commit antes de usarlo en producción.
- Los pesos `main` son EMA (decaimiento 0,999) de la fase final de recuperación autorregresiva; la rama `live` contiene los pesos en línea del mismo paso y puede diferir en comportamiento.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, sin cláusulas de uso aceptable adicionales documentadas.
- El código de inferencia no publica variantes cuantizadas ni GGUF, por lo que el despliegue en runners de uso común requeriría porte adicional de la arquitectura.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SLM-Records/joelhenwang__OdinNext-138M-Base
- Repositorio original del autor: https://huggingface.co/joelhenwang/OdinNext-138M-Base
- Variante Instruct: https://huggingface.co/joelhenwang/OdinNext-138M-Instruct
- Dataset de preentrenamiento (Dolmino mix): https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
- Referencias arXiv citadas en la model card: 2404.07904, 2605.06546, 2407.12665, 2506.14202 (sin enlace directo en la información disponible)
