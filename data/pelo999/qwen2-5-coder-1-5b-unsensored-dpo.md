# Pelo999/Qwen2.5-Coder-1.5B-Unsensored-DPO

## Resumen

Pelo999/Qwen2.5-Coder-1.5B-Unsensored-DPO es un ajuste fino del modelo base Qwen2.5-Coder-1.5B, desarrollado por el usuario Pelo999 y publicado en Hugging Face. El nombre indica dos intervenciones sobre el modelo original: un proceso de "unsensoring" (eliminacion o atenuacion de los mecanismos de rechazo y filtros de contenido) y un entrenamiento posterior mediante DPO (Direct Preference Optimization), tecnicamente habilitado por la libreria TRL que aparece en las etiquetas del repositorio. El modelo esta pensado para generacion de texto conversacional, con enfasis declarado en tareas de codigo por herencia de la familia Qwen2.5-Coder.

El modelo tiene 1.543.714.304 parametros totales (aproximadamente 1,5 mil millones), segun los pesos en safetensors del repositorio, que ocupa 3,1 GB. Se distribuye en formato safetensors y es compatible con transformers y text-generation-inference. La model card del autor es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva sobre datos de entrenamiento, hiperparametros de DPO, licencia ni idiomas soportados.

La relevancia de esta ficha es limitada y fundamentalmente critica: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin documentacion tecnica verificable y con un nombre que sugiere la eliminacion deliberada de salvaguardas. Cualquier evaluacion en produccion deberia tratar estos pesos como no auditados y asumir los riesgos propios de un modelo sin filtros de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B soporta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser un modelo transformers en safetensors es cuantizable a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-1.5B, un transformer decoder-only denso de la familia Qwen2, con atencion causal estandar y sin componentes MoE ni SSM. El repositorio incluye la etiqueta `qwen2` y el pipeline `text-generation`, lo que confirma la familia arquitectonica, pero no aporta detalles sobre configuracion de capas, dimensiones ocultas ni cabezas de atencion para este ajuste concreto.

El entrenamiento declarado consiste en un ajuste fino con DPO (Direct Preference Optimization) sobre el modelo base, segun las etiquetas `trl` y `dpo` y el sufijo del nombre. No se especifica el dataset de preferencias utilizado, el numero de pasos, la tasa de aprendizaje, el valor de beta ni la composicion del conjunto de datos. Tampoco se documenta el procedimiento de "unsensoring": no hay informacion sobre si se realizo mediante fine-tuning supervisado, DPO con pares de preferencia que penalizan rechazos, o ambas tecnicas. No hay datos sobre tokens de entrenamiento, mezcla de datos ni uso de RLHF adicional.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-Coder.
- Generacion y completado de codigo en multiples lenguajes de programacion, por herencia de la familia Coder.
- Razonamiento sobre fragmentos de codigo y explicacion de logica de programacion.
- Respuesta a instrucciones sin los rechazos tipicos del modelo base, segun la intencion declarada del ajuste "unsensored".
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este ajuste concreto (el modelo base Qwen2.5 lo soporta, pero no se confirma tras el DPO).
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este ajuste.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles; el modelo base no es multimodal.

## Casos de uso

- Prototipado rapido de asistentes de codigo en local: el tamano de 1,5 mil millones de parametros permite ejecutar el modelo en una GPU de consumo con cuantizacion de 4 bits, lo que lo hace util para experimentar con autocompletado y explicacion de codigo en entornos de desarrollo sin conexion.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de como el DPO puede modificar el comportamiento de rechazo de un modelo base, permitiendo comparar respuestas antes y despues del ajuste en un entorno controlado.
- Generacion de texto creativo sin restricciones tematicas: para proyectos de escritura que requieren respuestas sin filtros de contenido, siempre que el operador asuma la responsabilidad legal y etica del uso.
- Fine-tuning posterior como base: al ser un checkpoint de 1,5B en safetensors, puede servir como punto de partida para experimentos de DPO adicionales con TRL en hardware modesto.
- Evaluacion comparativa de tecnicas de desalineacion: util en laboratorios que estudian la robustez de los filtros de seguridad frente a ajustes con preferencias.
- Despliegue de bajo coste en entornos con recursos limitados: con text-generation-inference o llama.cpp tras conversion a GGUF, puede servir respuestas de codigo con latencia baja en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en fp16 (tamano de los pesos en safetensors); alrededor de 1,5-2 GB en cuantizacion de 4 bits; en torno a 0,8-1 GB en cuantizacion de 3 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas, y en algunas integradas con 8 GB compartidos.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` presente), vLLM, llama.cpp y Ollama tras conversion a GGUF; el repositorio solo incluye safetensors, por lo que la conversion a GGUF es un paso previo necesario.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pelo999/Qwen2.5-Coder-1.5B-Unsensored-DPO | 1,54B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-Coder-1.5B (base oficial) | 1,54B | 32.768 tokens | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-1.5B-Instruct (oficial) | 1,54B | 32.768 tokens | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16.384 tokens | DeepSeek License | Hugging Face |

La comparativa se limita a parametros, contexto y licencia porque no hay datos de rendimiento publicados para el ajuste de Pelo999. Frente al modelo base, la diferencia principal es el ajuste DPO y la eliminacion de filtros, no una mejora de capacidad.

## Limitaciones y advertencias

- Modelo sin documentacion tecnica: la model card es la plantilla autogenerada y no aporta datos de entrenamiento, evaluacion ni uso previsto.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion por terceros.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo base Qwen2.5-Coder-1.5B se distribuye bajo Apache 2.0, pero el ajuste no declara licencia propia.
- Riesgo elevado de alucinacion: al ser un modelo de 1,5B sin evaluacion publicada, la fiabilidad en tareas de codigo y razonamiento es incierta.
- Eliminacion deliberada de salvaguardas: el sufijo "Unsensored" indica que el modelo puede generar contenido que el modelo base rechazaria, con implicaciones legales y de seguridad.
- Sesgos desconocidos: no se ha realizado ninguna evaluacion de sesgos sobre este ajuste.
- Idiomas no documentados: no se puede confirmar el soporte multilingue ni la calidad en castellano.
- Contexto no confirmado: aunque el modelo base soporta 32.768 tokens, no hay garantia de que el ajuste DPO preserve esa ventana.
- No apto para produccion sin auditoria: la ausencia de benchmarks, licencia y documentacion desaconseja su uso en sistemas criticos.

## Enlaces

- Hugging Face: https://huggingface.co/Pelo999/Qwen2.5-Coder-1.5B-Unsensored-DPO
- Modelo base de referencia (familia Qwen2.5-Coder): https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Articulo citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Libreria TRL (mencionada en las etiquetas): https://github.com/huggingface/trl
