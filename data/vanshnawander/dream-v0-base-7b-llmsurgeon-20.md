# vanshnawander/Dream-v0-Base-7B-LLMSurgeon-20

## Resumen

Dream-v0-Base-7B-LLMSurgeon-20 es una variante podada del modelo Dream-v0-Base-7B de Dream-org, un modelo de lenguaje basado en difusión enmascarada (masked diffusion LM) en lugar de la generación autorregresiva clásica. El autor, vanshnawander, aplica la técnica Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024) para eliminar filas y columnas de todas las capas lineales del decodificador, manteniendo la forma densa mediante ceros, hasta alcanzar un 20 % de esos pesos podados (medido como 0,2000).

El modelo conserva la arquitectura y los pesos del checkpoint base Dream-org/Dream-v0-Base-7B (commit 6572adb5535263e4d1a337b56942ba48b6dee2a9) con 7.615.616.512 parámetros totales en el repositorio, y se publica en formato safetensors en BF16 (podado en fp32). Es relevante porque explora la combinación de poda estructurada con modelos de difusión para lenguaje, un área poco cubierta por las técnicas de compresión habituales, que suelen asumir modelos autorregresivos.

La ficha se basa únicamente en la información disponible en el Hub y la model card; no hay datos publicados de benchmarks, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión enmascarada (masked diffusion LM) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Dream-v0-Base-7B, un transformer de 7,6 mil millones de parámetros que genera texto mediante un proceso de difusión enmascarada: el modelo predice tokens enmascarados bajo un objetivo de entropía cruzada condicionado al nivel de ruido t ~ U(eps, 1). Sobre ese checkpoint se aplica poda estructurada con LLM Surgeon: se eliminan filas y columnas de cada capa lineal del decodificador usando curvatura KFAC, un umbral global y un calendario lineal de 40 pasos hasta el 20 % de esos pesos.

La adaptación al modelo de difusión afecta únicamente a la función de pérdida: la curvatura se calcula con el objetivo de difusión enmascarada propio del modelo (CE sobre tokens enmascarados dividido por t). La calibración usa las mismas 128 ventanas de 2048 tokens de WikiText-2 (semilla 42) que los baselines SparseGPT, SinkAware y SliceGPT. El proceso se ejecutó en fp32, se guardó en BF16 y se verificó la recarga. Los ajustes están documentados en pruning_statistics.json. Existe además un checkpoint derivado con adaptadores LoRA y recuperación tipo SliceGPT, con orden de entrenamiento wikitext2 → c4.

## Capacidades

- Generación de texto mediante difusión enmascarada (no autorregresiva).
- Razonamiento y código: capacidades heredadas del modelo base Dream-v0-Base-7B; no se documentan métricas específicas tras la poda.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento o visión/audio: no disponible.
- Carga mediante transformers.AutoModel.from_pretrained con trust_remote_code=True (requiere código personalizado).

## Casos de uso

- Investigación en compresión de modelos de difusión: el checkpoint sirve como referencia reproducible para comparar técnicas de poda (LLM Surgeon, SparseGPT, SinkAware, SliceGPT) sobre modelos de lenguaje no autorregresivos, con la misma calibración y semilla.
- Evaluación de recuperación tras poda: el par LLMSurgeon-20 y su variante LoRA permite medir cuánto rendimiento se recupera con ajuste fino sobre wikitext2 y c4.
- Experimentos académicos de eficiencia: al mantener la forma densa con ceros, el modelo es útil para estudiar el efecto de la poda estructurada sin cambiar la arquitectura ni el flujo de inferencia.
- Integración en pipelines de transformers: se puede cargar directamente con AutoModel y trust_remote_code para reproducir los experimentos del autor.
- Estudio de robustez de modelos de difusión: permite analizar cómo afecta la eliminación de filas y columnas al proceso de denoising enmascarado.
- Base para desarrollo de técnicas de poda específicas para diffusion LMs: la model card documenta la adaptación del objetivo de pérdida, lo que facilita extender el método a otros checkpoints de la familia Dream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 7,6 mil millones de parámetros en BF16 se requiere aproximadamente 15 GB solo para pesos, más memoria para activaciones y KV/contexto.
- GPU recomendadas: no disponible; por tamaño, GPUs de 24 GB o superiores (RTX 4090, A100, H100) son las candidatas habituales, aunque el autor no lo especifica.
- Cabe en GPU consumer: no confirmado; el tamaño del repo es de 15,2 GB, lo que apunta a que una GPU de 24 GB podría alojar los pesos, pero no hay datos de latencia ni de requisitos mínimos.
- Opciones de despliegue: transformers con trust_remote_code=True es el método documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con código personalizado puede limitar su soporte directo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dream-v0-Base-7B-LLMSurgeon-20 | 7.615.616.512 | no disponible | no disponible | Hugging Face, 90 descargas |
| Dream-org/Dream-v0-Base-7B (base) | 7B (aprox.) | no disponible | no disponible | Hugging Face |
| vanshnawander/Dream-v0-Base-7B-LLMSurgeon-20-LoRA | no disponible | no disponible | no disponible | Hugging Face (variante con LoRA) |

No se dispone de datos de rendimiento ni de especificaciones de contexto para establecer una comparativa cuantitativa con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La poda elimina el 20 % de los pesos de las capas lineales del decodificador; el impacto en calidad no está cuantificado en la información disponible.
- Riesgo de alucinación: no evaluado tras la poda; se hereda del modelo base sin métricas publicadas.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia no disponible: no se puede confirmar el uso comercial permitido; conviene verificar la licencia del modelo base Dream-org/Dream-v0-Base-7B antes de usarlo en producción.
- Requiere trust_remote_code=True y código personalizado, lo que implica revisar el código remoto antes de ejecutarlo.
- Es un checkpoint de investigación (baseline de poda), no un modelo orientado a despliegue en producción; no hay garantías de estabilidad ni de soporte.
- El repositorio tiene 90 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-20
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Variante con LoRA: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-20-LoRA
- Paper de LLM Surgeon (van der Ouderaa et al., ICLR 2024): no disponible como enlace en la información proporcionada.
