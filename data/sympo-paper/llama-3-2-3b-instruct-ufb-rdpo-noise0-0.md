# sympo-paper/Llama-3.2-3B-Instruct-UFB-RDPO-noise0.0

## Resumen

Llama-3.2-3B-Instruct-UFB-RDPO-noise0.0 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario sympo-paper como artefacto de investigacion asociado al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se obtiene partiendo de sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT (un SFT intermedio sobre el mismo dataset) y aplicando una etapa de optimizacion de preferencias con el metodo rDPO, en el que el parametro de ruido epsilon se fija a 0 (equivalente a DPO estandar) sobre UltraFeedback binarizado.

Se trata, por tanto, de una referencia de control (baseline) dentro de un estudio sobre robustez frente a ruido en etiquetas de preferencia: la variante "noise0.0" representa el caso sin ruido, que sirve como punto de comparacion frente a otras variantes con distintos niveles de ruido. El modelo conserva la arquitectura Llama 3.2 de 3.212.749.824 parametros (3B), con contexto de 128.000 tokens heredado del modelo base, y se distribuye en formato safetensors con licencia Llama 3.2 Community License.

Su relevancia es principalmente metodologica: permite reproducir los experimentos del paper y validar la implementacion de rDPO/DPO sobre UltraFeedback con un checkpoint publico y verificable, aunque su utilidad en produccion queda limitada por su caracter de artefacto de investigacion y por la ausencia de evaluaciones publicadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, con GQA y RoPE) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B Instruct; el entrenamiento uso max length 512 y max prompt length 256) |
| Tipos de cuantizacion | No disponible en la model card; compatible con cuantizacion estandar de Llama (8-bit, 4-bit) via herramientas como bitsandbytes, llama.cpp o vLLM |
| Idiomas soportados | No disponible en la model card; el modelo base Llama 3.2 3B soporta oficialmente 8 idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.2 Community License (con Llama 3.2 Acceptable Use Policy) |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 6,4 GB |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT, un checkpoint SFT intermedio. Sobre esa base se aplica una etapa de optimizacion de preferencias con rDPO (una variante de DPO disenada para ser robusta frente a ruido en las etiquetas de preferencia), configurada con epsilon = 0, es decir, la misma funcion de perdida que DPO estandar. Los hiperparametros documentados son: beta = 0,1, 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, max length 512, max prompt length 256, precision bfloat16 y semilla 0.

Los datos de entrenamiento provienen de HuggingFaceH4/ultrafeedback_binarized (split train_prefs), un dataset de preferencias binarizadas construido a partir de UltraFeedback. La innovacion tecnica principal no reside en la arquitectura (que es la de Llama 3.2 3B sin cambios) sino en el objetivo de entrenamiento: rDPO introduce una formulacion de perdida simetrica que permite acotar el efecto del ruido en las etiquetas de preferencia, y esta variante con epsilon = 0 actua como control sin ruido del estudio. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Generacion de texto conversacional en formato chat, usando la plantilla de chat de Llama 3 que el tokenizer conserva.
- Razonamiento general y respuesta a instrucciones heredados de Llama-3.2-3B-Instruct.
- Generacion de codigo y asistencia de programacion basica, propia de la familia Llama 3.2 Instruct.
- Capacidades multilingues limitadas a las del modelo base (8 idiomas oficiales, con especial enfasis en ingles).
- Soporte de tool calling / function calling: no documentado en la model card; el modelo base Llama 3.2 3B Instruct incluye soporte de function calling, pero no se verifica en este fine-tune.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; depende de las capacidades heredadas del modelo base.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; Llama 3.2 3B es un modelo solo de texto y no incorpora modo de razonamiento explicito.
- Ajuste especifico para preferencias humanas mediante DPO/rDPO sobre UltraFeedback, orientado a mejorar la calidad de las respuestas frente al checkpoint SFT.

## Casos de uso

- Reproduccion de experimentos de investigacion: el modelo sirve como baseline sin ruido en el estudio de SymPO; los investigadores pueden ejecutar `python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-UFB-RDPO-noise0.0` para comparar curvas de recompensa y win-rate frente a variantes con ruido.
- Evaluacion de metodos de optimizacion de preferencias: permite medir el efecto de rDPO con epsilon = 0 frente a DPO estandar y a variantes con ruido, usando UltraFeedback como conjunto controlado.
- Generacion de respuestas conversacionales en prototipos: al estar ajustado sobre instrucciones y preferencias, puede usarse en demos de chatbot de un solo turno o multi-turno corto (max prompt 256 tokens en entrenamiento), siempre con fines de validacion.
- Fine-tuning posterior como punto de partida: al estar inicializado desde un SFT sobre UltraFeedback, puede servir como checkpoint intermedio para experimentos de alineacion adicional con otros datasets de preferencias.
- Analisis de sesgos y robustez: util como referencia para estudiar como el ruido en etiquetas afecta a la alineacion, comparando sus salidas con las de las variantes ruidosas del mismo autor.
- Despliegue en entornos con recursos limitados para pruebas: con 3B parametros y cuantizacion de 4 bits cabe en GPUs de consumo, lo que facilita validaciones rapidas de pipelines de inferencia con transformers o vLLM.
- Educacion y docencia: ejemplo practico de un pipeline completo SFT + DPO sobre un dataset publico, con hiperparametros y semilla documentados para replicar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB para secuencias cortas y mas para contextos largos.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 3,5-4 GB de pesos; con 4 bits, aproximadamente 2-2,5 GB de pesos.
- GPU recomendadas para produccion: A100 40GB, H100 80GB o L40S para servir con vLLM o TGI y aprovechar el contexto de 128.000 tokens.
- GPU de consumo: cabe en RTX 4090 (24 GB) sin problemas en bfloat16; en RTX 3090 (24 GB) y RTX 4080 (16 GB) tambien; en GPUs de 8 GB es viable solo con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversion a GGUF, y Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-UFB-RDPO-noise0.0 | 3,21B | 128.000 tokens | Llama 3.2 Community | Fine-tune de investigacion con rDPO (epsilon = 0) sobre UltraFeedback |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community | Modelo base oficial de Meta, con RLHF propio y soporte de tool calling |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,21B | 128.000 tokens | Llama 3.2 Community | Checkpoint SFT previo del que parte este modelo; sin etapa de preferencias |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | Alternativa de tamano similar con licencia permisiva y buen rendimiento multilingue |

No se dispone de resultados de benchmarks comparativos publicados para este checkpoint, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia publica de calidad en produccion ni evaluaciones independientes.
- La model card no reporta resultados de benchmarks; no se puede asumir que supere al modelo base Llama-3.2-3B-Instruct en tareas generales.
- El entrenamiento se realizo con max length 512 y max prompt length 256, muy por debajo del contexto nominal de 128.000 tokens; el comportamiento en contextos largos no esta validado.
- Riesgo de alucinacion inherente a los modelos de 3B parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Sesgos heredados del modelo base y de UltraFeedback, que esta sesgado hacia preferencias de anotadores y hacia el idioma ingles.
- Restricciones de licencia: Llama 3.2 Community License impone condiciones de uso, atribucion y politica de uso aceptable; no es una licencia permisiva tipo Apache o MIT y requiere revision legal para uso comercial.
- El modelo esta ajustado sobre preferencias binarizadas de UltraFeedback; puede mostrar sobreajuste al estilo de respuesta de ese dataset.
- No se documenta soporte verificado de tool calling ni de agentes en este fine-tune concreto.
- El tokenizer conserva la plantilla de chat de Llama 3; usar plantillas distintas puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-RDPO-noise0.0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT previo: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo (GitHub): https://github.com/nissymori/SymPO
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
