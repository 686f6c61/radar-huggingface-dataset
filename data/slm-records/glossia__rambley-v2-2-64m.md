# SLM-Records/glossia__Rambley-V2.2-64M

## Resumen

Rambley-V2.2-64M es un modelo de lenguaje pequeno (SLM) de 63,87 M de parametros desarrollado por SLM-Records, publicado en el Hub de Hugging Face bajo el identificador `SLM-Records/glossia__Rambley-V2.2-64M`. Se trata de un ajuste fino del checkpoint base `glossia/Rambley-V2.2-64M-Pretrain`, entrenado primero sobre unos 12,9 mil millones de tokens y despues refinado con aproximadamente 4 mil millones de tokens adicionales de una mezcla filtrada de alta calidad, combinando datos reales y sinteticos para mejorar las metricas de evaluacion sin degradar por completo el modelado general del lenguaje.

Su relevancia radica en que documenta de forma exhaustiva una arquitectura moderna de transformer pequeno con innovaciones poco habituales en modelos de este tamano: entrenamiento nativo en FP8, MLPs SwiGLU de tamano intermedio 2,5x, atencion con compuertas a nivel de cabeza, attention sinks aprendidos por cabeza, un patron de atencion SWA:SWA:GQA con ventana deslizante de 128 tokens, embeddings posicionales HoPE, preentrenamiento a nivel de parche durante el 60% del presupuesto de tokens y optimizadores Muon con restricciones de norma Hyperball junto a AdamW. La longitud de contexto nativa es de 2048 tokens.

El modelo tiene licencia CC BY-SA 4.0, un tamano de repositorio de 0,1 GB y cero descargas y cero "likes" en el momento de la consulta, lo que indica que es una publicacion reciente y practicamente sin adopcion todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion SWA:SWA:GQA, headwise gated attention, attention sinks aprendidos y embeddings posicionales HoPE |
| Parametros totales | 63.874.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens nativos (ventana deslizante de 128 tokens en capas SWA) |
| Tipos de cuantizacion | no disponible (entrenado nativamente en FP8; pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 63,87 M de parametros entrenado nativamente en FP8. Entre sus particularidades destacan los MLPs SwiGLU con dimension intermedia 2,5x, la atencion con compuertas a nivel de cabeza (headwise, en lugar de elementwise, para ahorrar parametros en las familias de modelos pequenos, segun Qiu et al., 2025), attention sinks aprendidos en cada cabeza de atencion, un patron de atencion SWA:SWA:GQA donde la ultima capa se fuerza a GQA, una ventana deslizante de 128 tokens y embeddings posicionales HoPE aplicados tanto en capas SWA como GQA. El contexto nativo es de 2048 tokens.

En cuanto al entrenamiento, el modelo parte de un preentrenamiento de aproximadamente 12,9 mil millones de tokens con DCLM-Edu, UltraData-Math y otras mezclas; el 60% del presupuesto de preentrenamiento se realizo con preentrenamiento a nivel de parche (patch-level). Posteriormente se aplico un ajuste de aproximadamente 4 mil millones de tokens sobre una mezcla de datos reales y sinteticos de mayor calidad y filtrados. El optimizador combina Muon (LR 0,02) para matrices con restricciones de norma de peso Hyperball y AdamW (LR 0,002) para embeddings, vectores y normas, sin weight decay ni Hyperball, con planificador de LR AIR. Los datasets citados son `glossia/picl-text`, `IFM/TxT360-v2`, `HuggingFaceTB/dclm-edu`, `common-pile/libretexts_filtered`, `ByteDance-Seed/mga-fineweb-edu` y `gvlassis/ClimbMix`; de este ultimo solo se usaron los clusters 2, 6, 12 y 15, excluyendo el cluster de matematicas y la mayor parte de los de STEM. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles: el modelo realiza modelado de lenguaje autoregresivo con un contexto nativo de 2048 tokens.
- Respuesta a preguntas y tareas de conocimiento general de nivel basico, evaluado en ARC-Challenge, ARC-Easy, HellaSwag y PIQA con resultados modestos.
- Aritmetica basica: se reporta una evaluacion en `arithmark-3` con un 33,10% en bruto y 33,20% normalizado sobre 1000 ejemplos.
- Procesamiento de contextos relativamente cortos gracias a la ventana deslizante de 128 tokens combinada con capas GQA.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- Multilingue: no disponible; no se especifican idiomas soportados.
- No se mencionan etiquetas think ni mecanismos de cadena de pensamiento.

## Casos de uso

- Clasificacion y filtrado de texto a gran escala: con 64 M de parametros y un coste de inferencia minimo, el modelo es adecuado para puntuar o clasificar grandes volumenes de documentos dentro de pipelines de curacion de datos, donde la ventana de 2048 tokens cubre articulos y parrafos completos.
- Prototipado rapido de interfaces de lenguaje en entornos con recursos limitados: al ocupar un repositorio de 0,1 GB, puede cargarse en CPU o en GPU de gama baja para validar prompts, plantillas y flujos antes de pasar a un modelo mayor.
- Experimentacion academica con tecnicas de entrenamiento: su combinacion de Muon con norma Hyperball, planificador AIR, preentrenamiento a nivel de parche y atencion con attention sinks lo convierte en un banco de pruebas reproducible para investigar estas tecnicas a escala de 64 M de parametros.
- Modelos de base para ajuste fino especifico de dominio: el checkpoint preentrenado y el ajustado sirven como punto de partida de bajo coste para tareas de generacion o completado en dominios concretos, aprovechando la licencia CC BY-SA 4.0 para trabajos derivados con la misma licencia.
- Evaluacion comparativa de arquitecturas en entornos de investigacion: sirve para medir el efecto de las capas SWA frente a GQA y de los attention sinks en tareas estandar como ARC, HellaSwag o PIQA, dado que las metricas publicadas son reproducibles con el codigo disponible.
- Generacion de texto corto para prerrelleno o datos sinteticos: con un throughput alto en hardware modesto (se reporta una velocidad de evaluacion de 931,5 ejemplos por segundo en el script de evaluacion del autor), puede emplearse para generar y filtrar candidatos en procesos de destilacion o aumento de datos.
- Educacion y demostraciones tecnicas: permite mostrar en un entorno de aula o taller el ciclo completo de preentrenamiento, ajuste y evaluacion de un SLM sin necesidad de infraestructura de GPU de alta gama.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (0-shot, filtro `none`):

| Tarea | Metrica | Valor | Stderr |
|---|---|---|---|
| arc_challenge | acc | 0,1980 | 0,0116 |
| arc_challenge | acc_norm | 0,2474 | 0,0126 |
| arc_easy | acc | 0,4903 | 0,0103 |
| arc_easy | acc_norm | 0,4390 | 0,0102 |
| hellaswag | acc | 0,2883 | 0,0045 |
| hellaswag | acc_norm | 0,3061 | 0,0046 |
| piqa | acc | 0,6289 | 0,0113 |
| piqa | acc_norm | 0,6208 | 0,0113 |
| arithmark-3 | raw / normalized | 33,10% (331/1000) / 33,20% (332/1000) | no disponible |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible. Tampoco se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16 los 63,87 M de parametros ocupan aproximadamente 0,13 GB de pesos; con activaciones y cache KV para 2048 tokens el consumo total se mantiene por debajo de 1 GB. En cuantizaciones de 8 o 4 bits el peso se reduce a cifras del orden de decenas de megabytes.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas; tambien funciona en CPU sin problemas de memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPUs con poca RAM. El repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: el modelo usa `custom_code` y `rambley_v2` como arquitectura personalizada, por lo que requiere la implementacion del autor para cargarse con `transformers`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: el script de evaluacion del autor reporta 931,5 ejemplos por segundo (tokenizacion 0,24 s, evaluacion 1,07 s) cargando los pesos en 236 shards en bf16. No se publican cifras de latencia por token ni throughput de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Rambley-V2.2-64M | 63,87 M | 2048 | CC BY-SA 4.0 | Arquitectura experimental con SWA, attention sinks, HoPE y entrenamiento nativo en FP8 |
| No disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la informacion proporcionada |

No se dispone de comparativas publicadas con otros SLM de tamano similar en la informacion disponible. La model card no incluye comparaciones ni datos de MMLU, HumanEval o GSM8K que permitan situar el modelo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Rendimiento bajo en tareas de conocimiento: ARC-Challenge 19,80% en accuracy y HellaSwag 28,83%, valores muy por debajo de los modelos de referencia en estas tareas; no es apto para aplicaciones que exijan precision factual.
- Riesgo de alucinacion elevado dado el tamano del modelo y la ausencia de etapas documentadas de RLHF o DPO.
- Capacidad aritmetica limitada: 33,10% en arithmark-3.
- Contexto nativo de 2048 tokens con ventana deslizante de 128 tokens, lo que restringe tareas que requieran dependencias de largo alcance.
- El conjunto de datos excluye el cluster de matematicas y la mayor parte de los clusters STEM de ClimbMix, lo que puede sesgar el rendimiento en dominios cientificos y matematicos.
- Idiomas soportados no documentados; los datasets de entrenamiento son predominantemente en ingles.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a reconocer la autoria, lo que puede ser problematico en productos propietarios.
- Requiere `custom_code` (arquitectura `rambley_v2`): no hay garantia de compatibilidad con motores de inferencia estandar y puede necesitar versiones concretas de `transformers` y `torch`.
- El modelo tiene cero descargas y cero "likes", y una antiguedad de minutos en el momento de la consulta; no existe evidencia de uso en produccion ni soporte de la comunidad.
- Los metadatos de la model card incluyen referencias bibliograficas con fechas de 2026; conviene verificar su procedencia antes de citarlas en trabajos tecnicos.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/glossia__Rambley-V2.2-64M
- Modelo base: https://huggingface.co/glossia/Rambley-V2.2-64M-Pretrain
- Codigo de preentrenamiento: https://code.allura.moe/fizz/lobotomy
- Discord del autor: https://discord.gg/6acXmq3yx2
- Paper headwise gated attention (Qiu et al., 2025): https://arxiv.org/abs/2505.06708
- Paper attention sinks (OpenAI, 2026): https://arxiv.org/abs/2508.10925
- Paper attention sinks (LLM-Core Xiaomi, 2026): https://arxiv.org/abs/2601.02780
- Paper SWA (Qiao et al., 2026): https://arxiv.org/abs/2606.15378
- Paper HoPE (Chen et al., 2024): http://arxiv.org/abs/2410.21216v2
- Paper patch-level pretraining (Shao et al., 2025): https://arxiv.org/abs/2407.12665v3
- Paper patch-level pretraining (Peng et al., 2026): https://arxiv.org/abs/2605.06546
- Paper Muon con Hyperball (Wen et al., 2026): https://arxiv.org/abs/2606.16899v1
- Paper planificador AIR (Yu et al., 2026): https://arxiv.org/abs/2610.40362
- Incidencia de torchao referenciada en los logs: https://github.com/pytorch/ao/issues/2919
- Dataset glossia/picl-text: https://huggingface.co/datasets/glossia/picl-text
- Dataset IFM/TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset HuggingFaceTB/dclm-edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset common-pile/libretexts_filtered: https://huggingface.co/datasets/common-pile/libretexts_filtered
- Dataset ByteDance-Seed/mga-fineweb-edu: https://huggingface.co/datasets/ByteDance-Seed/mga-fineweb-edu
- Dataset gvlassis/ClimbMix: https://huggingface.co/datasets/gvlassis/ClimbMix
