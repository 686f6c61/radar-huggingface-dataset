# Xylolabs/ETA0-27B-NVFP4

## Resumen

ETA0-27B-NVFP4 es una version cuantizada en formato NVFP4 (4 bits de pesos) del modelo multimodal OpenMOSS-Team/ETA0-27B, publicada por Xylolabs. El modelo original es un transformer de tipo qwen3_5 con capacidad de image-text-to-text (entrada de imagen y texto, salida de texto) y 27.000 millones de parametros nominales, orientado a tareas conversacionales y de razonamiento multimodal.

La cuantizacion se ha realizado con OBS/GPTQ sobre las 64 capas del decodificador, dejando en BF16 los embeddings, el `lm_head`, las proyecciones `linear_attn.in_proj_a/b`, las normalizaciones y el codificador de vision (`model.visual.*`). El resultado son 2 shards que ocupan 19,744 GB, lo que reduce de forma sustancial el peso en disco y la memoria necesaria frente al checkpoint original en BF16.

Es relevante ahora porque permite desplegar un modelo multimodal de 27B en GPUs con menos VRAM manteniendo una fidelidad alta respecto al modelo BF16: la model card reporta una divergencia KL media de 0,0186 en WikiText-2 con un 94,28 % de coincidencia top-1, y 38/40 aciertos en la comprobacion de respuestas. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5), multimodal image-text-to-text |
| Parametros totales | 27B (nominal, segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (compressed-tensors, nvfp4-pack-quantized), W4A16; componentes selectos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, 19,744 GB) |

## Arquitectura y entrenamiento

El modelo base es OpenMOSS-Team/ETA0-27B, un transformer de la familia qwen3_5 con 64 capas de decodificador y un codificador de vision integrado (`model.visual.*`), disenado para tareas de image-text-to-text. La model card de la version cuantizada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta ficha es el proceso de cuantizacion: se aplica OBS/GPTQ a las 64 capas del decodificador para obtener pesos NVFP4 (4 bits), mientras que embeddings, `lm_head`, las proyecciones `linear_attn.in_proj_a/b`, las normalizaciones y el codificador de vision se mantienen en BF16. La cuantizacion se midio en NVIDIA H200 con PyTorch y `transformers 5.27.0` en modo W4A16. La model card menciona tambien resultados W4A4 y comparativas completas en `BENCHMARKS.md` y `accuracy-by-size.csv`, aunque esos ficheros no se han incluido en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprension de imagenes combinada con texto: el pipeline declarado es image-text-to-text y el codificador de vision se conserva en BF16.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible, aunque la familia qwen3_5 suele cubrir estas tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Asistente multimodal de atencion al cliente: el modelo puede recibir capturas de pantalla o fotos de productos junto con texto y mantener conversaciones multi-turno, aprovechando su naturaleza image-text-to-text y su ventana de contexto (no disponible).
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos escaneados combinando el codificador de vision con el decodificador de lenguaje.
- Descripcion y etiquetado automatico de imagenes en pipelines de contenido: generacion de descripciones y metadatos a partir de imagenes para catalogos o moderacion.
- Despliegue en servidores con VRAM limitada: al ocupar 19,744 GB en NVFP4, permite servir un modelo de 27B en GPUs de 24-48 GB donde el checkpoint BF16 no cabria, usando vLLM segun la guia de Model Zoo de Xylolabs.
- Investigacion sobre cuantizacion: sirve como referencia reproducible de cuantizacion NVFP4 con OBS/GPTQ sobre 64 capas, con metricas KL y top-1 publicadas frente a BF16.
- Evaluacion comparativa de fidelidad: util para medir el impacto de W4A16 frente a BF16 en tareas de chat y texto retenido, usando las metricas de la model card.
- Integracion en aplicaciones conversacionales con imagen: chatbots que responden preguntas sobre imagenes enviadas por el usuario en entornos con licencia Apache-2.0.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` en modo W4A16:

| Metrica | WikiText-2 | Chat | Texto retenido |
|---|---:|---:|---:|
| KL divergence | 0,018646 | 0,038864 | 0,035709 |
| Top-1 agreement | 94,28 % | 94,85 % | 93,96 % |

| Comprobacion | Resultado |
|---|---:|
| Answer check | 38/40 |
| Tamano de pesos | 19,744 GB |

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los resultados W4A4 y las comparativas completas se remiten a `BENCHMARKS.md` y `accuracy-by-size.csv`, no incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 19,744 GB en NVFP4; a ello hay que sumar la cache KV, activaciones y el codificador de vision en BF16, por lo que se recomienda al menos 24-32 GB de VRAM para inferencia en W4A16.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de la model card) y GPUs con soporte de NVFP4; no se detallan otras GPU recomendadas en la informacion disponible.
- Cabe en GPU consumer: no confirmado; con 19,744 GB de pesos, encajaria en GPUs de 24 GB o mas solo si el soporte NVFP4 y la cache KV lo permiten, dato no disponible.
- Opciones de despliegue: vLLM (referenciado en la model card via vllm-project/vllm y la guia de Model Zoo de Xylolabs) y `transformers` (libreria declarada). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ETA0-27B-NVFP4 | 27B (nominal) | no disponible | NVFP4 (W4A16), 19,744 GB | Apache-2.0 | Hugging Face, 116 descargas |
| OpenMOSS-Team/ETA0-27B | 27B (nominal) | no disponible | BF16 (checkpoint original) | Apache-2.0 | Hugging Face |
| Alternativas de 27B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es frente al checkpoint original OpenMOSS-Team/ETA0-27B en BF16, del que esta version es una cuantizacion con las metricas de fidelidad indicadas en la seccion de benchmarks. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la model card.
- Riesgo de alucinacion: no cuantificado; la cuantizacion introduce una divergencia KL respecto a BF16 (0,0186-0,0389 segun el conjunto), lo que puede degradar ligeramente la fidelidad en tareas sensibles.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, por lo que no se puede garantizar cobertura multilingue ni ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del repositorio; el modelo deriva del checkpoint upstream en la revision `00420b36a47d131968c417be0df5f04728a23fd5`.
- Caveats para produccion: el soporte de NVFP4 depende de hardware y software compatibles (vLLM, `transformers` reciente); el recuento de parametros de 27B no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM; los resultados W4A4 y las comparativas completas no se han podido verificar porque los ficheros referenciados no estan en la informacion disponible.
- El modelo tiene 0 likes y 116 descargas, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Guia de despliegue (Model Zoo): https://modelzoo.xylolabs.com/m/eta0-27b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion (referenciado en assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de benchmarks referenciados (no incluidos): `BENCHMARKS.md`, `accuracy-by-size.csv` en el repositorio de Hugging Face.
