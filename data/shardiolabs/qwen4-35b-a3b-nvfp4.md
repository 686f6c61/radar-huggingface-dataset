# shardiolabs/Qwen4-35B-A3B-NVFP4

## Resumen

`shardiolabs/Qwen4-35B-A3B-NVFP4` es un reempaquetado de compatibilidad del modelo `RadixArk/Qwen4-35B-A3B-NVFP4`, una variante cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) de un modelo Qwen4 con arquitectura MoE de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B del identificador). El autor del reempaquetado (shardiolabs) no modifica los pesos: los 11 shards `.safetensors` son copias byte a byte del repositorio original.

El objetivo del reempaquetado es que el modelo cargue en versiones estandar de `vLLM 0.35.0` y `SGLang 1.0.0` sin necesidad de `trust_remote_code=True`. Para ello se renombran los `model_type` y `architectures` en `config.json` (`qwen4_moe` a `qwen4_exp`, `Qwen4MoeForConditionalGeneration` a `Qwen4ExpForConditionalGeneration`) y se promocionan los ficheros de tokenizer compatibles a la raiz del repositorio, eliminando los `.py` personalizados.

Es relevante para desarrolladores que quieran desplegar un MoE grande cuantizado a 4 bits en infraestructura NVIDIA con motores de inferencia estandar, evitando la friccion de codigo remoto y las divergencias de registro de arquitectura entre versiones del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nomenclatura `qwen4_exp`; detalles internos no disponibles) |
| Parametros totales | 35.000 millones (segun identificador; no verificado) |
| Parametros activos | Aproximadamente 3.000 millones (segun identificador A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA); etiquetado como 8-bit y modelopt en los tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), inferida a partir del identificador `Qwen4-35B-A3B` y de los `model_type` renombrados (`qwen4_exp`, `qwen4_exp_text`, `qwen4_exp_vision`). La presencia de `vision_config` en `config.json` indica que el modelo original es multimodal (texto y vision), aunque no se dispone de detalles sobre el codificador visual ni sobre la fusion de modalidades.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El proceso de cuantizacion a NVFP4 se realizo en el repositorio original `RadixArk/Qwen4-35B-A3B-NVFP4`; el reempaquetado de shardiolabs no altera los pesos, solo la configuracion de carga y el tokenizer.

## Capacidades

- Generacion de texto y razonamiento (capacidades inferidas de la familia Qwen4; no verificadas en la informacion disponible).
- Procesamiento multimodal texto-vision (inferido de la presencia de `vision_config` en `config.json`; no confirmado con ejemplos).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado).
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Compatibilidad de despliegue con `vLLM 0.35.0` y `SGLang 1.0.0` sin `trust_remote_code`.

## Casos de uso

- Despliegue en produccion con vLLM: el reempaquetado permite cargar el modelo en `vLLM 0.35.0` estandar con `trust_remote_code=False`, lo que simplifica pipelines de serving en entornos con politicas de seguridad que prohiben ejecucion de codigo remoto.
- Serving con SGLang: compatible con `SGLang 1.0.0` sin parches, adecuado para aplicaciones que requieren programacion de peticiones y batching continuo.
- Inferencia en GPU NVIDIA con cuantizacion NVFP4: el formato de 4 bits reduce el footprint de memoria frente a BF16, permitiendo servir un MoE de 35.000 millones en GPUs con menos VRAM (siempre que el hardware soporte NVFP4).
- Evaluacion de modelos MoE cuantizados: util como punto de partida para comparar calidad de generacion entre el original en BF16 y la version NVFP4 en tareas de razonamiento y codigo.
- Prototipado de aplicaciones multimodales: si se confirma la capacidad de vision, puede emplearse para tareas de descripcion de imagenes o extraccion de informacion de documentos, aunque no hay documentacion al respecto.
- Integracion en pipelines de investigacion: al estar bajo licencia Apache 2.0, es apto para experimentacion academica y comercial sin restricciones de licencia, sujeto a las limitaciones tecnicas del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamano del repositorio es de 46,9 GB, lo que da una cota inferior aproximada del espacio en disco necesario; la VRAM en inferencia depende de la cuantizacion efectiva y del runtime, y no se ha confirmado.
- GPU recomendadas: no disponible. El formato NVFP4 requiere GPUs NVIDIA con soporte para ese formato (generacion Blackwell o posterior, segun la documentacion de NVIDIA); no se confirma en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `vLLM 0.35.0` y `SGLang 1.0.0` (confirmadas por el autor del reempaquetado). Otras opciones como llama.cpp, Ollama o TGI no estan confirmadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shardiolabs/Qwen4-35B-A3B-NVFP4 | 35B totales / ~3B activos (no verificado) | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / ~3B activos (no verificado) | no disponible | Apache 2.0 (segun model card) | Hugging Face |
| Otros MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el repositorio original `RadixArk/Qwen4-35B-A3B-NVFP4`, del que este es una copia de pesos con configuracion y tokenizer ajustados para runtimes estandar. No se dispone de informacion sobre modelos alternativos comparables en la busqueda realizada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo de lenguaje generativo, cabe esperar alucinaciones, pero no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: no disponible; el campo de idiomas no esta poblado y la longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base puede tener terminos adicionales no reflejados en este repositorio.
- El identificador de parametros no esta verificado; no debe inferirse VRAM ni tamano de pesos a partir de el.
- El reempaquetado renombra `model_type` y `architectures`; esto puede romper la carga en versiones de vLLM o SGLang distintas de las indicadas (0.35.0 y 1.0.0).
- La cuantizacion NVFP4 puede degradar la calidad respecto al modelo original en BF16; no hay evaluaciones comparativas publicadas.
- El repositorio tiene 40 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion comunitaria.
- No se confirma el soporte de tool calling, agentes ni modo de razonamiento; no asumir estas capacidades en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/Qwen4-35B-A3B-NVFP4
- Repositorio base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Revision fijada del modelo base: `b5e5f103d0413640b83981af5b9cb932fd0e6d53`
