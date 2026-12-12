# wonchandev/Soonlife-Qwen3.5-9B-v4-FP8

## Resumen

Soonlife-Qwen3.5-9B-v4-FP8 es una cuantizacion en FP8 del modelo Soonlife-Qwen3.5-9B-v4, desarrollado por el usuario wonchandev. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre la familia Qwen3.5, con 9.653.104.368 parametros totales, afinado para tareas de destilacion, RAG y tool calling, y orientado principalmente al idioma coreano. La cuantizacion en FP8 mediante compressed-tensors reduce el peso del repositorio a 14,0 GB y esta pensada para su despliegue eficiente en vLLM.

El modelo hereda la arquitectura de la familia Qwen3.5 (transformer denso, no MoE segun los parametros totales disponibles) y anade capacidades de procesamiento de imagen y texto. Su publicacion es muy reciente (diciembre de 2026) y, en el momento de redactar esta ficha, no acumula descargas ni interacciones, por lo que se trata de un artefacto de nicho sin validacion comunitaria.

La relevancia de esta ficha es doble: por un lado, documenta un caso de cuantizacion FP8 lista para produccion con vLLM; por otro, advierte de que el acceso esta restringido (gated) y de que la informacion tecnica publica es limitada, lo que obliga a tratar muchos parametros como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) sobre Qwen3.5; familia qwen3_5 |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | Coreano (ko); multilingue no confirmado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8, compressed-tensors); compatible con transformers y vLLM |
| Modelo base | wonchandev/Soonlife-Qwen3.5-9B-v4 |
| Dataset de entrenamiento | wonchandev/Soonlife_dataset |
| Tamano del repositorio | 14,0 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Fecha de creacion | 2026-12-12 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se construye sobre la arquitectura qwen3_5 con pipeline image-text-to-text, es decir, un transformer multimodal capaz de procesar entradas de imagen y texto. Los parametros totales (9.653 millones) corresponden a un modelo denso de aproximadamente 9B, coherente con la nomenclatura del nombre. No se especifica si incorpora mecanismos de atencion lineal, decodificacion especulativa u otras innovaciones propias de la familia Qwen3.5, por lo que estos detalles deben considerarse no disponibles.

En cuanto al entrenamiento, la model card solo referencia el dataset wonchandev/Soonlife_dataset y las etiquetas distillation, rag y tool-calling, lo que sugiere un proceso de ajuste orientado a destilacion, recuperacion aumentada y uso de herramientas. No se publican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion FP8 se realiza mediante compressed-tensors, un formato de compresion que permite pesos de 8 bits con escalas por grupo, optimizado para inferencia en vLLM.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta conversational.
- Procesamiento de imagen y texto combinados (image-text-to-text), lo que permite tareas de descripcion, VQA o extraccion de informacion a partir de imagenes.
- Soporte de tool calling / function calling, segun la etiqueta tool-calling.
- Capacidades orientadas a RAG (recuperacion aumentada), segun la etiqueta rag.
- Destilacion como tecnica de entrenamiento, segun la etiqueta distillation.
- Idioma principal: coreano (ko). No se confirma soporte multilingue adicional.
- No se documentan modos de razonamiento extendido (thinking), audio ni otras capacidades especiales.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno en coreano gracias a su naturaleza conversacional, aunque la longitud de contexto no esta confirmada y debe validarse antes de desplegarlo en produccion.
- Asistentes con recuperacion aumentada (RAG): la etiqueta rag sugiere que fue ajustado para integrar contexto recuperado; se usaria como generador final en un pipeline de busqueda documental en coreano.
- Automatizacion con herramientas: el soporte de tool calling permite integrarlo en agentes que invocan APIs externas, como consultas a bases de datos o sistemas de ticketing.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y resumir informacion de capturas, formularios o documentos escaneados en coreano.
- Destilacion de conocimiento: dado su origen en un proceso de destilacion, puede servir como modelo estudiante en pipelines de generacion de datos sinteticos o etiquetado.
- Despliegue eficiente en vLLM: la cuantizacion FP8 con compressed-tensors reduce el peso a 14 GB, lo que facilita servir el modelo en infraestructura con GPUs de 24 GB o superiores.
- Prototipado de asistentes multimodales: util para equipos que necesitan un modelo coreano con vision y tool calling sin partir de un modelo base de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado en FP8 y pesar 14,0 GB en el repositorio, se estima un consumo de aproximadamente 14-16 GB de VRAM para los pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para despliegue comodo; GPUs de 24 GB como la RTX 3090 o 4090 deberian poder alojar los pesos FP8, aunque el margen para contexto largo es limitado.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) y RTX 3090 (24 GB); no se confirma para GPUs de 16 GB.
- Opciones de despliegue: vLLM (soporte explicito via compressed-tensors), transformers; llama.cpp y Ollama no estan confirmados para este formato FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Soonlife-Qwen3.5-9B-v4-FP8 | 9,65B | no disponible | Apache 2.0 | Gated en Hugging Face |
| Soonlife-Qwen3.5-9B-v4 (base) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.5 (familia base) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Informacion tecnica incompleta: no se publican contexto, composicion del dataset ni resultados de benchmarks, lo que dificulta evaluar su calidad.
- Idioma: el modelo esta orientado al coreano; su rendimiento en castellano u otros idiomas no esta confirmado.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks no puede cuantificarse.
- Sesgos: no documentados; al ser un ajuste sobre un dataset propio, pueden heredar sesgos del modelo base y del dataset Soonlife.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base y el dataset cumplan las mismas condiciones.
- Formato FP8: la cuantizacion puede degradar ligeramente la precision respecto al modelo base; conviene validar en tareas sensibles.
- Sin validacion comunitaria: cero descargas y cero likes en el momento de la ficha, por lo que no hay evidencia externa de su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/wonchandev/Soonlife-Qwen3.5-9B-v4-FP8
- Modelo base: https://huggingface.co/wonchandev/Soonlife-Qwen3.5-9B-v4
- Dataset: https://huggingface.co/datasets/wonchandev/Soonlife_dataset
