# SZLHOLDINGS/khipu-r3-GGUF

## Resumen

khipu-r3-GGUF es la version cuantizada en formato GGUF (Q4_K_M) del modelo SZLHOLDINGS/khipu-r3, publicada por SZLHOLDINGS el 2 de diciembre de 2026 y actualizada el 21 de diciembre de 2026. El artefacto pesa 0,5 GB en el repositorio y el modelo original cuenta con 752.393.024 parametros segun los metadatos del Hub. Su proposito es permitir la ejecucion directa del modelo en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm) sin necesidad de infraestructura de GPU de datacenter.

La relevancia de esta publicacion es practica: la cuantizacion Q4_K_M reduce el tamano aproximadamente 4x respecto a fp16, lo que permite desplegar un modelo de unos 752 millones de parametros en hardware de consumo. La model card es deliberadamente sobria y no incluye afirmaciones de capacidades ni resultados de evaluacion del artefacto cuantizado, por lo que cualquier decision de despliegue debe basarse en pruebas propias contra el adaptador original.

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, los idiomas soportados ni las capacidades especificas del modelo fuente en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`, pero no se confirma como contexto nativo) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo fuente en la documentacion disponible. La model card del artefacto GGUF no describe si el modelo base es un transformer denso, un modelo MoE, una arquitectura hibrida o un SSM, ni detalla el numero de capas, dimensiones de atencion o tipo de normalizacion.

Tampoco se especifican los datos de entrenamiento: no hay cifras de tokens, composicion del dataset, ni referencia a fases de RLHF, DPO o ajuste por instrucciones. La unica informacion tecnica concreta del proceso de produccion del artefacto es que la cuantizacion Q4_K_M se realizo en la "estate acceleration campaign 1" sobre un cluster "Massed A6000" el 2 de diciembre de 2026, partiendo del adaptador fuente SZLHOLDINGS/khipu-r3. No se mencionan innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y el tag de la ficha incluye "conversational".
- Compatibilidad con runtimes GGUF: llama.cpp, LM Studio, Ollama, text-generation-webui y mlc-llm.
- Servidor compatible con la API de OpenAI: el ejemplo de la model card arranca `llama-server` en `http://127.0.0.1:8080/v1`, lo que permite usar clientes OpenAI-compatibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: el modelo puede servirse con `llama-server -m ./khipu-r3-GGUF-Q4_K_M.gguf -c 8192 --host 127.0.0.1 --port 8080` y consumirse desde cualquier cliente OpenAI-compatible, lo que permite integrarlo en aplicaciones de chat sin depender de servicios en la nube.
- Prototipado rapido de aplicaciones de texto generativo: al ocupar 0,5 GB en disco y caber en GPU de consumo, permite iterar sobre prompts y flujos conversacionales antes de decidir si se necesita un modelo mayor.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M reduce el peso aproximadamente 4x frente a fp16, lo que lo hace adecuado para portatiles, mini-PC o contenedores con poca memoria.
- Integracion en pipelines de prueba y evaluacion: sirve como modelo de referencia para validar infraestructura de inferencia GGUF (llama.cpp, Ollama, LM Studio) antes de sustituirlo por el adaptador fuente o por modelos mayores.
- Uso en aplicaciones de escritorio offline: la combinacion de formato GGUF y servidor local permite ofrecer generacion de texto sin conexion a internet en herramientas de escritorio.
- Evaluacion comparativa de cuantizaciones: el artefacto puede usarse como punto de partida para medir la perdida de precision de Q4_K_M frente al adaptador original en las tareas concretas del usuario, tal como recomienda la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe un "per-quant eval receipt" para este artefacto y recomienda evaluar la version cuantizada contra el adaptador fuente antes de hacer afirmaciones de calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repositorio (0,5 GB) y los 752 millones de parametros en Q4_K_M, el peso en memoria es de aproximadamente 0,5 GB, a lo que hay que sumar la cache KV segun el contexto configurado (el ejemplo usa 8192 tokens).
- GPU recomendadas: no especificadas en la documentacion. La cuantizacion se genero en un cluster de A6000, pero el artefacto esta pensado para runtimes GGUF en hardware variado.
- GPU de consumo: por el tamano del artefacto, es razonable esperar que quepa en GPUs de consumo con 6-8 GB o mas de VRAM, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui y mlc-llm, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos del modelo fuente ni del artefacto cuantizado.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas que permitan estimarlo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto nativa. El ejemplo de la model card usa `-c 8192`, pero no confirma que ese sea el contexto de entrenamiento.
- Restricciones de licencia: la licencia es "other", heredada del banner original sin modificaciones. No se detallan los terminos, por lo que es necesario consultar la licencia del modelo fuente SZLHOLDINGS/khipu-r3 antes de cualquier uso comercial.
- Perdida de precision por cuantizacion: Q4_K_M sacrifica un margen de precision a cambio de una reduccion de tamano de aproximadamente 4x frente a fp16. La propia model card recomienda usar el adaptador fuente para casos criticos de precision.
- Ausencia de evaluacion del artefacto: no hay resultados de evaluacion publicados para esta cuantizacion concreta, por lo que no deben hacerse afirmaciones de calidad de despliegue sin pruebas propias.
- Documentacion escasa: no hay informacion sobre arquitectura, entrenamiento, capacidades ni tool calling, lo que limita la evaluacion tecnica del modelo.

## Enlaces

- Repositorio Hugging Face del artefacto GGUF: https://huggingface.co/SZLHOLDINGS/khipu-r3-GGUF
- Modelo fuente (adaptador original): https://huggingface.co/SZLHOLDINGS/khipu-r3
- Ledger de receipts (wave-logs mesh): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Home de receipts del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
