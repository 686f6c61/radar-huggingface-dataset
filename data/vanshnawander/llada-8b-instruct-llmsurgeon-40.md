# vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40

## Resumen

LLaDA-8B-Instruct-LLMSurgeon-40 es una variante podada del modelo de difusión enmascarada LLaDA-8B-Instruct de GSAI-ML, publicada por el usuario vanshnawander el 29 de diciembre de 2026. La poda se ha realizado con Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024), eliminando filas y columnas de todas las capas lineales del decodificador mediante un criterio de curvatura KFAC, un umbral global y un calendario lineal de 40 pasos hasta el 40 % de los pesos de esas capas (fracción medida: 0,4000).

El modelo conserva la forma densa original de 8.015.581.184 parámetros, pero aproximadamente el 40 % de los pesos de las capas lineales del decodificador están a cero. El proceso se ejecutó en fp32, se guardó en BF16 y se verificó la recarga. Sirve como referencia (baseline) experimental para comparar estrategias de compresión en modelos de difusión enmascarada frente a otros métodos como SparseGPT, SinkAware o SliceGPT.

Por su naturaleza, es una pieza de investigación con 140 descargas y 1 like, no un modelo listo para producción. No se indica licencia en el repositorio, lo que condiciona cualquier uso comercial más allá de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión enmascarada (LLaDA), capas lineales del decodificador podadas estructuralmente (40 % a cero) |
| Parametros totales | 8.015.581.184 (forma densa conservada; ~40 % de las capas lineales del decodificador a cero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio (pesos en BF16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles (heredados del modelo base LLaDA-8B-Instruct, no declarados) |
| Licencia | No disponible |
| Formato de pesos | safetensors, con código personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base es LLaDA-8B-Instruct, un transformer de difusión enmascarada (masked diffusion LM) de 8.000 millones de parámetros. Sobre él se ha aplicado Structured LLM Surgeon: para cada capa lineal del decodificador se eliminan filas y columnas (puestas a cero, manteniendo la forma densa) seleccionadas por curvatura KFAC bajo un umbral global, con un calendario lineal de 40 disparos hasta alcanzar el 40 % de esos pesos.

La adaptación al paradigma de difusión afecta solo a la función de pérdida: la curvatura se calcula con el propio objetivo de difusión enmascarada del modelo (t ~ U(eps, 1), entropía cruzada sobre tokens enmascarados dividida por t). La calibración emplea las mismas 128 ventanas de 2048 tokens de WikiText-2 (semilla 42) que los baselines SparseGPT, SinkAware y SliceGPT, lo que garantiza comparabilidad. El podado se realizó en fp32 y se almacenó en BF16; la recarga fue verificada. Los detalles están en `pruning_statistics.json` del repositorio.

Existe además un checkpoint complementario con adaptadores LoRA y modelo fusionado (`LLaDA-8B-Instruct-LLMSurgeon-40-LoRA`), entrenado en el orden wikitext2 → c4 → alpaca como fase de recuperación tras la poda.

## Capacidades

- Generación de texto mediante decodificación por difusión enmascarada (orden no autorregresivo, iterativo).
- Capacidad instructiva heredada de LLaDA-8B-Instruct (formato de instrucciones).
- Razonamiento y generación de código: no verificadas en esta variante podada; dependen de la degradación introducida por la poda.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no declaradas; dependen del modelo base.
- Capacidad especial: la propia naturaleza de difusión enmascarada permite generación en bloque (no estrictamente secuencial por token).
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Investigación en compresión de modelos: servir como baseline reproducible (mismos datos de calibración y semilla) para comparar Structured LLM Surgeon con SparseGPT, SinkAware y SliceGPT sobre el mismo LLaDA-8B-Instruct.
- Estudios académicos sobre difusión enmascarada: analizar cómo la poda del decodificador afecta la calidad de la denoización iterativa y la fidelidad de la generación.
- Reproducción de experimentos: el repo incluye `pruning_statistics.json` y la referencia exacta del commit del modelo base (08b83a6feb34df1a6011b80c3c00c7563e963b07), lo que permite reproducir el pipeline.
- Evaluación de recuperación con LoRA: comparar el modelo podado sin recuperación frente al checkpoint fusionado con adaptadores LoRA (wikitext2 → c4 → alpaca) para medir cuánta capacidad se recupera.
- Prototipos de generación en bloque con hardware limitado: al estar disponible en BF16 con ~8B parámetros, cabe en un único acelerador para pruebas de difusión enmascarada, aunque no hay datos de latencia.
- Base para destilación o cuantización posterior: al conservar la forma densa con ceros estructurales, resulta un punto de partida para cuantizar o re-podar con técnicas más agresivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la métrica de la poda (fracción de pesos eliminados: 0,4000).

## Requisitos de hardware

- VRAM estimada en BF16: ~16 GB de pesos (tamaño de repo 16,0 GB), lo que implicaría del orden de 18-20 GB en inferencia con overhead de activaciones y KV cache; el dato exacto no está publicado.
- GPU recomendadas: un acelerador único con >= 24 GB en BF16 (A10G, L40S, RTX 4090) o A100/H100 para mayor margen y throughput.
- Cabe en GPU de consumo: sí en RTX 4090 (24 GB) en BF16; en tarjetas de 12-16 GB requeriría cuantización a 8 bits o menor, no publicada.
- Opciones de despliegue: requiere `transformers` con `trust_remote_code=True` (arquitectura LLaDA de decodificación por difusión enmascarada). vLLM, llama.cpp, Ollama y TGI no están documentados para este modelo; no hay ficheros GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles. La generación por difusión itera varias pasadas sobre la secuencia, por lo que la latencia típica es superior a la de un modelo autorregresivo de tamaño equivalente, pero no hay mediciones publicadas en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Instruct-LLMSurgeon-40 (este) | ~8,0 B (40 % de capas lineales del decodificador a cero) | no disponible | Sin benchmarks publicados | no disponible | Hub, 140 descargas, 1 like |
| GSAI-ML/LLaDA-8B-Instruct | ~8,0 B | no disponible en la ficha | Modelo base de referencia | no disponible | Hub (modelo base) |
| SparseGPT / SinkAware / SliceGPT sobre LLaDA-8B-Instruct | ~8,0 B | no disponible | Usados como baselines en el mismo experimento | no disponible | No se enlazan en esta ficha |

Los dos métodos de poda comparables se mencionan en la model card como baselines con la misma calibración (128 ventanas de 2048 tokens de WikiText-2, semilla 42), pero no se aportan sus repositorios ni sus métricas en los datos disponibles.

## Limitaciones y advertencias

- Modelo experimental (baseline de poda) sin benchmarks publicados: no hay evidencia de que conserve calidad utilizable en producción.
- El 40 % de los pesos de las capas lineales del decodificador está a cero; se espera degradación de la calidad de generación frente a LLaDA-8B-Instruct, aunque no se cuantifica.
- Licencia no declarada en el repositorio: no se puede determinar si el uso comercial es permisivo; consultar la licencia del modelo base GSAI-ML/LLaDA-8B-Instruct antes de cualquier despliegue.
- Idiomas soportados no declarados; sesgos no documentados.
- Riesgo de alucinación: no medido; probablemente superior al del modelo base debido a la poda.
- Requiere `trust_remote_code=True` y arquitectura de difusión enmascarada: no funcionará en servidores de inferencia estándar (vLLM, TGI, llama.cpp) sin soporte específico.
- No hay cuantizaciones publicadas (GGUF, GPTQ, AWQ), lo que limita el despliegue en hardware de gama media.
- Fase de recuperación con LoRA solo disponible en el repositorio hermano `LLaDA-8B-Instruct-LLMSurgeon-40-LoRA`; no debe asumirse incluida aquí.
- Metadatos incompletos en el Hub: pipeline y lenguas no definidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40
- Checkpoint LoRA y fusi&#243;n: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-40-LoRA
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Paper de Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024): no se proporciona enlace en la informacion disponible.
