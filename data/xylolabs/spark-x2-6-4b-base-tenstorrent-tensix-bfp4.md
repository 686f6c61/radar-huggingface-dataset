# Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs, especificamente empaquetada para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo original, desarrollado por el equipo SparkLLM, es un transformer de 4.447.623.680 parametros orientado a generacion de texto y a tareas de agente en dispositivo (on-device agents), segun el titulo de la cita incluida en la model card.

El interes de esta publicacion no reside en el modelo base en si, sino en el formato de cuantizacion: pesos en block floating point (bfloat4_b y bfloat8_b, formatos nativos de tt-metal/ttnn) que reducen el peso empaquetado a 2,798 GB en BFP4 y 4,685 GB en BFP8, con una divergencia KL media frente a BF16 de 0,03158 y 0,00029 respectivamente sobre 8.188 posiciones de texto en ingles y coreano. Esto lo convierte en una opcion practica para desplegar un modelo de 4B en hardware de inferencia de bajo consumo o en aceleradores dedicados.

La relevancia actual es doble: por un lado, demuestra un pipeline de cuantizacion post-entrenamiento (GPTQ) adaptado a un backend de hardware no convencional; por otro, mantiene la licencia Apache 2.0 del modelo base, lo que facilita su uso comercial. El repositorio incluye scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) y una variante GGUF Q4_K_M alojada en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (codigo `modeling_spark.py` del modelo base, requiere `trust_remote_code=True`) |
| Parametros totales | 4.447.623.680 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP y atencion, resto bf16); BFP8 (bfloat8_b en MLP y atencion, resto bf16); GGUF Q4_K_M en repositorio aparte |
| Idiomas soportados | en, zh (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para ttnn); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con atencion causal y ventana deslizante (el codigo del modelo base referencia `create_sliding_window_causal_mask`), con 36 matrices `q_k_v_proj` fusionadas, lo que sugiere una atencion con proyecciones QKV combinadas en 36 de las capas. El codigo de modelado y configuracion proviene de XHToken/Spark-X2.6-4B-Base y apunta a transformers 4.57.1; en transformers 5.x requiere dos ajustes documentados (mapa `_tied_weights_keys` y paso de `inputs_embeds` a las funciones de mascara causal). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de esta publicacion es la cuantizacion en block floating point nativa de Tensix. Las matrices de MLP y atencion se almacenan en bfloat4_b o bfloat8_b, mientras el resto de pesos permanece en bf16. El empaquetado respeta la rejilla de representacion del dispositivo: las 36 matrices `q_k_v_proj` fusionadas se guardan en el orden de filas del modelo base pero solo caen sobre la rejilla BFP4 en el orden de filas del dispositivo. Se incluyen utilidades de verificacion (`verify_grid.py`) y un modo `--device` para round-trip de los valores empaquetados. La fidelidad se mide con divergencia KL frente a BF16 sobre 8.188 posiciones de ingles y coreano.

## Capacidades

- Generacion de texto autoregresiva: es un modelo base preentrenado, por lo que continua texto; no esta ajustado para seguir instrucciones de forma nativa.
- Razonamiento y conocimiento general: capacidades propias de un transformer de 4B preentrenado, sin datos de benchmarks publicados en la informacion disponible.
- Multilingue limitado: ingles y chino declarados; la evaluacion de cuantizacion incluye coreano.
- Inferencia sobre Tenstorrent Tensix (Wormhole y Blackhole) mediante ttnn, con tipos bfloat4_b y bfloat8_b.
- Compatibilidad con transformers mediante `trust_remote_code=True` y `device_map="auto"`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Cargar los pesos BFP4 o BFP8 en Wormhole o Blackhole mediante ttnn para servir generacion de texto con un consumo de memoria de 2,8 GB o 4,7 GB respectivamente, muy por debajo del peso en bf16.
- Prototipado de pipelines de cuantizacion: usar `pack_tensix.py` y `verify_grid.py` como referencia para empaquetar otros modelos en block floating point y validar la rejilla de representacion del dispositivo.
- Generacion de texto en ingles y chino en entornos con restricciones de memoria: el formato BFP4 permite alojar un modelo de 4B en DRAM de dispositivos con presupuesto ajustado.
- Fine-tuning posterior sobre la variante BFP8: al mantener MLP y atencion en bfloat8_b con KL de 0,00029 frente a BF16, es una base razonable para adaptaciones de dominio cuando se necesita fidelidad alta.
- Evaluacion comparativa de formatos: comparar BFP4, BFP8 y GGUF Q4_K_M (KL 0,03158, 0,00029 y 0,02702) para decidir el compromiso entre tamano y fidelidad en un despliegue concreto.
- Investigacion sobre fidelidad de cuantizacion: el repositorio documenta la metodologia KL sobre 8.188 posiciones, util para replicar estudios de degradacion en block floating point.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| Xylolabs BFP4 (bfloat4_b en MLP y atencion) | 2,798 | 0,03158 |
| Xylolabs BFP8 (bfloat8_b en MLP y atencion) | 4,685 | 0,00029 |
| Xylolabs Q4_K_M (llama.cpp, repo separado) | 2,600 | 0,02702 |

La KL se mide sobre 8.188 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la model card remite a BENCHMARKS.md para la comparacion completa.

## Requisitos de hardware

- VRAM/peso en memoria: 2,798 GB para BFP4 y 4,685 GB para BFP8 (pesos empaquetados). El peso en bf16 del modelo base de 4.447.623.680 parametros seria aproximadamente 8,9 GB, por lo que la cuantizacion reduce el footprint entre un 47 % y un 69 %.
- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole con tt-metal/ttnn. No se documenta soporte para GPU NVIDIA o AMD en esta publicacion.
- GPU de consumo: no aplica directamente; para GPU convencionales existe la variante GGUF Q4_K_M (2,600 GB), que cabe en GPUs con 4 GB o mas de VRAM mediante llama.cpp.
- Opciones de despliegue: ttnn sobre Tensix (formato nativo); transformers con `trust_remote_code=True` y `device_map="auto"`; llama.cpp para la variante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4 (este) | 4,45 B | no disponible | BFP4, BFP8, GGUF Q4_K_M | Apache 2.0 | Hugging Face, 44 descargas |
| XHToken/Spark-X2.6-4B-Base | 4,45 B | no disponible | bf16 | Apache 2.0 | Hugging Face (modelo base) |
| Xylolabs/Spark-X2.6-4B-Base-GGUF | 4,45 B | no disponible | Q4_K_M | Apache 2.0 | Hugging Face (repo separado) |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento frente a otros modelos de 4B de la misma categoria; la comparacion disponible se limita a formatos del mismo modelo y a la fidelidad KL documentada.

## Limitaciones y advertencias

- Es un modelo base preentrenado: continua texto y no sigue instrucciones de forma fiable; la plantilla de chat del repositorio base se conserva pero no convierte al modelo en un asistente ajustado.
- La evaluacion de cuantizacion (KL) se realizo sobre ingles y coreano, pese a que los idiomas declarados son ingles y chino; no hay datos de fidelidad para chino.
- El formato BFP4 introduce una divergencia KL de 0,03158, notablemente superior a BFP8 (0,00029); para tareas sensibles a la fidelidad conviene BFP8 o GGUF Q4_K_M.
- Dependencia de hardware especifico: los pesos estan empaquetados para Tensix; usarlos fuera de tt-metal requiere el codigo del modelo base y puede no aprovechar el formato.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo base; auditar antes de desplegar en produccion.
- En transformers 5.x el codigo del modelo base necesita dos modificaciones documentadas; sin ellas la carga falla.
- Las 36 matrices `q_k_v_proj` fusionadas solo caen sobre la rejilla BFP4 en el orden de filas del dispositivo, no en el del modelo base; manipularlas sin respetar ese orden rompe la cuantizacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a un modelo base de 4B sin ajuste por alineamiento.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero NOTICE segun indica la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante GGUF: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix/blob/main/LICENSE
