# xv0y5ncu/gemma-4-26B-A4B-it-GLQ-5bpw

## Resumen

`xv0y5ncu/gemma-4-26B-A4B-it-GLQ-5bpw` es una cuantización de 5 bits por peso (5,0 bpw) del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, publicada por el usuario xv0y5ncu. Utiliza GLQ, un método de cuantización basado en un codebook de retícula E8 combinado con una transformada de Hadamard aleatorizada (RHT) y LDLQ, con kernels CUDA fusionados que descomprimen los pesos en memoria bajo demanda. El resultado es un checkpoint de 21,1 GB que mantiene el decodificador de texto comprimido mientras conserva las torres de visión y audio en su formato nativo.

El modelo base es un transformer disperso (MoE) multimodal con etiquetas de razonamiento (thinking mode), orientado a generación texto-imagen-a-texto y a tareas de razonamiento complejo. Esta variante cuantizada está pensada para servir el modelo en menos VRAM y, sobre todo, para combinarse con la caché KV cuantizada E8 que incluye el paquete GLQ, que reduce el KV cache aproximadamente 4× respecto a fp16 y permite contextos más largos o mayor concurrencia en la misma GPU.

La relevancia práctica es doble: por un lado, demuestra que una cuantización de 5 bpw puede mantener una fidelidad estadísticamente indistinguible del bf16 en pruebas pareadas pequeñas (MMLU-Pro y AIME-2024); por otro, ofrece una ruta de despliegue completa con vLLM, Transformers y agentes de código (pi-code, opencode) mediante endpoint compatible con OpenAI. La licencia declarada es Apache 2.0, aunque conviene revisar la licencia propia de Gemma 4 enlazada por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión + audio) con mezcla de expertos, según el modelo base Gemma 4; detalles internos del base no disponibles en la información proporcionada |
| Parámetros totales | 10.545.504.206 (según safetensors del checkpoint cuantizado); el nombre del base indica 26B-A4B |
| Parámetros activos | No disponible (el nombre "A4B" sugiere ~4B activos, pero no se confirma en la información) |
| Longitud de contexto | No disponible para el base; el ejemplo de vLLM usa `max_model_len=4096` y las pruebas de fidelidad usan presupuestos de 16k y 32k tokens |
| Tipos de cuantización | GLQ 5,0 bpw uniforme (codebook E8 + RHT + LDLQ); caché KV E8 opcional (~4× menor que fp16) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors; integración con transformers y vLLM mediante el plugin `glq` |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base `google/gemma-4-26B-A4B-it`, no un modelo entrenado desde cero. La técnica GLQ aplica un codebook de retícula E8 junto con una transformada de Hadamard aleatorizada y LDLQ para cuantizar de forma uniforme a 5,0 bits por peso. La calibración se realizó con 128 muestras de 2048 tokens de WikiText-2, y el SQNR medio de pesos reportado es de 23,24 dB sobre 7885 capas cuantizadas. Solo se cuantiza el decodificador de texto; las torres de visión y audio se mantienen en su formato original.

El modelo base es multimodal y está pensado para operar con etiquetas think (thinking mode), que es el modo recomendado por el autor para evaluar y usar el modelo. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base Gemma 4. La innovación destacable de esta ficha es el propio pipeline GLQ: pesos comprimidos en memoria con descompresión en kernels CUDA fusionados y una caché KV cuantizada en E8 que reduce el consumo de memoria de contexto.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo thinking, con etiquetas think gestionadas por la plantilla de chat de Gemma 4.
- Procesamiento multimodal texto-imagen-a-texto (pipeline `image-text-to-text`), con torres de visión y audio conservadas en formato nativo.
- Razonamiento matemático y resolución de problemas tipo competición (evaluado en AIME-2024).
- Conocimiento general y profesional evaluado en MMLU-Pro.
- Servicio como endpoint compatible con OpenAI mediante vLLM, apto para agentes de código como pi-code y opencode.
- Soporte de caché KV cuantizada E8 para contextos largos y mayor concurrencia.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte explícito de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de competición con presupuestos de pensamiento de 32k tokens, como demuestra la evaluación en AIME-2024, y es adecuado para tutores o verificadores de soluciones paso a paso.
- Agentes de código locales: sirviendo con `vllm serve` en el puerto 8000 y apuntando pi-code u opencode al endpoint compatible con OpenAI, se puede integrar el modelo en flujos de edición y refactorización de código sin depender de la nube.
- Análisis de documentos con imagen: al conservar la torre de visión, el modelo puede responder preguntas sobre capturas, diagramas o páginas escaneadas en un pipeline image-text-to-text.
- Despliegue en VRAM ajustada: con 5,0 bpw y caché KV E8 (~4× menor que fp16), es posible mantener conversaciones multi-turno largas en una sola GPU donde el bf16 no cabría con el mismo contexto.
- Evaluación interna de modelos: el checkpoint permite comparar fidelidad de cuantización frente al bf16 en modo thinking con subconjuntos pareados, útil para validar pipelines de cuantización antes de producción.
- Servicio de chat con contexto largo: la combinación de pesos comprimidos y KV cache E8 permite atender más sesiones concurrentes o contextos más extensos en el mismo hardware.
- Prototipado de asistentes multimodales: la integración con Transformers (`AutoModelForImageTextToText`) facilita experimentar con entradas de texto e imagen en notebooks y scripts.

## Benchmarks y rendimiento

Los únicos datos disponibles son las pruebas de fidelidad pareadas del autor, en modo thinking y con muestreo `temperature=1.0, top_p=0.95, top_k=64`, pass@1 de una sola muestra:

| Benchmark | bf16 base | GLQ 5bpw |
|---|---|---|
| MMLU-Pro (n=60, pareado, presupuesto 16k) | 91,7% (55/60) | 88,3% (53/60) |
| AIME-2024 (n=30, pareado, presupuesto 32k) | 93,3% (28/30) | 90,0% (27/30) |

El autor indica que las diferencias están dentro del ruido de muestras pequeñas (IC 95% ≈ ±8% en MMLU-Pro y ±15% en AIME) y que no constituyen ni una mejora ni una regresión medida. La tarea `mmlu_pro` por defecto de lm-eval, sin plantilla de chat y con thinking desactivado, puntúa ~31% en ambas precisiones por un artefacto de extracción de respuestas; el autor recomienda evaluar siempre en modo thinking. No se completaron la ejecución con presupuesto de 64k ni el conjunto AIME 2025+2026 a 5 bpw.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 21,1 GB en safetensors; con overhead de runtime y caché KV conviene prever al menos 24 GB para contextos cortos y más para contextos largos.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) o A100/H100 son opciones razonables, pero no hay confirmación en la información.
- ¿Cabe en GPU de consumo? Probablemente en GPUs de 24 GB para contextos moderados, aunque no está confirmado por el autor.
- Despliegue: vLLM 0.27.1 (recomendado, con `quantization="glq"` y plugin automático) y Transformers con `glq.hf_integration`; requiere `transformers>=5.13.1,<5.15` porque 5.15.0 rompe gemma-4 en vLLM.
- Caché KV E8 opcional mediante variables de entorno (`GLQ_KV_QUANT=e8_relaxed:2`, `GLQ_KV_E8_SIDECAR=1`, etc.) para reducir ~4× el KV cache.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-GLQ-5bpw (este) | 10.545.504.206 en safetensors; base 26B-A4B | No disponible | GLQ 5,0 bpw + KV E8 | apache-2.0 | Hugging Face, 39 descargas |
| google/gemma-4-26B-A4B-it (bf16) | 26B-A4B según nombre | No disponible | bf16 | Licencia Gemma 4 | Hugging Face (modelo base) |
| Otras cuantizaciones de gemma-4-26B-A4B-it | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes o de la misma categoría; los datos de rendimiento del base bf16 solo aparecen en las pruebas pareadas del autor.

## Limitaciones y advertencias

- Las pruebas de fidelidad son de muestra pequeña (n=60 y n=30) y el propio autor las califica de ruido estadístico, no de resultados de leaderboard.
- El benchmark `mmlu_pro` por defecto de lm-eval da ~31% por un artefacto de extracción; hay que evaluar en modo thinking con la plantilla de chat de Gemma 4.
- La cuantización a 5 bpw aporta un ahorro de peso modesto; el beneficio principal es la combinación con la caché KV E8, no la compresión de pesos por sí sola.
- Requiere fijar `transformers<5.15`: la versión 5.15.0 rompe gemma-4 en vLLM (también en bf16), y el script de vLLM necesita el guard `if __name__ == "__main__":` por el método de multiprocesamiento spawn.
- Solo se cuantiza el decodificador de texto; las torres de visión y audio quedan en formato nativo, lo que condiciona el ahorro de memoria en uso multimodal.
- La licencia declarada es apache-2.0, pero el autor enlaza la licencia de Gemma 4 de Google; conviene verificar las condiciones de uso comercial del modelo base antes de producción.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específico de esta variante.
- Solo 39 descargas y 0 likes: es un checkpoint reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-5bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Configuración de opencode: https://opencode.ai/config.json
