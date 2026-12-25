# xv0y5ncu/gemma-4-26B-A4B-it-GLQ-4bpw

## Resumen

gemma-4-26B-A4B-it-GLQ-4bpw es una cuantización de 4,0 bits por peso del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el usuario xv0y5ncu. Aplica el método GLQ (codebook basado en retículos E8, transformada de Hadamard aleatorizada y LDLQ) para reducir el peso de los pesos de aproximadamente 50 GB en bf16 a unos 15 GB, manteniendo el modelo comprimido en memoria y descomprimiéndolo al vuelo mediante kernels CUDA fusionados. El modelo base es un transformer multimodal de 26B parámetros totales y 4B activos (denominación A4B), con soporte de imagen, texto, vídeo y audio según los tags del repo, aunque la documentación se centra en el uso textual.

La relevancia de esta versión radica en que permite ejecutar un modelo de razonamiento de gran tamaño en hardware más modesto, y los datos publicados muestran una fidelidad muy cercana al bf16 en evaluaciones de razonamiento en modo thinking: 93,3% en MMLU-Pro (n=60 emparejado) y 93,3% en AIME-2024 (n=30), aunque con mayor consumo de tokens (unas 12,5k de media frente a 10,5k en bf16). La model card indica que esta versión ha sido sustituida por `gemma-4-26B-A4B-it-GLQ-trellis-3inst-4bpw` como formato recomendado, pero los pesos siguen disponibles sin cambios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base google/gemma-4-26B-A4B-it), cuantización GLQ con codebook E8, RHT y LDLQ |
| Parámetros totales | 26B (modelo base); 7.485.075.406 parámetros en los pesos publicados por metadatos del Hub |
| Parámetros activos | 4B (denominación A4B del modelo base) |
| Longitud de contexto | No disponible. En el ejemplo de vLLM se usa `max_model_len=4096`; en las evaluaciones de AIME se usan presupuestos de razonamiento de 32k y 64k tokens |
| Tipos de cuantización | GLQ 4,0 bits por peso (uniforme), E8-lattice codebook |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (enlace a la licencia de Gemma 4 en la model card) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B-it, un transformer multimodal con 26B parámetros totales y 4B activos (arquitectura Mixture-of-Experts según la nomenclatura A4B), entrenado para entrada de imagen y texto (`image-text-to-text`). Esta versión cuantizada aplica GLQ: un codebook de retículo E8 combinado con transformada de Hadamard aleatorizada (RHT) y LDLQ, con 128 muestras de calibración de 2048 tokens procedentes de WikiText-2. La reconstrucción media de pesos (SQNR medio) es de 18,89 dB sobre 7.885 capas cuantizadas.

La model card indica que el método GLQ ofrece la mayor ganancia tamaño-precisión entre 2 y 4 bits por peso, y recomienda combinarlo con la caché KV en retículo E8 (aproximadamente 4 veces menor), lo que permite contextos más largos en la misma VRAM. No se documentan en esta model card los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), solo el proceso de cuantización.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think), que es el ajuste previsto por el autor.
- Capacidades multimodales según el pipeline y los tags del repo: entrada de imagen, vídeo y audio (en el ejemplo de vLLM se desactivan con `limit_mm_per_prompt` para servir solo texto).
- Conversacional (tag `conversational`) con plantilla de chat de gemma-4.
- Razonamiento matemático y benchmarks de conocimiento en modo thinking (MMLU-Pro, AIME).
- Compatibilidad con endpoints (`endpoints_compatible`).
- No hay mención explícita en esta model card a tool calling, function calling ni agentes multi-paso; si el modelo base los soporta, no está documentado aquí (no disponible).

## Casos de uso

- Razonamiento matemático con presupuesto de tokens controlado: el modelo resuelve problemas de tipo AIME con precisión cercana a bf16 cuando se le da un presupuesto amplio (64k tokens), por lo que es adecuado para entornos de evaluación y asistencia matemática de alta dificultad en GPU única.
- Servicio conversacional en GPU única de 24 GB: al ocupar los pesos unos 15 GB, permite alojar el modelo en una RTX 4090 o similar con margen para caché KV y prompts de varios miles de tokens, algo inviable con el bf16 de ~50 GB.
- Análisis multimodal de documentos y capturas: el pipeline image-text-to-text permite describir imágenes, extraer texto y responder preguntas sobre capturas con un modelo de razonamiento de 26B en hardware de consumo.
- Evaluación reproducida de cuantizaciones: el autor documenta comparativas emparejadas GLQ vs bf16 (MMLU-Pro, AIME), lo que hace de este checkpoint una referencia útil para investigar el efecto de la cuantización en modelos de razonamiento.
- Prototipado local de asistentes en castellano u otros idiomas: aunque los idiomas soportados no están documentados en esta ficha, la plantilla de chat y el pipeline de transformers permiten integrarlo con `AutoModelForImageTextToText`.
- Investigación sobre cuantización y caché KV: la arquitectura GLQ (codebook E8, RHT, LDLQ) y la recomendación de usar caché KV E8 lo convierten en un caso de estudio práctico para técnicas de compresión de modelos grandes.
- Razonamiento con cadenas largas en producción con vLLM: el plugin de `glq` se registra automáticamente en vLLM, lo que facilita el despliegue como servidor compatible con la API de OpenAI si no se requiere multimodalidad.

## Benchmarks y rendimiento

La model card publica comparativas emparejadas de fidelidad GLQ 4bpw frente a bf16 en modo thinking:

| Benchmark | bf16 base | GLQ 4bpw |
|---|---|---|
| MMLU-Pro (n=60, emparejado) | 91,7% (55/60) | 93,3% (56/60) |
| AIME-2024 (n=30, emparejado) | 93,3% (28/30) | 93,3% (28/30) |

Sensibilidad al presupuesto de razonamiento en AIME-2024:

| Presupuesto AIME-2024 | bf16 | GLQ 4bpw |
|---|---|---|
| 32k tokens | 93,3% (28/30) | 86,7% (26/30) |
| 64k tokens | 93,3% (28/30) | 93,3% (28/30) |

AIME 2025+2026 (n=60):

| AIME 2025+2026 (n=60) | bf16 | GLQ 4bpw |
|---|---|---|
| Precisión | 93,3% (56/60) | 85,0% (51/60) |
| Truncados a 64k | 7 | 14 |

Notas metodológicas de la model card: subconjuntos emparejados con semilla fija, plantilla de chat gemma-4, `enable_thinking=True`, muestreo `temperature=1.0, top_p=0.95, top_k=64`, vLLM, presupuesto de razonamiento 16384 (MMLU-Pro) y 65536 (AIME). Estas son comparativas de fidelidad con n pequeño (intervalo de confianza del 95% de aproximadamente ±8% en MMLU-Pro y ±15% en AIME), pass@1 con una muestra, y no puntuaciones de leaderboard. La tarea por defecto `mmlu_pro` de lm-eval (sin plantilla de chat y con thinking desactivado) puntúa aproximadamente 31% en ambas precisiones por un artefacto de extracción de respuesta; hay que evaluar este modelo en modo thinking.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 15 GB de pesos en GLQ 4bpw (frente a aproximadamente 50 GB en bf16); hay que sumar activaciones, overhead de vLLM y caché KV.
- GPU recomendadas: el autor ha verificado el despliegue con vLLM 0.27.1 y transformers 5.14.1 (con `dtype="bfloat16"`). No se indican GPU concretas; por tamaño, una GPU de 24 GB (RTX 4090, L4, A10G) o superior (A100 40/80 GB, H100) es el rango natural.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más, siempre que el contexto y la caché KV se dimensionen dentro del margen restante.
- Opciones de despliegue: vLLM (recomendado, con `quantization="glq"` y plugin automático) y transformers con `glq.hf_integration`; no se documenta soporte en llama.cpp, Ollama ni TGI en esta model card.
- Latencia y throughput: no disponibles. La model card indica que el formato trellis (TCQ) recomendado desde v0.7 tiene decodificación single-stream más rápida con el mismo bit-rate.
- Requisito de versión: fijar `transformers>=5.13.1,<5.15`; la versión 5.15.0 cambió gemma-4 a configuración por capa y rompe vLLM antes de cargar pesos (afecta también al bf16 original).
- Al ejecutar como script con vLLM es obligatorio el guard `if __name__ == "__main__":`; sin él, el método de multiprocessing "spawn" provoca un bucle de arranque.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / bits | Tamaño de pesos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| xv0y5ncu/gemma-4-26B-A4B-it-GLQ-4bpw (esta ficha) | 26B totales / 4B activos | GLQ 4bpw (E8 + RHT + LDLQ) | ~15 GB | No disponible (ejemplos con 4096; presupuestos de razonamiento de 32k-64k) | Apache-2.0 | Hugging Face; 33 descargas, 0 likes |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | bf16 | ~50 GB | No disponible en esta ficha | Apache-2.0 (enlace a licencia Gemma 4) | Hugging Face (modelo base oficial) |
| xv0y5ncu/gemma-4-26B-A4B-it-GLQ-trellis-3inst-4bpw | 26B totales / 4B activos | GLQ trellis (TCQ) 4bpw | No disponible | No disponible | Apache-2.0 | Hugging Face (formato recomendado desde v0.7) |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | — | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los checkpoints citados en la información disponible; no se han encontrado datos de otras alternativas en la búsqueda.

## Limitaciones y advertencias

- Superioridad del formato: la model card indica que esta versión está sustituida por `gemma-4-26B-A4B-it-GLQ-trellis-3inst-4bpw` (trellis/TCQ), recomendado desde v0.7 por mejor calidad a bajo bpw y decodificación single-stream más rápida al mismo bit-rate.
- Eficiencia de tokens: la cuantización a 4 bpw razona más tiempo que bf16 (media de 12,5k frente a 10,5k tokens en AIME; 24k frente a 18k en AIME 2025+2026), por lo que con presupuestos ajustados pierde precisión (86,7% frente a 93,3% en AIME-2024 con 32k). A mayor dificultad (AIME 2025+2026) la diferencia fue de 85,0% frente a 93,3% y truncó el doble (14 frente a 7), sin que esté resuelto si se debe a ineficiencia de tokens o a degradación del razonamiento.
- Evaluaciones con n pequeño: las cifras de fidelidad tienen intervalos de confianza amplios (±8% y ±15%); no son comparables con resultados de leaderboard.
- Modo thinking obligatorio: el modelo debe evaluarse con la plantilla de chat y thinking activado; sin ello, `mmlu_pro` de lm-eval da aproximadamente 31% por un artefacto de extracción.
- Idiomas soportados: no disponibles en esta ficha; no se puede confirmar el rendimiento multilingüe.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Licencia: la ficha declara Apache-2.0, pero enlaza a la licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar los términos de uso de Gemma 4 antes de un despliegue comercial.
- Incompatibilidad de versiones: `transformers>=5.15.0` rompe la carga en vLLM (también con el base bf16); hay que fijar `<5.15`. El uso como script requiere el guard `__main__`.
- No está documentado en esta ficha el soporte de tool calling ni de agentes; comprobar en la model card del base antes de diseñar pipelines agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-4bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Versión sustituida (recomendada): https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-trellis-3inst-4bpw
- Repositorio GLQ: https://github.com/cnygaard/glq
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
