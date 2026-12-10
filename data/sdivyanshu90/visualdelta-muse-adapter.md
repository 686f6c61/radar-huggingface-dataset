# sdivyanshu90/visualdelta-muse-adapter

## Resumen

VisualDelta Muse adapter es un adaptador LoRA de rango 16 entrenado sobre el modelo base meta-models/Muse-Glimmer-30B, publicado por el usuario sdivyanshu90 bajo licencia Apache 2.0. El adaptador forma parte del proyecto VisualDelta, cuyo objetivo es la inspección de diagramas de flujo de trabajo (workflows) para determinar el estado de bypass de nodos concretos en dos versiones de una misma imagen. El entrenamiento se realizó mediante SFT (supervised fine-tuning) durante 300 pasos sobre el checkpoint 1297fd7dfeac4598948a5d15886968435c81c2b7 del modelo base.

El adaptador está empaquetado en formato PEFT (safetensors) y ocupa aproximadamente 0,1 GB en el repositorio, lo que es coherente con un LoRA de rango 16 sobre un modelo de 30B de parámetros. La tarea que aborda es una clasificación binaria emparejada dentro de una gramática visual concreta: diagramas generados con tres nodos y un posible bypass. El propio autor advierte que los diagramas dibujados de forma independiente y los grafos de mayor tamaño no han sido evaluados, lo que acota estrictamente el dominio de validez declarado.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador de nicho para inspección visual de workflows; por otro, ilustra el patrón de publicación de adaptadores PEFT que dependen de un modelo base propietario o no disponible públicamente, lo que condiciona su reproducibilidad. No se dispone de información sobre el pipeline, los idiomas soportados ni métricas de rendimiento publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal (modelo base Muse-Glimmer-30B) |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el modelo base tiene 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo base meta-models/Muse-Glimmer-30B, identificado por el commit 1297fd7dfeac4598948a5d15886968435c81c2b7. El entrenamiento consistió en SFT durante 300 pasos, un régimen corto y muy focalizado, coherente con una tarea de clasificación binaria emparejada sobre una gramática visual restringida. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO; tampoco se detalla la configuración de hiperparámetros más allá del rango y el número de pasos.

La tarea de entrenamiento se describe como la inspección de dos versiones de un workflow para identificar el estado de bypass en cada imagen. El generador de imágenes emplea tres nodos y un posible bypass, de modo que el espacio de entrada está acotado a esa plantilla. El autor declara explícitamente que los diagramas dibujados de forma independiente y los grafos de mayor tamaño no han sido probados, lo que sugiere que el adaptador ha aprendido sesgos específicos de la distribución sintética de entrenamiento y no una capacidad general de comprensión de diagramas.

## Capacidades

- Inspección de pares de imágenes de workflows generados con una plantilla fija de tres nodos y un posible bypass.
- Clasificación binaria del estado de bypass en cada una de las dos imágenes del par.
- Razonamiento visual acotado al dominio de la gramática de diagramas descrita en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking mode, audio, etc.) más allá de la capacidad visual heredada del modelo base.

## Casos de uso

- Auditoría de pipelines de automatización visual: el adaptador puede comparar dos versiones de un workflow de tres nodos y señalar si un nodo ha quedado en estado de bypass, útil para revisar cambios en herramientas de orquestación con representación gráfica.
- Control de calidad en generación de diagramas: integrado en un pipeline que genere workflows sintéticos, el adaptador puede verificar que el estado de bypass esperado se refleja correctamente en la imagen producida.
- Detección de regresiones en plantillas de workflow: al comparar la versión antigua y la nueva de un diagrama, el adaptador permite detectar cambios no intencionados en el estado de bypass de un nodo.
- Etiquetado asistido de datasets visuales: el adaptador puede preetiquetar pares de imágenes con el estado de bypass, reduciendo el coste de anotación manual en dominios que compartan la misma gramática visual.
- Validación en sistemas de documentación técnica: para equipos que mantienen diagramas de proceso versionados, el adaptador puede señalar discrepancias de bypass entre revisiones antes de publicar la documentación.
- Prueba de concepto en investigación sobre adaptadores visuales: sirve como ejemplo reproducible de LoRA de rango 16 sobre un modelo de 30B para tareas de clasificación binaria emparejada, útil para estudiar el efecto del SFT corto en dominios restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa aproximadamente 0,1 GB, pero requiere cargar el modelo base Muse-Glimmer-30B para la inferencia.
- VRAM estimada para el modelo base en precisión completa (FP16/BF16): en torno a 60 GB, lo que exige GPUs de clase A100 80GB o H100.
- Con cuantización de 8 bits, la VRAM estimada se reduce a unos 30-35 GB, viable en A100 40GB o en configuraciones multi-GPU consumer.
- Con cuantización de 4 bits, la VRAM estimada ronda los 16-20 GB, lo que permitiría su uso en una RTX 4090 (24 GB) o RTX 3090.
- Opciones de despliegue: PEFT sobre transformers, vLLM con soporte de adaptadores, TGI y llama.cpp si el modelo base dispone de conversión GGUF (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisualDelta Muse adapter | LoRA r16 sobre 30B | no disponible | Clasificación binaria de bypass en workflows | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre adaptadores o modelos comparables en la misma categoría de inspección visual de workflows con clasificación binaria emparejada.

## Limitaciones y advertencias

- El adaptador solo ha sido entrenado y descrito para diagramas generados con tres nodos y un posible bypass; los diagramas dibujados de forma independiente y los grafos de mayor tamaño no han sido evaluados.
- El entrenamiento de 300 pasos sobre un LoRA de rango 16 es muy corto, lo que incrementa el riesgo de sobreajuste a la plantilla sintética y de baja generalización.
- No se documentan sesgos conocidos, pero al ser un adaptador visual sobre un modelo base no inspeccionado, puede heredar sesgos de este último.
- Riesgo de alucinación: en tareas de clasificación visual fuera de la distribución de entrenamiento, el modelo puede producir etiquetas plausibles pero incorrectas sin señal de incertidumbre.
- La licencia Apache 2.0 del adaptador no garantiza que el modelo base Muse-Glimmer-30B tenga la misma licencia; es responsabilidad del usuario verificar los términos del modelo base antes de un uso comercial.
- No se especifican idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- La reproducibilidad depende de la disponibilidad del checkpoint exacto del modelo base (1297fd7dfeac4598948a5d15886968435c81c2b7); si este no es accesible, el adaptador no puede utilizarse.
- No hay métricas publicadas de precisión, recall ni F1, por lo que no es posible evaluar su calidad antes de desplegarlo.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/sdivyanshu90/visualdelta-muse-adapter
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Writeup público del proyecto: https://huggingface.co/spaces/sdivyanshu90/visualdelta-muse-halo
