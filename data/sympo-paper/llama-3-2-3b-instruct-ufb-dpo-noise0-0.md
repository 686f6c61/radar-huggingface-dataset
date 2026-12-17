# sympo-paper/Llama-3.2-3B-Instruct-UFB-DPO-noise0.0

## Resumen

Llama-3.2-3B-Instruct-UFB-DPO-noise0.0 es un ajuste fino del modelo instructivo Llama-3.2-3B-Instruct de Meta, publicado por el equipo de investigacion sympo-paper como parte del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se entrena mediante DPO (Direct Preference Optimization) sobre el conjunto de datos UltraFeedback binarizado (`train_prefs`) sin inyectar ruido de etiquetas, sirviendo como referencia limpia (baseline) dentro de un estudio sobre funciones de perdida simetricas para optimizacion de politicas con preferencias ruidosas.

El punto de partida no es directamente el modelo original de Meta, sino un checkpoint intermedio obtenido tras una fase de SFT sobre el mismo dataset (`Llama-3.2-3B-Instruct-UFB-SFT`). Sobre esa base se aplica una unica epoca de DPO con beta 0.1, tasa de aprendizaje 5e-6, 150 pasos de warmup, optimizador AdamW, tamano de lote 64 y precision bfloat16. El resultado es un modelo de 3.212.749.824 parametros con la misma arquitectura transformer densa y la misma ventana de contexto que Llama 3.2 3B Instruct (128.000 tokens segun la documentacion oficial de Meta, aunque la model card no lo explicita).

Su relevancia es fundamentalmente metodologica: permite reproducir y comparar el comportamiento de DPO estandar frente a variantes con perdidas simetricas cuando las preferencias contienen ruido. No es un modelo pensado para produccion generalista, sino para investigacion en alineacion y aprendizaje por preferencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2, decoder-only) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (la familia Llama 3.2 3B Instruct soporta 128.000 tokens segun Meta) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, probablemente bfloat16; no se listan variantes GGUF ni GPTQ) |
| Idiomas soportados | no disponible en la model card (heredados de Llama 3.2: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes segun Meta) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer denso decoder-only con atencion agrupada (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado originalmente con un vocabulario de 128.256 tokens y soporte nativo de contexto largo mediante atencion con enmascaramiento escalado. El checkpoint aqui publicado no modifica la arquitectura, solo los pesos tras dos etapas de ajuste.

El proceso de entrenamiento consta de dos fases. Primero, un SFT sobre UltraFeedback que produce el checkpoint `Llama-3.2-3B-Instruct-UFB-SFT`. Segundo, una fase de DPO con beta 0.1 sobre el split `train_prefs` de `HuggingFaceH4/ultrafeedback_binarized`, durante 1 epoca, con learning rate 5e-6, 150 pasos de warmup, AdamW, batch size 64, longitud maxima 512 tokens y longitud maxima de prompt 256 tokens, en bfloat16 y con semilla 0. En esta variante concreta (`noise0.0`) no se anade ruido artificial a las etiquetas de preferencia, por lo que actua como referencia frente a las variantes con distintos niveles de ruido del mismo estudio. El tokenizer conserva la plantilla de chat de Llama 3 con la que se entreno el modelo.

La innovacion tecnica del trabajo no reside en el modelo en si, sino en el marco teorico: el articulo propone funciones de perdida simetricas para optimizacion de politicas que son robustas al ruido en las preferencias, y este checkpoint sirve como punto de comparacion sin ruido para validar dichas perdidas.

## Capacidades

- Generacion de texto conversacional en formato chat con la plantilla de Llama 3.
- Razonamiento de proposito general y respuesta a instrucciones, heredados de Llama 3.2 3B Instruct y reforzados con SFT y DPO sobre UltraFeedback.
- Generacion de codigo y matematicas basicas, en linea con las capacidades del modelo base de 3B parametros.
- Capacidades multilingues heredadas del modelo original de Meta (ocho idiomas oficiales), aunque la model card no las documenta explicitamente para este checkpoint.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la model card.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla de lo que ofrece el modelo base.

## Casos de uso

- Investigacion en alineacion y DPO: el modelo sirve como baseline sin ruido para comparar el efecto de perdidas simetricas frente a DPO estandar en experimentos con preferencias ruidosas, usando el codigo de SymPO (`python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-UFB-DPO-noise0.0 ...`).
- Reproducibilidad de articulos: al fijar semilla 0, hiperparametros y dataset exactos, permite replicar los resultados del paper TMLR 2026 en entornos de investigacion con recursos limitados.
- Experimentos de ablacion sobre ruido de etiquetas: al existir variantes con distintos niveles de ruido del mismo pipeline, este checkpoint actua como control para medir degradacion de calidad.
- Evaluacion de tecnicas de preferencia en modelos pequenos: con 3.2B parametros, es viable ejecutar barridos de hiperparametros (beta, learning rate, epocas) en una unica GPU consumer o de gama media.
- Generacion de texto conversacional en entornos de laboratorio: puede usarse con transformers para probar plantillas de chat, prompts y formatos de respuesta antes de escalar a modelos mayores.
- Estudio de sesgos y comportamiento de modelos ajustados con DPO: permite analizar como cambia el estilo de respuesta respecto al checkpoint SFT intermedio y al Llama 3.2 3B Instruct original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB para contextos cortos y bastante mas para contextos largos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2 GB. No obstante, el repositorio solo publica safetensors en bfloat16, por lo que habria que cuantizar localmente.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para inferencia en bfloat16 a contextos moderados (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4). Para entrenamiento o DPO adicional se recomienda A100 40/80 GB o H100.
- Cabe en GPU consumer: si, en tarjetas con 8-12 GB o mas en bfloat16, y en tarjetas de 4-6 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles (etiqueta `endpoints_compatible`). No se documenta soporte oficial de llama.cpp u Ollama, aunque al ser arquitectura Llama 3.2 es probable que funcione tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-DPO-noise0.0 | 3,21B | no disponible en card (128k segun Meta) | SFT + DPO (sin ruido) sobre UltraFeedback | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k | RLHF oficial de Meta | Llama 3.2 Community License | Hugging Face (meta-llama) |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,21B | no disponible en card | SFT sobre UltraFeedback | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| Otras variantes SymPO con ruido (mismo autor) | 3,21B | no disponible en card | SFT + DPO con ruido de etiquetas | Llama 3.2 Community License | Hugging Face (sympo-paper) |

La comparativa relevante es interna al estudio: frente al checkpoint SFT intermedio, este modelo anade una fase de DPO; frente a las variantes con ruido, representa el caso limpio de referencia. Frente al Llama 3.2 3B Instruct original de Meta, las diferencias se limitan al pipeline de ajuste sobre UltraFeedback.

## Limitaciones y advertencias

- Modelo de investigacion: no se han publicado benchmarks ni evaluaciones de seguridad en la informacion disponible, por lo que no hay evidencia de su calidad en tareas reales frente al modelo base.
- Riesgo de alucinacion: inherente a un modelo de 3B parametros ajustado con preferencias; no hay datos que lo cuantifiquen.
- Sesgos conocidos: heredados de Llama 3.2 3B Instruct y de UltraFeedback; no se documenta analisis de sesgos en la model card.
- Longitud de contexto: el entrenamiento DPO se realizo con longitud maxima 512 y prompt maximo 256, por lo que el comportamiento en contextos muy largos puede degradarse aunque la arquitectura lo soporte.
- Restricciones de licencia: Llama 3.2 Community License con la Acceptable Use Policy asociada; el uso comercial esta permitido bajo condiciones, pero requiere cumplir la licencia y la politica de uso aceptable de Meta.
- Idiomas: la model card no documenta idiomas soportados; conviene asumir los del modelo base y validar en el caso de uso concreto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en comunidad ni soporte activo.
- Al ser un checkpoint de un estudio sobre ruido de etiquetas, su proposito principal es experimental; para produccion generalista es preferible el Llama 3.2 3B Instruct oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-DPO-noise0.0
- Checkpoint SFT base: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset UltraFeedback binarizado: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Articulo (TMLR 2026, OpenReview): https://openreview.net/forum?id=cBWGLmSeao
- Codigo SymPO: https://github.com/nissymori/SymPO
