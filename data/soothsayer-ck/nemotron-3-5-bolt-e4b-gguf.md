# Soothsayer-CK/Nemotron-3.5-Bolt-E4B-GGUF

## Resumen

Nemotron-3.5-Bolt-E4B es un modelo de lenguaje de NVIDIA, publicado en formato GGUF por el usuario Soothsayer-CK para su uso en el proyecto Soothsayer Saga. Se trata de una cuantizacion Q8_0 (8 bits) del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-BF16`, orientado a generacion de texto y tareas conversacionales, con un enfoque declarado en la model card hacia la redaccion de resumenes de reuniones en local.

El modelo cuenta con aproximadamente 7.518 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos pequenos-medianos aptos para ejecucion en hardware de consumo. El repositorio ocupa 8,0 GB y contiene un unico archivo GGUF cuantizado a 8 bits (Q8_0), lo que facilita su despliegue con herramientas como llama.cpp u Ollama sin necesidad de GPU de datacenter.

La relevancia de esta ficha radica en que ofrece una via sencilla de ejecutar un modelo de NVIDIA en local con cuantizacion de alta fidelidad, si bien la informacion publicada sobre arquitectura, entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.518.069.290 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, mecanismos de atencion, posible uso de MoE o tecnicas hibridas) en la informacion disponible. El nombre "E4B" sugiere una variante de eficiencia o expertos, pero no hay datos que confirmen su significado.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La unica informacion tecnica verificable es que el modelo base es `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-BF16` y que la version distribuida en este repositorio es una conversion a GGUF en precision Q8_0 realizada por ggml-org, sin modificaciones adicionales por parte de Soothsayer-CK.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Redaccion de resumenes de reuniones en local, segun la descripcion de la model card.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Resumen de reuniones en local: el modelo esta explicitamente orientado a generar resumenes de reuniones ejecutandose en la propia maquina, lo que encaja con su tamano reducido y su formato GGUF para despliegue sin conexion.
- Asistente conversacional de escritorio: al ser un modelo de ~7.500 millones de parametros en Q8_0, puede ejecutarse en un portatil con GPU de consumo para tareas de chat y generacion de texto cotidiana.
- Integracion en aplicaciones de escritorio con llama.cpp: el formato GGUF permite cargar el modelo mediante la libreria llama.cpp o bindings derivados, facilitando su inclusion en aplicaciones nativas sin dependencias de servidores externos.
- Prototipado de pipelines de generacion de texto: util para desarrolladores que quieran evaluar un modelo de NVIDIA en local antes de escalar a versiones mayores o a despliegues en servidor.
- Generacion de borradores y notas: adecuado para tareas de redaccion asistida de baja latencia donde la privacidad de los datos es prioritaria al no requerir envio a la nube.
- Inferencia en entornos con recursos limitados: la cuantizacion Q8_0 reduce el peso a 8 GB, permitiendo su uso en equipos con 8-12 GB de VRAM o incluso en CPU con suficiente RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB para el archivo Q8_0 de 8,00 GB, mas overhead de contexto y KV cache.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, encaja en GPU de consumo como RTX 3090, RTX 4070 Ti, RTX 4080 o RTX 4090, y en GPU profesionales como A100 o H100 con holgura.
- Cabe en GPU de consumo: si, en tarjetas con 10-12 GB de VRAM o mas; en tarjetas de 8 GB puede requerir descarga parcial a RAM o cuantizacion menor (no incluida en este repositorio).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes sobre el modelo base ni sobre alternativas comparables en la informacion proporcionada para elaborar una comparativa fiable. Se indica "no disponible".

## Limitaciones y advertencias

- La informacion publicada es muy escasa: no hay datos de arquitectura, contexto, idiomas ni benchmarks, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, debe validarse en aplicaciones criticas.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: la licencia OpenMDW-1.1 es una licencia de pesos abiertos de NVIDIA; deben revisarse sus terminos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- Esta copia no esta respaldada por NVIDIA; el autor del repositorio (Soothsayer-CK) solo redistribuye la conversion GGUF de ggml-org sin cambios.
- El repositorio incluye un archivo `SHA256SUMS` para verificar la integridad del GGUF; se recomienda comprobarlo antes de su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soothsayer-CK/Nemotron-3.5-Bolt-E4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-BF16
- GGUF original de ggml-org: https://huggingface.co/ggml-org/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
