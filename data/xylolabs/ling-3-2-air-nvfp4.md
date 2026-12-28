# Xylolabs/Ling-3.2-air-NVFP4

## Resumen

Ling-3.2-air-NVFP4 es una version cuantizada en NVFP4 (formato de 4 bits de NVIDIA, gestionado mediante `compressed-tensors`) del modelo multimodal inclusionAI/Ling-3.2-air, publicada por Xylolabs. El modelo original es un transformer de mezcla de expertos (MoE) con capacidad de vision, disenado para tareas de image-text-to-text y generacion de texto conversacional. La cuantizacion reduce el peso total a 77,89 GB repartidos en 17 shards, manteniendo en BF16 las capas densas iniciales, la atencion, los expertos compartidos, los routers, el codificador de vision, los embeddings y el `lm_head`, mientras que los expertos MoE enrutados (capas 2 a 41 y la capa MTP 42) se almacenan en FP4 con grupos de 16.

Su relevancia radica en que permite desplegar un modelo MoE multimodal de gran tamano en una unica GPU H200 (141 GB) con vLLM, algo inviable en BF16 para hardware de gama alta convencional. La ficha tecnica del autor reporta una divergencia KL media frente al modelo original de 0,0636 (solo pesos) y 0,0324 en datos held-out, con una tasa de coincidencia top-1 del 92,70 %, lo que indica una degradacion acotada por la cuantizacion. La licencia es MIT, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (clase `bailing_moe_v3_vl`) con capa MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona cache de 0,3 GB para 32K de contexto) |
| Tipos de cuantizacion | NVFP4 (FP4 con grupos de 16) en expertos MoE enrutados; BF16 en capas densas, atencion, expertos compartidos, routers, vision encoder, embeddings y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (17 shards, 77,89 GB), `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `bailing_moe_v3_vl` del modelo base inclusionAI/Ling-3.2-air: un transformer de mezcla de expertos con capacidad multimodal (procesa imagen y texto) y una capa MTP (multi-token prediction) adicional en la posicion 42. La cuantizacion aplicada por Xylolabs afecta exclusivamente a los expertos MoE enrutados de las capas 2 a 41 y a la capa MTP 42, que pasan a FP4 con escalas por grupo de 16; el resto de componentes criticos (atencion, routers, expertos compartidos, vision encoder, embeddings y cabeza de salida) permanecen en BF16 para preservar la precision numerica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion se realizo con el metodo de Xylolabs (repo `tensix-bfp-gptq`) y se documenta en `BENCHMARKS.md`, con hashes de ficheros en `MANIFEST`. La model card advierte de un detalle tecnico relevante: en las ultimas capas, el kernel por defecto de vLLM limita las activaciones de los expertos a 7, mientras que el limite propio del modelo es 4, por lo que se recomienda usar `--moe-backend marlin` en H100 y H200.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal image-text-to-text: el pipeline declarado es `image-text-to-text` e incluye un vision encoder en BF16.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base, no verificadas en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas soportados.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Decodificacion con multi-token prediction (capa MTP 42 presente en la arquitectura).
- Cuantizacion NVFP4 optimizada para inferencia en GPU NVIDIA con vLLM.

## Casos de uso

- Despliegue de un modelo MoE multimodal en una unica GPU H200: con 77,9 GB de pesos y 0,3 GB de cache para 32K de contexto, el modelo cabe en los 141 GB de una H200 junto con los buffers de vLLM, evitando la necesidad de sharding multi-GPU.
- Asistentes conversacionales con entrada de imagen: el pipeline image-text-to-text permite construir chatbots que reciben capturas, documentos escaneados o fotos y responden en texto, aprovechando el vision encoder en BF16 para no degradar la percepcion visual.
- Servicio de inferencia de alto rendimiento con vLLM: el backend marlin para los expertos FP4 y el soporte de `compressed-tensors` permiten servir el modelo con `vllm serve Xylolabs/Ling-3.2-air-NVFP4 --trust-remote-code --moe-backend marlin`, con throughput superior al de una version BF16 equivalente.
- Evaluacion comparativa de cuantizacion: los datos de divergencia KL (0,0636 solo pesos; 0,0324 held-out) y coincidencia top-1 (92,70 %) permiten usar este checkpoint como referencia para estudiar el impacto de NVFP4 frente al modelo original en tareas de generacion y chat.
- Procesamiento de documentos largos con contexto extendido: la cache de 0,3 GB para 32K sugiere soporte de ventanas largas; se puede emplear para resumen y extraccion de informacion sobre documentos extensos con imagenes incrustadas.
- Integracion en pipelines de agentes de codigo: la model card incluye un prompt listo para agentes de programacion que arrancan el modelo en vLLM, lo que facilita su uso como backend en flujos de generacion asistida de codigo.
- Prototipado en entornos con licencia permisiva: al ser MIT, el checkpoint puede integrarse en productos comerciales sin restricciones de licencia, siempre que se cumplan los avisos de `LICENSE` y `NOTICE`.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo original (no benchmarks estandar como MMLU o HumanEval):

| Metrica | WikiText-2 KL | Chat KL | Held-out KL | Mean top-1 |
|---|---:|---:|---:|---:|
| Xylolabs NVFP4, solo pesos | 0,0636 | 0,0236 | 0,0324 | 92,70 % |
| Xylolabs NVFP4, pesos y activaciones | 0,1151 | 0,0447 | 0,0634 | 90,25 % |

Las activaciones se redondearon en software con las escalas almacenadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 77,9 GB de pesos mas 0,3 GB de cache para 32K de contexto; los buffers de vLLM se suman aparte. La model card recomienda planificar para una H200 (141 GB).
- GPU recomendadas: NVIDIA H200 (141 GB) como objetivo principal; H100 con `--moe-backend marlin` (la model card menciona H100 y H200 para el backend marlin, aunque no confirma que los 77,9 GB quepan en los 80 GB de una H100).
- Cabe en GPU de consumo: no disponible; con 77,9 GB de pesos no cabe en RTX 4090 (24 GB) ni en GPUs consumer actuales.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Ling-3.2-air-NVFP4 --trust-remote-code --moe-backend marlin`); existe una version GGUF publicada por el mismo autor (Xylolabs/Ling-3.2-air-GGUF) para otros motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-air-NVFP4 | no disponible | no disponible (cache 32K) | NVFP4 (77,89 GB, 17 shards) | MIT | Hugging Face |
| inclusionAI/Ling-3.2-air | no disponible | no disponible | BF16 (original) | MIT | Hugging Face |
| Xylolabs/Ling-3.2-air-GGUF | no disponible | no disponible | GGUF | MIT (heredada) | Hugging Face |

No se dispone de datos de benchmarks ni de parametros para comparar con modelos de otras familias; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce divergencia respecto al modelo original: KL de 0,0636 (solo pesos) y 0,1151 (pesos y activaciones) en WikiText-2, con coincidencia top-1 del 90,25 % en el peor caso.
- En las ultimas capas, el kernel por defecto de vLLM limita las activaciones de los expertos a 7 frente al limite propio del modelo de 4; es obligatorio usar `--moe-backend marlin` en H100 y H200 para evitar degradacion.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo personalizado del repositorio.
- El modelo base no documenta idiomas soportados en la informacion disponible; no se puede asumir cobertura multilingue.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Los requisitos de memoria (77,9 GB de pesos) excluyen su uso en GPUs de consumo; el despliegue realista exige H200 o configuraciones multi-GPU.
- La licencia MIT permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` del repositorio.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Version GGUF: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Guia de despliegue: https://modelzoo.xylolabs.com/m/ling-3.2-air-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodo y calibracion: https://huggingface.co/Xylolabs/Ling-3.2-air-NVFP4/blob/main/BENCHMARKS.md
- Hashes de ficheros: https://huggingface.co/Xylolabs/Ling-3.2-air-NVFP4/blob/main/MANIFEST
