# Prience91/Climate-1000-Qwen-4b

## Resumen

Climate-1000-Qwen-4b es un modelo de generacion de texto obtenido al fusionar (merge) un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, en su version original sin cuantizar en BF16. Lo publica el usuario Prience91 en Hugging Face y esta especializado en tematica climatica, ya que el adaptador se entreno mediante SFT sobre el dataset Prience91/Climate-1000-canary. El resultado es un modelo autonomo: los pesos del base estan incluidos y no es necesario cargar el adaptador por separado.

El modelo resuelve el problema de disponer de un asistente conversacional de dominio climatico sin el coste de servir un modelo mayor. Con 4.205.751.296 parametros y arquitectura Qwen3_5ForCausalLM (tipo qwen3_5_text), se posiciona en el segmento de modelos pequenos que caben en GPU de consumo. El entrenamiento consistio en un SFT completo de 460 pasos y dos epocas, con el base congelado en BF16 y adaptadores LoRA en FP32.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de ajuste fino de bajo coste (LoRA rank 32 sobre un base de 4B) y porque publica artefactos de procedencia: manifiesto de merge, checkpoints y dataset. No obstante, el propio autor advierte de que no reclama evaluacion de calidad de generacion para este export y de que el benchmark retenido es provisional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, clase Qwen3_5ForCausalLM, tipo qwen3_5_text |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso un limite de 8.192 tokens, no confirmado como contexto maximo del modelo) |
| Tipos de cuantizacion | pesos publicados en BF16 sin cuantizar; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, en su variante de texto (qwen3_5_text). El export contiene unicamente el modelo de texto entrenado, no el codificador de vision del base. Los pesos se distribuyen en BF16 sin cuantizacion.

El entrenamiento fue un SFT con el base congelado en BF16, precision mixta BF16 y adaptadores LoRA en FP32 con rank 32, alpha 64, dropout 0.05, aplicados a las capas lineales soportadas y con perdida completion-only. Se uso el dataset V17-Turbo (3.665 ejemplos de entrenamiento y 406 de validacion), learning rate 1e-4, microbatch 1 con acumulacion 16, techo de 8.192 tokens, semilla 3407 y etiquetas think desactivadas. El proceso completo fueron 460 pasos en dos epocas, finalizado el 22 de octubre de 2026. Se selecciono el checkpoint 230 (final de la primera epoca) con perdida de validacion 0.37746524810791016; la perdida de validacion en el paso 460 fue 0.38062456250190735. Una ejecucion previa detenida se reanudo desde el checkpoint 120. El merge se valido con Transformers 5.15.1, verificando tensores del adaptador, pesos finitos, aritmetica exacta del merge en las capas 0, 15 y 31, recarga del modelo autonomo y carga de tokenizer y plantilla de chat.

## Capacidades

- Generacion de texto conversacional en el dominio climatico, ajustada sobre el dataset Climate-1000-canary.
- Conversacion multi-turno mediante la plantilla de chat incluida, con `enable_thinking=False` para replicar las condiciones de entrenamiento.
- Razonamiento y conocimiento general heredados del base Qwen3.5-4B, aunque sin evaluacion especifica publicada para este export.
- Capacidades multilingues: no documentadas para este modelo; dependen del base y no se han verificado.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Vision: el export no incluye el codificador de vision, por lo que no es multimodal.
- Modo thinking: desactivado durante el entrenamiento; las etiquetas think no forman parte del flujo previsto.

## Casos de uso

- Asistente conversacional sobre cambio climatico: el modelo puede mantener dialogos multi-turno sobre mitigacion, adaptacion y politicas climaticas, apoyandose en el ajuste SFT de dominio y en la plantilla de chat del base.
- Clasificacion y resumen de documentos tecnicos climaticos: informes, articulos y notas de politica pueden resumirse o etiquetarse con un modelo de 4B que cabe en hardware modesto, reduciendo coste frente a modelos mayores.
- Prototipado rapido de aplicaciones de divulgacion climatica: al ser un modelo autonomo con licencia Apache 2.0, se puede integrar en demos y entornos de investigacion sin cargar adaptadores por separado.
- Generacion de respuestas en entornos con recursos limitados: su tamano permite desplegarlo en una unica GPU de consumo para tareas de generacion de texto de baja latencia.
- Base para experimentos de ajuste fino adicional: al publicarse el flujo completo (adapter, dataset y manifiesto de merge), sirve como punto de partida reproducible para nuevos SFT de dominio.
- Evaluacion de tecnicas de merge LoRA: el modelo y su manifiesto permiten estudiar la fidelidad del merge y comparar checkpoints intermedios en tareas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama evaluacion de calidad de generacion para este export y que el benchmark retenido es provisional (98 casos redactados y revisados, 78 aprobados). Las unicas metricas publicadas son perdidas de validacion del entrenamiento del adaptador (0.3775 en el checkpoint 230 y 0.3806 en el paso 460), que no se remidieron sobre el export fusionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 10-12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: del orden de 4,5-5 GB para pesos, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: A100 o H100 para despliegue de produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16 en una sola GPU.
- GPU de consumo: cabe en tarjetas con 12 GB o mas en BF16; con cuantizacion de 8 o 4 bits podria caber en GPUs de 8 GB, aunque esa ruta no esta documentada por el autor.
- Opciones de despliegue: transformers (validado con 5.15.1); vLLM, TGI, llama.cpp u Ollama no estan documentados para este export y requeririan conversion o verificacion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Climate-1000-Qwen-4b | 4,2B | no disponible | Apache 2.0 | SFT climatico sobre Qwen3.5-4B; sin benchmarks publicados |
| Qwen/Qwen3.5-4B | 4B (aprox.) | no disponible | no disponible | Modelo base; capacidades generales, sin ajuste climatico |
| Qwen2.5-3B / 7B | 3B / 7B | 32K (familia Qwen2.5) | Apache 2.0 | Alternativas de tamano similar con benchmarks publicados; no especializadas en clima |

La comparacion cuantitativa con alternativas no es posible porque el autor no publica resultados de benchmarks para este export. El base Qwen3.5-4B y la familia Qwen2.5 son las referencias naturales por tamano y licencia.

## Limitaciones y advertencias

- No hay evaluacion de calidad de generacion sobre el export fusionado; las perdidas reportadas provienen del entrenamiento del adaptador y no se remidieron tras el merge.
- El benchmark retenido es provisional (98 casos, 78 aprobados) y la perdida de tokens no garantiza precision cientifica ni calidad de citas.
- Riesgo de alucinacion en afirmaciones cientificas y climaticas: el ajuste SFT no incluye verificacion factual ni recuperacion de fuentes.
- Idiomas soportados no documentados; el comportamiento fuera del ingles o del castellano no esta verificado.
- Contexto maximo no confirmado: el entrenamiento uso un techo de 8.192 tokens, pero no se especifica la ventana nativa del base.
- Tool calling, agentes y modo thinking no estan documentados y las etiquetas think se desactivaron durante el entrenamiento.
- No es multimodal: el export excluye el codificador de vision.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El modelo tiene muy poca traccion (21 descargas, 0 likes) y procede de un unico autor; conviene tratarlo como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prience91/Climate-1000-Qwen-4b
- Adaptador fuente: https://huggingface.co/Prience91/Climate-1000-Qwen-4b-adapter
- Dataset: https://huggingface.co/datasets/Prience91/Climate-1000-canary
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
