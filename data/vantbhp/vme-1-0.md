# vantbhp/VME-1.0

## Resumen

VME-1.0 (Vietnamese Multimodal Education 1.0) es un modelo derivado de `google/gemma-4-12B` (en su variante Base, no instruct) desarrollado por el investigador independiente Van Le (`vantbhp`). El modelo transforma el transformer estándar de Gemma-4 en una arquitectura "looped" de tres segmentos: un preludio de 12 capas (L0-L11), un núcleo recurrente de 24 capas (L12-L35) que puede ejecutarse en una o dos pasadas, y una coda de 12 capas (L36-L47). Está orientado a educación multimodal en vietnamita, con soporte secundario de inglés.

La relevancia del modelo radica en su enfoque de eficiencia computacional: introduce un Adaptive Depth Gate que enruta aproximadamente el 27,5 % de las consultas a una segunda pasada del núcleo recurrente, junto con una caché KV cuantizada TurboQuant de 3 bits y un aislamiento específico de la caché KV entre pasadas para evitar colapso por repetición autoregresiva. Todo ello está empaquetado para ejecutarse en GPUs de consumo de 16 GB (RTX 5060, RTX 4060 Ti) o en una Google Colab T4 gratuita.

El repositorio ocupa 42,6 GB e incluye checkpoints en bf16, 4-bit NF4 y una variante mixta QAT de 16 GB, además de un repositorio GGUF separado para llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer multimodal sobre Gemma-4 (12-24-12: preludio, núcleo recurrente, coda) |
| Parametros totales | 12B (heredados de google/gemma-4-12B; no se detalla recuento tras el upcycling) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262 144 tokens (configuración verificada en llama-server con caché KV compartida) |
| Tipos de cuantizacion | bf16, 4-bit NF4, mixed-16gb-qat, GGUF Q8_0/Q4_K_M, caché KV TurboQuant 3-bit y q8_0/q4_0 |
| Idiomas soportados | Vietnamita (vi) e inglés (en) |
| Licencia | Gemma Terms of Use para los pesos derivados; Apache-2.0 para código, harnesses, TurboQuant KV y datasets |
| Formato de pesos | safetensors (en subcarpetas `vme-1.0-bf16/`, `vme-1.0-4bit-nf4/`, `vme-1.0-mixed-16gb-qat/`) y GGUF en repositorio separado |

## Arquitectura y entrenamiento

VME-1.0 parte del modelo base `google/gemma-4-12B`, un modelo multimodal sin encoder separado (encoder-free), y lo convierte en un transformer con recurrencia en profundidad. La estructura divide las 48 capas en tres bloques: preludio (L0-L11), núcleo recurrente (L12-L35, ejecutable en una o dos pasadas) y coda (L36-L47). La segunda pasada del núcleo se controla mediante una puerta residual con inicialización a cero (`h_2 = h_1 + tanh(alpha) * (Core(RMSNorm_loop(h_1)) - h_1)`), verificada con identidad matemática exacta en el paso 0 (`abs_loss_diff = 0.0`, `max_logit_abs_diff = 0.0`). El Adaptive Depth Gate enruta el 27,5 % de las consultas a la segunda pasada con un umbral de 0,002045.

Una innovación destacable es el aislamiento de la caché KV del núcleo entre la pasada 1 y la pasada 2 (`_vme_pass1_core_cache`), que evita el colapso por repetición autoregresiva (verificado con `step0_max_diff = 0.0000` y `top1_match = True`). Además, incorpora una caché KV cuantizada TurboQuant de 3 bits basada en rotación de Hadamard aleatorizada, orientada a reducir el consumo de memoria en GPUs de 16 GB.

Los datasets utilizados incluyen `vantbhp/VME-1.0-STEM-Socratic-VN`, `vantbhp/vn-sovereignty-eval`, `ura-hcmut/Vietnamese-MATH`, `hllj/vi_gsm8k` y `vilm/OpenOrca-Viet`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en vietnamita e inglés, con orientación educativa (STEM, matemáticas, razonamiento socrático).
- Razonamiento matemático de varios pasos, respaldado por datasets como Vietnamese-MATH y vi_gsm8k.
- Capacidades multimodales heredadas de Gemma-4 (el modelo base es multimodal; se incluye `mmproj-VME-1.0-bf16.gguf` para llama.cpp).
- Ejecución en modo de profundidad adaptativa: el Adaptive Depth Gate decide dinámicamente si una consulta requiere una o dos pasadas del núcleo recurrente.
- Soporte de plantillas de chat: formato nativo VME (`vme_prompt.jinja`) y ChatML (`chatml.jinja`, requiere stop string `<|im_end|>`).
- Servidor compatible con OpenAI (`/v1/chat/completions`) mediante `scripts.serve_vme_openai`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de profundidad adaptativa está orientado a razonamiento.

## Casos de uso

- Tutoría STEM en vietnamita: el modelo está entrenado sobre datasets educativos vietnamitas (STEM-Socratic-VN, Vietnamese-MATH) y puede gestionar explicaciones paso a paso de problemas matemáticos, aprovechando el modo de profundidad adaptativa para consultas complejas.
- Atención al cliente en vietnamita: con una ventana de contexto de hasta 262 144 tokens y 12 slots concurrentes en 16 GB de VRAM, puede mantener conversaciones multi-turno largas con historial extenso.
- Generación de código y asistencia técnica en inglés: al heredar el conocimiento de Gemma-4-12B y soportar ChatML, puede integrarse en pipelines de desarrollo, aunque no se documenta soporte explícito de tool calling.
- Evaluación educativa automatizada: el dataset `vn-sovereignty-eval` sugiere capacidad para evaluar respuestas en contexto vietnamita; el modelo puede usarse para corregir y puntuar ejercicios.
- Despliegue en entornos con recursos limitados: las variantes GGUF Q4_K_M (12 GB) y mixed-16GB-QAT (16 GB) permiten ejecutar el modelo en RTX 4060, RTX 5060 o Colab T4 gratuita, con throughput de 249-404 tok/s agregados según configuración.
- Procesamiento multimodal educativo: al conservar la naturaleza multimodal de Gemma-4 y el proyector `mmproj`, puede analizar imágenes en contextos educativos (diagramas, figuras matemáticas), aunque la información disponible no detalla las capacidades de visión específicas.
- Servidor API de bajo coste: el script `serve_vme_openai` expone un endpoint compatible con OpenAI en el puerto 8000, adecuado para prototipado e integración en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas de verificación interna de la arquitectura: `abs_loss_diff = 0.0`, `max_logit_abs_diff = 0.0`, `alpha_step0_grad_norm = 0.1953125`, `step0_max_diff = 0.0000`, `top1_match = True`, umbral del gate `0.002045`, retención de pass-2 del 100 % y enrutamiento del 27,5 % de consultas a la segunda pasada. También se reportan métricas de rendimiento en inferencia: 249 tok/s agregados con 12 slots y 262K de KV compartida (15,5 GB VRAM), 377 tok/s con 32 slots (15,3 GB VRAM) y 404 tok/s con Q4_K_M y 24 slots (14,7 GB VRAM).

## Requisitos de hardware

- VRAM estimada para inferencia: ~7,15 GB en 4-bit NF4; ~10,23 GB en mixed-16gb-qat; ~22,28 GB en bf16.
- GPU recomendadas: RTX 5060 Ti 16GB, RTX 4060 Ti 16GB, Google Colab T4 16GB; para bf16 se requiere una GPU de 24 GB o superior (no especificada en la información).
- Cabe en GPU de consumo: sí, en RTX 4060/5060 de 16 GB con cuantización 4-bit o GGUF Q4_K_M (12 GB); también en RTX 4060 de 12 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp / llama-server, Ollama, LM Studio (vía repositorio GGUF), transformers >= 5.0.0 con bitsandbytes, y servidor OpenAI-compatible propio (`scripts.serve_vme_openai`).
- Latencia y throughput: 249 tok/s agregados (12 slots, mixed-16GB-QAT, Q8_0/Q4_K_M, 15,5 GB VRAM); 377 tok/s (32 slots, KV q4_0, 15,3 GB VRAM); 404 tok/s (24 slots, Q4_K_M, 14,7 GB VRAM). No se reporta latencia por token individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VME-1.0 | 12B | 262 144 | Looped transformer multimodal (Gemma-4) | Gemma Terms of Use | Hugging Face (safetensors + GGUF) |
| google/gemma-4-12B | 12B | No disponible | Transformer multimodal encoder-free | Gemma Terms of Use | Hugging Face |
| Alternativas de 12B en vietnamita | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de VME-1.0 con alternativas de la misma categoría. La comparación con `google/gemma-4-12B` es estructural (modelo base), no de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al derivar de Gemma-4 y entrenarse con datasets vietnamitas específicos, puede heredar sesgos del modelo base y de los datasets.
- Riesgo de alucinación: no se reporta evaluación específica; el modelo está orientado a educación, donde la precisión factual es crítica, por lo que se recomienda validación humana en producción.
- Limitaciones de contexto o idioma: solo se declaran vietnamita e inglés; el rendimiento en otros idiomas no está documentado. El contexto máximo verificado es de 262 144 tokens en configuración específica de llama-server.
- Restricciones de licencia: los pesos derivados están sujetos a Gemma Terms of Use, que imponen restricciones de uso comercial y obligaciones de atribución; el código y los datasets son Apache-2.0.
- Caveat de plantilla de chat: el GGUF no incluye `chat_template` embebido; con ChatML es obligatorio pasar `-r "<|im_end|>"` como stop string, ya que `<|im_end|>` son 6 tokens ordinarios de Gemma y no `<eos>`.
- Caveat de ejecución: llama-server estándar ejecuta VME-1.0 en modo de una sola pasada de 48 capas; para la ejecución completa de 2 pasadas de 72 capas con Adaptive Depth Gate y TurboQuant 3-bit es necesario usar el loader de 16 GB del repositorio GitHub.
- Los checkpoints están en subcarpetas; es obligatorio especificar `subfolder=...` en transformers.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/vantbhp/VME-1.0
- Repositorio GGUF: https://huggingface.co/vantbhp/VME-1.0-GGUF
- Código y loader 16GB (GitHub): https://github.com/vantbhp/VME-1.0
- Notebook Colab T4 16GB: https://colab.research.google.com/github/vantbhp/VME-1.0/blob/main/notebooks/vme1_quickstart_colab_t4_16gb.ipynb
- Colección HF: https://huggingface.co/collections/vantbhp/vme-10-6b15b750bc9b1f1290e1ac14
- Portal de investigación: https://vantbhp.github.io
- DOI Zenodo: https://doi.org/10.5281/zenodo.24903721
- ORCID del autor: https://orcid.org/0009-0005-3514-106X
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
