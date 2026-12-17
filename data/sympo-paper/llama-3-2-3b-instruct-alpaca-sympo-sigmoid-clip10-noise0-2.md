# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip10-noise0.2

## Resumen

Este modelo es un ajuste fino de `meta-llama/Llama-3.2-3B-Instruct` desarrollado por el grupo de investigacion `sympo-paper` (Soichiro Nishimori, Yu-Jie Zhang, Thanawat Lodkaew y Masashi Sugiyama), publicado junto con el articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" en TMLR 2026. Se trata de un modelo de lenguaje de 3.212.749.824 parametros basado en la arquitectura transformer de Llama 3.2, inicializado desde un checkpoint SFT previo (`Llama-3.2-3B-Instruct-Alpaca-SFT`) y optimizado mediante SymPO, una variante de optimizacion de preferencias con funcion de perdida sigmoide disenada para ser robusta frente a ruido en las etiquetas.

El problema que resuelve es la sensibilidad de los metodos de optimizacion de preferencias (como DPO) al ruido en las etiquetas de comparacion: en este caso, el 20% de los pares de entrenamiento tienen las etiquetas `chosen` y `rejected` intercambiadas aleatoriamente. El modelo demuestra que una perdida simetrica con recorte de recompensa implícita (`beta * log(pi/pi_ref)` recortado a [-10, 10]) mantiene un rendimiento util pese a esa corrupcion. Es relevante para investigadores que trabajan en alineacion robusta y para desarrolladores que necesitan un modelo conversacional pequeno, de 3B parametros, con licencia Llama 3.2 y compatible con el ecosistema `transformers` y TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max length 512 y max prompt length 256) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16; repo de 6,4 GB) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA) y tokenizador Llama 3, heredado integramente del checkpoint base. El ajuste parte de `sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT`, un SFT intermedio sobre datos Alpaca, y aplica una etapa de optimizacion de preferencias con SymPO y perdida sigmoide. Los hiperparametros documentados son: beta = 0,1, recorte de la recompensa implícita `beta * log(pi/pi_ref)` al intervalo [-10, 10], 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, max length 512, max prompt length 256, precision bfloat16 y seed 0.

Los datos provienen del conjunto de comparaciones Alpaca de GPT-4-LLM (`comparison_data_v2.json`), donde tres modelos responden a cada instruccion Alpaca y GPT-4 las puntua; el par de preferencia se forma con la respuesta mejor y peor puntuada, descartando empates, y se reservan 2000 prompts como test. La innovacion clave es la inyeccion de ruido: en el 20% de los pares de entrenamiento se intercambian `chosen` y `rejected` de forma independiente con probabilidad 0,2. El objetivo es mostrar que la perdida simetrica de SymPO, combinada con el recorte de recompensa, evita el colapso que sufre DPO estandar bajo etiquetas ruidosas.

## Capacidades

- Generacion de texto conversacional en formato chat, con la plantilla de chat de Llama 3 conservada en el tokenizador.
- Razonamiento de proposito general y respuesta a instrucciones, heredados de Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas, propias del modelo base de 3B.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada; depende de las capacidades del checkpoint base.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este ajuste.
- Capacidades multilingues: no disponibles en los metadatos; el modelo base Llama 3.2 soporta varios idiomas, pero este ajuste se entreno solo con datos Alpaca en ingles.
- Modo de razonamiento extendido (thinking): no disponible.
- Vision y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigacion en alineacion robusta: el modelo sirve como referencia reproducible para estudiar el efecto de perdidas simetricas frente a ruido en etiquetas de preferencia, comparando su comportamiento con DPO estandar bajo el mismo 20% de ruido.
- Evaluacion de metodos de optimizacion de preferencias: permite medir la degradacion de un modelo de 3B cuando se entrena con pares corruptos y validar si el recorte de recompensa a [-10, 10] estabiliza el entrenamiento.
- Prototipado de asistentes conversacionales ligeros: con 3,2B parametros y pesos en bfloat16, puede desplegarse en una unica GPU consumer para experimentar con plantillas de chat Llama 3 antes de escalar a modelos mayores.
- Generacion de respuestas en pipelines de instrucciones: el ajuste sobre datos Alpaca lo hace adecuado para tareas de seguir instrucciones en ingles, como resumen, reescritura o preguntas y respuestas simples.
- Benchmark de robustez en produccion: util para equipos que quieren estimar cuanto empeora un modelo alineado cuando los anotadores humanos introducen errores sistematicos en los pares de preferencia.
- Base para experimentos de destilacion o ajuste posterior: al estar inicializado desde un SFT concreto, sirve como punto de partida para comparar trayectorias de entrenamiento (SFT frente a SFT + SymPO) en modelos de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de win rate frente a otros modelos; solo describe la configuracion experimental.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB de VRAM para contexto moderado.
- En cuantizacion de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits: alrededor de 2-2,5 GB, aunque estos formatos no estan documentados por el autor y requeririan conversion propia.
- GPU recomendadas: cabe en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en bfloat16; para despliegue con mayor throughput, A100 40GB, H100 o L40S.
- Opciones de despliegue: `transformers` (soporte nativo documentado), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible` en los metadatos del Hub) y, mediante conversion, llama.cpp u Ollama si se generan pesos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip10-noise0.2 | 3,21B | no disponible (entrenado con max 512) | SFT Alpaca + SymPO con 20% de ruido en etiquetas | Llama 3.2 Community License | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K tokens (segun documentacion de Meta, no en la informacion proporcionada) | RLHF de Meta | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21B | no disponible | SFT sobre Alpaca | Llama 3.2 Community License | Hugging Face, checkpoint base de este modelo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y origen del entrenamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Llama 3.2 y entrenarse con datos Alpaca generados por GPT-4, hereda los sesgos del modelo base y del dataset.
- Riesgo de alucinacion: propio de un modelo de 3B; no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- Limitaciones de contexto e idioma: el entrenamiento se realizo con max length 512 y max prompt length 256, por lo que el comportamiento con contextos largos no esta validado aunque el modelo base los soporte. Los datos de entrenamiento son en ingles; los metadatos de idiomas no estan disponibles.
- Restricciones de licencia: Llama 3.2 Community License, con la Acceptable Use Policy de Llama 3.2; el uso comercial esta permitido bajo esas condiciones, pero requiere cumplir los terminos de Meta.
- Caveat para produccion: es un modelo de investigacion con 0 descargas y 0 likes en el Hub, sin validacion independiente; el 20% de ruido en etiquetas durante el entrenamiento puede degradar la calidad de las respuestas frente al checkpoint SFT o al Llama 3.2 Instruct original.
- No se han publicado benchmarks ni evaluaciones de seguridad; no se recomienda su uso en produccion sin una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip10-noise0.2
- Checkpoint SFT base: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Articulo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo SymPO: https://github.com/nissymori/SymPO
- Dataset GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
