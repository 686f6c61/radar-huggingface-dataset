# nnumbers/Reflex-Laya-Champion

## Resumen

Reflex-Laya-Champion es un modelo de clasificación de texto desarrollado por nnumbers, afinado a partir del modelo base convaiinnovations/laya. Su propósito es funcionar como modelo de decisión para agentes y uso de herramientas (tool-use), clasificando entradas para determinar acciones dentro de flujos automatizados. Se distribuye en formato safetensors con 321.908.998 parámetros en pesos completos y un repositorio de 0,7 GB.

El modelo se etiqueta con los identificadores laya, reflex, decision-model, agents, tool-use, mmbert y research-checkpoint, lo que indica que se concibe como un checkpoint de investigación orientado a la toma de decisiones en agentes más que como un generador de texto generalista. Su librería asociada es laya y la tarea declarada en el Hub es text-classification.

Su relevancia radica en su carácter especializado: en lugar de competir en generación abierta, aporta un componente ligero y desacoplado para enrutar decisiones en pipelines de agentes. El acceso está restringido (gated) y la licencia es propia (nnumbers-open-model-license), lo que condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: laya, mmbert) |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, es, pt |
| Licencia | nnumbers-open-model-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el procedimiento de entrenamiento. Las etiquetas del Hub apuntan a una base de tipo laya con componentes mmbert, y el modelo se describe como un fine-tune de convaiinnovations/laya orientado a clasificación de texto y decisión en agentes. No se publican en la información proporcionada datos sobre número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El modelo se marca como research-checkpoint, lo que sugiere que su publicación tiene fines de investigación más que de despliegue productivo consolidado.

## Capacidades

- Clasificación de texto: tarea principal declarada en el Hub.
- Toma de decisiones para agentes: etiquetas decision-model y agents.
- Uso de herramientas (tool-use): etiqueta explícita tool-use.
- Multilingüe limitado: inglés, español y portugués.
- Perfil de investigación: etiqueta research-checkpoint.
- No se documentan capacidades de generación abierta, razonamiento extendido, visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Enrutamiento de peticiones en agentes: usar el modelo como clasificador para decidir qué herramienta o acción corresponde a cada entrada del usuario, integrándolo como componente previo a un LLM orquestador.
- Filtrado de intenciones en asistentes conversacionales: clasificar mensajes entrantes en categorías para derivar a flujos específicos, aprovechando el soporte en inglés, español y portugués.
- Control de calidad en pipelines de datos: clasificar textos para detectar categorías o etiquetas antes de alimentar etapas posteriores de un sistema.
- Moderación preliminar: como primera capa de clasificación de contenido en aplicaciones multilingües (en, es, pt).
- Evaluación de decisiones de agentes en investigación: emplear el checkpoint como baseline o comparador en experimentos sobre tool-use y planificación.
- Prototipado de sistemas de recomendación de acciones: clasificar el estado de una conversación para sugerir la siguiente acción dentro de un flujo automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 321,9 millones de parámetros en safetensors en precisión de 16 bits, la inferencia requeriría aproximadamente 0,65 GB de VRAM para los pesos, más overhead de activaciones; no se especifica el tipo de cuantización soportado.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs de consumo como RTX 3060 o superiores, aunque esto es una estimación derivada del recuento de parámetros y no un dato publicado.
- Cabe en GPU de consumo: sí, según la estimación de tamaño, si bien no se confirma oficialmente.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reflex-Laya-Champion | 321,9 M | no disponible | Clasificación / decisión | nnumbers-open-model-license | Gated |
| convaiinnovations/laya (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos comparables de clasificación | no disponible | no disponible | Clasificación | no disponible | no disponible |

No se dispone de información suficiente para identificar alternativas comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de su descarga.
- Licencia propia (nnumbers-open-model-license): es necesario revisar los términos antes de usar comercialmente; las restricciones exactas no se detallan en la información disponible.
- Checkpoint de investigación: no está orientado explícitamente a producción y carece de documentación de robustez.
- Cobertura idiomática limitada a inglés, español y portugués.
- Sin datos de benchmarks ni de evaluación de sesgos, por lo que el riesgo de alucinación o de clasificación errónea no está cuantificado.
- Descargas y likes a cero en el momento de la consulta, sin historial de validación por parte de la comunidad.
- Longitud de contexto no documentada, lo que limita estimar su comportamiento en entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/nnumbers/Reflex-Laya-Champion
- Modelo base: convaiinnovations/laya (referenciado en los metadatos)
- Publicaciones referenciadas en las etiquetas: arXiv:2509.06888 y arXiv:2203.05482
- Licencia: nnumbers-open-model-license (etiqueta license:other)
