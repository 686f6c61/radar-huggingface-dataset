# Tech2wild/GLM-5.4-Int4-Int8Mix

## Resumen

GLM-5.4-Int4-Int8Mix es una cuantizacion mixta Int4/Int8 del modelo base zai-org/GLM-5.4-BF16, publicada por el usuario Tech2wild el 24 de diciembre de 2026. El checkpoint emplea el formato `compressed-tensors` (desarrollado por Neural Magic/Red Hat para vLLM) con el objetivo de reducir el peso del modelo hasta un tamano de repositorio de 406,7 GB, repartido en 282 shards y 177.920 tensores, de modo que quepa en cuatro nodos NVIDIA DGX Spark (GB10).

La cuantizacion es de solo pesos, estatica, simetrica y con group size 128, sin datos de calibracion. Los expertos MoE se almacenan en Int4 (w4a16) y las proyecciones de atencion, expertos compartidos y capas MLP densas posteriores a la capa 0 en Int8 (w8a16); el bloque MTP (capa 78), la capa 0, el router MoE, el indexador de atencion dispersa, las puertas de loop, la torre de vision, los embeddings y `lm_head` permanecen en BF16.

Es relevante para desarrolladores que necesiten desplegar un modelo MoE de gran tamano en hardware de memoria limitada mediante vLLM, aunque el autor advierte explicitamente de que todavia no ha medido la calidad de salida frente al modelo BF16 ni el rendimiento, memoria o longitud de contexto efectivos en los cuatro Sparks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atencion dispersa, bloque MTP y torre de vision; arquitectura GLM-5.4 (tag `glm_loop`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no medida en el checkpoint cuantizado) |
| Tipos de cuantizacion | Int4 (w4a16) en expertos MoE; Int8 (w8a16) en atencion, expertos compartidos, MLP densas y bloque MTP; BF16 sin cuantizar en capa 0, router, indexador, puertas de loop, vision, embeddings y `lm_head` |
| Idiomas soportados | No disponible |
| Licencia | GLM-5.4 License (`other`, copyright 2026 Z.AI) |
| Formato de pesos | `compressed-tensors` (safetensors), 282 shards, 177.920 tensores |

## Arquitectura y entrenamiento

El modelo base GLM-5.4-BF16 de Z.ai es una arquitectura MoE con atencion dispersa, bloque MTP (multi-token prediction, en la capa 78) y torre de vision, segun los componentes descritos en la model card del checkpoint. El checkpoint cuantizado no ha sido entrenado desde cero: es una modificacion de los pesos originales mediante cuantizacion de solo pesos, estatica y simetrica, con group size 128 y sin datos de calibracion.

La receta de cuantizacion divide el modelo en dos regimenes: los expertos MoE se cuantizan a Int4 (formato w4a16) para maximizar el ahorro de memoria, mientras que las proyecciones de atencion, expertos compartidos y capas MLP densas posteriores a la capa 0 se cuantizan a Int8 (w8a16). Se mantienen en BF16 las componentes mas sensibles: capa 0, router MoE, indexador de atencion dispersa, puertas de loop, torre de vision, embeddings y `lm_head`, ademas del bloque MTP completo. Esta asignacion sigue la receta Int4-Int8Mix de QuantTrio. El autor verifico bit width en 58.368 tensores de expertos (0 erroneos) y que 282 de 282 shards contienen todos los modulos fuente. No se dispone de datos sobre el dataset de entrenamiento del modelo base (tokens, composicion, RLHF/DPO), por lo que se indica como no disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento y generacion de codigo, asumibles por la arquitectura del modelo base, aunque no medidas en este checkpoint.
- Capacidades de vision: la torre de vision se conserva en BF16 sin cuantizar.
- Soporte de prediccion multi-token mediante el bloque MTP en Int8.
- Atencion dispersa con indexador propio (mantenido en BF16).
- Soporte para `compressed-tensors` en vLLM con soporte de GLM-5.4.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito, tool calling y agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en cuatro nodos DGX Spark (GB10): el checkpoint esta disenado expresamente para caber en cuatro Sparks con vLLM en imagen `vllm/vllm-openai:glm54`, siendo el escenario de referencia del autor.
- Servicio de inferencia vLLM en produccion: al usar `compressed-tensors`, se integra en el servidor OpenAI-compatible de vLLM con cuantizacion nativa w4a16/w8a16.
- Evaluacion comparativa frente a BF16: los pesos permiten cargar el modelo en memoria y comparar salidas frente al checkpoint `zai-org/GLM-5.4-BF16` (calidad aun no medida por el autor).
- Prototipado en entornos de memoria restringida: la mezcla Int4/Int8 reduce el tamano del repo a 406,7 GB frente a un BF16 completo, facilitando pruebas en hardware consumer o de nodo unico.
- Tareas multimodal con torre de vision en BF16: al no cuantizarse la torre, se mantiene precision completa para entrada de imagenes en escenarios que la requieran.
- Investigacion de tecnicas de cuantizacion MoE: la receta Int4-Int8Mix con protection de router, capa 0 e indexador sirve como referencia para estudiar el impacto de la cuantizacion en modelos MoE.
- Integracion en pipelines de generacion de texto conversacional: el pipeline `text-generation` y tags `conversational` indican uso en dialogos, sujeto a verificar calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha evaluado la calidad de salida frente al modelo BF16, ni ha medido velocidad, memoria o longitud de contexto en cuatro Sparks.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 406,7 GB para 282 shards, pensado para repartirse en cuatro nodos DGX Spark (GB10). No se indica VRAM por GPU en la informacion disponible.
- GPU recomendadas: NVIDIA DGX Spark (GB10), cuatro nodos; no se ha probado en otras GPUs.
- Consumer GPU: no se indica compatibilidad; el autor no ha probado otras GPUs.
- Opciones de despliegue: vLLM con soporte de GLM-5.4, imagen `vllm/vllm-openai:glm54`; el uso con llama.cpp/Ollama/TGI no esta disponible.
- Requisito critico: la imagen stock de DGX Spark no soporta la atencion dispersa de GLM-5.4; el autor esta probando un build parcheado y promete publicar la receta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tech2wild/GLM-5.4-Int4-Int8Mix | Cuantizacion mixta Int4/Int8 de GLM-5.4 | `compressed-tensors` (safetensors) | GLM-5.4 (other) | Hugging Face, 354 descargas |
| zai-org/GLM-5.4-BF16 | Modelo base en BF16 | safetensors | GLM-5.4 | Hugging Face |
| Receta QuantTrio Int4-Int8Mix | Receta de cuantizacion de referencia | `compressed-tensors` | no disponible | Hugging Face |

## Limitaciones y advertencias

- Calidad no evaluada: no hay eval contra el modelo BF16; no se debe asumir equivalencia de calidad.
- Metricas no medidas: velocidad, memoria y longitud de contexto en los cuatro Sparks estan pendientes.
- Soporte limitado a DGX Spark/vLLM: la imagen stock de Spark no soporta la atencion dispersa de GLM-5.4; requiere build parcheado. No se ha probado en otras GPUs.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; la cuantizacion Int4 puede incrementar el riesgo.
- Contexto e idiomas: no disponibles en la informacion.
- Licencia: GLM-5.4 License (other) con copyright de Z.AI; el uso comercial requiere revisar el texto completo en LICENSE.
- Idoneidad para produccion: el autor no avala uso en produccion sin evaluacion previa; el checkpoint esta en fase de pruebas.
- Se desaconseja inferir el tamano real del modelo a partir del recuento de parametros del repositorio, que no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Tech2wild/GLM-5.4-Int4-Int8Mix
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Receta de cuantizacion QuantTrio: https://huggingface.co/QuantTrio
- Repositorio del autor: https://github.com/tonyd2wild
- Z.ai: https://huggingface.co/zai-org
- Licencia: LICENSE del repositorio (https://huggingface.co/Tech2wild/GLM-5.4-Int4-Int8Mix/blob/main/LICENSE)
