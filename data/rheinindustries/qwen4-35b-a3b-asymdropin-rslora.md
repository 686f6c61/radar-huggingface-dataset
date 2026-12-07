# RheinIndustries/Qwen4-35B-A3B-AsymDropIn-rsLoRA

## Resumen

Qwen4-35B-A3B-AsymDropIn-rsLoRA es un adaptador LoRA de tipo PEFT publicado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. El adaptador no modifica los pesos del modelo base: se aplica en tiempo de inferencia y anade solo 14,15 millones de parametros entrenables (26,99 MB), lo que lo convierte en un complemento extremadamente ligero para tareas especializadas.

El objetivo del adaptador es doble: correccion gramatical y de estilo multilingue en 12 lenguas europeas (checo, aleman, griego, ingles, espanol, frances, italiano, neerlandes, polaco, portugues, sueco y ucraniano) y traduccion directa entre 66 pares de idiomas (132 direcciones) dentro de ese mismo conjunto de lenguas. Esta especializacion lo hace relevante para pipelines de procesamiento linguistico europeo que necesitan un unico modelo capaz de corregir y traducir sin recurrir a sistemas separados por idioma.

La relevancia tecnica del adaptador reside en su estrategia de colocacion asimetrica de rangos (asymmetric peak-band QSA, late-shared y deltaNet suave en capas medias y tardias) con `use_rslora=True`, que segun el autor supera a un adaptador uniforme un 3,6 veces mas grande (50,87 M de parametros) en 0,99 puntos de F0.5 en el benchmark publico de correccion gramatical. Ademas, al ser un LoRA puro sin `modules_to_save`, es compatible con la carga dinamica de modulos LoRA en vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 14.148.096 parametros entrenables (adaptador); modelo base: 35B (MoE) |
| Parametros activos | 3B en el modelo base (MoE); no aplica al adaptador |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el autor menciona compatibilidad con `surgical_nvfp4_merge.py`) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen4-35B-A3B, un modelo base de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. El adaptador en si es un LoRA de rango asimetrico (`r=8`) con `use_rslora=True`, sin `modules_to_save`, lo que significa que solo se entrenan las matrices de bajo rango inyectadas en las capas seleccionadas y no se duplica ninguna capa completa del modelo base. La estrategia de colocacion descrita por el autor combina un "peak-band QSA" asimetrico, modulos "late-shared" y un deltaNet suave en capas medias y tardias.

El entrenamiento se realizo con un learning rate de 4e-5 durante 400 pasos, equivalentes a 12.800 filas publicas, sobre los datasets RheinIndustries/EuroGEC-Real-12L (correccion gramatical real en 12 lenguas) y RheinIndustries/EuroMT-Clean-12L (traduccion limpia entre 66 pares). No se detalla en la informacion disponible la composicion exacta de los datos, el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; el autor solo indica que el adaptador mantiene un 97,5% de retencion general en una prueba de 40 preguntas.

## Capacidades

- Correccion gramatical y de estilo multilingue en 12 lenguas europeas, con salida en texto plano y en JSON explicado (correcciones con justificacion).
- Traduccion directa entre 66 pares de idiomas (132 direcciones) sin pasar por el ingles, dentro del conjunto de 12 lenguas.
- Generacion de texto general heredada del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base, no documentado en la model card del adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a las 12 lenguas declaradas; no se documentan otras.
- Capacidad especial de "JSON explicado": devuelve las correcciones en formato JSON estructurado con una tasa de validez del 94,2% segun el autor.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Correccion gramatical en produccion editorial: el adaptador puede integrarse en un pipeline de revision de textos en checo, aleman, espanol, frances, italiano, polaco, portugues, sueco y demas lenguas soportadas, devolviendo correcciones con justificacion en JSON para que un editor humano las valide. Su tasa de sobrecorreccion del 8,9% en texto limpio lo hace adecuado para flujos donde no se quiere alterar texto ya correcto.
- Traduccion directa entre lenguas europeas no inglesas: para pares como polaco-ucraniano, sueco-neerlandes o griego-portugues, el adaptador evita el pivote por ingles y logra un chrF++ de 60,53 en direcciones directas X<->Y, lo que reduce perdida de matices en traduccion institucional o de documentacion tecnica.
- Localizacion de productos y software: un unico adaptador cubre las 12 lenguas, simplificando el mantenimiento de un pipeline de localizacion frente a tener un modelo por idioma; el formato JSON explicado permite auditar cada cambio aplicado a los ficheros de recursos.
- Atencion al cliente multilingue: el modelo base aporta generacion de texto conversacional y el adaptador anade correccion y traduccion, util para normalizar mensajes de usuarios en distintas lenguas antes de pasarlos a un sistema de tickets o a un agente de respuesta.
- Preprocesamiento de corpus para investigacion linguistica: el adaptador puede limpiar y normalizar corpus multilingues (correccion de erratas, unificacion de variantes) antes de usarlos para entrenar otros modelos o para analisis estadistico, gracias a su bajo coste computacional (26,99 MB de pesos adicionales).
- Moderacion y normalizacion de contenido generado por usuarios: en foros o plataformas con audiencia paneuropea, el adaptador puede corregir y traducir publicaciones automaticamente, manteniendo el texto original cuando ya es correcto (sobrecorreccion baja) y ofreciendo traducciones directas entre lenguas minoritarias.
- Evaluacion de calidad de traduccion automatica: el adaptador puede usarse como referencia o como corrector posterior en pipelines de MT, comparando su salida con la de sistemas comerciales mediante chrF++ en los 66 pares documentados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| EuroGEC-Real-12L (test) | Edit F0.5 | 0,7120 |
| EuroGEC-Real-12L (test) | Precision | 74,7% |
| EuroGEC-Real-12L (test) | Recall | 60,1% |
| EuroGEC-Real-12L (test) | Clean Over-Edit Rate | 8,89% |
| EuroGEC-Real-12L (test) | Explained JSON Corrected F0.5 | 0,6948 |
| EuroGEC-Real-12L (test) | JSON valido | 94,2% |
| EuroMT-Clean-12L (test) | 66-Pair chrF++ | 61,79 |
| EuroMT-Clean-12L (test) | Direct Non-English X<->Y chrF++ | 60,53 |
| Retencion general (40 preguntas) | Precision | 97,5% |

El autor compara el adaptador con un LoRA uniforme de 50,87 M de parametros (3,6 veces mayor) entrenado durante los mismos 400 pasos, sobre el que obtiene una mejora de +0,99 puntos de F0.5 (0,7021 -> 0,7120). No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este adaptador.

## Requisitos de hardware

- VRAM para inferencia: depende enteramente del modelo base Qwen4-35B-A3B (35B totales, 3B activos). El adaptador anade solo 26,99 MB, por lo que no cambia los requisitos de memoria de forma significativa.
- El modelo base MoE de 35B requiere, en cuantizacion de 4 bits, del orden de 18-22 GB de VRAM; en 8 bits, alrededor de 35-40 GB; en BF16, unos 70 GB. Estas cifras son estimaciones generales para un MoE de ese tamano, no datos publicados en la model card.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU para precision completa; en consumer, una RTX 4090 (24 GB) podria alojar el modelo base en cuantizacion de 4 bits, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: vLLM y SGLang con carga dinamica de modulos LoRA (`--lora-modules`), PEFT >= 0.15.0 y transformers >= 5.26.0. El autor menciona compatibilidad con `surgical_nvfp4_merge.py` para fusion en NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AsymDropIn-rsLoRA | 14,15 M (adaptador) sobre 35B MoE | no disponible | Correccion gramatical y traduccion en 12 lenguas europeas | apache-2.0 | Hugging Face (PEFT) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Generacion de texto general | no disponible | Hugging Face |
| LoRA uniforme de referencia del autor | 50,87 M (adaptador) | no disponible | Misma tarea, colocacion uniforme | no disponible | No publicado como modelo independiente |

No se dispone en la informacion proporcionada de comparaciones con otros adaptadores de correccion gramatical o traduccion multilingue de terceros (por ejemplo, adaptadores sobre NLLB, mT5 o modelos GEC dedicados), por lo que la comparativa se limita al modelo base y al adaptador de referencia del propio autor.

## Limitaciones y advertencias

- Resultados no verificados: todas las metricas de la model card estan marcadas como `verified: false`; proceden del autor y no han sido replicadas de forma independiente.
- Cobertura linguistica limitada: solo 12 lenguas europeas; no se documenta soporte para otras lenguas ni para variantes regionales.
- Riesgo de sobrecorreccion: aunque la tasa es baja (8,89%), en texto ya correcto el adaptador puede introducir cambios no deseados, lo que exige validacion en flujos editoriales sensibles.
- Alucinacion: al ser un adaptador sobre un modelo generativo, hereda el riesgo de alucinacion del modelo base, especialmente en traduccion de terminos tecnicos o nombres propios; no se documentan mitigaciones especificas.
- Dependencia de versiones: requiere transformers >= 5.26.0 y PEFT >= 0.15.0; versiones anteriores pueden no cargar el adaptador correctamente.
- Licencia apache-2.0 en el adaptador, pero el uso comercial del modelo base Qwen4-35B-A3B debe verificarse por separado, ya que la model card del adaptador no detalla la licencia del base.
- Sin datos de contexto: no se especifica la longitud de contexto soportada, lo que impide garantizar su comportamiento en documentos largos.
- Sin informacion sobre sesgos: la model card no documenta evaluaciones de sesgo ni de equidad en las 12 lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-AsymDropIn-rsLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de correccion gramatical: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset de traduccion: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Repositorio del estudio: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Space interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
