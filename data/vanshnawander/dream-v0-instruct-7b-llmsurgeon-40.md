# vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40

## Resumen

Dream-v0-Instruct-7B-LLMSurgeon-40 es una versión podada de forma estructurada del modelo de difusión de lenguaje Dream-v0-Instruct-7B, publicado por el usuario vanshnawander en Hugging Face. El modelo emplea la técnica LLM Surgeon (van der Ouderaa et al., ICLR 2024), un método de poda basado en curvatura KFAC que elimina filas y columnas de las capas lineales de cada bloque decodificador manteniendo la forma densa de los tensores (los pesos podados se ponen a cero).

Se trata de un experimento de investigación: parte del checkpoint `Dream-org/Dream-v0-Instruct-7B` (commit `05334cb9...`) y aplica una poda estructurada del 40 % de los pesos de las capas lineales del decodificador mediante un umbral global y un calendario lineal de 40 pasos. El modelo conserva 7.615.616.512 parámetros en total, con pesos guardados en BF16 y un tamaño de repositorio de 15,2 GB.

La relevancia es doble: por un lado, Dream-v0 es un modelo de lenguaje de difusión enmascarada (no autorregresivo), y por otro, este trabajo adapta la poda LLM Surgeon a dicho objetivo de difusión (la curvatura se calcula sobre el propio objetivo de difusión, con t ~ U(eps, 1) y entropía cruzada sobre tokens enmascarados dividida por t). Además, el autor lo publica como base de comparación frente a otros métodos de poda (SparseGPT, SinkAware, SliceGPT) evaluados sobre las mismas ventanas de calibración de WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión enmascarada (no autorregresivo); requiere `trust_remote_code=True` |
| Parametros totales | 7.615.616.512 (forma densa conservada; 40 % de los pesos de las capas lineales del decodificador anulados) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se publica en BF16; el autor no menciona cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (guardado en BF16; la poda se realizó en fp32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Dream-v0-Instruct-7B: un modelo de lenguaje de difusión enmascarada en el que la generación de texto se plantea como un proceso de denoising sobre tokens enmascarados. La diferencia respecto a transformers autorregresivos está en la función de pérdida y la decodificación, no tanto en la estructura de bloques, que sigue siendo un transformer con capas lineales en cada bloque decodificador.

La poda se aplica con LLM Surgeon: se computa la curvatura KFAC de la propia función objetivo de difusión enmascarada (t ~ U(eps, 1), entropía cruzada sobre tokens enmascarados dividida por t), se fija un umbral global y se sigue un calendario lineal de 40 pasos hasta eliminar el 40 % de las filas y columnas de todas las capas lineales lineales del decodificador (verificado como 0.4000). La calibración usa 128 ventanas de 2048 tokens de WikiText-2 con semilla 42, idénticas a las empleadas por los baselines SparseGPT, SinkAware y SliceGPT, con el fin de permitir una comparación directa. Los pesos podados se mantienen en la forma densa (a cero) y no se han reentrenado ni fine-tuneado; el ajuste se realizó en fp32 y el checkpoint resultante se guardó en BF16 con verificación de recarga. Los detalles del proceso están en `pruning_statistics.json`.

## Capacidades

- Generación de texto mediante difusión enmascarada (el modelo base es un LM instructivo de difusión).
- Razonamiento y generación de código: capacidades heredadas del modelo base; no se ha reentrenado tras la poda, por lo que se espera degradación proporcional al 40 % de pesos anulados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta versión podada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas del modelo base no se detallan en la información aportada).
- Capacidad especial: es un experimento de poda estructurada metodológicamente reproducible (mismas ventanas de calibración que otros baselines) pensado para comparar técnicas de compresión sobre LM de difusión.

## Casos de uso

- Investigación en compresión de modelos: sirve como baseline LLM Surgeon aplicado a un LM de difusión, comparable con SparseGPT, SinkAware y SliceGPT bajo idénticas condiciones de calibración (128×2048 ventanas WikiText-2, semilla 42).
- Experimentos de ablación sobre métodos de poda: permite medir cómo se comporta un LM de difusión enmascarada al anular el 40 % de las filas/columnas de sus capas lineales, útil para estudiar sensibilidad por capa.
- Evaluación de decodificación no autorregresiva en entornos con requisitos de memoria reducidos: al mantener 7,6B parámetros en forma densa pero con el 40 % de las capas lineales a cero, puede integrarse en pipelines de investigación para medir el impacto de la dispersión estructural en el muestreo por difusión.
- Estudio de transferencia de métodos de poda entre paradigmas: el autor adapta solo la pérdida KFAC al objetivo de difusión, lo que convierte este checkpoint en un punto de partida para probar adaptaciones a otros LM de difusión.
- Enseñanza y reproducción científica: la publicación de `pruning_statistics.json`, la semilla y el commit del modelo base facilitan la réplica del procedimiento en clases o laboratorios de compresión de modelos.
- Base para fine-tuning ligero posterior: si se quisiera recuperar rendimiento tras la poda, este checkpoint en BF16 con 15,2 GB de repo puede servir como inicialización para reentrenamiento parcial (no incluido en la información del autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor solo reporta la métrica interna de poda: fracción de pesos anulados medida en 0.4000 (40 %) sobre las capas lineales del decodificador, con una programación lineal de 40 pasos y calibración en 128 ventanas de 2048 tokens de WikiText-2 (semilla 42).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia de orden de magnitud, los pesos completos en BF16 suman ~15,2 GB (coincide con el tamaño del repo), por lo que se requiere al menos ~16 GB de VRAM para cargar el modelo en BF16 sin cuantización adicional.
- GPU recomendadas: no especificadas por el autor. Por tamaño de checkpoint (7,6B parámetros en BF16), son razonables A100 40/80 GB, H100, L40S o RTX 4090 24 GB para inferencia en BF16 con tensores densos.
- Cabe en GPU de consumidor: sí, en tarjetas con >= 16-24 GB de VRAM (p. ej. RTX 4090 24 GB) si se dispone de un backend compatible con la arquitectura de difusión y `trust_remote_code=True`.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` (método de carga verificado por el autor). No se mencionan soportes para vLLM, llama.cpp, Ollama o TGI; su compatibilidad con este LM de difusión podado no está documentada en la información disponible.
- Latencia y throughput: no disponibles. La difusión enmascarada implica pasos de denoising iterativos, por lo que la latencia real dependerá del número de pasos y no se ha medido en la información aportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-LLMSurgeon-40 | 7.615.616.512 (40 % de lineales del decoder a cero) | no disponible | LM de difusión enmascarada podado (LLM Surgeon) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Dream-org/Dream-v0-Instruct-7B | no disponible en la información | no disponible | LM de difusión enmascarada instructivo | no disponible | Modelo base en Hugging Face |
| Baselines de poda referidos por el autor (SparseGPT, SinkAware, SliceGPT) | no disponible | no disponible | No son modelos: son métodos de poda comparados bajo la misma calibración | no disponible | No disponible en la información |

No se dispone de resultados de rendimiento del modelo podado ni de los baselines, por lo que la comparación de calidad queda fuera del alcance de la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: procede de la poda de un checkpoint de difusión y no consta evaluación de calidad tras la poda.
- Sesgos conocidos: no disponibles; se heredarían en su caso del modelo base Dream-org/Dream-v0-Instruct-7B, del que tampoco se detallan sesgos en la información aportada.
- Riesgo de alucinación: no evaluado tras la poda; el procedimiento anula el 40 % de filas y columnas de todas las capas lineales del decodificador, lo que previsiblemente degrada la fidelidad de la generación.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: la licencia no está indicada en Hugging Face para esta aplicación; antes de cualquier uso comercial debe consultarse la licencia del modelo base.
- Advertencia de producción: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; no publica benchmarks, no tiene descargas ni likes y no se documentan backends de inferencia (vLLM, TGI, llama.cpp) compatibles con esta arquitectura de difusión.
- Complejidad de despliegue: al ser un LM de difusión enmascarada, la generación no es autorregresiva estándar y puede no encajar en los pipelines habituales de decodificación.
- Reproducibilidad de la poda: depende del commit exacto del modelo base (`05334cb...`) y de las ventanas WikiText-2 con semilla 42; cambiar la calibración puede alterar el resultado.

## Enlaces

- [Hugging Face: vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40](https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-40)
- Modelo base: Dream-org/Dream-v0-Instruct-7B (no se ha proporcionado URL exacta en la información).
- Referencia del método: van der Ouderaa et al., LLM Surgeon, ICLR 2024 (no se ha proporcionado URL en la información).
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios ni demos.
