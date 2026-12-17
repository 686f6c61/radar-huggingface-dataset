# Xylolabs/Spark-X2.6-4B-Tensix-BFP8

## Resumen

Spark-X2.6-4B-Tensix-BFP8 es una cuantización en formato block floating point (BFP8) del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs y orientada específicamente a aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El objetivo del proyecto es ofrecer pesos ya empaquetados y verificados para ejecutar el modelo sobre NPUs de Tenstorrent mediante el stack tt-metal, ttnn y tt-forge, evitando al usuario el proceso de conversión y permutación de matrices.

El repositorio incluye dos variantes de cuantización: BFP8 (MLP y atención en bfloat8_b, resto en bf16, 4,685 GB empaquetados) y BFP4 (MLP y atención en bfloat4_b, resto en bf16, 2,798 GB empaquetados). La variante BFP8 reporta una divergencia media de KL de 0,00091 frente a BF16, mientras que BFP4 sube a 0,06221, lo que hace de BFP8 la opción recomendada para producción.

El modelo base es un transformer de 4B parámetros con soporte para inglés y chino, licencia Apache 2.0, y código de modelado propio que requiere `trust_remote_code=True`. La ficha está pensada para desarrolladores que necesitan evaluar rápidamente si esta cuantización es adecuada para su hardware Tenstorrent.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (código propio `configuration_spark.py` / `modeling_spark.py`, atención con ventana deslizante y capas de atención completa parcial-rotary) |
| Parámetros totales | 4B (según nombre del modelo base; recuento no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BFP8 (bfloat8_b en MLP y atención), BFP4 (bfloat4_b en MLP y atención), resto en bf16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (carpetas `bfp8/` y `bfp4/`) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.6-4B emplea una arquitectura transformer con atención de ventana deslizante combinada con capas de atención completa cada cuatro capas, donde se aplica un layout parcial-rotary. Las 36 matrices fusionadas `q_k_v_proj` se almacenan en el orden de filas del modelo base y se permutan antes del empaquetado: los pares rotatorios adyacentes se reordenan en las capas de ventana deslizante, y en cada cuarta capa de atención completa se aplica primero el layout parcial-rotary; las filas v permanecen sin cambios. La permutación reversible está documentada en `bfp4/spark_layout.py`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización es de tipo block floating point (BFP), un formato nativo de los NPUs Tensix que agrupa bloques de valores con un exponente compartido, lo que reduce el ancho de bits efectivo manteniendo precisión relativa aceptable. Xylolabs publica scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en el dispositivo.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y conversación multi-turno (el modelo base está etiquetado como `text-generation`).
- Capacidad de seguir plantillas de chat (la evaluación KL incluye texto plano y con plantilla de chat).
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal, ttnn y tt-forge.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar el modelo en aceleradores Wormhole o Blackhole usando los pesos ya empaquetados en `bfp8/`, evitando la conversión manual desde BF16 y aprovechando el formato block floating point nativo del NPU.
- Evaluación de precisión de cuantización: comparar BFP8 (KL 0,00091) y BFP4 (KL 0,06221) frente a BF16 para decidir el equilibrio entre huella de memoria y fidelidad en una aplicación concreta.
- Generación de texto bilingüe inglés-chino: el modelo base soporta ambos idiomas, por lo que puede usarse en tareas de redacción, resumen o traducción en esos dos idiomas con contexto de chat.
- Prototipado en entornos de investigación con NPUs: usar el repo como referencia reproducible para validar pipelines tt-metal/ttnn antes de escalar a modelos mayores.
- Servicio de chat ligero en producción: con 4B parámetros y pesos BFP8 de 4,685 GB, el modelo cabe en memoria de un acelerador Tensix y puede atender cargas de generación de texto de baja latencia.
- Verificación de layout de matrices fusionadas: reutilizar `spark_layout.py` y `verify_grid.py` como base para portar otros modelos con matrices `q_k_v_proj` fusionadas al formato Tensix.

## Benchmarks y rendimiento

| Variante | Formato | Tamaño empaquetado (GB) | KL medio vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP y atención bfloat4_b, resto bf16 | 2,798 | 0,06221 |
| Xylolabs BFP8 | MLP y atención bfloat8_b, resto bf16 | 4,685 | 0,00091 |

La métrica KL cubre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de KL medio de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repo ocupa 16,4 GB en total, con la variante BFP8 empaquetada en 4,685 GB y la BFP4 en 2,798 GB.
- GPU recomendadas: no aplica; el modelo está orientado a NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- Compatibilidad con GPU consumer: no documentada; el formato BFP y el empaquetado Tensix no son directamente ejecutables en GPU estándar sin conversión previa.
- Opciones de despliegue: tt-metal, ttnn y tt-forge; el código de modelado se carga con `trust_remote_code=True` en transformers 4.57.1 (con dos cambios necesarios en transformers 5.x: `_tied_weights_keys` como mapa y `create_causal_mask`/`create_sliding_window_causal_mask` con `inputs_embeds`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Tensix-BFP8 (este) | 4B | No disponible | BFP8/BFP4 para Tensix | Apache 2.0 | Hugging Face (120 descargas) |
| XHToken/Spark-X2.6-4B (base) | 4B | No disponible | BF16, transformers | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M citada en la model card | No disponible | No disponible | GGUF Q4_K_M | No disponible | No disponible |

No se dispone de datos de rendimiento de tareas para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL de 0,06221 frente a BF16, considerablemente mayor que la de BFP8 (0,00091); para producción se recomienda BFP8 salvo que la restricción de memoria sea crítica.
- El modelo base solo declara soporte para inglés y chino; no hay evidencia de rendimiento en castellano.
- El código de modelado requiere `trust_remote_code=True`; el propio autor recomienda revisar `configuration_spark.py` y `modeling_spark.py` antes de ejecutarlos.
- El código apunta a transformers 4.57.1; en transformers 5.x son necesarios dos parches manuales documentados en la model card.
- El recuento de parámetros de 4B no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de 4B, cabe esperar limitaciones típicas de esa escala.
- La licencia Apache 2.0 permite uso comercial, siempre que se respeten las condiciones de atribución y el archivo NOTICE con los cambios realizados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de referencia Tensix: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix
- Layout de permutación: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/bfp4/spark_layout.py
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
