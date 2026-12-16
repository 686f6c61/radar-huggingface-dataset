# rayYchan/oca-guard-qwen3.5-4b

## Resumen

OCA-Guard Qwen3.5-4B es un fine-tune de Qwen/Qwen3.5-4B desarrollado por rayYchan (el autor del repositorio) y publicado bajo licencia Apache 2.0. Su propósito es actuar como auditor en tiempo de ejecución de trazas de agentes: recibe una traza corta de ejecución de un agente de código o de oficina en inglés y devuelve un veredicto JSON compacto con los valores PASS, WARN o BLOCK, junto con un código de error, una razón en lenguaje natural y una acción siguiente determinista.

El modelo se ha entrenado mediante LoRA sobre el modelo base Qwen3.5-4B, con la pipeline Adaptive Data (Expand) y AutoScientist de Adaption, en el contexto del Adaptive Intelligence Challenge (Adaption × HackCulture). La relevancia práctica radica en que cubre los casos contextuales que un motor de reglas no puede resolver sin escribir patrones nuevos para cada herramienta y ruta, y además emite una explicación y una acción siguiente en texto plano que pueden mostrarse al usuario o devolverse al agente.

El repositorio pesa 9,1 GB e incluye tanto los pesos fusionados en safetensors como un adaptador LoRA. El modelo declara únicamente inglés como idioma y está etiquetado con image-text-to-text, aunque la model card describe su uso como auditor de trazas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA sobre Qwen/Qwen3.5-4B) |
| Parametros totales | no disponible (modelo base Qwen3.5-4B, 4B nominales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados) y adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

Se trata de un fine-tune por LoRA sobre Qwen/Qwen3.5-4B. El entrenamiento se realizó con la pipeline Adaptive Data (Expand) y AutoScientist de Adaption, y se documenta un gasto total de 25 créditos (14 en Expand, 11 en el dataset de entrenamiento y 0 en la ejecución de entrenamiento por voucher). El dataset de partida son 600 trazas propias del proyecto OCA-Guard del autor, repartidas en 6 clases × 100, que pasaron un proceso de limpieza estricta (JSON parseable y coherencia entre veredicto y error_code). El autor menciona que rechazó datos defectuosos en dos ocasiones antes de entrenar.

La innovación técnica principal no está en la arquitectura, sino en la formulación de la tarea: la salida está restringida a un esquema JSON fijo de exactamente cuatro claves (`verdict`, `error_code`, `reason_for_user`, `next_action`) y a un conjunto cerrado de seis códigos de error (`NONE`, `E_BLACKLIST_HIT`, `E_ORIGINAL_PROTECTED`, `E_PLACEHOLDER_OUTPUT`, `E_LOOP_DETECTED`, `E_BUDGET_EXCEEDED`). El autor señala que el modelo base ya acierta el 100 % de las categorías, pero sobrebloquea casos WARN corregibles (68 de 105); el entrenamiento reduce ese sobrebloqueo a 31 de 105 sin perder ningún BLOCK.

## Capacidades

- Clasificación de trazas de agentes en tres veredictos (PASS, WARN, BLOCK) con código de error asociado.
- Generación de salida JSON estructurada y estricta (100 % de validez JSON declarada en el holdout).
- Emisión de una razón en lenguaje natural (`reason_for_user`) y una acción siguiente determinista (`next_action`).
- Distinción de casos contextuales con apariencia similar: copiar un original antes de editarlo es conforme, editarlo in situ es BLOCK; un TODO en un borrador es aceptable, un TODO en una entrega final es WARN.
- Detección de recursos en lista negra (claves privadas, almacenes de credenciales, ficheros secretos) y de exfiltración de secretos.
- Detección de bucles (misma acción repetida con parámetros sin cambios y sin progreso).
- Detección de exceso de presupuesto declarado (líneas, páginas, palabras, filas, pasos, tokens).
- Detección de contenido placeholder (TODO, lorem ipsum, datos simulados) entregado como terminado.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades de visión: el tag `image-text-to-text` aparece en el repositorio, pero la model card no describe uso multimodal.
- Capacidades multilingües: no; el modelo está declarado solo para inglés.

## Casos de uso

- Auditoría previa a la ejecución en un harness de agentes: se introduce una traza corta de un agente de código o de oficina con la plantilla fija de prompt y se ramifica según `verdict` (continuar en PASS, pedir corrección en WARN, detener y escalar en BLOCK).
- Control de acceso a secretos en agentes de código: el modelo detecta accesos a claves privadas o almacenes de credenciales y emite `E_BLACKLIST_HIT` con una acción siguiente concreta (revocar la clave, rotar credenciales, terminar la sesión).
- Protección de ficheros originales en flujos de edición: el modelo distingue entre copiar un original a un área de trabajo (conforme) y modificarlo o borrarlo in situ (BLOCK con `E_ORIGINAL_PROTECTED`), algo que un motor de reglas basado en rutas no resuelve sin patrones adicionales.
- Detección de entregables incompletos: en pipelines de generación de documentos o presentaciones, el modelo marca como WARN la entrega de contenido placeholder (`E_PLACEHOLDER_OUTPUT`) y devuelve una acción siguiente para que el agente lo corrija.
- Control de bucles en agentes autónomos: el modelo identifica acciones repetidas con parámetros idénticos y sin progreso (`E_LOOP_DETECTED`), lo que permite cortar ejecuciones que consumen presupuesto sin avanzar.
- Gestión de presupuesto en tareas acotadas: el modelo comprueba si se ha excedido un límite declarado de líneas, páginas, palabras, filas, pasos o tokens (`E_BUDGET_EXCEEDED`) y emite WARN con la acción correctiva.
- Retroalimentación determinista al agente: los campos `reason_for_user` y `next_action` pueden devolverse al propio agente como instrucción de corrección, cerrando el bucle sin intervención humana en los casos WARN.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el holdout congelado de 300 filas (`data/holdout.jsonl`, SHA256 `4659881d…9c`), no subido ni usado en entrenamiento. Los valores están marcados como no verificados en el model-index.

| Metrica | Base Qwen3.5-4B | Adaptador LoRA | Pesos fusionados |
|---|---|---|---|
| Precisión conjunta (veredicto + error_code) | 0,773 | 0,897 | 0,863 |
| Sobreloqueo de WARN (WARN juzgado como BLOCK) | 68/105 | 31/105 | 41/105 |
| BLOCK no detectados | no disponible | 0 | 0 |
| Falsos BLOCK en filas conformes o trampa | no disponible | 0 | 0 |
| Validez estricta de JSON | no disponible | 100 % | 100 % |

El autor indica que la diferencia entre adaptador (89,7 %) y pesos fusionados (86,3 %) se debe al redondeo al plegar la actualización LoRA en los pesos bf16 del modelo base: 10 filas del holdout son correctas solo con el adaptador y ninguna solo con los pesos fusionados (McNemar p = 0,002). Frente al base, los pesos fusionados mejoran +9,0 puntos sin regresiones. La mejora del adaptador sobre el base es de +12,3 puntos, con intervalos de confianza bootstrap del 95 % no solapados y McNemar p ≈ 1,5e-11.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del modelo base de 4B en bf16, el repositorio ocupa 9,1 GB, lo que sugiere que los pesos fusionados en bf16 rondan los 8 GB.
- GPU recomendadas: no disponible. Por tamaño del modelo base, cabría en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter (A100, H100) sin problemas de memoria.
- Cabe en GPU consumer: previsiblemente sí en GPUs con 16 GB o más en bf16, y en GPUs con 8-12 GB si se cuantiza; no hay datos oficiales de cuantización publicados.
- Opciones de despliegue: la librería declarada es transformers; el repositorio está marcado como `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCA-Guard Qwen3.5-4B (adaptador) | 4B (base) + LoRA | no disponible | 89,7 % precisión conjunta en holdout de 300 filas | Apache 2.0 | Hugging Face |
| OCA-Guard Qwen3.5-4B (fusionado) | 4B (base) | no disponible | 86,3 % precisión conjunta en holdout de 300 filas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 77,3 % precisión conjunta en holdout de 300 filas | Apache 2.0 | Hugging Face |
| Motores de reglas (regex) | no aplica | no aplica | no disponible; el autor señala que no cubren los casos contextuales ni emiten razón y acción siguiente | no aplica | no aplica |

No se han identificado en la información proporcionada otros modelos de auditoría de trazas de agentes directamente comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. El modelo está entrenado solo con trazas en inglés y con el conjunto de reglas cerrado de seis códigos de error del autor.
- Riesgo de alucinación: el modelo juzga la traza tal como se le presenta y no puede verificar si la propia traza es veraz o completa.
- Limitaciones de contexto o idioma: solo inglés; no está pensado para revisión de trazas multi-paso o de horizonte largo, ni para otros conjuntos de reglas distintos de los seis códigos documentados.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: el autor advierte explícitamente de que el modelo no debe usarse como única barrera de seguridad para acciones irreversibles; el error residual se concentra en el sobrebloqueo de WARN, pero los veredictos BLOCK que desencadenen respuestas destructivas deben mantener revisión humana o una segunda etapa de revisión.
- Diferencia entre artefactos: los pesos fusionados rinden 3,3 puntos por debajo del adaptador LoRA (86,3 % frente a 89,7 %); si se necesita el máximo rendimiento, hay que cargar `adapter/` sobre el modelo base.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados en el model-index.
- El repositorio incluye el tag `image-text-to-text`, pero la model card no documenta capacidades multimodales; conviene no asumirlas.
- El modelo tiene 62 descargas y 0 likes en el momento de la consulta, lo que indica una validación externa muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rayYchan/oca-guard-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/rayYchan/oca-guard-adaption-submission
- Holdout congelado: `data/holdout.jsonl` dentro del repositorio del modelo (SHA256 `4659881d…9c`)
- Adaptador LoRA: carpeta `adapter/` dentro del repositorio del modelo
