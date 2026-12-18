# thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3 es una cuantización EXL3 de terceros del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario thundron. Se trata de un empaquetado listo para ejecutar en una única NVIDIA DGX Spark (128 GB de memoria unificada), con pesos comprimidos a 1,55 bits por peso (bpw) en los expertos enrutados y 1,50 bpw en el módulo de decodificación especulativa DSpark, más visión en BF16. El modelo base pertenece a la familia DeepSeek-V4.1-Flash, una arquitectura Mixture-of-Experts (MoE) de 763B parámetros totales, con contexto de 1M tokens mediante una caché KV compartida MLA de 5 bits gestionada por TensorFold.

La relevancia de esta ficha radica en que muestra un ejemplo extremo de compresión y adaptación para hardware de borde: el stack Megazord añade bucleo de profundidad recurrente (Boundary-20 Looping con T=2/3), destilación offline de trazas concisas (Swift-T1) y un mecanismo de profundidad armónica adaptativa (phase_latch). Todo ello mantiene intactos los 384 expertos enrutados y el módulo DSpark del paquete base de Mia-AiLab, lo que permite servir un modelo de 763B en un solo nodo DGX Spark con decodificación especulativa activa.

El repositorio ocupa 116,7 GB y usa la librería exllamav3, con licencia MIT heredada del modelo base. No es un modelo entrenado desde cero, sino una receta de cuantización y adaptación reproducible para un entorno concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con transformer bucleado (looped-transformer) y profundidad recurrente |
| Parámetros totales | 763B (según etiqueta del autor; recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1M tokens (caché KV compartida MLA de 5 bits vía TensorFold) |
| Tipos de cuantización | EXL3: 1,55 bpw en expertos enrutados, 1,50 bpw en DSpark, BF16 en visión |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 763B parámetros con atención MLA (Multi-head Latent Attention) y una caché KV compartida de 5 bits que permite alcanzar 1M tokens de contexto con un consumo de memoria reducido. Sobre esa base, el stack Megazord introduce tres modificaciones: (1) Boundary-20 Looping, que permite ejecutar el modelo con T=2 o T=3 pasadas de profundidad recurrente sobre las capas 24–37; (2) destilación offline de trazas concisas Swift-T1, que pliega LoRAs densos en `dense-24..37.safetensors` con verificación de coseno > 0,998; y (3) profundidad armónica adaptativa con `phase_latch`, que ajusta dinámicamente el número de iteraciones.

Los 384 expertos enrutados (106,02 GiB) y el módulo DSpark de 1,50 bpw se mantienen bit a bit idénticos al paquete calibrado de Mia-AiLab. Las capas 38–39 quedan congeladas para preservar la decodificación especulativa estándar. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto, razonamiento y modo thinking (etiquetas think).
- Generación de código y tareas de programación (etiquetas coding, agentic).
- Razonamiento matemático y multi-paso.
- Capacidades multimodales: pipeline image-text-to-text con visión en BF16.
- Tool calling y function calling (etiquetas agentic y conversational).
- Soporte de agentes y razonamiento multi-paso.
- Multilingüe en inglés, chino, ruso, italiano y francés.
- Decodificación especulativa nativa mediante DSpark (1,50 bpw).
- Profundidad recurrente configurable (T=1/2/3) y profundidad armónica adaptativa.

## Casos de uso

- Asistente de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión automática de parches, generación de tests y explicación de errores, aprovechando su soporte de tool calling y su contexto de 1M tokens para incluir repositorios completos en la ventana.
- Atención al cliente multi-turno: con 1M tokens de contexto y caché KV comprimida, puede mantener conversaciones largas con historial extenso sin degradar el rendimiento de memoria en un único DGX Spark.
- Análisis de documentos largos con imágenes: el pipeline image-text-to-text permite procesar informes, facturas o capturas de pantalla junto con texto extenso, útil en auditoría y extracción de datos.
- Agente autónomo de investigación: el modo thinking y el razonamiento multi-paso permiten descomponer tareas complejas, invocar herramientas y sintetizar resultados en un flujo agéntico.
- Generación de código multilingüe: con soporte para inglés, chino, ruso, italiano y francés, es adecuado para equipos distribuidos que trabajan con bases de código en varios idiomas.
- Despliegue en borde con presupuesto de memoria ajustado: al caber en 128 GB de memoria unificada con decodificación especulativa activa, permite servir un modelo de 763B en una sola máquina sin clúster.
- Evaluación de técnicas de compresión extrema: investigadores pueden usar este repositorio como referencia reproducible de cuantización EXL3 a 1,55 bpw con bucleo de profundidad y destilación offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas internas de fidelidad de la destilación (coseno > 0,998 en las LoRAs plegadas) y de la variante abliterada (80% de cumplimiento en JBB harmful, 100% en benigno, 5,0/5 en EN/RU/ZH/IT/FR), pero no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas estándar.

## Requisitos de hardware

- VRAM/memoria estimada: 108,475 GiB residentes en el paquete base, más 1M tokens de caché KV compartida de 5 bits y 0 MiB en visión inactiva. El repositorio ocupa 116,7 GB en disco.
- GPU recomendada: una NVIDIA DGX Spark con 128 GB de memoria unificada. No cabe en GPUs de consumo (RTX 4090 con 24 GB, RTX 5090 con 32 GB) ni en A100/H100 de 80 GB individuales.
- Opciones de despliegue: receta TensorFold de MiaAI-Lab sobre exllamav3, con `spark-attic` para gestión del nodo; existe una variante GGUF para llama.cpp/Strata en seis niveles, pero no es este repositorio.
- Latencia y throughput: no disponibles. La decodificación especulativa DSpark de 1,50 bpw está activa y las capas 38–39 congeladas para preservarla.
- Requisito adicional: descargar los shards FP8 de Engram 47–48 del modelo base DeepSeek-V4.1-Flash-1214 y verificar su SHA-256 antes de servir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3 (este) | 763B (sin verificar) | 1M | EXL3 1,55 bpw + DSpark 1,50 bpw | MIT | Hugging Face (thundron) |
| DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3 | 763B (sin verificar) | 1M | EXL3 1,55 bpw + DSpark 1,50 bpw + abliteración 1,20 | MIT | Hugging Face (thundron) |
| DeepSeek-V4.1-Flash-1214-One-DGX-Spark (base de Mia-AiLab) | 763B (sin verificar) | 1M | EXL3 1,55 bpw + DSpark 1,50 bpw | MIT | Hugging Face (Mia-AiLab) |
| DeepSeek-V4.1-Flash-1214 (modelo base) | 763B (sin verificar) | 1M | FP8 (shards originales) | MIT | Hugging Face (deepseek-ai) |

La diferencia principal frente al paquete de Mia-AiLab es la incorporación de Swift-T1, el bucleo Boundary-20 y el phase_latch; frente a la variante abliterada, este repositorio mantiene el comportamiento original sin modificar (ABLITERATION_STRENGTH = 0,0). Frente al modelo base en FP8, la ventaja es la reducción de memoria para caber en un DGX Spark.

## Limitaciones y advertencias

- El recuento de 763B parámetros está sin verificar; no se debe inferir el tamaño real de los pesos ni la VRAM a partir de esa cifra.
- La cuantización a 1,55 bpw es agresiva y puede degradar la calidad en tareas sensibles; no hay benchmarks públicos que cuantifiquen la pérdida.
- El modelo base no documenta sesgos conocidos en la información disponible; se recomienda evaluar sesgos antes de uso en producción.
- Riesgo de alucinación inherente a modelos de lenguaje de gran tamaño; el modo thinking no elimina este riesgo.
- El contexto de 1M tokens depende de la caché KV compartida de 5 bits de TensorFold; fuera de esa receta, el contexto efectivo puede ser menor.
- La licencia MIT permite uso comercial, pero el stack depende de componentes con licencias propias (ExLlamaV3 MIT, TensorFold Apache-2.0, spark-attic) que deben respetarse.
- Requiere descargar shards externos de Engram del modelo base y verificar su integridad; sin ellos el modelo no funciona.
- El despliegue está pensado para una DGX Spark con 128 GB; no es portable a GPUs de consumo sin recurrir a la variante GGUF.
- La model card menciona una variante abliterada con fines de cumplimiento dañino; este repositorio es la versión limpia, pero conviene revisar el uso previsto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete base de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- Receta TensorFold: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TensorFold: https://github.com/ashhart/TensorFold
- spark-attic: https://github.com/bertholomus/spark-attic
- Variante abliterada: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3
- Adaptador Looped-Swift: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Parche abliterado: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- GGUF limpio: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF
- GGUF abliterado: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- LoopCD (arXiv:2610.02185): https://arxiv.org/abs/2610.02185
- Swift (arXiv:2608.07935): https://arxiv.org/abs/2608.07935
- Referencia arXiv:2611.11901: https://arxiv.org/abs/2611.11901
- Looped-DeepSeek-V4.1-Flash: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- mlx-stq-trainer: https://github.com/jasontitus/mlx-stq-trainer
- dsv41-loop-eval: https://github.com/jasontitus/dsv41-loop-eval
