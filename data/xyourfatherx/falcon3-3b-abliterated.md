# XyourfatherX/falcon3-3b-abliterated

## Resumen

XyourfatherX/falcon3-3b-abliterated es un modelo de generacion de texto de la familia Falcon 3, en su variante de 3.000 millones de parametros, sometido a un proceso de "abliteracion" (eliminacion selectiva de direcciones de rechazo en los pesos) por el usuario XyourfatherX. El modelo base Falcon 3-3B fue desarrollado por TII (Technology Innovation Institute) y este checkpoint se distribuye en formato transformers/safetensors con un tamano de repositorio de 6,5 GB.

El modelo resuelve el caso de uso de generacion de texto conversacional en espanol o multilingue con requisitos de hardware moderados, al tratarse de un modelo de 3.227.655.168 parametros que puede ejecutarse en GPU de consumo. La relevancia de esta variante concreta radica en la modificacion de los pesos para reducir las negativas del modelo, algo que interesa a desarrolladores que necesitan respuestas sin filtros de rechazo en aplicaciones de investigacion o generacion creativa.

La model card del autor es la plantilla por defecto de Hugging Face sin rellenar, por lo que no hay informacion sobre datos de entrenamiento, licencia, idiomas o evaluacion. Toda la informacion tecnica disponible proviene de los metadatos del Hub y de las caracteristicas conocidas de la familia Falcon 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Falcon 3, segun la etiqueta `llama` del Hub) |
| Parametros totales | 3.227.655.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Falcon 3, un transformer decoder-only con atencion causal y mecanismos de atencion agrupada (GQA) en el modelo base. El checkpoint concreto ha sido modificado mediante "abliteracion", una tecnica de edicion de pesos que identifica y elimina direcciones de activacion asociadas al rechazo de peticiones, sin reentrenamiento adicional. No se ha publicado informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si el modelo base empleo RLHF o DPO.

El autor no documenta el procedimiento de abliteracion aplicado (capas afectadas, metrica de exito, evaluacion del deterioro de capacidades). La model card no incluye detalles sobre la infraestructura de entrenamiento, hiperparametros ni datos de evaluacion.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno.
- Razonamiento basico y respuesta a instrucciones, heredadas del modelo base Falcon 3-3B.
- Generacion de codigo y matematicas de nivel basico-intermedio, segun las capacidades tipicas de un modelo de 3B.
- Capacidad multilingue no documentada; la familia Falcon 3 soporta varios idiomas pero no hay confirmacion para esta variante.
- Sin soporte documentado de tool calling, function calling ni modo de razonamiento explicito.
- La abliteracion reduce los rechazos del modelo, lo que puede aumentar la tasa de respuestas a peticiones sensibles.
- No hay capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio para evaluar como la abliteracion afecta a la tasa de rechazo y a la calidad de las respuestas en comparacion con el modelo base.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde el modelo base podria rechazar tematicas adultas o controvertidas.
- Asistentes conversacionales locales: despliegue en GPU de consumo para chatbots de proposito general con requisitos de privacidad, dado que el tamano de 3B permite inferencia local.
- Prototipado rapido de aplicaciones de texto: generacion de resumenes, parafraseo o clasificacion en entornos de desarrollo donde no se requiere maxima calidad.
- Evaluacion comparativa de tecnicas de edicion de pesos: comparar el checkpoint abliterado frente al Falcon 3-3B original en benchmarks de utilidad y seguridad.
- Generacion de datos sinteticos: produccion de texto de entrenamiento o aumentacion de datasets en dominios donde los filtros del modelo base resultan limitantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluacion alguna y el autor no reporta metricas de MMLU, HumanEval, GSM8K ni comparativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,5 GB de pesos mas overhead de activaciones, en torno a 8 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para fp16; RTX 3060 12 GB o superior para cuantizacion 4/8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y desde 4 GB en cuantizacion 4 bits.
- Opciones de despliegue: transformers (libreria indicada en el Hub), text-generation-inference (etiqueta `text-generation-inference`), y potencialmente llama.cpp u Ollama si se generan conversiones GGUF, aunque el autor no las publica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| XyourfatherX/falcon3-3b-abliterated | 3,23B | no disponible | no disponible | Hub HF, 0 descargas |
| Falcon 3-3B (TII, base) | 3,23B | no disponible | TII Falcon License | Hub HF, ampliamente usado |
| Llama 3.2 3B | 3,21B | 128K | Llama 3.2 Community License | Hub HF, ampliamente usado |
| Qwen2.5 3B | 3,09B | 32K | Apache 2.0 | Hub HF, ampliamente usado |

La ventaja diferencial de esta variante es la abliteracion, ausente en los modelos base comparados. Como contrapartida, carece de documentacion, evaluacion y licencia explicita, y su disponibilidad es marginal (0 descargas, 0 likes).

## Limitaciones y advertencias

- La model card es la plantilla por defecto sin rellenar: no hay informacion sobre licencia, idiomas, datos de entrenamiento ni evaluacion.
- La ausencia de licencia explicita impide determinar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Falcon 3-3B de TII.
- La abliteracion puede degradar capacidades generales del modelo (razonamiento, coherencia, seguimiento de instrucciones) y no hay evaluacion que cuantifique el deterioro.
- Riesgo elevado de alucinacion, propio de un modelo de 3B sin datos de evaluacion publicados.
- La reduccion de rechazos aumenta la probabilidad de generar contenido sensible, peligroso o inapropiado; no es apto para produccion sin filtros adicionales.
- Sin soporte documentado de tool calling ni agentes, lo que limita su uso en pipelines automatizados.
- Contexto maximo desconocido; no se debe asumir una ventana larga.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/XyourfatherX/falcon3-3b-abliterated
- Paper de referencia citado en la model card (Lacoste et al., 2019, Machine Learning Impact calculator): https://arxiv.org/abs/1910.09700
- Modelo base Falcon 3-3B (TII): no disponible en la informacion proporcionada
- Repositorio, paper o demo del autor: no disponible
