# Xylolabs/TML-d24-varloop-research-Tenstorrent-Tensix

## Resumen

TML-d24-varloop-research-Tenstorrent-Tensix es una exportación cuantizada del modelo base thinkingmachines/TML-d24-varloop-research, preparada por Xylolabs para su ejecución en aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer de tipo mezcla de expertos (MoE) orientado a generación de texto en inglés, con una innovación arquitectónica denominada "inkling2-loop" que implica múltiples pasadas de bucle sobre el mismo cómputo. Esta versión sustituye los formatos nativos NVFP4/MXFP8 del modelo original por block floating point (BFP4/BFP8) compatibles con el hardware Tensix.

El interés de esta ficha reside en que es un artefacto de despliegue, no un modelo nuevo: no reentrena ni modifica los pesos más allá de la cuantización, y su utilidad es permitir la inferencia del modelo base en NPUs de Tenstorrent en lugar de GPUs convencionales. El repositorio ocupa 52,2 GB, aunque la carpeta `bfp4/` empaquetada pesa 20,041 GB, y se distribuye bajo licencia Apache 2.0. No se especifican en la información disponible el número de parámetros, la longitud de contexto ni los datos de entrenamiento del modelo base.

La relevancia es doble: por un lado, demuestra una ruta de cuantización específica para hardware (BFP con GPTQ) aplicada a un MoE con capas de precisión mixta; por otro, publica métricas de divergencia KL frente a la referencia en F32, lo que permite evaluar la pérdida de calidad de forma cuantitativa antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con esquema "inkling2-loop" (pasadas de bucle); detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se publica el recuento) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) y BFP8 (`bfloat8_b`) en rejillas block-floating-point de Tensix; mezcla de bf16 y fp32 para capas sensibles |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`top.safetensors`, `layers-00.safetensors` a `layers-23.safetensors`), con índice en `export.json` |

Detalle de la asignación de precisión en la carpeta `bfp4/`:

| Componente | Precisión |
|---|---|
| Gate/up de expertos enrutados | `bfloat4_b` |
| Down de expertos enrutados, proyecciones de atención y LM head | `bfloat8_b` |
| Embeddings, norms, convoluciones y pesos del router | `bf16` |
| Sesgos del router y consultas de bucle | `fp32` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 24 capas (los ficheros van de `layers-00` a `layers-23`) y un mecanismo de bucle ("varloop", "inkling2-loop") que repite cómputo sobre el estado oculto; la evaluación KL se realiza a 3 pasadas de bucle, lo que confirma que el número de pasadas es un parámetro de inferencia. El modelo original emplea cuantización NVFP4 en las capas 0-19 y MXFP8 en las capas 20-23, un esquema de precisión mixta por profundidad que sugiere mayor sensibilidad en las capas finales. Esta exportación reproduce esa filosofía con BFP4 en las proyecciones de mayor volumen (gate/up de expertos) y BFP8 en el resto de matrices, manteniendo en bf16 o fp32 los componentes de normalización, enrutamiento y embeddings.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO. La cuantización se realizó con la herramienta tensix-bfp-gptq de Xylolabs, que aplica GPTQ sobre rejillas block-floating-point; la model card indica que los pesos se exportaron sin el "MTP drafter" (cabezal de decodificación especulativa multi-token) presente en el modelo base, por lo que esa capacidad no está incluida en esta versión.

## Capacidades

- Generación de texto en inglés, con el pipeline declarado `text-generation`.
- Razonamiento multi-paso mediante el mecanismo de bucle del modelo base (3 pasadas en la evaluación publicada).
- Mezcla de expertos: enrutamiento por token a expertos especializados, con pesos de router en bf16 y sesgos en fp32.
- Capacidad de decodificación especulativa MTP ausente en esta exportación (el drafter no se incluyó).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Multilingüismo: limitado a inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el caso principal es ejecutar el modelo base en aceleradores Wormhole o Blackhole, donde los formatos BFP4/BFP8 son nativos; se descargan los ficheros de `bfp4/` y se apunta `WEIGHTS_DIR` al directorio para cargarlos con el runtime tt-metal/ttnn.
- Evaluación de pérdida por cuantización: los valores de KL publicados (0,011966 en WikiText-2, 0,033081 en chat, 0,009906 en held-out) permiten decidir si la degradación es aceptable para una tarea concreta antes de invertir en hardware.
- Servicio de generación de texto en inglés con requisitos de eficiencia energética: al ejecutarse sobre NPU en lugar de GPU, encaja en despliegues donde el consumo por token es el criterio dominante.
- Investigación en cuantización block-floating-point: sirve como referencia reproducible para comparar BFP4/BFP8 con NVFP4/MXFP8 sobre el mismo modelo base y las mismas suites de evaluación.
- Prototipado de pipelines MoE en entornos Tenstorrent: permite validar el soporte de enrutamiento de expertos y las pasadas de bucle en tt-metal antes de pasar a producción.
- Baseline para ajuste fino posterior: al estar bajo Apache 2.0, puede servir de punto de partida para tareas en inglés que toleren la cuantización, aunque requeriría herramientas compatibles con BFP para el reentrenamiento.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K), sino métricas de divergencia KL frente a la referencia desquantizada en F32, calculadas en el host con 3 pasadas de bucle sobre fragmentos de 512 tokens (posiciones 256-510).

| Suite | KL (BFP4/BFP8) | Retención frente a referencia | Tamaño empaquetado (GB) |
|---|---:|---:|---:|
| WikiText-2 | 0,011966 | 95,29 % | 20,041 |
| Chat | 0,033081 | 90,33 % | 20,041 |
| Held-out | 0,009906 | 96,60 % | 20,041 |
| NVFP4/MXFP8 nativo (referencia) | 0 | 100 % | 19,59 |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole; no está pensado para GPU convencional.
- VRAM estimada: no aplica; el requisito es memoria del dispositivo Tensix. El peso empaquetado es de 20,041 GB, por lo que se necesita al menos esa capacidad más el espacio de activaciones y buffers de inferencia.
- GPU recomendadas: no disponible; el artefacto no está formateado para CUDA.
- Compatibilidad con GPU de consumo: no, salvo conversión manual a otro formato, que no se documenta.
- Opciones de despliegue: runtime tt-metal/ttnn con los pesos cargados desde `WEIGHTS_DIR`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este modelo (TML-d24-varloop-research Tenstorrent Tensix) | no disponible (MoE, 24 capas) | no disponible | BFP4/BFP8 | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| thinkingmachines/TML-d24-varloop-research (base) | no disponible (MoE, 24 capas) | no disponible | NVFP4 (capas 0-19) + MXFP8 (20-23) | no disponible en la información | GPU |
| Versiones cuantizadas GGUF de modelos MoE equivalentes | no disponible | no disponible | Q4_K_M, Q8_0, etc. | variable | CPU/GPU |

La comparación con alternativas de la misma categoría no está disponible porque no se han proporcionado datos de otros modelos MoE de referencia ni resultados de benchmarks de tareas que permitan un emparejamiento justo.

## Limitaciones y advertencias

- Solo inglés: la etiqueta de idioma es `en`; no hay evidencia de capacidades multilingües.
- Degradación medible por cuantización: la retención en la suite de chat cae al 90,33 %, el peor resultado de las tres suites; conviene validar en la tarea concreta antes de producción.
- Sin decodificación especulativa: el MTP drafter del modelo base no se incluyó, por lo que se pierde esa aceleración.
- Dependencia de hardware: los pesos solo son utilizables en Tensix; no hay ruta documentada a GPU o CPU.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de sesgos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la licencia del repositorio original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.
- No se documentan limitaciones de contexto porque la longitud de contexto del modelo base no está disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Revisión concreta del modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research/tree/657b53ba5da7baefe9ff15dca5cd25f5bd3dbaa2
- Código de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/TML-d24-varloop-research-Tenstorrent-Tensix/blob/main/LICENSE
