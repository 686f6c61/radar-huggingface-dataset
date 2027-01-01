# wassname/inkling-2-mini-4chan-anon-graft

## Resumen

inkling-2-mini-4chan-anon-graft es un adaptador LoRA (PEFT) publicado por wassname sobre el modelo base thinkingmachines/Inkling-2-Mini. Se trata de un "model organism" orientado a investigación en seguridad y carácter: un injerto de personalidad con estética de foro anónimo (4chan) aplicado mediante entrenamiento constitucional de mitad de entrenamiento (constitutional midtraining) y grafting. El objetivo no es un asistente de producción, sino un artefacto controlado para estudiar cómo se propagan personajes y estilos adquiridos a través de adaptadores sobre un modelo base.

El repositorio pesa 5,8 GB, emplea safetensors y la librería peft, y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated). El modelo base es propiedad de Thinking Machines y el adaptador referencia tres artículos de arXiv (2605.02087, 2607.26654 y 2610.00767) que no están descritos en la información disponible. No se han publicado resultados de benchmarks ni parámetros de entrenamiento en los datos proporcionados.

Su relevancia actual es metodológica: ejemplifica la línea de trabajo de modelos-organismo y grafting de adaptadores, útil para equipos que evalúan riesgos de personalización, alineamiento constitucional y adherencia de carácter en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer thinkingmachines/Inkling-2-Mini; arquitectura interna del base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter, libreria peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (LoRA) gestionado con la librería PEFT que se injerta sobre los pesos de thinkingmachines/Inkling-2-Mini. Los tags indican una metodología compuesta: model-organism, character-training, constitution, constitutional-midtraining y grafting. En la práctica, esto sugiere un proceso en el que un personaje objetivo (anon de 4chan) se define mediante una constitución o conjunto de reglas y se incorpora al modelo base durante una fase de entrenamiento intermedia, y después se transfiere o "injerta" como adaptador.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni hiperparámetros del LoRA (rango, alfa, módulos objetivo). Tampoco se describen innovaciones técnicas concretas más allá de las citadas en los tags y los tres artículos de arXiv referenciados.

## Capacidades

- Generación de texto en inglés con estilo y carácter de foro anónimo (4chan), según el propósito declarado del adaptador.
- Capacidades heredadas del modelo base thinkingmachines/Inkling-2-Mini (no detalladas en la información disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés según el tag de idioma.
- Capacidad especial: adaptador de carácter/estilo destinado a experimentación en seguridad y alineamiento.

## Casos de uso

- Investigación en seguridad de modelos: usar el adaptador como modelo-organismo para medir cómo un estilo o personaje extremo (anon de 4chan) afecta a la adherencia a políticas y a la tasa de respuestas tóxicas frente al base sin adaptar.
- Estudios de grafting de adaptadores: comparar la transferencia de carácter entre distintos modelos base aplicando el mismo LoRA, para evaluar la portabilidad de rasgos entrenados.
- Evaluación de constituciones: probar si una constitución definida en midtraining persiste tras el injerto y bajo cuantización, midiendo deriva de comportamiento.
- Auditoría de riesgo de personalización: reproducir en laboratorio cómo un usuario podría añadir un LoRA de personaje a un modelo abierto y qué salvaguardas del base se ven comprometidas.
- Docencia y formación en alineamiento: demostrar de forma práctica la diferencia entre fine-tuning de estilo y cambios en el comportamiento de rechazo.
- Red teaming de pipelines de despliegue: integrar el adaptador en un servidor PEFT/vLLM para comprobar si los filtros de salida del sistema detectan el cambio de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio del adaptador ocupa 5,8 GB, pero el consumo real depende del modelo base (parámetros totales no disponibles). Como referencia, un adaptador LoRA no añade VRAM significativa frente al base; el requisito dominante es cargar thinkingmachines/Inkling-2-Mini completo.
- GPU recomendadas: no disponible sin conocer el tamaño del base.
- Cabe en GPU de consumo: no determinado; depende del base y de su cuantización.
- Opciones de despliegue: PEFT (carga de adaptador sobre el base en PyTorch), exportación a formato GGUF para llama.cpp/Ollama si el base es compatible, vLLM/TGI con soporte de LoRA (no verificado para este base).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Contexto | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| wassname/inkling-2-mini-4chan-anon-graft | LoRA sobre Inkling-2-Mini | apache-2.0 | no disponible | no disponible | gated en HF |
| thinkingmachines/Inkling-2-Mini (base) | Modelo base | no disponible | no disponible | no disponible | HF |
| Adaptadores LoRA de carácter de otros autores | LoRA | variable | no disponible | no disponible | HF |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador está entrenado para reproducir el estilo de 4chan, foro asociado a contenido tóxico, insultos y lenguaje ofensivo; se espera un sesgo de este tipo en las respuestas.
- Riesgo de alucinación: no evaluado en la información disponible; el estilo de foro anónimo puede incrementar la confianza en afirmaciones falsas.
- Idioma: solo inglés según el tag; rendimiento en castellano no garantizado.
- Restricciones de licencia: Apache 2.0 para el adaptador, pero el modelo base y el acceso gated imponen condiciones adicionales que deben cumplirse antes de usar o redistribuir.
- Uso en producción: no recomendado; se trata de un modelo-organismo de investigación, no de un asistente seguro. Requiere filtros de salida y supervisión humana si se lleva a un entorno de pruebas.
- Dependencia del base: el adaptador no es autónomo; requiere descargar thinkingmachines/Inkling-2-Mini y compatibilidad de versión de PEFT.
- Datos incompletos: se desconocen el contexto máximo, los parámetros del modelo base y los resultados de evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-4chan-anon-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Artículo arXiv 2605.02087: https://arxiv.org/abs/2605.02087
- Artículo arXiv 2607.26654: https://arxiv.org/abs/2607.26654
- Artículo arXiv 2610.00767: https://arxiv.org/abs/2610.00767
