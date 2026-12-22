# seungduk/hy-mt3-1.8b-q4f16-webgpu

## Resumen

Hy-MT3 1.8B (q4f16 WebGPU) es una conversion a ONNX del modelo de traduccion tencent/Hy-MT3-1.8B, publicada por el usuario seungduk para su ejecucion en navegador mediante Transformers.js y WebGPU. El modelo original lo desarrolla Tencent y esta orientado a tareas de traduccion automatica, con un pipeline declarado de `translation`.

Esta version concreta no aporta pesos nuevos: es un empaquetado cuantizado a 4 bits con activaciones y cache KV en float16 (`dtype: "q4f16"`), pensado para reducir el peso del repositorio a 1,1 GB y permitir inferencia local en el cliente sin servidor. La arquitectura subyacente es `hunyuan_v1_dense`, con 1.800 millones de parametros y licencia Apache-2.0.

Su relevancia practica es acotada pero clara: demuestra un flujo reproducible de conversion de un modelo de traduccion de 1.8B a ONNX con cuantizacion int4 y soporte de cache KV en float16 para WebGPU, lo que permite integrar traduccion neuronal directamente en aplicaciones web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parametros totales | 1.8B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 con block size 32 y accuracy level 4 (pesos), float16 en activaciones y cache KV; formato q4f16 |
| Idiomas soportados | no disponible en esta ficha; la model card remite a la del modelo original |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx` + `onnx/model_q4f16.onnx_data`); el modelo base usa safetensors |

Datos adicionales del repositorio: tamano 1,1 GB, libreria `transformers.js`, pipeline `translation`, tags `onnx`, `webgpu`, `q4f16`. Creado y actualizado el 2026-12-22. Descargas y likes: 0.

## Arquitectura y entrenamiento

El modelo base pertenece a la familia `hunyuan_v1_dense` de Tencent, una arquitectura transformer densa de 1.8B parametros especializada en traduccion. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion esta en el proceso de conversion, no en el entrenamiento. Se genero con `onnxruntime_genai.models.builder` (0.17.1), `onnx` 1.24.0, `transformers` 5.17.0 y `torch` 2.16.0+cpu sobre Python 3.12, partiendo del commit `3e6f986e50bc409f31168973183bf653b236174d` del modelo original y verificando el SHA-256 LFS de `model.safetensors`. El grafo ONNX emplea GroupQueryAttention, RotaryEmbedding, SimplifiedLayerNormalization y SkipSimplifiedLayerNormalization, con MatMulNBits para pesos 4-bit (block size 32, accuracy level 4) y GatherBlockQuantized para los embeddings de tokens. Ademas, se fijo la dimension simbolica `kv_cache_dim` a 128 (dimension de cabeza) para que Transformers.js pueda construir la cache vacia en la primera pasada, y se anadio el bloque `transformers.js_config` en `config.json` con `kv_cache_dtype` float16 para q4f16.

## Capacidades

- Traduccion automatica de texto mediante el pipeline `text-generation` de Transformers.js con plantilla de chat.
- Soporte de formatos de prompt especificos de traduccion (por defecto, terminologia, estilo y otros), documentados en la model card del modelo original.
- Ejecucion en navegador con WebGPU, sin backend de servidor.
- Generacion determinista disponible (`do_sample: false`) y control de longitud con `max_new_tokens`.
- Compatibilidad con el chat template embebido en `tokenizer_config.json` (`chat_template.jinja`).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion integrada en aplicaciones web: el modelo se carga con `pipeline("text-generation", ..., { dtype: "q4f16", device: "webgpu" })` y traduce texto directamente en el cliente, evitando enviar contenido a un servidor y reduciendo costes de infraestructura.
- Traduccion con glosario o terminologia controlada: los formatos de prompt de terminologia permiten forzar equivalencias concretas en dominios tecnicos o legales, algo util para documentacion de producto.
- Traduccion con control de estilo: los formatos de prompt de estilo permiten ajustar el registro (formal, informal) sin reentrenar el modelo.
- Procesamiento de contenido generado por usuarios en el navegador: comentarios, chats o formularios pueden traducirse localmente antes de mostrarse, lo que ayuda con requisitos de privacidad y RGPD.
- Extensiones de navegador para lectura multilingue: al caber en 1,1 GB y ejecutarse sobre WebGPU, es viable empaquetar el modelo para traducir paginas o selecciones de texto de forma offline.
- Prototipado rapido de pipelines de traduccion: la build ONNX sirve para validar latencia y calidad en WebGPU antes de decidir un despliegue en servidor con el modelo en safetensors.
- Traduccion por lotes en entornos sin GPU dedicada: la cuantizacion int4 reduce el requisito de memoria y permite ejecutar el modelo en equipos con GPU integrada compatible con WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas de calidad de traduccion (BLEU, COMET, chrF) ni de latencia o throughput; remite a la model card del modelo original para datos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 1,1 GB, por lo que el peso de los parametros cuantizados a 4 bits es aproximadamente ese orden; a ello hay que sumar la cache KV en float16, cuyo tamano depende de la longitud de contexto, que no se especifica.
- GPU recomendadas: cualquier GPU con soporte WebGPU (navegadores basados en Chromium). No se indican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, es el escenario previsto (WebGPU en el navegador), aunque no se detallan modelos minimos verificados.
- Opciones de despliegue: Transformers.js con `device: "webgpu"` y `dtype: "q4f16"`; el grafo ONNX tambien es ejecutable con onnxruntime-genai, la herramienta con la que se genero.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| seungduk/hy-mt3-1.8b-q4f16-webgpu | 1.8B | no disponible | ONNX q4f16 | Apache-2.0 | Build para navegador con WebGPU |
| tencent/Hy-MT3-1.8B | 1.8B | no disponible | safetensors | Apache-2.0 | Modelo original, mismo autor y arquitectura |
| Otros modelos de traduccion de ~1-2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La unica comparativa solida es frente al modelo original: misma arquitectura y licencia, pero con pesos cuantizados a 4 bits y grafo ONNX preparado para WebGPU en lugar de safetensors para ejecucion en servidor.

## Limitaciones y advertencias

- Es una conversion de terceros: el autor del repositorio es seungduk, no Tencent; los cambios respecto al original se documentan en el archivo `NOTICE`.
- La cuantizacion int4 con block size 32 y accuracy level 4 puede degradar la calidad de traduccion frente al modelo en precision completa; no hay evaluacion publicada que cuantifique esa perdida.
- La lista de idiomas soportados no esta disponible en esta ficha; debe consultarse la model card de tencent/Hy-MT3-1.8B antes de asumir cobertura para un par de idiomas concreto.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar traduccion de documentos largos sin verificar el limite real.
- La ejecucion depende de WebGPU y de un navegador compatible; en entornos sin WebGPU el modelo no es utilizable con este pipeline.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso ni de incidencias resueltas.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE.txt` y `NOTICE` para conocer los cambios realizados y las obligaciones de atribucion.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card proporcionada; al ser un modelo de traduccion, los riesgos tipicos son omisiones, cambios de sentido y fallos en terminologia especializada.

## Enlaces

- Repositorio de la conversion: https://huggingface.co/seungduk/hy-mt3-1.8b-q4f16-webgpu
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Commit del modelo base usado en la conversion: `3e6f986e50bc409f31168973183bf653b236174d` (en el repositorio tencent/Hy-MT3-1.8B)
