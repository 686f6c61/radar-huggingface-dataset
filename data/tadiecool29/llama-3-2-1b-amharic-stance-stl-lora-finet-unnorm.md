# tadiecool29/Llama-3.2-1B-Amharic-Stance-STL-LoRA-FineT-UnNorm

## Resumen

Este modelo es un adaptador LoRA para detección de postura (stance detection) en amárico, desarrollado por el usuario tadiecool29 sobre el modelo base rasyosef/Llama-3.2-1B-Amharic-Instruct, que a su vez deriva del Llama 3.2 de 1B parámetros de Meta. El adaptador está entrenado para clasificar la postura en textos políticos en amárico, una tarea de clasificación de texto con relevancia directa para el análisis de opinión y el estudio de discurso político en lenguas de bajos recursos. Resuelve el problema de la escasez de herramientas de procesamiento de lenguaje natural especializadas en amárico para tareas de clasificación fina.

El modelo se distribuye como un adaptador PEFT (LoRA) de aproximadamente 0,1 GB, no como un modelo completo, y requiere cargar el modelo base para su uso. Se entrenó sobre el dataset AmPolSS_Unnormalized con una configuración de LoRA de rango 16 y alpha 32, aplicada a los módulos de atención y MLP. La selección del checkpoint se hizo por F1 de postura en validación, no por pérdida, lo que indica un cuidado metodológico orientado a la métrica final.

Es relevante ahora porque demuestra que es posible adaptar modelos pequeños (1B) a tareas específicas de clasificación en lenguas de bajos recursos con recursos computacionales modestos, y porque publica métricas de validación y entrenamiento detalladas que permiten evaluar su robustez y sus limitaciones antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA (PEFT) |
| Parametros totales | 1B en el modelo base; el adaptador LoRA no disponible (r=16 sobre 7 módulos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia usada en entrenamiento); contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en bf16, sin QLoRA) |
| Idiomas soportados | Amárico (am) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tarea | Clasificación de texto (detección de postura) |
| Dataset de entrenamiento | tadiecool29/AmPolSS_Unnormalized |
| Modelo base | rasyosef/Llama-3.2-1B-Amharic-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Llama 3.2 con 1B parámetros, concretamente la variante ajustada para amárico por rasyosef. La adaptación se realiza mediante LoRA con rango 16, alpha 32 y dropout 0,05, aplicada a los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, es decir, a toda la atención y a las capas MLP. No se usó cuantización de 4 bits (no es QLoRA), y el entrenamiento se hizo en precisión bf16.

El entrenamiento se configuró para un máximo de 5 épocas, con parada temprana tras 4 épocas completadas (paciencia de 1 época sobre el F1 de postura en validación). Se usó batch size por dispositivo de 4, acumulación de gradientes de 4 (batch efectivo de 16), learning rate de 2e-4, longitud máxima de secuencia de 256 y semilla 42. El mejor checkpoint fue el 754, con un F1 de postura en validación de 0,7829. La selección del checkpoint se basó en la métrica F1 de validación, no en la pérdida, lo que es coherente con la tarea de clasificación. Las versiones de framework fueron transformers 5.26.0, peft 0.22.0 y torch 2.14.1+cu130.

## Capacidades

- Clasificación de texto para detección de postura (stance detection) en amárico, orientada a textos políticos.
- Entrenado específicamente sobre el dataset AmPolSS_Unnormalized, con datos no normalizados (sin normalización lingüística previa).
- Salida de clasificación de una sola tarea (single-task); no se documentan capacidades de generación, razonamiento, código o matemáticas en la información proporcionada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al amárico según la model card; el modelo base podría tener capacidades adicionales, pero no se declaran para este adaptador.
- No se documentan modos especiales (thinking mode, visión, audio) en la información disponible.

## Casos de uso

- Análisis de discurso político en amárico: el adaptador clasifica la postura de textos políticos, lo que permite monitorizar la orientación de medios y redes sociales en amárico con un modelo de 1B parámetros y bajo coste de inferencia.
- Investigación en ciencias sociales: permite etiquetar grandes corpus de texto político en amárico para estudios de opinión, polarización o framing, usando el adaptador sobre el modelo base en un pipeline de clasificación por lotes.
- Moderación de contenido en plataformas: puede integrarse como clasificador de postura para detectar discursos con orientación política concreta en contenido en amárico, con la cautela de que no se ha evaluado su robustez fuera del dominio político.
- Análisis de sentimiento y postura en redes sociales: al estar entrenado sobre datos no normalizados, es adecuado para texto informal de redes sociales en amárico, donde la normalización ortográfica suele ser inconsistente.
- Enriquecimiento de datasets para entrenamiento: las predicciones del adaptador pueden usarse para preetiquetar corpus en amárico y acelerar la anotación humana en proyectos de NLP de bajos recursos.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 1B, puede ejecutarse en una sola GPU consumer, lo que facilita su uso en laboratorios o instituciones con infraestructura modesta.
- Evaluación comparativa de adaptaciones LoRA: sirve como referencia reproducible para estudiar el efecto de la selección de checkpoint por F1 frente a pérdida en tareas de clasificación en lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Stance Accuracy (eval) | 0,7643 |
| Stance Macro-F1 (eval) | 0,7694 |
| Loss (eval) | 0,1401 |
| Mejor F1 de validación (checkpoint 754) | 0,7829 |

Evolución durante el entrenamiento:

| Epoca | Training loss | Validation loss | Stance accuracy | Stance F1 |
|---:|---:|---:|---:|---:|
| 1 | 0,1225 | 0,1317 | 0,7307 | 0,7406 |
| 2 | 0,0895 | 0,1401 | 0,7756 | 0,7829 |
| 3 | 0,0145 | 0,2307 | 0,7556 | 0,7637 |
| 4 | 0,0093 | 0,2831 | 0,7544 | 0,7654 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 1B parámetros más un adaptador LoRA, la inferencia en bf16 requiere aproximadamente 2-3 GB de VRAM, y en cuantización de 8 bits o 4 bits podría reducirse aún más (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base, cabría en GPU consumer como RTX 3060, RTX 4060, RTX 4090, así como en A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque el dato no está confirmado en la model card.
- Opciones de despliegue: el adaptador es compatible con la librería PEFT; puede cargarse con transformers + peft. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de detección de postura en amárico en la información proporcionada. Como referencia estructural, se puede comparar con el propio modelo base y con adaptadores LoRA genéricos, pero no hay datos de rendimiento de alternativas en la misma tarea.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tadiecool29/Llama-3.2-1B-Amharic-Stance-STL-LoRA-FineT-UnNorm | 1B (base) + LoRA | 256 (entrenamiento) | Clasificación de postura en amárico | other | Hugging Face |
| rasyosef/Llama-3.2-1B-Amharic-Instruct | 1B | No disponible | Instrucciones en amárico | No disponible | Hugging Face |
| Alternativas de stance detection en amárico | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo no ha sido evaluado para robustez fuera del dominio político, ni en otros dialectos o registros del amárico, ni frente a entradas adversarias.
- Riesgo de alucinación y de clasificaciones erróneas en textos que se alejen de la distribución del dataset AmPolSS_Unnormalized.
- La longitud de contexto usada en entrenamiento es de solo 256 tokens, por lo que textos más largos pueden truncarse y perder información relevante para la clasificación.
- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base rasyosef/Llama-3.2-1B-Amharic-Instruct, lo que añade dependencia y complejidad de despliegue.
- La licencia es "other", lo que implica que las condiciones de uso comercial no están claramente especificadas en la información disponible; es necesario consultar los términos del modelo base y del adaptador antes de usarlo en producción.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El modelo está especializado en una única tarea (single-task) y un único idioma (amárico), por lo que no debe esperarse un rendimiento generalista.
- No se documentan sesgos específicos, pero al entrenarse sobre textos políticos puede heredar sesgos del corpus de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadiecool29/Llama-3.2-1B-Amharic-Stance-STL-LoRA-FineT-UnNorm
- Modelo base: https://huggingface.co/rasyosef/Llama-3.2-1B-Amharic-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/tadiecool29/AmPolSS_Unnormalized
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
