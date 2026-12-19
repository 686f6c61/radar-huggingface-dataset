# ridcyber/brieflock-qwen3.5-4b-lora

## Resumen

BriefLock-4B es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario ridcyber para la HackCulture × Adaption Adaptive Intelligence Challenge. Su proposito es auditar requisitos arquitectonicos: compara la lista de deseos original de un cliente, notas de reunion fechadas y el ultimo calendario textual de planos, y clasifica cada requisito original en una de cinco etiquetas (KEPT_SAFE, CHANGED_WITH_PERMISSION, BROKEN_PROMISE, QUIETLY_DELETED, NOT_ENOUGH_INFO) acompanado de extractos de evidencia y una justificacion breve.

El adaptador se entrenó con el dataset sintetico ridcyber/brieflock-arch-audit y se distribuye como pesos PEFT en safetensors (0,4 GB), no como modelo fusionado. Es un prototipo de apoyo a la decision, no un sustituto de una auditoria profesional, y en esta evaluacion no interpreta imagenes de planos arquitectonicos.

Su relevancia radica en el enfoque de evaluacion: el autor documenta de forma transparente una comparacion diagnostica frente al modelo base con prompt optimizado, reportando mejoras sustanciales en cobertura de requisitos (97,94 % frente a 71,19 %) y fundamentacion de citas (98,96 % frente a 82,80 %), aunque con una ganancia modesta en precision de clasificacion (51,44 % frente a 36,63 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA de 0,4 GB en disco; el modelo base Qwen/Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

BriefLock es un adaptador LoRA de bajo rango ajustado sobre el modelo base Qwen/Qwen3.5-4B, que actua como modelo de lenguaje subyacente. El adaptador no es autonomo: requiere el modelo base Qwen y una instalacion compatible de Transformers y PEFT para su carga. El ajuste se realizo con el dataset sintetico ridcyber/brieflock-arch-audit, generado con las herramientas de Adaption (Invent a Dataset, AutoScientist y Visualize) para la HackCulture × Adaption Adaptive Intelligence Challenge.

La tarea es de extraccion estructurada y clasificacion: para cada requisito original, el modelo devuelve una etiqueta de estado, citas de evidencia de las tres secciones de entrada y una razon breve. La evaluacion diagnostica v2 se realizo con decodificacion greedy, modo de razonamiento desactivado (etiquetas think deshabilitadas) y un limite de 3.072 tokens nuevos, comparando el prompt base original, un prompt base optimizado y BriefLock con el mismo prompt optimizado. El autor advierte que el conjunto de prueba es sintetico y que las etiquetas no han sido revisadas de forma independiente ni se ha verificado la exclusion de datos de entrenamiento.

## Capacidades

- Clasificacion de requisitos arquitectonicos en cinco etiquetas: KEPT_SAFE, CHANGED_WITH_PERMISSION, BROKEN_PROMISE, QUIETLY_DELETED y NOT_ENOUGH_INFO.
- Extraccion de citas de evidencia textual de tres secciones de entrada (lista de deseos, notas de reunion, calendario de planos).
- Generacion de justificaciones breves por requisito.
- Salida estructurada en JSON (aunque el adaptador tiende a envolverla en bloques de codigo Markdown, lo que requiere un wrapper de validacion).
- Soporte de deteccion de requisitos eliminados silenciosamente y de cambios con aprobacion explicita.
- Capacidad de abstenerse con NOT_ENOUGH_INFO cuando falta informacion para determinar el cumplimiento (recall bajo: 12,82 %).
- No interpreta imagenes de planos arquitectonicos en esta evaluacion.
- Solo ingles.

## Casos de uso

- Auditoria de requisitos en proyectos de construccion: dado el wishlist del cliente, notas de reunion y el calendario de planos actualizado, el modelo clasifica cada requisito y senala cambios no aprobados, util como pre-filtro antes de revision humana.
- Deteccion de cambios no autorizados en contratos de obra: la etiqueta BROKEN_PROMISE y las citas de evidencia permiten localizar modificaciones que contradicen el requisito original sin aprobacion explicita del cliente.
- Control de requisitos eliminados silenciosamente: la etiqueta QUIETLY_DELETED identifica requisitos que desaparecen de un calendario completo sin aprobacion, un caso dificil de detectar manualmente en documentos extensos.
- Apoyo a revision de ordenes de cambio: el modelo extrae citas verbatim de las notas de reunion para respaldar si un cambio cuenta con aprobacion del cliente.
- Generacion de informes estructurados de cumplimiento: la salida JSON con estado, citas y razon puede integrarse en un pipeline que valide el esquema y derive un informe de auditoria para el equipo de proyecto.
- Evaluacion de brechas de informacion: la etiqueta NOT_ENOUGH_INFO senala requisitos donde faltan datos para determinar el cumplimiento, orientando que documentacion solicitar al cliente.
- Prototipado de asistentes de revision contractual: como decision-support en flujos de revision de contratos y requisitos, siempre con supervision humana.

## Benchmarks y rendimiento

Evaluacion diagnostica v2 (50 filas candidatas, 47 estructuralmente utiles, 243 requisitos de referencia; decodificacion greedy, razonamiento desactivado, limite de 3.072 tokens nuevos). El autor advierte que es una comparacion diagnostica, no un test held-out verificado.

| Metrica (%) | Prompt base original | Prompt base optimizado | BriefLock + prompt optimizado |
|---|---:|---:|---:|
| Validez JSON estricta cruda | 0,00 | 70,21 | 0,00 |
| JSON recuperable | 0,00 | 72,34 | 97,87 |
| Cobertura de requisitos | 0,00 | 71,19 | 97,94 |
| Precision de estado end-to-end | 0,00 | 36,63 | 51,44 |
| Precision de estado condicional emparejada | N/A | 51,45 | 52,52 |
| Macro F1 | 0,00 | 34,64 | 44,82 |
| Recall de informacion faltante | 0,00 | 7,69 | 12,82 |
| Fundamento de citas verbatim | N/A | 82,80 | 98,96 |
| Cobertura de slots de evidencia fundamentada | 0,00 | 59,08 | 94,85 |

Recall por clase (%):

| Etiqueta | Prompt base optimizado | BriefLock |
|---|---:|---:|
| KEPT_SAFE | 73,24 | 90,14 |
| CHANGED_WITH_PERMISSION | 29,63 | 53,70 |
| BROKEN_PROMISE | 26,83 | 34,15 |
| QUIETLY_DELETED | 18,42 | 34,21 |
| NOT_ENOUGH_INFO | 7,69 | 12,82 |

Mejora end-to-end de 14,81 puntos porcentuales sobre el prompt base optimizado. En los 168 requisitos emparejados por ambos modelos, el base optimizado clasifico 87 correctamente y BriefLock 90. El autor senala que la evidencia no establece una gran ganancia de razonamiento autonoma y que el 0,00 del prompt base original se debe a que emite prosa no puntuada por el evaluador JSON.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen/Qwen3.5-4B y de la cuantizacion empleada. El adaptador LoRA ocupa 0,4 GB en disco.
- GPU recomendadas: no disponible; al tratarse de un adaptador sobre un modelo de 4B, es previsible que quepa en GPU de consumo, pero no se aportan datos especificos.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: requiere Qwen base y una instalacion compatible de Transformers/PEFT; no es un modelo fusionado autonomo. No se documentan opciones de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El unico punto de comparacion documentado es el modelo base Qwen/Qwen3.5-4B con prompt base original y con prompt optimizado (ver seccion de benchmarks).

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere el modelo base Qwen/Qwen3.5-4B y una instalacion compatible de Transformers/PEFT.
- Formato de salida problemático: las 47 respuestas crudas de BriefLock fallan el parseo estricto del esquema; en 46 casos el JSON es recuperable eliminando bloques de codigo Markdown. Se debe reportar 97,87 % como recuperable, no como validez estricta cruda, y usar un wrapper que valide el esquema y solicite reintento o revision humana ante fallos.
- Precision de clasificacion moderada: 51,44 % end-to-end y macro F1 de 44,82; las clases BROKEN_PROMISE (34,15 %) y QUIETLY_DELETED (34,21 %) tienen recall bajo.
- Recall de informacion faltante muy bajo (12,82 %, 5 de 39), lo que limita la utilidad de NOT_ENOUGH_INFO; se requiere revision humana.
- El conjunto de prueba es sintetico; las etiquetas no han sido revisadas de forma independiente ni se ha verificado la exclusion de datos de entrenamiento. Es una comparacion diagnostica, no un test held-out verificado.
- La presencia de una cita no prueba que el extracto sea relevante ni que la conclusion sea correcta.
- No interpreta imagenes de planos arquitectonicos en esta evaluacion.
- Solo soporta ingles.
- Es un prototipo de apoyo a la decision, no un sustituto de una auditoria arquitectonica o contractual profesional.
- Riesgo de alucinacion y sesgos: no documentados especificamente en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridcyber/brieflock-qwen3.5-4b-lora
- Dataset: https://huggingface.co/datasets/ridcyber/brieflock-arch-audit/tree/main/evaluation_v2
- Informe de evaluacion (en el repo): evaluation_v2/EVALUATION_V2.md
- Metricas de benchmark y revisiones fijadas (en el repo): evaluation_v2/benchmark_results.json
- Notebook de reproduccion (en el repo): evaluation_v2/reproduce_evaluation.ipynb
- Model card original preservada (en el repo): evaluation_v2/original_model_card.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
