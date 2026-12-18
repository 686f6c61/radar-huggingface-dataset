# styal/pointing-halo-contract-thinking

## Resumen

`styal/pointing-halo-contract-thinking` es un modelo de lenguaje afinado mediante supervisión fina (SFT) por el usuario `styal` a partir del modelo base `mistralai/Ministral-3-3B-Reasoning-2512`. Se trata, por tanto, de un derivado de un modelo de 3.000 millones de parámetros de la familia Ministral de Mistral AI, especializado en una tarea concreta que el nombre del repositorio sugiere: el seguimiento de contratos de "pointing halo" con modo de razonamiento (thinking). El modelo se distribuye en formato `safetensors` y es compatible con la librería `transformers` y con endpoints de Hugging Face.

La relevancia de este modelo es limitada y de nicho: no es un modelo fundacional nuevo, sino un ajuste fino experimental con cero descargas y cero "likes" en el momento de la consulta, creado con TRL (versión 1.14.2) y entrenado con las versiones más recientes de Transformers (5.24.1) y PyTorch (2.11.0+cu130). Su interés principal reside en servir como ejemplo de flujo de trabajo SFT sobre un modelo de razonamiento pequeño, no como una alternativa de producción.

La model card es extremadamente escasa: no documenta el dataset de entrenamiento, la licencia efectiva, los idiomas soportados ni resultados de evaluación. Cualquier uso en producción requeriría una validación independiente exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral-3-3B-Reasoning-2512); detalles internos no disponibles |
| Parametros totales | 3B (según el modelo base declarado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | No disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card contiene un campo `licence: license` sin valor real) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `mistralai/Ministral-3-3B-Reasoning-2512`, un transformer decoder-only de 3.000 millones de parámetros de la familia Ministral de Mistral AI, orientado a tareas de razonamiento. No se dispone de información sobre el número de capas, dimensiones de atención, tipo de atención (full o sliding window) ni vocabulario, ya que la model card no los documenta.

El entrenamiento se realizó mediante SFT (supervised fine-tuning) con TRL 1.14.2, sobre un dataset no especificado. No se indica el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas posteriores de RLHF, DPO o RLVR. Tampoco se documenta ninguna innovación técnica propia del ajuste. El nombre del repositorio sugiere que el ajuste se orienta a una tarea de seguimiento de contratos de "pointing halo" con modo de razonamiento, pero no se aporta evidencia ni descripción de dicha tarea.

## Capacidades

- Generación de texto autoregresiva en modo conversacional (la model card muestra un ejemplo con `pipeline("text-generation")` y formato de mensajes con rol `user`).
- Modo de razonamiento (thinking) heredado del modelo base, presumiblemente mediante etiquetas think, aunque no se documenta explícitamente.
- Ajuste específico para una tarea denominada "pointing halo contract", cuyo alcance exacto no se describe.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado (el modelo base está orientado a razonamiento, pero el ajuste SFT podría haber degradado o modificado estas capacidades).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de flujos SFT con TRL: el modelo sirve como referencia reproducible para validar pipelines de ajuste fino supervisado sobre modelos de razonamiento pequeños con las versiones recientes de Transformers y TRL.
- Experimentación académica en tareas de "pointing halo contract": si el ajuste realmente implementa dicha tarea, podría emplearse en investigación sobre seguimiento de instrucciones contractuales o restricciones estructuradas, siempre que se valide su comportamiento.
- Generación de texto conversacional en entornos de prueba: el ejemplo de la model card muestra su uso con `transformers.pipeline` para preguntas abiertas, útil para pruebas de integración de endpoints compatibles con la API de Hugging Face.
- Prototipado de asistentes con modo de razonamiento en local: al derivar de un modelo de 3B, puede ejecutarse en GPUs de consumo para pruebas de concepto de razonamiento en cadena.
- Base para ajustes posteriores: al estar en safetensors y ser compatible con Transformers, puede utilizarse como punto de partida para nuevos SFT o DPO en dominios específicos.
- Comparación de derivados de Ministral: útil para estudiar cómo el SFT afecta a las capacidades de razonamiento del modelo base en tareas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en FP16/BF16 para un modelo de 3B; alrededor de 2-3 GB en cuantización de 4 bits (estimación basada en el tamaño del modelo, no confirmada por el autor).
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A10, L4 o superiores para FP16; GPUs con 8 GB o más para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más en cuantización de 4 bits; en FP16 requiere al menos 8 GB (idealmente 12 GB o más).
- Opciones de despliegue: `transformers` (confirmado por la model card), endpoints compatibles con Hugging Face; vLLM, llama.cpp, Ollama o TGI no están confirmados, aunque el formato safetensors permite su conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| styal/pointing-halo-contract-thinking | 3B | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| mistralai/Ministral-3-3B-Reasoning-2512 (modelo base) | 3B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros derivados SFT de Ministral 3B | 3B | Variable | No disponible | Variable | Hugging Face |

La comparativa detallada con alternativas concretas no está disponible en la información proporcionada. El único punto de referencia claro es el modelo base, del cual este ajuste hereda tamaño y arquitectura.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que no es posible evaluar sesgos introducidos por el ajuste.
- Riesgo de alucinación: inherente a los modelos de 3B y potencialmente incrementado por un SFT sobre datos no verificados.
- Limitaciones de contexto e idioma: no documentadas; deben validarse empíricamente antes de cualquier uso.
- Restricciones de licencia: el campo de licencia está vacío (`licence: license`), lo que impide determinar si el uso comercial está permitido. Es imprescindible contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue.
- El modelo tiene cero descargas y cero "likes", sin evidencia de validación por parte de la comunidad.
- El ajuste podría haber degradado capacidades del modelo base (razonamiento, multilingüismo, tool calling) al no documentarse el alcance del SFT.
- No se han publicado evaluaciones de seguridad, toxicidad ni robustez.
- Para producción, se recomienda tratar este modelo como experimental y no como una alternativa validada.

## Enlaces

- Hugging Face: https://huggingface.co/styal/pointing-halo-contract-thinking
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
