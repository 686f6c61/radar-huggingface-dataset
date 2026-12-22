# yujie11112222/evo-decision-text-4b-v1.1

## Resumen

evo-decision-text-4b-v1.1 es un modelo de decisión tipada de 4.539 millones de parámetros (4B) desarrollado por el usuario de Hugging Face yujie11112222. No es un modelo generativo al uso: recibe un `state` y un conjunto de `questions` tipadas (selección múltiple con hasta 255 opciones, o preguntas binarias sí/no con criterios explícitos) y devuelve una probabilidad para cada opción. Se construye sobre Qwen/Qwen3.5-4B mediante ajuste fino completo y una interpolación de pesos (model soup) con un checkpoint de entrenamiento continuado.

La versión 1.1 es una interpolación lineal en FP32 (almacenada en BF16) con alpha 0.25 entre Adjudex 4B v7 y un checkpoint de entrenamiento continuado de 5.000 pasos sobre una mezcla de 320.000 preguntas. La torre de visión es idéntica bit a bit al modelo base; la variación se concentra en el backbone de lenguaje y la cabeza de lectura (readout). Se distribuye bajo licencia Apache-2.0 con código de servicio incluido en el repositorio.

Su relevancia radica en que empaqueta un motor de decisión estructurado (clasificación de opciones con probabilidades calibradas) en un modelo de 4B desplegable en una sola GPU, con latencia mediana de 34,6 ms en batch 8 sobre una RTX PRO 5000 de 72 GB, y con resultados completos publicados sobre el suite Decision Index 0.3 (140.620 peticiones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen/Qwen3.5-4B (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a), con torre de visión y cabeza de lectura separada |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (las peticiones más largas se rechazan como no soportadas, nunca se truncan) |
| Tipos de cuantizacion | no disponible (el artefacto publicado está en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), con `readout.safetensors` separado; sin prefijo `model.` en las claves |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta con entrenamiento continuado de parámetros completos en FP32 durante 5.000 pasos (10 checkpoints) sobre una mezcla de 320.000 preguntas compuesta por di_valen, decider y embdata. Posteriormente se aplica una interpolación lineal de pesos en FP32 con el checkpoint-3500 a alpha 0.25: `theta = 0.75 * Adjudex-4B-v7 + 0.25 * v3-checkpoint-3500`, y el resultado se almacena en BF16. La torre de visión permanece bit-idéntica al base (`max|delta| = 0`); el desplazamiento de pesos se localiza en el backbone de lenguaje (`max|delta| = 2.5e-3`) y en la cabeza de lectura (`2.4e-3`).

La inferencia utiliza atención no causal completa (`enable_noncausal_full_attention`) con SDPA, pooling de último token, padding a la izquierda y temperatura 0.9740167320975155 tomada de `decision_config.json`. El modo de razonamiento (etiquetas think) está desactivado (`enable_thinking=False`). Las preguntas `noul` se renderizan con `false` primero, coincidiendo con el orden de claves `["false", "true"]` del servidor. Los códigos de respuesta son los 255 códigos de un solo token definidos en `decision_config.json`.

## Capacidades

- Decisión tipada: selección múltiple con hasta 255 opciones y preguntas binarias sí/no con criterios explícitos, devolviendo una probabilidad por opción.
- Clasificación de texto (`pipeline_tag: text-classification`).
- Evaluación en modo no causal con pooling de último token, sin caché KV y una secuencia por pregunta en orden original.
- Soporte de entrada con estado (`State:`) y pregunta (`Question:` / `Options:`) mediante plantilla de chat idéntica a `autojev.model.decision_messages`.
- Capacidad multimodal heredada del base Qwen3.5-4B (torre de visión presente y sin modificar), aunque la model card no documenta casos de uso de visión.
- Razonamiento (thinking) desactivado en la configuración de referencia; no se documenta su uso.
- Multilingüe: no disponible en la información proporcionada (existe un benchmark `ZhDecisionBench` con puntuación 0.9171, lo que sugiere cobertura de chino, pero no se detallan idiomas oficiales).
- Tool calling y agentes: no disponible explícitamente; el modelo se expone como servidor HTTP con el endpoint `POST /v1/systemone`.

## Casos de uso

- Enrutamiento de decisiones en pipelines de datos: el modelo recibe un estado y una pregunta con opciones y devuelve probabilidades por opción, lo que permite umbralizar y auditar decisiones de forma reproducible en lugar de depender de texto generado libremente.
- Sistemas de moderación o clasificación con criterios explícitos: las preguntas `noul` con `criteria` permiten evaluar si un contenido cumple una condición binaria y obtener una probabilidad calibrada para fijar el umbral de revisión humana.
- Evaluación automática de respuestas en benchmarks: el formato de selección múltiple con hasta 255 opciones encaja con tareas de tipo examen, con resultados publicados en Decision Index 0.3 (67,87) y seis benchmarks privados (por ejemplo, DecisionBench 0,8061).
- Servicio de decisión de baja latencia en producción: con 34,6 ms de mediana y 479,6 ms de p95 en batch 8 sobre una RTX PRO 5000 de 72 GB, es viable como microservicio HTTP (`autojev.server`) detrás de un orquestador.
- Selección de herramientas o acciones en agentes: el modelo puede puntuar un conjunto de opciones candidatas (hasta 255) y devolver la más probable, integrándose como "decider" en un bucle de agente que ejecuta la acción elegida.
- Clasificación multietiqueta con probabilidades: al devolver una probabilidad por opción, permite ordenar y filtrar candidatos en tareas de recuperación o ranking (área retrieval con skill 0.7007 en el suite público).
- Evaluación de decisiones sobre estados estructurados: el bloque `State:` admite contexto textual largo (hasta 8.192 tokens), útil para decidir sobre registros, informes o trazas de sistema sin truncar.

## Benchmarks y rendimiento

Decision Index 0.3 (suite público completo, 140.620 peticiones; 140.178 puntuadas de 158.028 filas, 349 rechazadas por longitud y contadas como incorrectas):

| Modelo | Decision Index 0.3 | raw |
|---|---:|---:|
| Adjudex 4B v7 | 68,01 | 75,93 |
| evo-decision-text-4b-v1.1 | 67,87 | 75,82 |

Ensamblaje neutral en cobertura de las mismas predicciones: balanced_skill 68,78; balanced_raw 77,26; breadth 65,08; public_index 65,84. Skill por área: knowledge 0,5124; language 0,7506; retrieval 0,7007; tools 0,8789; arts 0,5964.

Suite privado de decisión de texto (tier quick-3k, seis benchmarks, skill):

| Benchmark | v1.1 |
|---|---:|
| DecisionBench | 0,8061 |
| JevAltBench | 0,8106 |
| TypedDecisions | 0,6041 |
| OpenDecisions | 0,7672 |
| JevBench | 0,7525 |
| ZhDecisionBench | 0,9171 |

Latencia registrada (tiempo de pared sincronizado con dispositivo, batch 8, una RTX PRO 5000 de 72 GB): mediana 34,6 ms, media 110,2 ms, p95 479,6 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,1 GB en BF16, por lo que se necesita aproximadamente 9-10 GB de VRAM solo para pesos, más memoria para activaciones y el contexto de hasta 8.192 tokens.
- GPU recomendadas: RTX PRO 5000 de 72 GB (configuración usada en la evaluación publicada); cualquier GPU con al menos 16 GB de VRAM debería poder cargar los pesos en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (por ejemplo, RTX 4080/4090 de 16-24 GB) en BF16; no se documentan cuantizaciones oficiales para reducir requisitos.
- Opciones de despliegue: servidor incluido en el repositorio (`autojev.server`, endpoint `POST /v1/systemone`), con `AUTOJEV_CHECKPOINT`, `AUTOJEV_HOST` y `PORT`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana 34,6 ms, media 110,2 ms y p95 479,6 ms en batch 8 con una RTX PRO 5000 de 72 GB; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evo-decision-text-4b-v1.1 | 4.539.265.536 | 8.192 tokens | 67,87 (raw 75,82) | Apache-2.0 | Hugging Face (29 descargas, 0 likes) |
| Adjudex 4B v7 | no disponible (4B por nombre) | no disponible | 68,01 (raw 75,93) | no disponible | referenciado como base del linaje |
| Qwen/Qwen3.5-4B | no disponible (4B por nombre) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| PelaAI/KnowLine-4B-Gen5.5 | no disponible (4B por nombre) | no disponible | no disponible | no disponible | citado como linaje de la v1, no de la v1.1 |

No se han publicado resultados de benchmarks comparativos con modelos de la misma categoría (motores de decisión tipada) más allá del linaje Adjudex.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta análisis de sesgo.
- Riesgo de alucinación: el modelo no genera texto libre, sino probabilidades por opción, lo que reduce el riesgo de contenido inventado; sin embargo, puede asignar alta probabilidad a opciones incorrectas en dominios con baja skill (knowledge 0,5124, arts 0,5964).
- Limitaciones de contexto: las peticiones que superan 8.192 tokens se rechazan como no soportadas y nunca se truncan; en la evaluación publicada, 349 peticiones rechazadas contaron como incorrectas.
- Idiomas: no se especifican idiomas oficiales; el benchmark ZhDecisionBench (0,9171) sugiere buen rendimiento en chino, pero no hay lista de idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el modelo base y el código de servicio también son Apache-2.0 (véanse `LICENSE` y `NOTICE`).
- Caveat de linaje: la v1.1 no es una continuación de la v1; parte de Adjudex 4B v7, por lo que los resultados de la v1 no son transferibles.
- Requiere código personalizado (`custom-code`, `autojev`) para servir el modelo; no es un modelo estándar de `transformers` con pipeline listo para usar.
- La interpolación de pesos con alpha 0.25 produce un ligero retroceso frente a Adjudex 4B v7 en el Decision Index (67,87 frente a 68,01), aunque con resultados en el mismo orden de magnitud.
- El modelo está pensado para decisión tipada; no debe esperarse generación de texto libre, código o matemáticas de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujie11112222/evo-decision-text-4b-v1.1
- Artefactos de evaluación (dataset): https://huggingface.co/datasets/yujie11112222/evo-decision-text-4b-v1.1-runs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código de servicio: incluido en el propio repositorio del modelo (`source/src/autojev`), derivado de perplexity-ai/pplx-decider-v1.1-27b
