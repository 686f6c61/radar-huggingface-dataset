# Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix

## Resumen

Spark-X2.6-4B-Tenstorrent-Tensix es una version cuantizada del modelo de lenguaje Spark-X2.6-4B (de XHToken), redistribuida por Xylolabs y optimizada para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo resuelve el problema de ejecutar un LLM de 4.000 millones de parametros sobre NPUs de Tenstorrent, que no emplean los formatos de cuantizacion habituales (GGUF, AWQ, GPTQ) sino block-floating-point propietario (bfloat8_b y bfloat4_b).

Se publican dos variantes en carpetas separadas: BFP8 (MLP y atencion en bfloat8_b, resto en bf16; 4,685 GB empaquetados) y BFP4 (MLP y atencion en bfloat4_b, resto en bf16; 2,798 GB empaquetados). La cuantizacion se ha validado con KL divergence frente al modelo en BF16 sobre 16.288 posiciones de texto en ingles y coreano.

Es relevante porque demuestra un flujo de cuantizacion reproducible y verificable para hardware no-GPU, con scripts de empaquetado y verificacion incluidos, y porque el modelo base es un transformer de 4B con contexto y arquitectura no detallados en la informacion disponible. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas no disponibles; se mencionan 36 matrices fusionadas q_k_v_proj, capas de atencion deslizante y capas de atencion completa cada cuarta) |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8) y bfloat4_b (BFP4) en MLP y atencion; resto en bf16 |
| Idiomas soportados | en, zh (la evaluacion KL incluye ademas coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (carpetas bfp4/ y bfp8/) |

## Arquitectura y entrenamiento

El modelo base es XHToken/Spark-X2.6-4B, un transformer de 4.000 millones de parametros con atencion deslizante en la mayoria de capas y atencion completa cada cuarta capa, segun se deduce de la descripcion del reordenamiento de filas q y k. El codigo del modelo (configuration_spark.py y modeling_spark.py) proviene del modelo base y requiere trust_remote_code=True, con compatibilidad declarada para transformers 4.57.1 y dos parches necesarios en transformers 5.x.

Esta version no reentrena el modelo: aplica cuantizacion block-floating-point sobre las matrices de MLP y atencion, manteniendo el resto en bf16. Las 36 matrices fusionadas q_k_v_proj se almacenan en el orden de filas del modelo base y se permutan (filas q y k) al orden del dispositivo antes del empaquetado: pares rotatorios adyacentes en capas deslizantes, con layout parcial rotatorio aplicado primero en cada cuarta capa de atencion completa; las filas v no cambian. La permutacion reversible esta en bfp4/spark_layout.py. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, RLHF/DPO ni innovaciones de decodificacion del modelo base.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a en y zh segun la model card.
- Capacidad especial: cuantizacion block-floating-point para NPUs Tenstorrent Tensix, con verificacion de fidelidad mediante KL divergence frente a BF16.
- No se mencionan modos de pensamiento, vision ni audio.

## Casos de uso

- Inferencia en aceleradores Tenstorrent Wormhole y Blackhole: el modelo esta empaquetado especificamente para Tensix mediante tt-metal, ttnn y tt-forge, por lo que es la opcion directa para desplegar un LLM de 4B en estas NPUs sin portar manualmente la cuantizacion.
- Despliegue con restricciones de memoria: la variante BFP4 ocupa 2,798 GB empaquetados y la BFP8 4,685 GB, lo que permite ejecutar el modelo en dispositivos con poca memoria dedicada manteniendo fidelidad controlada (KL media de 0,06221 y 0,00091 respectivamente).
- Generacion de texto en ingles y chino: el modelo base declara soporte para ambos idiomas, adecuado para asistentes o generacion de contenido bilingue en esos dos idiomas.
- Evaluacion de fidelidad de cuantizacion: los scripts verify_grid.py y pack_tensix.py permiten reproducir el empaquetado y comprobar la salida frente al modelo de referencia, util en pipelines de validacion de modelos cuantizados.
- Integracion en transformers: el modelo se carga con trust_remote_code=True y transformers 4.57.1, lo que facilita pruebas en CPU/GPU antes de desplegar en Tensix.
- Prototipado de cuantizacion block-floating-point: el repositorio sirve como referencia para aplicar bfloat8_b y bfloat4_b a otros modelos con el mismo flujo de permutacion de filas q/k.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP y atencion bfloat4_b; resto bf16 | 2,798 | 0,06221 |
| Xylolabs BFP8 | MLP y atencion bfloat8_b; resto bf16 | 4,685 | 0,00091 |

La KL se mide sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un limite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 2,798 GB empaquetados para BFP4 y 4,685 GB para BFP8; el modelo base en bf16 rondaria los 8 GB para 4B parametros.
- GPU recomendadas: no aplica directamente; el destino son NPUs Tenstorrent Wormhole y Blackhole. Para pruebas previas al despliegue puede usarse cualquier GPU con memoria suficiente para el modelo en bf16 (aproximadamente 8 GB o mas).
- Compatibilidad con GPU consumer: no es el objetivo; el empaquetado es especifico de Tensix.
- Opciones de despliegue: tt-metal, ttnn y tt-forge sobre Tenstorrent; carga en transformers con trust_remote_code=True (transformers 4.57.1, con dos parches en 5.x). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Tenstorrent-Tensix (BFP8/BFP4) | 4B | no disponible | safetensors Tensix (Wormhole, Blackhole) | Apache 2.0 | Hugging Face |
| XHToken/Spark-X2.6-4B (base) | 4B | no disponible | safetensors, transformers | Apache 2.0 | Hugging Face |
| Alternativas de 4B en formato GGUF/AWQ/GPTQ | no disponible | no disponible | GPU/CPU | variable | no disponible |

No se dispone de datos de rendimiento de tareas para comparar con modelos de la misma categoria; la unica comparacion publicada es la KL frente a BF16 y frente a la referencia Q4_K_M.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una KL media de 0,06221 frente a BF16, muy superior a la de BFP8 (0,00091); para tareas sensibles a la precision conviene usar BFP8.
- El modelo solo declara soporte para ingles y chino; el coreano aparece en la evaluacion KL pero no como idioma soportado.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0, uso comercial permitido; los cambios respecto al modelo base se listan en NOTICE.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del autor del modelo base; la model card recomienda leer configuration_spark.py y modeling_spark.py antes de ejecutarlos.
- En transformers 5.x (por ejemplo 5.22.1) el codigo del modelo necesita dos cambios: _tied_weights_keys como mapa {"lm_head.weight": "model.embedding.weight"} y llamar a create_causal_mask y create_sliding_window_causal_mask con inputs_embeds en lugar de input_embeds.
- El empaquetado es especifico de Tensix; no es portable a GPU sin reempaquetar.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Longitud de contexto no disponible, lo que impide valorar escenarios de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Permutacion de layout: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/bfp4/spark_layout.py
