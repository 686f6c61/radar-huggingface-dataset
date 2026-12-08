# thousandml/Inkling-2-Mini-CQ-4bit

## Resumen

Inkling 2 Mini CQ 4-bit es una versión cuantizada del modelo thinkingmachines/Inkling-2-Mini, un mixture of experts (MoE) "looped" de 26.000 millones de parámetros. La cuantización la firma thousandml mediante su método CQ, que no requiere datos de calibración y deja el checkpoint en unos 15,4 GB (frente al tamaño del modelo original en 16 bits). El resultado es un modelo que se puede servir y afinar en una única GPU de 48 GB, algo que el autor verificó en una A40.

La relevancia práctica está en el binomio cuantización + adaptadores: el repositorio incluye instrucciones para servir el modelo con Transformers (endpoint compatible con OpenAI) y para entrenar adaptadores GCMP sobre la base ya cuantizada, manteniendo los expertos enrutados congelados en CQ. Es, por tanto, una propuesta orientada a experimentación y ajuste fino en hardware relativamente modesto para el tamaño del modelo.

Conviene tener presente que esta ficha describe un artefacto de cuantización, no el modelo original: muchas especificaciones del modelo base (contexto, idiomas, benchmarks) no se detallan en la información disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) "looped" (modelo base Inkling 2 Mini); cuantización CQ de thousandml |
| Parametros totales | 1.330.692.096 (dato de safetensors del repo cuantizado); el modelo base se describe como MoE de 26B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CQ 4-bit (capas de atención y expertos enrutados); embeddings, norms, routers, capa de salida y encoder de visión en 16-bit |
| Idiomas soportados | no disponible |
| Licencia | inkling (hereda la del modelo base; componentes de Training Factory con su propia licencia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts con arquitectura "looped", es decir, con bloques que se reutilizan en varias pasadas, según la model card. La versión de este repositorio aplica cuantización CQ de 4 bits sin calibración: las capas de atención y todos los expertos enrutados se almacenan en 4 bits, mientras que embeddings, normas, routers, la capa de salida y el encoder de visión permanecen en 16 bits. Además, cualquier matriz cuya cuantización supere un error de -22 dB (error cuadrático medio normalizado) se mantiene automáticamente en 16 bits.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). La model card sí indica que el modelo "razona antes de responder", generando un bloque de razonamiento previo a la respuesta final, y que requiere Transformers 5.25 o superior para cargarse.

## Capacidades

- Generación de texto conversacional (chat) a través de un endpoint compatible con OpenAI.
- Razonamiento previo a la respuesta: el modelo emite un bloque de razonamiento antes del texto final, por lo que hay que reservar suficientes `max_tokens`.
- Capacidad multimodal: el repositorio mantiene un encoder de visión en 16 bits, lo que sugiere soporte de entrada de imágenes (no se detalla el alcance en la información disponible).
- Ajuste fino mediante adaptadores GCMP sobre la base cuantizada, entrenando las proyecciones de atención con los expertos congelados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Prototipado de asistentes conversacionales: el servidor `serve_cq_hf.py` expone un endpoint compatible con OpenAI, lo que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente, aunque con una petición simultánea como máximo.
- Evaluación de modelos MoE en hardware de gama profesional: al caber en una GPU de 48 GB (A40), sirve para comparar el comportamiento de un MoE de 26B frente a alternativas densas en el mismo equipo.
- Ajuste fino con recursos limitados: entrenar adaptadores GCMP sobre la base 4-bit permite especializar el modelo en un dominio concreto sin necesidad de GPUs de 80 GB.
- Investigación en cuantización: el checkpoint permite medir el impacto de CQ 4-bit frente al modelo original en 16 bits, incluyendo la lista de matrices que se mantienen en alta precisión por superar el umbral de error.
- Experimentación con razonamiento explícito: útil para estudiar el formato de razonamiento previo a la respuesta en tareas de lógica o matemáticas, ajustando `max_tokens` para capturar el bloque completo.
- Despliegue en Docker con GPU: la imagen `thousandml/cq:4bit-hf` permite levantar el modelo con un solo comando, adecuado para demos internas y entornos de pruebas con NVIDIA Container Toolkit.
- Fine-tuning multi-GPU: mediante `torchrun` o `--split-model` se puede repartir el modelo entre varias GPUs para entrenar o servir en configuraciones mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa unos 15,4 GB en disco; el autor indica que tanto el modelo base como el afinado caben en una GPU de 48 GB (probado en A40).
- GPU recomendadas: A40 (48 GB) verificada por el autor; GPUs de 48 GB o más en general. El modelo base en 16 bits requeriría bastante más memoria.
- GPU de consumo: no se confirma que quepa en GPUs de consumo; con 15,4 GB de pesos en 4 bits, una RTX 4090 (24 GB) podría albergarlo, pero no hay confirmación en la información disponible.
- Opciones de despliegue: `serve_cq_hf.py` de Training Factory (Transformers, endpoint compatible con OpenAI, una petición a la vez), imagen Docker `thousandml/cq:4bit-hf`. El plugin CQ para vLLM todavía no cubre este modelo.
- Latencia y throughput: no disponible; el servidor de referencia procesa una petición simultánea, por lo que no está pensado para tráfico de producción.
- Requisitos de software: Transformers >= 5.25, kernels nativos compilados con comprobación de licencia de ThousandML (gratuita en acceso anticipado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Inkling-2-Mini-CQ-4bit (este) | 26B (MoE, base) | no disponible | CQ 4-bit | inkling | Transformers + Training Factory; vLLM no soportado aún |
| thinkingmachines/Inkling-2-Mini (base) | 26B (MoE) | no disponible | 16-bit | inkling | Requiere más VRAM; sirve de referencia de calidad |
| Alternativas MoE cuantizadas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Es una cuantización de 4 bits: puede haber degradación de calidad respecto al modelo base en 16 bits, especialmente en tareas sensibles a la precisión numérica.
- El servidor incluido procesa una sola petición a la vez; no es apto para producción con tráfico concurrente hasta que exista soporte en el plugin CQ de vLLM.
- Los kernels nativos requieren una comprobación de licencia de ThousandML; durante el acceso anticipado es gratuita, pero puede cambiar.
- La licencia "inkling" hereda las condiciones del modelo base; hay que revisar el enlace de licencia original antes de un uso comercial. Los componentes de Training Factory tienen licencia propia.
- El modelo genera razonamiento antes de la respuesta: con `max_tokens` insuficientes la respuesta puede quedar truncada.
- No se detallan idiomas soportados ni longitud de contexto; no se puede garantizar un comportamiento multilingüe ni un contexto largo sin verificación.
- Riesgo de alucinación y sesgos: no hay documentación específica en la información disponible, pero son riesgos habituales en modelos generativos.
- El número de parámetros de safetensors (1.330.692.096) no coincide con la descripción de 26B del modelo base; probablemente refleja solo una parte de los tensores o un recuento parcial, por lo que conviene no tomar ese dato como el total real del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Inkling-2-Mini-CQ-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues y soporte: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
