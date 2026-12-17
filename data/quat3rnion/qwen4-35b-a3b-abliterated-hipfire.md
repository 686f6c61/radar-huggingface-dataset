# Quat3rnion/Qwen4-35B-A3B-abliterated-HipFire

## Resumen

Qwen4-35B-A3B-abliterated-HipFire es un checkpoint cuantizado en formato HFQM (HipFire) del modelo Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del propio identificador. El checkpoint ha sido modificado mediante una tecnica de "abliteration" (eliminacion selectiva de direcciones de rechazo en los pesos) por el usuario Quat3rnion, y posteriormente empaquetado en tres presets de cuantizacion MQ6 para el runtime HipFire.

El modelo esta pensado para ejecutarse sobre hardware AMD con backend HIP/ROCm (no CUDA), y la validacion del autor se realizo en un AMD Strix Halo (arquitectura `gfx1151`). Cada pack ocupa 42.370.588.696 bytes (aproximadamente 42,4 GB) e incluye tokenizer embebido, datos PLE y 31 tensores de prediccion multi-token (MTP) actualizados a la revision "Update MTP weights (1207)" de Qwen.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B en un unico equipo con memoria unificada AMD, en un formato optimizado para ese runtime, con la particularidad de que los pesos han sido editados para reducir los rechazos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con prediccion multi-token (MTP) y PLE |
| Parametros totales | 35B (segun identificador; cifra exacta no disponible) |
| Parametros activos | 3B (segun identificador; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MQ6 con tres presets: RTN asimetrico, RTN simetrico y GPTQ3 calibrado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HFQM (`.hfq`, runtime HipFire); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos con 35B parametros totales y 3B activos. Incluye tensores de prediccion multi-token (MTP), lo que permite decodificacion especulativa nativa, y datos PLE (probablemente embeddings posicionales o de capa, segun la nomenclatura del runtime). Los pesos troncales provienen de la revision `e8f9b99f` del modelo editado en BF16 de Quat3rnion, que a su vez parte de la revision `c06f0c19` de Qwen.

La edicion "abliterated" se realizo con la herramienta Model Brewery del propio autor, y consiste en la modificacion de los pesos para reducir el comportamiento de rechazo del modelo original. Los 31 tensores `mtp.*` se actualizaron a la revision "1207" de Qwen; el resto de pesos permanece identico a la revision anterior. Los tres packs comparten el tronco MQ6 y difieren unicamente en la codificacion de los expertos enrutados: RTN asimetrico (encoder por defecto de HipFire), RTN simetrico y GPTQ3 calibrado con captura de activaciones (Hessian) sobre el pack simetrico. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en un modelo unicamente de texto (text-only).
- Razonamiento y generacion de codigo, segun las capacidades heredadas del modelo base Qwen4-35B-A3B (no detalladas en la model card).
- Decodificacion especulativa mediante los tensores MTP incluidos.
- Reduccion de rechazos gracias a la edicion abliterated de los pesos.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware AMD con memoria unificada: el pack de 42,4 GB esta disenado para ejecutarse en equipos como AMD Strix Halo con backend HIP/ROCm, permitiendo usar un MoE de 35B en un unico equipo sin GPU dedicada de gran VRAM.
- Despliegue de un asistente de texto con baja latencia por token: al activar solo 3B parametros por token, el modelo puede ofrecer throughput alto en hardware de gama media con memoria suficiente para los 42,4 GB del pack.
- Aplicaciones que requieren menor tasa de rechazo: la edicion abliterated es adecuada para escenarios donde se necesita que el modelo responda a peticiones que el modelo base rechazaria, siempre que se cumplan las politicas de uso.
- Generacion de texto con decodificacion especulativa: los tensores MTP permiten acelerar la generacion en el runtime HipFire, util en tareas de generacion larga.
- Experimentacion e investigacion en cuantizacion: los tres presets (RTN asimetrico, RTN simetrico y GPTQ3) permiten comparar el impacto de cada esquema de cuantizacion sobre la calidad del modelo.
- Integracion en pipelines de generacion de texto en entornos ROCm: al ser un formato HFQM con tokenizer embebido, se puede cargar directamente con el runtime HipFire sin pasos adicionales de conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 42,4 GB por pack MQ6 (tamano exacto del archivo `.hfq`).
- GPU recomendadas: AMD Strix Halo (`gfx1151`) es el hardware usado para la validacion; el runtime HipFire usa HIP/ROCm, no CUDA.
- Compatibilidad con GPU consumer: no disponible; el autor no indica compatibilidad con GPUs NVIDIA ni con GPUs AMD de escritorio.
- Opciones de despliegue: runtime HipFire en su build beta con soporte 35B-A3B (PR #1290, commit `c0a19bd24eb0c34e0f613ead85e5109e32b24b40`); HipFire v0.4.8 no soporta este modelo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-HipFire | 35B totales / 3B activos | no disponible | Apache 2.0 | Hub de Hugging Face, formato HFQM |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hub de Hugging Face, BF16 |
| Quat3rnion/Qwen4-35B-A3B-BF16-abliterated | 35B totales / 3B activos | no disponible | Apache 2.0 | Hub de Hugging Face, BF16 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion abliterated reduce los rechazos del modelo; esto puede aumentar la probabilidad de generar contenido inapropiado o inseguro, y debe evaluarse antes de usar en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de benchmarks en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la edicion abliterated pueden estar sujetos a las condiciones de Qwen; se recomienda revisar el archivo LICENSE original.
- El runtime HipFire solo funciona con HIP/ROCm y requiere un build beta concreto; HipFire v0.4.8 no soporta este modelo.
- El modelo es text-only; no incluye vision ni audio.
- El repositorio ocupa 254,2 GB en total, aunque cada pack individual es de 42,4 GB.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-HipFire
- Modelo base editado: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated/tree/e8f9b99fddb1e9cbccf1ffa89f03d8cb4495ac78
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Commit MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Runtime HipFire (build beta): https://github.com/warpfront/hipfire/commit/c0a19bd24eb0c34e0f613ead85e5109e32b24b40
- PR de soporte 35B-A3B: https://github.com/warpfront/hipfire/pull/1290
- Informe GPTQ3: https://github.com/warpfront/hipfire/pull/1291
- Herramienta Model Brewery: https://github.com/Quat3rnion/model-brewery
