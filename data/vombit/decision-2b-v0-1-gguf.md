# Vombit/decision-2b-v0.1-GGUF

## Resumen

decision-2b-v0.1-GGUF es la exportación cuantizada en Q4_K_M del modelo decision-2b-v0.1, un modelo de decisión estructurada desarrollado por Vombit a partir de Qwen3.5-2B. A diferencia de un modelo conversacional convencional, no genera respuestas de chat: incorpora una cabeza de decisión Clef que puntúa directamente opciones definidas por un esquema, devolviendo la opción seleccionada, su confianza y las probabilidades por opción. Está pensado para clasificación y enrutamiento estructurado, por ejemplo la triage de peticiones de soporte.

El modelo cuenta con 1.912.297.796 parámetros (aproximadamente 1,9 mil millones) y se distribuye bajo licencia Apache 2.0. El repositorio GGUF ocupa 1,7 GB e incluye el backbone cuantizado junto con la cabeza de decisión, además de un proyector de visión opcional en Q8_0 y un fichero de metadatos de exportación. Los pesos completos en safetensors y el cargador en Python se publican por separado en el repositorio base.

Su relevancia práctica radica en que aborda un problema distinto al de la generación de texto: convertir un estado en lenguaje natural en una decisión discreta y auditable. Soporta tres tipos de pregunta (choice con opciones nombradas, noul con probabilidad verdadera y score con valor esperado sobre niveles ordenados). El principal requisito es usar un runtime que soporte explícitamente la arquitectura Clef y su cabeza de decisión; la compatibilidad con GGUF conversacionales convencionales no garantiza que funcione.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B con cabeza de decisión Clef (joint schema decision head) |
| Parametros totales | 1.912.297.796 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (backbone y cabeza de decisión); proyector de visión opcional en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model-Q4_K_M.gguf, mmproj-Q8_0.gguf); safetensors en el repositorio base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B (upstream Qwen/Qwen3.5-2B y unsloth/Qwen3.5-2B) y le añade una cabeza de decisión Clef que opera sobre un esquema conjunto. En lugar de decodificar texto token a token, evalúa preguntas definidas por el usuario con sus criterios y devuelve una distribución de probabilidad sobre las opciones. La exportación GGUF incluye tanto el backbone cuantizado como esa cabeza de decisión, lo que implica que el runtime debe reconocer la arquitectura Clef para cargar el modelo correctamente.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla innovaciones de decodificación ni mecanismos de atención específicos más allá de la herencia de Qwen3.5. El repositorio incluye un fichero NOTICE con la procedencia y las modificaciones, y la evaluación publicada se realizó íntegramente sobre esta exportación Q4_K_M mediante la API de decisión Clef, sin ejemplos few-shot, recuperación, herramientas ni respuestas generadas.

## Capacidades

- Decisión estructurada sobre esquemas: responde preguntas de tipo choice (opciones nombradas con criterios), noul (probabilidad verdadera) y score (valor esperado sobre niveles ordenados).
- Clasificación y enrutamiento: diseñado para asignar un estado de entrada a una categoría o ruta predefinida.
- Salida con confianza: devuelve la opción seleccionada, la confianza y las probabilidades por opción.
- Soporte de visión opcional mediante el proyector mmproj-Q8_0.gguf, aunque no se evaluó en los benchmarks de texto.
- Integración vía endpoint /v1/systemone de un runtime compatible con Clef.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada (el modelo no genera texto ni ejecuta herramientas).

## Casos de uso

- Triage de soporte al cliente: el modelo recibe el estado de la conversación y decide, por ejemplo, si el cliente solicita un operador humano, devolviendo la opción y su probabilidad para enrutar el ticket.
- Enrutamiento de peticiones en pipelines internos: clasificar solicitudes entrantes en categorías definidas por esquema antes de derivarlas al servicio correspondiente.
- Moderación y etiquetado: asignar etiquetas discretas a contenidos según criterios explícitos, aprovechando la salida probabilística por opción.
- Encuestas y valoraciones: usar preguntas de tipo score para obtener un valor esperado sobre escalas ordenadas a partir de texto libre.
- Verificación de condiciones booleanas: responder preguntas sí/no (tipo choice o noul) sobre afirmaciones, útil en validaciones automáticas.
- Clasificación de documentos o correos: decidir la categoría de un mensaje con criterios definidos y umbral de confianza configurable.
- Automatización de decisiones con umbral: combinar la confianza devuelta con una política de escalado a revisión humana cuando la probabilidad no supere un umbral.

## Benchmarks y rendimiento

Evaluación publicada sobre la exportación Q4_K_M con la API de decisión Clef, sin few-shot, recuperación ni herramientas:

| Benchmark | Split | Correctas / total | Precision | Intervalo Wilson 95% |
|---|---|---:|---:|---:|
| ARC-Easy | test | 2.088 / 2.376 | 87,88% | 86,50–89,13% |
| ARC-Challenge | test | 860 / 1.172 | 73,38% | 70,78–75,83% |
| BoolQ | validation | 2.667 / 3.270 | 81,56% | 80,19–82,85% |

Calibración (ECE de 10 bins, menor es mejor): 0,2112 en ARC-Easy, 0,1756 en ARC-Challenge y 0,0815 en BoolQ. El SHA256 del fichero evaluado es 50640bde1b0a6140a60c24b1276c293a17a4c657ef1ad0673a5152e8ebe38cc8. No se incluye comparación con el modelo base ni benchmark completo en BF16.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa aproximadamente 1,7 GB en el repositorio; la inferencia requiere espacio adicional para el contexto y el proyector de visión opcional (Q8_0).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, un modelo de 1,9 mil millones de parámetros en Q4_K_M es apto para GPUs de consumo.
- GPU de consumo: cabe en GPUs consumer con VRAM suficiente para el fichero y el contexto; no se especifican modelos concretos.
- Despliegue: requiere un runtime que soporte explícitamente la arquitectura Clef y su cabeza de decisión, con el endpoint /v1/systemone. No se garantiza compatibilidad con runtimes GGUF conversacionales estándar (llama.cpp, Ollama, vLLM, TGI) salvo que soporten Clef.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decision-2b-v0.1 (este) | 1.912.297.796 | no disponible | Decisión estructurada con cabeza Clef | Apache 2.0 | GGUF Q4_K_M y safetensors |
| Qwen3.5-2B (base) | ~2B | no disponible | Generación de texto conversacional | no disponible en esta ficha | safetensors |
| Alternativas de clasificación de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones publicadas no garantizan fiabilidad en enrutamiento de producción ni descartan contaminación de benchmarks.
- No se incluye comparación con el modelo base ni evaluación completa en BF16.
- No se evaluaron la calidad multimodal, las preguntas de tipo score ni la robustez frente a inyección de prompts.
- La confianza es dependiente de la tarea: el ECE de 0,2112 en ARC-Easy indica calibración deficiente; no debe tratarse toda probabilidad devuelta como confianza calibrada.
- El modelo no genera texto: usarlo como chat convencional no es su función y puede fallar.
- Requiere un runtime compatible con Clef; la compatibilidad con GGUF estándar no está garantizada.
- Idiomas soportados y sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial sujeto a sus términos; deben conservarse los avisos y el fichero NOTICE al redistribuir.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Vombit/decision-2b-v0.1-GGUF
- Repositorio base (safetensors y cargador Python): https://huggingface.co/Vombit/decision-2b-v0.1
- Upstream Qwen3.5-2B (Qwen): https://huggingface.co/Qwen/Qwen3.5-2B
- Upstream Qwen3.5-2B (unsloth): https://huggingface.co/unsloth/Qwen3.5-2B
- Autor: https://huggingface.co/Vombit
