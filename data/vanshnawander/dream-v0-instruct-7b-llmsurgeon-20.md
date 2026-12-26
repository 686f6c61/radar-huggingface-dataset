# vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-20

## Resumen

Dream-v0-Instruct-7B-LLMSurgeon-20 es una variante podada de Dream-v0-Instruct-7B, un modelo de lenguaje de difusion enmascarada (masked diffusion LM) desarrollado originalmente por Dream-org y adaptado por el usuario vanshnawander como linea base de una comparativa de poda estructurada. La poda se ha realizado con el metodo Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024), eliminando (poniendo a cero y manteniendo la forma densa) filas y columnas de cada capa lineal del decodificador hasta alcanzar el 20 % de esos pesos (0,2000 medido).

El modelo parte de Dream-v0-Instruct-7B en el commit 05334cb9faaf763692dcf9d8737c642be2b2a6ae y cuenta con 7.615.616.512 parametros de pesos completos segun los metadatos del Hub, con un repo de 15,2 GB. Es relevante ahora como referencia metodologica: adapta la curvatura KFAC de LLM Surgeon al objetivo de difusion enmascarada del propio modelo (tiempo de difusion muestreado uniformemente y entropia cruzada sobre tokens enmascarados normalizada por el tiempo), usando las mismas 128 ventanas de 2048 tokens de WikiText-2 (seed 42) que los baseline SparseGPT, SinkAware y SliceGPT.

No dispone de pipeline declarado, licencia ni idiomas especificados en el Hub, y no consta ninguna descarga ni like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada (masked diffusion LM), adaptado del Dream-v0-Instruct-7B |
| Parametros totales | 7.615.616.512 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible de forma nativa; pesos guardados en BF16 y poda realizada en FP32 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors con codigo personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Dream-v0-Instruct-7B, un modelo de difusion enmascarada que genera tokens de forma no autoregresiva mediante denoising iterativo. La variante LLMSurgeon-20 no anade entrenamiento nuevo: aplica una poda estructurada post-entrenamiento con el metodo Structured LLM Surgeon. El proceso elimina filas y columnas de cada capa lineal del decodificador mediante curvatura KFAC estimada sobre el objetivo de difusion enmascarada del propio modelo (muestreo de tiempo t ~ U(eps, 1) y entropia cruzada sobre tokens enmascarados dividida por t), con umbral global y una programacion lineal de 40 disparos hasta alcanzar el 20 % de los pesos de esas capas (valor medido 0,2000).

Los pesos se podaron en FP32, se guardaron en BF16 y se verifico la recarga. La calibracion utilizo las mismas 128 ventanas de 2048 tokens de WikiText-2 (seed 42) empleadas en los baseline SparseGPT, SinkAware y SliceGPT, lo que permite comparar metodos en igualdad de condiciones. La configuracion exacta de poda esta registrada en `pruning_statistics.json` dentro del repositorio. No se indica en la informacion disponible el numero de tokens de preentrenamiento del modelo base ni detalles de RLHF o DPO.

## Capacidades

- Generacion de texto mediante decodificacion por difusion (denoising iterativo), no autoregresiva.
- Hereda las capacidades de instrucciones del modelo base Dream-v0-Instruct-7B.
- Soporte de carga con `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`.
- Poda estructurada aplicada sobre las capas lineales del decodificador (hasta el 20 % de esos pesos).
- Capacidad de tool calling, agentes, vision, audio o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre poda en modelos de difusion: sirve como baseline LLM Surgeon-20 frente a SparseGPT, SinkAware y SliceGPT bajo la misma calibracion (128 x 2048 de WikiText-2, seed 42), permitiendo reproducir la comparativa publicada por el autor.
- Evaluacion de reduccion de peso en decodificadores lineales: al mantener la forma densa con filas y columnas a cero, se puede medir el efecto de la poda sobre perplejidad y calidad de generacion sin cambiar el grafo de inferencia.
- Experimento de reentrenamiento selectivo: los pesos podados en BF16 permiten hacer fine-tuning sobre las regiones afectadas para evaluar si el modelo recupera rendimiento tras una poda del 20 %.
- Estudio metodologico de adaptacion KFAC al objetivo de difusion enmascarada: la curvatura calculada sobre `t ~ U(eps, 1)` y la CE sobre tokens enmascarados proporciona un punto de partida para validar dicha adaptacion frente al objetivo autorregresivo clasico.
- Prototipado de pipelines de codigo personalizado: el modelo requiere `trust_remote_code=True`, lo que lo hace adecuado para entornos controlados de investigacion donde se personalizan las clases de Hugging Face.
- Analisis de robustez por capas: al poder inspeccionar `pruning_statistics.json` y los pesos podados, se puede estudiar que capas lineales del decodificador son mas sensibles a la eliminacion de filas y columnas.
- Comparativa de metodos de compresion en modelos de difusion: al partir del mismo checkpoint (`05334cb9faaf763692dcf9d8737c642be2b2a6ae`) y calibracion, permite comparar curvas de degradacion a distintas tasas de poda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 15,2 GB en safetensors BF16, por lo que la inferencia en BF16 requiere aproximadamente ese espacio de memoria en GPU (mas overhead).
- No se indican VRAM estimadas para cuantizaciones concretas ni GPUs validadas en la informacion proporcionada.
- Al ser un modelo de difusion enmascarada con decodificacion iterativa, el coste de inferencia depende del numero de pasos de difusion, no solo del tamaño del modelo.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True`. Soporte para vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Estado |
|---|---|---|---|---|---|
| vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-20 | 7.615.616.512 | no disponible | no disponibles | no disponible | Poda estructurada del 20 %, densa |
| Dream-org/Dream-v0-Instruct-7B | no disponible en la ficha | no disponible | no disponibles | no disponible | Modelo base sin podar |
| SparseGPT baseline sobre Dream (misma calibracion) | no disponible | no disponible | no disponibles | no disponible | Baseline del autor |
| SinkAware / SliceGPT baseline sobre Dream (misma calibracion) | no disponible | no disponible | no disponibles | no disponible | Baselines del autor |

El autor cita como baselines comparables SparseGPT, SinkAware y SliceGPT, todos evaluados con la misma calibracion (128 x 2048 de WikiText-2, seed 42). No se proporcionan numeros de rendimiento ni licencias para estos modelos.

## Limitaciones y advertencias

- La poda elimina el 20 % de los pesos de las capas lineales del decodificador, lo que previsiblemente degrada la calidad de la generacion respecto al modelo base, aunque no se cuantifica en la informacion disponible.
- La poda es "estructural pero densa": las filas y columnas se ponen a cero manteniendo la forma, por lo que no reduce el tamaño del tensor en el repositorio (15,2 GB) ni la memoria necesaria en inferencia.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; debe revisarse antes de uso en produccion.
- La licencia no esta declarada en el Hub, por lo que no se puede asumir uso comercial sin verificar la licencia del modelo base Dream-org/Dream-v0-Instruct-7B.
- No se indican idiomas soportados; la evaluacion de multidilingüismo no esta disponible.
- El modelo se ha calibrado exclusivamente con WikiText-2 (128 ventanas de 2048 tokens, seed 42), lo que sesga la evaluacion hacia ese dominio.
- Al ser un artefacto de investigacion publicado por un usuario individual (0 descargas, 0 likes), no existe validacion externa ni mantenimiento garantizado.
- Los metadatos no declaran pipeline ni configuracion de inferencia de referencia.

## Enlaces

- [Hugging Face: vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-20](https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-20)
- [Modelo base: Dream-org/Dream-v0-Instruct-7B](https://huggingface.co/Dream-org/Dream-v0-Instruct-7B)
- Referencia metodologica citada: Structured LLM Surgeon, van der Ouderaa et al., ICLR 2024 (enlace no disponible)
- Repositorio del autor con `pruning_statistics.json` (no disponible como URL independiente)
