# SZLHOLDINGS/willay-r1-GGUF

## Resumen

willay-r1-GGUF es la version cuantizada en Q4_K_M del modelo SZLHOLDINGS/willay-r1, publicada por el usuario SZLHOLDINGS. Se trata de un artefacto GGUF de 4 bits (K-quant medium) generado el 2 de diciembre de 2026 en la campana de aceleracion "estate acceleration campaign 1" sobre un cluster de GPUs A6000. El modelo base cuenta con 494.032.768 parametros (aproximadamente 494 millones), lo que lo situa en la categoria de modelos pequenos de generacion de texto.

El artefacto esta pensado para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm), y expone compatibilidad con endpoints OpenAI a traves de `llama-server`. Su relevancia practica radica en que permite desplegar el modelo en hardware modesto con una reduccion de tamano de aproximadamente 4x frente a fp16, manteniendo la licencia Apache 2.0 del modelo original.

La model card es deliberadamente sobria: el autor declara explicitamente que no publica "capability claims" y que no existe un recibo de evaluacion por cuantizacion, por lo que cualquier afirmacion de calidad en produccion debe validarse por cuenta propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 494.032.768 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa `-c 8192`, pero no se especifica el contexto nativo del modelo) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto cuantizado); el modelo fuente SZLHOLDINGS/willay-r1 no especifica formato en la informacion disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en la informacion disponible. La model card del artefacto GGUF no describe si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida, ni detalla el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO.

El unico dato tecnico relevante es el proceso de cuantizacion: Q4_K_M aplicado sobre el adaptador fuente SZLHOLDINGS/willay-r1 mediante la campana "estate acceleration campaign 1" en un cluster de A6000 el 2 de diciembre de 2026. El autor indica que Q4_K_M sacrifica un margen pequeno de precision a cambio de una reduccion de tamano de aproximadamente 4x respecto a fp16, y recomienda usar el adaptador fuente en casos sensibles a la precision.

## Capacidades

- Generacion de texto conversacional (tag `conversational` y pipeline `text-generation`).
- Ejecucion en llama.cpp y runtimes GGUF compatibles: LM Studio, Ollama, text-generation-webui, mlc-llm.
- Compatibilidad con clientes OpenAI a traves del endpoint `/v1` de `llama-server`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Inferencia local en portatil o estacion de trabajo sin GPU dedicada: con aproximadamente 494 millones de parametros en Q4_K_M, el artefacto cabe en CPU con llama.cpp y permite generar texto conversacional sin depender de la nube.
- Prototipado rapido de aplicaciones conversacionales: `llama-server -m willay-r1-GGUF-Q4_K_M.gguf -c 8192` expone una API compatible con OpenAI, de modo que un cliente existente puede apuntar a `http://127.0.0.1:8080/v1` sin cambios de codigo.
- Integracion en Ollama o LM Studio para asistentes de escritorio: el formato GGUF es el nativo de estas herramientas, lo que simplifica la distribucion del modelo a usuarios finales.
- Evaluacion comparativa de cuantizaciones: el artefacto sirve como punto de referencia Q4_K_M frente al adaptador fuente para medir la perdida de calidad en tareas concretas antes de decidir el despliegue.
- Despliegue en entornos con restricciones de memoria: la reduccion de aproximadamente 4x frente a fp16 permite ejecutar el modelo en contenedores con limites estrictos de RAM.
- Filtrado o clasificacion de texto en pipelines ligeros: modelos de este tamano se usan habitualmente como primera etapa de filtrado antes de invocar modelos mayores, aunque el autor no publica metricas que respalden esta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe un recibo de evaluacion por cuantizacion ("No per-quant eval receipt has been published for this artifact") y recomienda evaluar el artefacto frente al adaptador fuente antes de emitir cualquier afirmacion de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,4 GB, por lo que el peso Q4_K_M ronda esa cifra y la huella total en memoria depende del contexto configurado (el ejemplo usa 8192 tokens).
- GPU recomendadas: no disponible. El modelo fuente se cuantizo en un cluster de A6000, pero la model card no indica GPUs objetivo para inferencia.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del artefacto (0,4 GB), aunque no se especifica que modelos concretos.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui y mlc-llm.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta sesgos del modelo base.
- Riesgo de alucinacion: no evaluado. Al no existir benchmarks publicados, no hay evidencia sobre la fiabilidad factual del modelo.
- Limitaciones de contexto o idioma: el contexto nativo no esta documentado y el campo de idiomas no esta informado, por lo que no se puede garantizar cobertura multilingue.
- Restricciones de licencia: Apache 2.0, heredada del modelo original; permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Perdida de precision por cuantizacion: Q4_K_M introduce un margen de error frente a fp16; el propio autor recomienda usar el adaptador fuente en casos criticos de precision.
- Ausencia de evaluacion del artefacto: no hay recibo de evaluacion por cuantizacion, por lo que cualquier afirmacion de calidad en produccion debe validarse con pruebas propias.
- Gobernanza: el artefacto se declara "provenance-governed" dentro del ecosistema SZLHOLDINGS, con auditoria fechada el 2026-12-21; conviene revisar los recibos enlazados antes de adoptarlo.

## Enlaces

- Hugging Face (artefacto GGUF): https://huggingface.co/SZLHOLDINGS/willay-r1-GGUF
- Modelo fuente: https://huggingface.co/SZLHOLDINGS/willay-r1
- Recibos (wave-logs mesh): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
