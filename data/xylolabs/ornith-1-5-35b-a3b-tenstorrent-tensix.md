# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-35B-A3B-Tenstorrent-Tensix es una cuantizacion del modelo Ornith 1.5 35B A3B, desarrollado originalmente por ornith-ai, adaptada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix mediante la libreria tt-metal y su API ttnn. El modelo base es un transformer MoE (Mixture of Experts) de 35.000 millones de parametros totales con 3.000 millones activos por token, heredero de componentes de Qwen3.5 segun declara la propia model card. La cuantizacion reduce el peso empaquetado a 21,2 GB, lo que permite desplegarlo en hardware NPU de Tenstorrent con un coste de memoria muy inferior al de los pesos en BF16.

La innovacion principal de esta variante es el uso de block floating point (BFP) en lugar de enteros: los expertos enrutados se almacenan en bfloat4_b, mientras que la atencion, los expertos compartidos y la cabeza LM se mantienen en bfloat8_b, y el resto en bf16. Esta estrategia de cuantizacion mixta logra una divergencia media de KL de 0,058006 frente a BF16 sobre 8.188 posiciones de textos en ingles y coreano, lo que indica una degradacion controlada de la distribucion de salida.

El modelo es relevante porque demuestra que es viable ejecutar un MoE de 35B con calidad cercana al original en hardware no-GPU, abriendo la puerta a despliegues en entornos con NPUs Tenstorrent. La variante es solo de texto: se han eliminado los pesos de vision y de MTP (multi-token prediction), y el drafting esta deshabilitado. La licencia es MIT, con componentes heredados de Qwen3.5 bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredero de componentes Qwen3.5) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en expertos enrutados; BFP8 (bfloat8_b) en atencion, expertos compartidos y LM head; bf16 en el resto |
| Idiomas soportados | en, ko |
| Licencia | MIT (componentes Qwen3.5 heredados bajo Apache 2.0) |
| Formato de pesos | safetensors (empaquetado para Tensix) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), con 35B de parametros totales y 3B activos por token, lo que le confiere un coste de inferencia por token mucho menor que un denso equivalente. La model card indica que hereda componentes de Qwen3.5, aunque no detalla la composicion exacta de la capa MoE ni el numero de expertos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta variante es la cuantizacion en block floating point para Tensix. Los expertos enrutados se cuantizan a bfloat4_b (4 bits con exponente compartido por bloque), mientras que las capas mas sensibles (atencion, expertos compartidos y cabeza LM) se mantienen en bfloat8_b, y el resto en bf16. Esta asignacion selectiva de precision busca preservar la calidad en las partes criticas del modelo. Ademas, se han eliminado los pesos de vision y de MTP, y el drafting esta deshabilitado, por lo que se trata de un artefacto estrictamente de decodificacion de texto. El repo incluye utilidades `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en el dispositivo.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y respuesta a instrucciones conversacionales (chat template con opcion de thinking deshabilitado).
- Soporte de modo thinking (la model card usa el parametro `enable_thinking` en el chat template).
- Capacidad de ejecucion en NPUs Tenstorrent Tensix mediante ttnn.
- No incluye vision (pesos eliminados en esta variante).
- No incluye MTP ni decodificacion especulativa (drafting deshabilitado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado especificamente para NPUs Tensix, por lo que encaja en entornos que ya dispongan de estos aceleradores y quieran ejecutar un MoE de 35B sin GPUs.
- Inferencia de texto en ingles y coreano: adecuado para aplicaciones de generacion y chat en estos dos idiomas, con la ventaja de un coste por token bajo gracias a los 3B parametros activos.
- Prototipado de asistentes conversacionales: el chat template permite alternar entre modo thinking y respuesta directa, util para experimentar con distintos estilos de salida.
- Investigacion en cuantizacion BFP: el repo incluye scripts de empaquetado y verificacion que permiten estudiar el impacto de bfloat4_b y bfloat8_b en la calidad del modelo.
- Evaluacion de degradacion por cuantizacion: la metrica de KL frente a BF16 (0,058006 sobre 8.188 posiciones) sirve como referencia para comparar estrategias de cuantizacion en MoE.
- Generacion de texto por lotes en entornos con restricciones de memoria: los 21,2 GB empaquetados permiten cargar el modelo en dispositivos con DRAM limitada frente a los pesos en BF16.
- Integracion en pipelines de transformers: la model card muestra uso con Transformers 5.23.0 y PyTorch, lo que facilita pruebas en CPU/GPU antes de portar a Tensix.

## Benchmarks y rendimiento

La model card solo publica la divergencia media de KL frente a BF16, no resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Valor |
|---|---|
| Mean KL a BF16 (8.188 posiciones, en/ko) | 0,058006 |
| Tamano empaquetado | 21,218 GB |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 21,2 GB para los pesos empaquetados en BFP4/BFP8; el modelo se carga en bf16 en el ejemplo de Transformers, por lo que el requisito en GPU convencional sera mayor (no especificado).
- GPU recomendadas: no disponible en la informacion proporcionada; el destino principal es NPU Tenstorrent Tensix.
- Cabe en consumer GPU: no confirmado; con 21,2 GB empaquetados podria caber en GPUs de 24 GB o mas, pero no se documenta.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch; tt-metal/ttnn para Tensix; scripts `pack_tensix.py` y `verify_grid.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B (base) | 35B totales / 3B activos | no disponible | MIT | Hugging Face (ornith-ai) |
| Esta variante (Tenstorrent Tensix) | 35B totales / 3B activos (cuantizado BFP4/BFP8) | no disponible | MIT | Hugging Face (Xylolabs) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: los pesos de vision y MTP han sido eliminados, y el drafting esta deshabilitado.
- Idiomas limitados a ingles y coreano; no se garantiza calidad en castellano ni en otros idiomas.
- La cuantizacion BFP4/BFP8 introduce una divergencia de KL de 0,058006 frente a BF16; puede haber degradacion en tareas sensibles a la precision.
- No se han publicado benchmarks estandar, por lo que el rendimiento real en tareas como codigo o matematicas no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT para el modelo, pero los componentes Qwen3.5 heredados mantienen Apache 2.0 y copyright de Alibaba Cloud; revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- El modelo esta pensado para hardware Tenstorrent Tensix; el uso en GPU requiere adaptaciones y no esta validado en la model card.
- Requiere Transformers 5.23.0, una version concreta que puede limitar la compatibilidad con entornos existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
