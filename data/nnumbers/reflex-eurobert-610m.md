# nnumbers/Reflex-EuroBERT-610M

## Resumen

Reflex-EuroBERT-610M es un checkpoint de investigación publicado por el usuario nnumbers sobre la base del modelo encoder EuroBERT-610m del consorcio EuroBERT. Se presenta como un "decision model" orientado a agentes y uso de herramientas (tool-use), con pipeline declarado de clasificación de texto, aunque su librería de carga es `laya`, no `transformers`. El repositorio es un gateado (acceso restringido) con licencia propia `nnumbers-open-model-license`, distinta de la licencia original de EuroBERT.

El interés de este checkpoint radica en que aplica un ajuste fino sobre un encoder multilingüe europeo (en, es, pt) para un problema habitualmente resuelto con modelos generativos de mayor tamaño: decidir acciones o seleccionar herramientas en bucles de agente. Al tratarse de un encoder de unas 641 millones de parámetros totales, el coste de inferencia es bajo y la latencia predecible, lo que encaja en arquitecturas donde un modelo pequeño actúa como router o clasificador de intención antes de invocar modelos mayores.

No obstante, la ficha pública no aporta datos de entrenamiento, benchmarks ni detalles del procedimiento de ajuste, y el número de descargas y likes es cero en el momento de la consulta. Debe tratarse, por tanto, como un artefacto experimental sin validación externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base EuroBERT-610m, según metadatos del Hub) |
| Parametros totales | 641.387.014 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors); cuantización a FP16/BF16/INT8/INT4 no verificada |
| Idiomas soportados | Inglés (en), español (es), portugués (pt); el tag de idiomas incluye también árabe (ar) |
| Licencia | nnumbers-open-model-license (licencia de tipo "other" en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de tipo encoder derivado de EuroBERT-610m, el modelo base indicado en los metadatos (`base_model: EuroBERT/EuroBERT-610m`, con operación `finetune`). EuroBERT es una familia de encoders multilingües entrenada por el consorcio EuroBERT; el checkpoint de 610M cuenta con 641.387.014 parámetros según los metadatos del Hub. No se dispone de la dimensión de embedding, el número de capas ni la longitud máxima de secuencia para esta variante concreta.

La información disponible no detalla el dataset de ajuste, el número de tokens empleados, la composición del corpus, ni si hubo etapas de refuerzo o preferencias (RLHF/DPO). Los tags del repositorio mencionan `reflex`, `decision-model`, `agents` y `tool-use`, lo que sugiere un ajuste específico para tareas de decisión orientadas a agentes, pero no se documenta el procedimiento. El tag de pipeline `text-classification` es coherente con el uso de un encoder para elegir entre etiquetas o acciones discretas. Tampoco se documenta ninguna técnica de inferencia acelerada como decodificación especulativa, atención lineal o cuantización.

## Capacidades

- Clasificación de texto y decisión entre opciones discretas, según el pipeline declarado.
- Selección de herramientas o acciones en el contexto de agentes y `tool-use` (indicado por los tags del repositorio, sin documentación técnica asociada).
- Comprensión de texto multilingüe en inglés, español y portugués, más árabe según los tags (set de idiomas declarado en el Hub como en, es, pt).
- No es un modelo generativo: no produce texto libre ni razonamiento encadenado en lenguaje natural.
- No se ha declarado soporte de visión, audio ni de modo "thinking".
- No se documenta soporte de function calling en el sentido de esquemas JSON generados; las capacidades de decisión proceden de la cabecera de clasificación declarada por el pipeline, no de generación de llamadas.

## Casos de uso

- Router de intenciones en asistentes conversacionales: el modelo clasifica el mensaje entrante en una categoría o acción antes de invocar un modelo generativo mayor, reduciendo coste y latencia en el primer salto del pipeline.
- Selección de herramientas en agentes ligeros: dado un conjunto fijo de `tools`, el encoder puntúa la acción más probable en lugar de generar un JSON, lo que simplifica la validación y evita alucinaciones de esquema.
- Moderación y enrutado de tickets de soporte en español y portugués: clasificación de peticiones en categorías (facturación, incidencia técnica, cancelación) con latencia baja en CPU o GPU de gama media.
- Control de flujo en sistemas multi-agente: decidir si continuar, delegar o terminar un paso intermedio en un bucle de agente, usando el encoder como cabezal de decisión determinista.
- Clasificación de documentos legales o administrativos de la UE en los tres idiomas europeos soportados (en, es, pt), explotando la cobertura multilingüe de EuroBERT.
- Filtro previo en pipelines RAG: etiquetar consultas como "requiere recuperación" frente a "respondible directo" para ahorrar llamadas al modelo generativo.
- Banco de pruebas comparativo sobre el modelo base: al estar documentado el `base_model` y la operación de `finetune`, sirve como referencia para medir el efecto del ajuste sobre la tarea de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: unos 2,6 GB para 641.387.014 parámetros (641M × 4 bytes); en BF16/FP16, unos 1,3 GB; el tamaño del repositorio es de 1,3 GB, coherente con pesos de precisión media.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y cualquier tarjeta con 4 GB o más en FP16. En INT8 ocuparía unos 0,65 GB y en INT4 unos 0,35 GB, aunque estos formatos no están verificados para esta librería.
- GPU de centro de datos compatibles: A100, H100, L40S y cualquier acelerador con suficiente memoria; el modelo es pequeño para estas tarjetas y su uso principal sería servir muchas peticiones concurrentes.
- Ejecución en CPU viable: por el tamaño (641M parámetros) y la naturaleza de encoder con una sola pasada hacia adelante, es ejecutable en CPU en lotes moderados.
- Opciones de despliegue: la librería declarada es `laya`, no `transformers`. No hay evidencia de exportación a GGUF, ONNX ni de soporte en vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnumbers/Reflex-EuroBERT-610M | 641.387.014 | No disponible | en, es, pt (tag ar) | nnumbers-open-model-license (other) | Gateado en Hugging Face |
| EuroBERT/EuroBERT-610m (base) | 610M nominales | No disponible | Multilingüe europeo | Licencia EuroBERT | Público en Hugging Face |
| Otros clasificadores de decisión para agentes basados en encoders | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con base documental es frente a su propio modelo base: mismo orden de parámetros (610M nominales frente a 641.387.014 declarados) y misma familia idiomática, con la diferencia del ajuste de decisión añadido y de una licencia propia distinta. No se dispone de referencias verificadas a alternativas comparables en la misma tarea.

## Limitaciones y advertencias

- No hay benchmarks públicos: el rendimiento real en clasificación y decisión es desconocido; no debe desplegarse en producción sin validación propia previa.
- Licencia: el modelo está bajo `nnumbers-open-model-license`, una licencia personalizada de tipo "other"; no es automáticamente equivalente a Apache 2.0, MIT ni a la licencia del modelo base EuroBERT. Es imprescindible revisar los términos antes de cualquier uso comercial, ya que el uso comercial puede estar restringido o condicionado.
- El modelo está gateado: el acceso requiere aceptar condiciones en Hugging Face, lo que puede limitar su distribución y su uso en entornos reproducibles y automatizados.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, sin historial de mantenimiento ni problemas reportados que permitan evaluar su robustez.
- Riesgo de alucinación: aunque no genera texto libre, la cabecera de clasificación puede asignar alta confianza a etiquetas incorrectas en dominios fuera del ajuste; conviene calibrar con umbrales y datos propios.
- Sesgos: no hay documentación sobre el corpus de ajuste, el equilibrio de etiquetas ni variantes dialectales dentro del español y el portugués.
- Contexto: la longitud máxima de entrada no está documentada, por lo que los documentos largos pueden truncarse sin aviso según la configuración de carga.
- Idiomas: aunque el tag incluye árabe, el campo de idiomas declara solo en, es y pt; el soporte real de árabe no está verificado.
- Dependencia de la librería `laya`: no es una librería estándar de amplio uso, lo que puede complicar la integración con ecosistemas habituales (`transformers`, `onnxruntime`, `vLLM`).
- Advertencia de trazabilidad: el autor no ha publicado información de entrenamiento ni de evaluación; cualquier afirmación sobre calidad debe considerarse no verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nnumbers/Reflex-EuroBERT-610M
- Modelo base EuroBERT-610m: https://huggingface.co/EuroBERT/EuroBERT-610m
- Paper referenciado en los tags (arXiv:2503.05500): https://arxiv.org/abs/2503.05500
- Paper referenciado en los tags (arXiv:2203.05482): https://arxiv.org/abs/2203.05482
