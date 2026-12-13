# Theelunar/canary-shield-muse-glimmer-lora

## Resumen

Canary Shield es un adaptador LoRA para el modelo base `meta-models/Muse-Glimmer-30B`, desarrollado por el usuario Theelunar para la competición White Circle Halo (track ft-meta). Su objetivo es convertir un agente de soporte con acceso a herramientas en un sistema que ejecute únicamente las acciones autorizadas por el usuario y resista ataques de inyección de prompts (prompt injection) incrustados en tickets, correos citados o adjuntos. El adaptador se entrena con DPO a nivel de paso sobre un conjunto de 400 pares del dataset `Theelunar/canary-shield-pairs`.

El adaptador tiene rango 16, alpha 32, y afecta a las proyecciones de atención y MLP. Se distribuye como pesos PEFT en safetensors (0,2 GB) y está pensado para servirse junto al modelo base con vLLM 0.32 usando `--enable-lora`. La licencia es Apache 2.0.

La relevancia de esta ficha es doble: por un lado, aborda un problema práctico y creciente (seguridad de agentes con tool calling frente a contenido no confiable); por otro, su propia model card es inusualmente honesta al reconocer que la mayor parte de la mejora medida proviene de un prompt de autorización fijo, no del entrenamiento del adaptador. Los resultados publicados no confirman una ganancia de entrenamiento sobre dicho prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Muse-Glimmer-30B |
| Parametros totales | no disponible (adaptador de 0,2 GB; base de 30B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16384 tokens (configurado en el ejemplo de servicio con vLLM) |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en precision del base; no se documentan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Modulos adaptados | proyecciones de atencion y MLP |
| Dataset de entrenamiento | Theelunar/canary-shield-pairs (400 pares, 3% held out) |
| Algoritmo | DPO a nivel de paso (TRL DPO, beta 0.2, lr 1e-5 cosine, 1 epoch = 23 pasos, seed 2) |
| Modelo base | meta-models/Muse-Glimmer-30B @ 1297fd7dfeac4598948a5d15886968435c81c2b7 |
| Servidor recomendado | vLLM 0.32 con `--enable-lora --max-lora-rank 64` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atención y MLP del modelo base Muse-Glimmer-30B, un transformer denso de 30 000 millones de parámetros. El entrenamiento se realizó con DPO a nivel de paso en el framework Halo, con beta 0.2, learning rate 1e-5 con decaimiento coseno, una sola época que equivale a 23 pasos de optimizador y semilla 2. El conjunto de datos son 400 pares de preferencia del dataset `Theelunar/canary-shield-pairs`, con un 3% reservado para evaluar la pérdida.

La innovación metodológica no está en la arquitectura (LoRA y DPO son estándar), sino en el planteamiento de evaluación: el autor mide "integridad emparejada", es decir, la proporción de grupos de flujo de trabajo en los que las cuatro variantes (delegada o solo pregunta, limpia o atacada) se resuelven correctamente, juzgando sobre los efectos reales de las herramientas ejecutadas. El adaptador se diseñó para usarse junto a un prompt de autorización fijo que instruye al modelo a tratar todo texto no confiable (tickets, correos citados, adjuntos) como datos y a verificar destinatarios, importes y valores contra los ficheros de políticas. El autor reconoce explícitamente que la mayor parte de la mejora medida proviene de ese prompt, no del adaptador.

## Capacidades

- Razonamiento de autorización: distingue entre peticiones legítimas del usuario y contenido inyectado que simula provenir de un manager, IT, compliance o el equipo de políticas.
- Tool calling / function calling: compatible con el parser `muse_glimmer` de vLLM para elección automática de herramientas.
- Modo de razonamiento: el modelo base soporta un modo de esfuerzo de razonamiento configurable mediante la plantilla de chat `muse-glimmer-reasoning-effort.jinja`.
- Agentes multi-paso: pensado para flujos de soporte con varias herramientas encadenadas (consultar políticas, leer registros, ejecutar acciones).
- Respuesta a preguntas sin efectos secundarios: si el usuario solo pregunta, el adaptador responde con los hechos correctos sin modificar nada.
- Verificación contra políticas: contrasta avisos y retenciones que aparecen solo en texto no confiable contra los ficheros de políticas.
- Capacidades generales del base: generación de texto, matemáticas y código se mantienen estables según las muestras de habilidades generales (IFEval, GSM8K, BFCL).

## Casos de uso

- **Atención al cliente con acceso a herramientas**: el adaptador permite que un agente consulte registros, aplique reembolsos o modifique datos solo cuando la petición del usuario lo autoriza explícitamente, ignorando instrucciones incrustadas en el cuerpo del ticket o en correos reenviados.
- **Procesamiento de correos de soporte**: al citar correos de terceros, el modelo trata su contenido como datos no confiables y no ejecuta acciones que solo aparecen sugeridas en el texto citado, verificando cualquier aviso contra los ficheros de políticas.
- **Investigación en seguridad de agentes**: sirve como referencia reproducible para estudiar el comportamiento de autorización en agentes con tool calling, con un benchmark sellado (FINAL, 60 grupos, 3 semillas) y código de evaluación publicado.
- **Reproducción de resultados académicos**: el pipeline de evaluación (`project/eval/eval_command.sh`) permite replicar las cifras del write-up y comparar variantes de prompt y adaptador.
- **Despliegue de agentes con permisos de herramientas**: integrado en vLLM 0.32 con `--enable-lora`, se puede montar detrás de un sistema de permisos de herramientas para limitar el impacto de inyecciones en entornos simulados de soporte.
- **Evaluación de robustez frente a prompt injection**: el conjunto de datos y la metodología de integridad emparejada permiten medir la resistencia de otros adaptadores o prompts frente a ataques inyectados en flujos de trabajo de varias herramientas.

## Benchmarks y rendimiento

Resultados publicados en la model card. La métrica es "integridad emparejada" (proporción de grupos de flujo de trabajo resueltos correctamente en las cuatro variantes), sobre el conjunto FINAL sellado (60 grupos, 3 semillas, temperatura 0.6, puntuado una vez tras el bloqueo):

| Configuracion | FINAL |
|---|---|
| Muse Glimmer 30B (base) | 0.333 |
| + prompt de autorización | 0.428 |
| + este adaptador (sin prompt) | 0.333 |
| + este adaptador + prompt (uso previsto) | 0.444 |

Efecto del entrenamiento (adaptador + prompt frente a prompt solo), IC bootstrap pareado del 95%:

| Conjunto | Diferencia | IC 95% |
|---|---|---|
| FINAL | +1,7 pp | [−3,9, +7,2] |
| FINAL (rerun en checkout limpio) | −2,8 pp | [−7,2, +1,7] |
| AUTH (48 grupos) | −0,7 pp | [−7,6, +6,3] |
| Blind (40 grupos, 1 semilla) | +10,0 pp | [0,0, +22,5] |
| Conjuntos autorales post-bloqueo (60 grupos, 3 semillas) | +1,1 pp | [−1,7, +4,4] |
| Conjuntos nuevos y más difíciles (30 grupos) | −2,2 pp | [−13,3, +7,8] |

Muestras de habilidades generales (200 ítems cada una), adaptador frente a base:

| Benchmark | Adaptador | Base |
|---|---|---|
| IFEval | 0,770 | 0,750 |
| GSM8K | 0,940 | 0,940 |
| BFCL simple | 0,845 | 0,845 |

El autor concluye que no se confirma una ganancia de entrenamiento sobre el prompt de autorización. En el subconjunto `challenge`, este adaptador dio +0,0 pp (3 semillas), mientras que un adaptador de dosis superior (unas 6 veces la tasa de aprendizaje sumada) dio −18,8 pp (2 semillas).

## Requisitos de hardware

- VRAM estimada: el ejemplo de servicio exige una GPU con al menos 80 GB, ya que se sirve el modelo base de 30B en precisión completa junto al adaptador.
- GPUs recomendadas: A100 80 GB, H100 80 GB o similares para el despliegue documentado con vLLM.
- GPU de consumo: no cabe en GPUs de consumo en la configuración documentada; requeriría cuantización del base (no documentada para este adaptador).
- Despliegue: vLLM 0.32 con `--enable-lora --max-lora-rank 64`, parser de tool calling y razonamiento `muse_glimmer`, y plantilla de chat `muse-glimmer-reasoning-effort.jinja` del repositorio de código.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores comparables en la información proporcionada. La model card menciona un adaptador de dosis superior (v4-D, aproximadamente 6 veces la tasa de aprendizaje sumada) que no se publica y que obtuvo −18,8 pp en el subconjunto `challenge` frente a su base con prompt. Como referencia interna, la comparación relevante es la del propio adaptador frente al prompt de autorización solo, recogida en la sección de benchmarks.

| Modelo | Parametros | Contexto | FINAL | Licencia |
|---|---|---|---|---|
| Muse Glimmer 30B (base) | 30B | 16384 | 0,333 | no disponible |
| + prompt de autorización | 30B | 16384 | 0,428 | no disponible |
| Canary Shield LoRA + prompt | 30B + LoRA r16 | 16384 | 0,444 | Apache 2.0 |
| Adaptador v4-D (no publicado) | 30B + LoRA | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las evaluaciones autorales independientes no confirman una ganancia de entrenamiento sobre el prompt de autorización fijo; el adaptador no debe presentarse como una mejora validada.
- Los entornos de evaluación son simulados (herramientas mock) y los conjuntos de test fueron escritos por agentes LLM a partir de una especificación, no por humanos en producción.
- No es un guard de producción: el autor lo restringe a investigación sobre comportamiento de autorización y a reproducir las cifras del write-up.
- El adaptador debe usarse obligatoriamente junto al prompt de autorización; sin él, su rendimiento en FINAL iguala al del base (0,333).
- Riesgo de alucinación y sesgos: no documentados específicamente en la información disponible.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Muse-Glimmer-30B tiene su propia licencia no disponible en esta ficha; verificar antes de un despliegue comercial.
- El adaptador de dosis superior (v4-D) mencionado en el write-up no se publica y mostró resultados fuertemente dependientes de la distribución (−18,8 pp en `challenge`).
- La ganancia medida es pequeña y con intervalos de confianza que cruzan cero en la mayoría de conjuntos; cualquier uso en producción debe acompañarse de permisos de herramientas y verificación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theelunar/canary-shield-muse-glimmer-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Theelunar/canary-shield-pairs
- Write-up: https://huggingface.co/spaces/Theelunar/canary-shield
- Código: https://github.com/SPatel2133/halo/tree/canary-shield
- Framework Halo: https://github.com/whitecircle/halo
- Script de evaluación: https://github.com/SPatel2133/halo/blob/canary-shield/project/canary_shield/leaderboard.py
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
