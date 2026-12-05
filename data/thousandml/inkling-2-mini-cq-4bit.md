# thousandml/Inkling-2-Mini-CQ-4bit

## Resumen

Inkling 2 Mini CQ 4-bit es una versión cuantizada del modelo Thinking Machines Inkling 2 Mini, un mixture of experts (MoE) "looped" de aproximadamente 26 mil millones de parámetros. La cuantización la realiza thousandml mediante su método propietario CQ, que no requiere datos de calibración y deja el checkpoint en unos 15,4 GB. El resultado es un modelo apto para inferencia y ajuste fino sobre una única GPU de 48 GB, algo que el modelo base en 16 bits no permitiría.

La relevancia de esta ficha radica en que demuestra una ruta práctica para llevar un MoE de 26B a hardware de gama alta de consumo profesional (una A40, por ejemplo) sin perder las capas críticas: embeddings, normas, routers, capa de salida y codificador visual permanecen en 16 bits, y cualquier matriz cuya cuantización supere un error de -22 dB en MSE normalizado se conserva también en 16 bits de forma automática.

El modelo base conserva su licencia original "inkling", por lo que el uso comercial de estos pesos queda sujeto a los términos del modelo original de Thinking Machines. El ecosistema de thousandml (Training Factory) añade además su propia licencia para las herramientas de entrenamiento y los kernels compilados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) "looped" con codificador visual |
| Parametros totales | 1.330.692.096 (según safetensors del repo cuantizado); el modelo base se describe como MoE de 26B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CQ 4-bit (sin calibración); capas críticas y matrices con error > -22 dB en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | inkling (licencia del modelo base Thinking Machines) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts con una particularidad estructural descrita como "looped": los bloques se reutilizan en varios pasos de cómputo, lo que incrementa la profundidad efectiva sin multiplicar el número de parámetros. Incluye un codificador visual, por lo que el modelo base es multimodal. Los detalles sobre el número de expertos, el enrutamiento y la composición del dataset de entrenamiento no están disponibles en la información proporcionada.

La cuantización CQ aplicada por thousandml es de tipo post-entrenamiento y sin datos de calibración. Las capas de atención y todos los expertos enrutados se almacenan en CQ 4-bit, mientras que embeddings, normas, routers, capa de salida y codificador visual se mantienen en 16 bits. Además, el sistema detecta automáticamente matrices con error de cuantización superior a -22 dB (MSE normalizado) y las carga en 16 bits. No se dispone de información sobre el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y razonamiento: el modelo razona antes de responder y el texto de razonamiento se incluye en la salida, por lo que conviene reservar suficientes tokens de generación.
- Capacidades multimodales: el modelo base incluye codificador visual, aunque la model card de esta versión cuantizada solo documenta el servicio de chat de texto.
- Ajuste fino con adaptadores GCMP sobre la base cuantizada, con los expertos enrutados congelados en CQ y entrenamiento sobre las proyecciones de atención.
- Servicio mediante endpoint compatible con OpenAI a través de `serve_cq_hf.py`.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de modelos MoE de gran tamaño en hardware limitado: con 15,4 GB de checkpoint, un investigador puede cargar y probar un MoE de 26B en una única A40 de 48 GB, algo imposible con los pesos en 16 bits.
- Ajuste fino eficiente con adaptadores GCMP: el flujo de Training Factory permite entrenar adaptadores sobre las proyecciones de atención manteniendo los expertos congelados en 4 bits, reduciendo el coste de memoria del entrenamiento.
- Prototipado de asistentes conversacionales con razonamiento: el servidor compatible con OpenAI permite integrar el modelo en aplicaciones de chat que necesiten trazas de razonamiento antes de la respuesta.
- Investigación en cuantización: el mecanismo de preservación automática de matrices con error superior a -22 dB sirve como caso de estudio para evaluar el impacto de la cuantización selectiva en MoE.
- Despliegue en entornos con una sola GPU: para equipos que no pueden costear clústeres multi-GPU, esta versión permite servir el modelo con `--split-model` solo cuando sea necesario repartir capas.
- Pruebas de concepto de pipelines multimodales: el codificador visual permanece en 16 bits, lo que permite explorar las capacidades de visión del modelo base sin cuantizar esa parte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 15,4 GB; con overhead de inferencia y caché KV, se recomienda al menos 24-32 GB de VRAM, aunque no se especifica una cifra exacta.
- GPU recomendadas: A40 de 48 GB (probada por el autor), y por capacidad, A100, H100 o L40S. Cabe en GPUs de consumo de 24 GB o más, aunque no está verificado por el autor.
- Despliegue: `serve_cq_hf.py` de Training Factory (endpoint compatible con OpenAI, una petición a la vez, no apto para producción); el plugin CQ para vLLM aún no cubre este modelo.
- Requisitos de software: Transformers 5.25 o superior, en un entorno separado del que instala Training Factory, porque el instalador fija una versión anterior para vLLM.
- Los kernels nativos compilados requieren una comprobación de licencia de ThousandML (gratuita durante el acceso anticipado).
- Latencia y throughput: no disponibles; el servidor documentado procesa una petición a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini CQ 4-bit | MoE 26B base, 1.330.692.096 en safetensors cuantizado | no disponible | CQ 4-bit | inkling | Requiere Transformers 5.25+ y kernels con licencia ThousandML |
| Inkling 2 Mini (base) | MoE 26B | no disponible | 16-bit | inkling | No cabe en una sola GPU de 48 GB según la model card |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El servidor incluido procesa una sola petición a la vez y está pensado para pruebas, no para tráfico de producción.
- El plugin CQ para vLLM todavía no soporta este modelo, lo que limita el despliegue de alto rendimiento.
- Los kernels nativos compilados requieren una comprobación de licencia de ThousandML; el acceso gratuito es solo durante la fase de acceso anticipado.
- El uso comercial está sujeto a la licencia "inkling" del modelo base, que no se detalla en la información disponible.
- Posibles pérdidas de calidad por la cuantización 4-bit en atención y expertos, aunque el sistema preserva en 16 bits las matrices con error superior a -22 dB.
- El modelo razona antes de responder e incluye ese razonamiento en la salida; con `max_tokens` insuficientes la respuesta puede quedar truncada.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura de idiomas ni longitud de contexto.
- La discrepancia entre los 26B descritos en la model card y los 1.330.692.096 parámetros del safetensors debe verificarse antes de planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Inkling-2-Mini-CQ-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues y soporte: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
