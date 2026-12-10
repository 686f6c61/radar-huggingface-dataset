# SZLHOLDINGS/willay-r1-GGUF

## Resumen

willay-r1-GGUF es un artefacto de cuantizacion en formato GGUF del modelo SZLHOLDINGS/willay-r1, publicado por el propio autor (SZLHOLDINGS) bajo licencia Apache 2.0. Se trata de una conversion a Q4_K_M de 4 bits orientada a ejecucion en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm). El repositorio ocupa 0,4 GB y el modelo cuenta con 494.032.768 parametros segun los datos de safetensors.

El modelo pertenece a la categoria de generacion de texto conversacional y esta etiquetado dentro del ecosistema interno "szl-estate" del autor. La model card es deliberadamente escueta en cuanto a capacidades: no declara arquitectura, idiomas, datos de entrenamiento ni resultados de evaluacion, y el propio autor indica que no se ha publicado ningun "receipt" de evaluacion por cuantizacion. Se trata, por tanto, de un artefacto de distribucion mas que de una ficha tecnica completa.

Su relevancia actual es limitada pero concreta: permite ejecutar un modelo de ~494 M de parametros en hardware de consumo con un footprint de aproximadamente 0,3-0,4 GB en disco, lo que lo hace util para prototipado local, pruebas de pipelines GGUF y despliegues de baja latencia en entornos con recursos restringidos. Quien necesite garantias de calidad debera evaluar el artefacto contra el adaptador de origen antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 494.032.768 (segun safetensors del modelo de origen) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa `-c 8192`, pero no se confirma como contexto nativo) |
| Tipos de cuantizacion | Q4_K_M (4 bits, K-quant medium); el autor menciona fp16 como referencia del modelo de origen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico artefacto publicado en este repo) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo de origen (transformer, MoE, SSM o hibrida). La model card no describe capas, atencion, normalizacion ni ningun detalle estructural. Tampoco se documenta el proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo unico verificable es el proceso de cuantizacion: el artefacto se genero como Q4_K_M durante la "estate acceleration campaign 1" sobre un cluster "Massed A6000" el 2026-12-02, a partir del adaptador de origen SZLHOLDINGS/willay-r1. El autor indica que Q4_K_M sacrifica un margen pequeno de precision a cambio de una reduccion de tamano de aproximadamente 4x frente a fp16. No se publican detalles sobre el calibrado de la cuantizacion ni sobre la preservacion de capas sensibles.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y la etiqueta "conversational" sugiere uso en dialogos multi-turno, aunque no se detallan capacidades concretas.
- Compatibilidad con runtimes GGUF: funciona en llama.cpp, LM Studio, Ollama, text-generation-webui y mlc-llm.
- Servidor compatible con OpenAI: el quickstart con `llama-server` expone un endpoint `/v1` que permite integrarlo con clientes OpenAI-compatibles.
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Razonamiento, codigo y matematicas: no se declaran capacidades especificas; el tamano del modelo (~494 M parametros) sugiere un alcance limitado en tareas complejas.

## Casos de uso

- Prototipado local de pipelines GGUF: sirve para validar integraciones con llama.cpp, LM Studio u Ollama antes de escalar a modelos mayores, gracias a su tamano reducido (0,4 GB) y a su licencia permisiva.
- Servidor de inferencia ligero compatible con OpenAI: usando `llama-server -m willay-r1-GGUF-Q4_K_M.gguf -c 8192`, se puede levantar un endpoint `/v1` en una maquina modesta para pruebas de integracion de clientes que esperan la API de OpenAI.
- Aplicaciones de baja latencia en CPU: con ~494 M parametros cuantizados a 4 bits, el modelo puede ejecutarse en CPU con latencias interactivas, adecuado para demos o entornos sin GPU.
- Generacion de texto conversacional basica: para asistentes simples o respuestas de formato corto donde no se requiera razonamiento profundo ni conocimiento factual fiable.
- Evaluacion comparativa de cuantizaciones: util como caso de estudio para medir la degradacion de Q4_K_M frente a fp16 en tareas concretas, tal como sugiere el propio autor ("benchmark the quantized artifact against the source adapter on your own gates").
- Despliegue en dispositivos de borde: su tamano permite incluirlo en imagenes de contenedor pequenas o en entornos con almacenamiento y RAM limitados, siempre que se acepten sus limitaciones de calidad.
- Pruebas de regresion en CI: se puede integrar en pipelines de test para verificar que los cambios en el codigo de inferencia no rompen la carga del GGUF ni la API compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existe un "receipt" de evaluacion por cuantizacion para este artefacto y recomienda evaluarlo contra el adaptador de origen antes de emitir cualquier afirmacion de calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en Q4_K_M (el repo pesa 0,4 GB); en fp16 el modelo de origen rondaria 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; no se requiere hardware de gama alta. Funciona en GTX 1050, RTX 3050, RTX 4090, A100 o H100 sin problema, aunque el hardware de gama alta estara infrautilizado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio, Ollama, text-generation-webui, mlc-llm y cualquier runtime compatible con GGUF. El endpoint `/v1` de `llama-server` permite integracion con clientes OpenAI.
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera una latencia baja en CPU y muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable: la model card no declara arquitectura, contexto, rendimiento ni idiomas, y no se identifican en la informacion proporcionada modelos directamente comparables de la misma familia o categoria. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| willay-r1-GGUF | 494 M | no disponible | Apache 2.0 | GGUF Q4_K_M | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de evaluacion: no hay benchmarks ni "receipt" de calidad para el artefacto cuantizado; el autor recomienda evaluarlo contra el adaptador de origen antes de usarlo en produccion.
- Perdida de precision por cuantizacion: Q4_K_M introduce un margen de error frente a fp16; para casos sensibles a la precision, el autor sugiere usar el adaptador de origen.
- Sesgos conocidos: no disponibles; no se documenta el dataset de entrenamiento ni procesos de alineacion.
- Riesgo de alucinacion: no cuantificado, pero esperable en un modelo de ~494 M parametros sin datos de evaluacion publicados.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto nativa; el valor de 8192 del quickstart es solo un ejemplo de configuracion, no una garantia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se declaran restricciones adicionales.
- Madurez del artefacto: el repositorio tiene pocas descargas (602) y cero "likes", y la model card ha sido ampliada en varias pasadas sin anadir informacion tecnica sustantiva; conviene tratarlo como un artefacto experimental.
- Trazabilidad limitada: la documentacion remite a un ledger de "receipts" interno del autor (SZLHOLDINGS/wave-logs) que no se ha verificado en esta ficha.

## Enlaces

- Hugging Face (artefacto GGUF): https://huggingface.co/SZLHOLDINGS/willay-r1-GGUF
- Modelo de origen: https://huggingface.co/SZLHOLDINGS/willay-r1
- Ledger de receipts (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Home de receipts del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
