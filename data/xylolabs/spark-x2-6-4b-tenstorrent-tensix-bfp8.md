# Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8

## Resumen

Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 es una version cuantizada del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs y optimizada para los aceleradores NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo emplea formatos de cuantizacion de bloque (block floating point) propietarios de Tenstorrent: bfloat8_b para las capas de atencion y MLP, manteniendo el resto de pesos en bf16.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 4B de parametros sobre hardware NPU de Tenstorrent, una alternativa emergente a las GPU tradicionales en el ambito de la inferencia de IA. El repositorio incluye scripts de empaquetado (`pack_tensix.py`) y verificacion (`verify_grid.py`), asi como una permutacion reversible de las matrices `q_k_v_proj` para adaptar el orden de las filas al layout del dispositivo.

El modelo soporta generacion de texto en ingles y chino, se distribuye bajo licencia Apache 2.0 y esta pensado para despliegues en inferencia sobre hardware Tensix. La cuantizacion BFP8 reporta una perdida de calidad muy baja (KL medio de 0.00091 frente a BF16) sobre 16.288 posiciones de texto en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Spark-X2.6-4B; detalles de atencion no disponibles) |
| Parametros totales | 4B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b en MLP y atencion, resto bf16) y BFP4 (bfloat4_b en MLP y atencion, resto bf16) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para Tensix) |

## Arquitectura y entrenamiento

El modelo base es XHToken/Spark-X2.6-4B, un transformer de aproximadamente 4.000 millones de parametros. La model card del modelo cuantizado no detalla la arquitectura interna (tipo de atencion, uso de atencion lineal, decodificacion especulativa, etc.), ni los datos de entrenamiento, numero de tokens o si se aplico RLHF/DPO. La informacion disponible se centra en el proceso de cuantizacion y empaquetado para hardware Tensix.

La innovacion tecnica destacable es la cuantizacion mediante block floating point (BFP) especifica para las NPU Tensix. Las matrices fusionadas `q_k_v_proj` (36 en total) se almacenan en el orden de filas del modelo base y se permutan antes del empaquetado: las filas q y k se reordenan al layout del dispositivo (pares rotatorios adyacentes en capas con sliding window, con layout de rotacion parcial aplicado primero en cada cuarta capa de atencion completa), mientras que las filas v permanecen sin cambios. La permutacion reversible se documenta en `bfp4/spark_layout.py`.

## Capacidades

- Generacion de texto en ingles y chino.
- Inferencia optimizada para NPU Tensix (Wormhole, Blackhole) mediante formatos bfloat8_b y bfloat4_b.
- Ejecucion sobre el stack de Tenstorrent: tt-metal, ttnn y tt-forge.
- Integracion con transformers 4.57.1 (con `trust_remote_code=True`); en transformers 5.x requiere dos ajustes documentados en la model card.
- Soporte de plantilla de chat (la evaluacion KL se realizo tanto en texto plano como con chat template).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia en hardware NPU de Tenstorrent: el modelo esta empaquetado especificamente para Wormhole y Blackhole, lo que permite desplegar generacion de texto en entornos sin GPU convencional, aprovechando la eficiencia energetica de las NPU Tensix.
- Evaluacion de cuantizacion BFP en produccion: los formatos bfloat8_b y bfloat4_b permiten comparar el impacto de la precision reducida en tareas reales, con metricas KL documentadas (0.00091 para BFP8 y 0.06221 para BFP4 frente a BF16).
- Generacion de texto bilingue ingles-chino: adecuado para aplicaciones que requieran respuestas en ambos idiomas, como asistentes de documentacion o chatbots multilingues basicos.
- Prototipado de pipelines de inferencia en Tenstorrent: los scripts `pack_tensix.py` y `verify_grid.py` facilitan la validacion del empaquetado antes de desplegar en dispositivo.
- Investigacion en cuantizacion de bloque: el modelo sirve como caso de estudio reproducible para comparar BFP4 y BFP8 en un transformer de 4B, con permutaciones de layout documentadas y reversibles.
- Despliegue en entornos de borde con restricciones de memoria: la version BFP8 ocupa 4.685 GB empaquetada (frente a 2.798 GB en BFP4), lo que permite ejecutar el modelo en dispositivos con memoria limitada.
- Fine-tuning o adaptacion sobre el modelo base: al estar bajo Apache 2.0 y mantener el codigo de modelo del base, es posible partir de el para tareas especificas en ingles o chino.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de fidelidad de cuantizacion (KL divergence media frente a BF16), evaluadas sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con chat template:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (bfloat4_b en MLP y atencion) | 2.798 | 0.06221 |
| BFP8 (bfloat8_b en MLP y atencion) | 4.685 | 0.00091 |

El limite de KL media aceptado es 1.5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: la version BFP8 ocupa 4.685 GB empaquetada; la BFP4, 2.798 GB. El repositorio completo pesa 16.4 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole, Blackhole). No esta disenado para GPU convencionales.
- Cabe en consumer GPU: no disponible; el empaquetado es especifico para Tensix y no se documenta ejecucion en GPU.
- Opciones de despliegue: stack de Tenstorrent (tt-metal, ttnn, tt-forge) mediante los scripts `pack_tensix.py` y `verify_grid.py`; carga del modelo con transformers 4.57.1 y `trust_remote_code=True`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 | ~4B | no disponible | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| XHToken/Spark-X2.6-4B (base) | ~4B | no disponible | Apache 2.0 | GPU/CPU generico |
| Modelos 4B cuantizados GGUF (Q4_K_M) | ~4B | no disponible | variable | GPU/CPU generico |

La comparativa se limita al modelo base y a referencias de cuantizacion mencionadas en la model card (Q4_K_M como referencia de KL). No se dispone de datos de rendimiento frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo esta empaquetado exclusivamente para NPU Tensix; no es ejecutable directamente en GPU o CPU sin reempaquetado.
- La cuantizacion BFP4 introduce una perdida de calidad notablemente mayor (KL 0.06221) que BFP8 (KL 0.00091); para produccion se recomienda BFP8 salvo restricciones severas de memoria.
- El codigo de modelo requiere `trust_remote_code=True`; la model card recomienda revisar `configuration_spark.py` y `modeling_spark.py` antes de ejecutarlo.
- En transformers 5.x (p. ej. 5.22.1) el codigo falla sin dos modificaciones documentadas (`_tied_weights_keys` como mapa y `create_causal_mask`/`create_sliding_window_causal_mask` con `inputs_embeds`).
- Solo se documentan idiomas ingles y chino; el rendimiento en otros idiomas no esta evaluado.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto especificas.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se listan en `NOTICE` y deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Permutacion de layout: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/bfp4/spark_layout.py
- Benchmarks: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
