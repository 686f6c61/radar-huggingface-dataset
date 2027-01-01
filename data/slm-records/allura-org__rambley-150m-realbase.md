# SLM-Records/allura-org__Rambley-150M-RealBase

## Resumen

Rambley-150M-RealBase es un modelo de lenguaje de 150 millones de parametros desarrollado por el usuario allura-org y alojado en Hugging Face bajo el identificador SLM-Records/allura-org__Rambley-150M-RealBase. Se trata de un modelo base (no instruido) preentrenado desde cero con una arquitectura de estilo OLMo-3, que incorpora atencion de ventana deslizante (SWA) en proporcion 2:1 con una ventana de 512 tokens. El entrenamiento se realizo sobre aproximadamente 150.000 millones de tokens del dataset Dolma 3, con computo patrocinado por lium.io.

El modelo forma parte de una cadena de publicaciones del autor: esta es la etapa de preentrenamiento (RealBase), a la que sigue una etapa de midtraining (Rambley-150M-Base) que anade 25.000 millones de tokens de la mezcla de midtraining de OLMo 3. El objetivo declarado es ofrecer una base limpia, sin datos especificos de benchmarks mezclados en el preentrenamiento, como punto de partida para experimentos de investigacion a pequena escala.

Es relevante como ejemplo de modelo pequeno (SLM) reproducible: el codigo de entrenamiento, los logs de Weights & Biases y los checkpoints intermedios estan publicados, lo que permite auditar el proceso completo de entrenamiento en un modelo que cabe en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo OLMo-3 con atencion de ventana deslizante (SWA) 2:1 y ventana de 512 tokens |
| Parametros totales | 149.935.616 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Ventana deslizante de 512 tokens; longitud de contexto maxima no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; probablemente compatible con cuantizacion estandar) |
| Idiomas soportados | no disponibles |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (tamano del repo: 0,6 GB) |

## Arquitectura y entrenamiento

El modelo usa una arquitectura transformer decoder-only de estilo OLMo-3 con atencion de ventana deslizante en proporcion 2:1 y una ventana de 512 tokens. El autor probo atencion XSA como alternativa, pero no convergia tan rapido, por lo que se mantuvo la atencion estandar. No se ha publicado informacion sobre el numero de capas, dimensiones de los estados ocultos ni numero de cabezas de atencion.

El preentrenamiento consumio aproximadamente 150.000 millones de tokens del dataset Dolma 3, sin mezclar datos especificos de benchmarks ni datos de dominio en la mezcla. Existe una etapa posterior de midtraining documentada (Rambley-150M-Base) que anade 25.000 millones de tokens de la mezcla de midtraining de OLMo 3. No se menciona el uso de RLHF, DPO u otras tecnicas de alineacion en esta etapa base. El codigo de entrenamiento se basa en OLMo-core y los logs estan disponibles en Weights & Biases.

## Capacidades

- Generacion de texto autoregresiva (modelo base, sin instrucciones).
- Continuacion de texto y completado de secuencias.
- Capacidades emergentes limitadas de razonamiento, sentido comun y conocimiento del mundo, coherentes con su escala de 150M de parametros.
- Razonamiento logico y cuantitativo basico (resultados parciales en ArithMark 3.0 y BananaMind Base Bench).
- No se ha documentado soporte de tool calling / function calling.
- No se ha documentado soporte de agentes ni de razonamiento multi-paso estructurado.
- No se ha documentado soporte multilingue especifico; los idiomas no estan listados.
- Sin modo de pensamiento (thinking) documentado ni capacidades de vision o audio.
- El modelo es una base de preentrenamiento: no incluye alineacion para chat ni seguimiento de instrucciones.

## Casos de uso

- Investigacion academica sobre escalado y mezclas de datos: al estar publicado el codigo de OLMo-core y los logs de W&B, y al no contener datos de benchmarks en el preentrenamiento, sirve como linea base limpia para estudiar efectos de cambios en la mezcla de datos.
- Fine-tuning de modelos pequenos: puede usarse como base para tareas especificas (clasificacion, extraccion de informacion, generacion de texto acotada) en entornos con recursos limitados, gracias a sus 150M de parametros.
- Completado de texto en entornos embebidos: el modelo cabe en GPU de consumo y en CPU con cuantizacion, lo que permite prototipar sistemas de autocompletado o generacion de texto en dispositivos locales.
- Experimentos de reproduccion de pipelines de preentrenamiento: la disponibilidad de checkpoints intermedios (en el bucket allura-forge/Rambley-150M-Base-Checkpoints) permite estudiar la evolucion del modelo durante el entrenamiento.
- Evaluacion de arquitecturas con atencion de ventana deslizante: la configuracion SWA 2:1 con ventana de 512 tokens permite a investigadores comparar el efecto de esta atencion frente a atencion completa en modelos pequenos.
- Base para distillation o ensembles: al ser un modelo pequeno con licencia permisiva, puede integrarse como componente en pipelines de destilacion o como modelo auxiliar en sistemas mayores.
- Benchmarking de eficiencia de inferencia: por su tamano, sirve para medir throughput y latencia en distintos motores de inferencia (llama.cpp, etc.) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (0-shot, filtro none):

| Tarea | Version | Metrica | Valor | Error estandar |
|---|---|---|---|---|
| arc_challenge | 1 | acc | 0,2039 | ± 0,0118 |
| arc_challenge | 1 | acc_norm | 0,2440 | ± 0,0126 |
| arc_easy | 1 | acc | 0,4945 | ± 0,0103 |
| arc_easy | 1 | acc_norm | 0,4474 | ± 0,0102 |
| hellaswag | 1 | acc | 0,2933 | ± 0,0045 |
| hellaswag | 1 | acc_norm | 0,3229 | ± 0,0047 |
| piqa | 1 | acc | 0,6300 | ± 0,0113 |
| piqa | 1 | acc_norm | 0,6257 | ± 0,0113 |
| blimp | 2 | acc | 0,7261 | ± 0,0015 |

Resultados en BananaMind Base Bench 1.1 (segunk se cita en la model card):

| Categoria | Elo | Precision | Precisión ponderada |
|---|---|---|---|
| language_completion | 1331 | 47/50 (94,00%) | 93,31% |
| commonsense | 1043 | 33/50 (66,00%) | 62,15% |
| world_knowledge | 1031 | 31/50 (62,00%) | 60,50% |
| context_tracking | 859 | 16/50 (32,00%) | 31,53% |
| quantitative | 822 | 11/50 (22,00%) | 21,77% |
| logical_reasoning | 1043 | 23/50 (46,00%) | 42,32% |
| code_completion | 1045 | 22/50 (44,00%) | 43,31% |
| Overall | 1006 | 183/350 (52,29%) | 48,76% |

Resultados en ArithMark 3.0: 37,20% (372/1000) en raw y normalized. Por categoria, los mejores resultados son en tiempo (100,00%), geometria de area (73,08%), multiplicacion (63,51%) y perimetro (60,00%); los peores en comparacion (22,73%), fracciones (22,00%) y suma (25,00%).

El autor indica que el modelo no es SOTA, pero que los resultados son razonables dado que no se incluyeron datos especificos de benchmarks en la mezcla de preentrenamiento. No se han publicado comparaciones directas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,3 GB para los pesos (149,9M de parametros a 2 bytes por parametro), mas memoria para activaciones y cache KV; en la practica, el modelo se carga en bfloat16 en una GPU CUDA (segun el log de ArithMark: 149.935.616 parametros, torch.bfloat16).
- En cuantizacion de 8 bits o 4 bits, el modelo cabe holgadamente en GPUs de consumo con 4 GB o menos; no se han publicado cifras especificas de cuantizacion para este modelo.
- GPUs recomendadas: cualquier GPU moderna; por su tamano, no requiere A100, H100 ni RTX 4090. Funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y previsiblemente en CPU mediante llama.cpp si se generan pesos GGUF (no se han publicado).
- Despliegue: no se ha publicado configuracion para vLLM, TGI, Ollama o llama.cpp; el codigo de entrenamiento/inferencia de OLMo-core esta disponible y la model card muestra una carga estandar de pesos safetensors.
- Latencia y throughput: en el log de ArithMark 3.0 se reporta una velocidad de 499,2 ejemplos/s en evaluacion (32 lotes en 2,00 s de evaluacion, 0,44 s de tokenizacion) sobre GPU CUDA, aunque no se especifica el modelo de GPU.

## Comparativa con modelos similares

No se dispone de datos de comparacion con modelos similares en la informacion proporcionada. Como referencia de categoria, modelos de escala comparable serian SMOL-LM-135M (HuggingFaceTB) o Qwen2.5-0.5B, pero no se han publicado en la model card comparaciones directas, por lo que no se ofrecen cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rambley-150M-RealBase | 149,9M | SWA 512 | CC BY-SA 4.0 | Hugging Face (este modelo) |
| Rambley-150M-Base (midtrained) | 149,9M | SWA 512 | no disponible | Hugging Face (allura-org) |
| SMOL-LM-135M | 135M | no disponible en la informacion | no disponible | Hugging Face |
| Qwen2.5-0.5B | ~500M | no disponible en la informacion | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones ni mantiene conversaciones de chat; su uso principal es continuacion de texto o fine-tuning.
- Ventana de contexto limitada: la atencion de ventana deslizante de 512 tokens condiciona la coherencia a largo plazo.
- Alucinacion: al ser un modelo de 150M de parametros, el riesgo de generar contenido incorrecto o incoherente es elevado, especialmente en tareas de conocimiento factual y razonamiento.
- Sesgos: no se ha documentado analisis de sesgos; al entrenarse sobre Dolma 3, hereda los sesgos y distribuciones de ese corpus.
- Idiomas: no se han publicado los idiomas soportados; no se garantiza un rendimiento multilingue.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribucion y compartir bajo la misma licencia las obras derivadas (share-alike). Cualquier modelo derivado o fine-tuning distribuido debe mantener la misma licencia y reconocer la autoría.
- Sin datos de cuantizacion ni de motores de despliegue probados: el soporte en produccion (vLLM, llama.cpp, Ollama) no esta verificado en la model card.
- Etapa de preentrenamiento: para uso practico se recomienda partir de la version con midtraining (Rambley-150M-Base), que anade 25.000 millones de tokens adicionales.
- El autor reconoce que no hay datos de ablaciones sistematicas que justifiquen todas las decisiones de diseno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/allura-org__Rambley-150M-RealBase
- Modelo original de allura-org: https://hf.co/allura-org/Rambley-150M-RealBase
- Version con midtraining: https://hf.co/allura-org/Rambley-150M-Base
- Checkpoints de preentrenamiento: https://huggingface.co/buckets/allura-forge/Rambley-150M-Base-Checkpoints
- Checkpoints de midtraining: https://huggingface.co/buckets/allura-forge/Rambley-150M-Midtrain-Checkpoints
- Codigo de entrenamiento (OLMo-core): https://code.allura.moe/fizz/OLMo-core
- Logs de preentrenamiento en W&B: https://wandb.ai/fizzzz/OLMo-core-src_scripts_fizz/groups/150M%20run%201/workspace?nw=nwuserfizzz
- Logs de midtraining en W&B: https://wandb.ai/fizzzz/OLMo-core-src_scripts_fizz/groups/150M%20midtrain/workspace?nw=nwuserfizzz
- Patrocinador: https://lium.io
