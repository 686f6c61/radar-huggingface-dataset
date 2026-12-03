# tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview

## Resumen

Moon-Beam-2-8B-A1B-MLX-Research-Preview es una compilacion en formato MLX del modelo Moon-Beam 2, un transformer de tipo mezcla de expertos (MoE) desarrollado por tablinum. Se trata de un build especifico para Apple Silicon que cuantiza los expertos enrutados en 4 bits afines (grupo de 64) y mantiene la atencion, el experto compartido, la capa densa L0, los embeddings y la cabeza de salida en 8 bits. El modelo base es `tablinum/Moon-Beam-2-8B-A1B-Research`, un retrofit de la ronda 2 sobre Moon-Beam 1 mediante un adaptador LoRA entrenado con 14 millones de tokens y 131K de contexto.

El modelo resuelve el problema de ejecutar un MoE de aproximadamente 7.900 millones de parametros totales en hardware de consumo Apple, aprovechando el framework MLX y el backend Metal. Su relevancia actual radica en que es una compilacion de investigacion (Research Preview) que permite probar la familia Moon-Beam 2 en Macs sin necesidad de GPUs de datacenter, si bien no incorpora todavia el bucle de dos pasadas nativo que define el comportamiento completo del modelo.

La licencia es MIT, heredada del modelo base inclusionAI/Ling-3.0-tiny, y el unico idioma declarado es el ingles. El repositorio ocupa 4,9 GB y acumula 458 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `bailing_hybrid`, derivado de Ling-3.0-tiny) |
| Parametros totales | 7.893.392.800 (aprox. 7,9B) |
| Parametros activos | no disponible (etiquetado A1B, sin cifra concreta en la informacion) |
| Longitud de contexto | 131K tokens en el adaptador de entrenamiento; el build MLX no declara contexto nativo distinto |
| Tipos de cuantizacion | MLX mixta: expertos enrutados en affine 4-bit (g64); atencion, experto compartido, L0 densa, embeddings y `lm_head` en 8-bit (g64) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con `custom_code` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con enrutamiento por bandas (band routers) y una capa densa inicial (L0). El tag `bailing_hybrid` sugiere una variante hibrida derivada de la familia Ling, aunque la model card no detalla la composicion exacta de capas ni la proporcion de atencion frente a otros mecanismos. El build MLX mantiene el tronco del Research Preview con el LoRA de la ronda 2 fusionado y los enrutadores adaptados, y se ejecuta como un modelo de una sola pasada en `mlx-lm` y `llama.cpp` estandar.

El entrenamiento del adaptador de retrofit se realizo sobre 14 millones de tokens con 131K de contexto. La model card anuncia una futura version Preview con entrenamiento completo por bucle de los 8B parametros (etapa 1 ya completada) y una ventana de contexto de 3 millones de tokens. El bucle de dos pasadas, que define el comportamiento completo del modelo, requiere hoy el script `loopmb.py` del repositorio de investigacion; el runtime nativo con bucle llegara con la version Preview. No se especifica la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento de varios pasos con modo de pensamiento (thinking) activado por defecto; la model card recomienda no usar decodificacion voraz ni temperaturas bajas para evitar bucles de repeticion.
- Capacidad de ejecucion como modelo de una sola pasada en `mlx-lm` y `llama.cpp`; el bucle de dos pasadas requiere el script `loopmb.py`.
- Soporte de contexto largo en el entrenamiento del adaptador (131K tokens).
- No se declara soporte de tool calling, function calling, vision, audio ni capacidades de agente en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo `language`.

## Casos de uso

- Prototipado local en Mac: el build MLX permite ejecutar un MoE de 7,9B en Apple Silicon con cuantizacion mixta, adecuado para desarrolladores que quieren evaluar el modelo sin infraestructura GPU.
- Experimentacion con enrutamiento MoE: el modelo expone enrutadores por bandas y una capa densa L0, lo que facilita estudiar la especializacion de expertos en un entorno de escritorio.
- Investigacion sobre contexto largo: el adaptador se entreno con 131K tokens, por lo que sirve para probar tareas de resumen y recuperacion sobre documentos extensos en ingles.
- Evaluacion de razonamiento con modo thinking: util para comparar la calidad de cadenas de razonamiento frente a modelos densos del mismo tamano.
- Integracion en pipelines de generacion de texto en ingles: al ejecutarse con `mlx_lm.generate`, puede incorporarse a scripts y flujos de trabajo locales de procesamiento de lenguaje.
- Pruebas de cuantizacion mixta: la combinacion 4-bit/8-bit permite medir el impacto de la precision en la calidad de salida y en el uso de memoria en hardware de consumo.
- Base para fine-tuning posterior: al ser un Research Preview con licencia MIT, puede servir como punto de partida para adaptaciones especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,9 GB en cuantizacion mixta 4-bit/8-bit; se recomienda al menos 8 GB de memoria unificada para cargar los pesos y algo mas para el contexto.
- Hardware objetivo: Apple Silicon con backend Metal (MLX); no se declara soporte para GPUs NVIDIA en este build.
- Cabe en Macs de consumo con memoria unificada suficiente; no se especifican modelos concretos de chip.
- Despliegue: `mlx-lm` mediante `mlx_lm.generate`; tambien puede ejecutarse como modelo de una sola pasada en `llama.cpp` estandar. El bucle de dos pasadas requiere `loopmb.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ajustes recomendados: temperatura 1.0, top-p 0.95, top-k 20, thinking activado y hasta 32768 tokens de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moon-Beam-2-8B-A1B-MLX-Research-Preview | 7,9B (MoE) | 131K (adaptador) | MIT | MLX, safetensors |
| Moon-Beam-2-8B-A1B-Research (base) | 7,9B (MoE) | 131K | MIT | Pesos completos + loop |
| Moon-Beam-2-8B-A1B-GGUF-Research | 7,9B (MoE) | 131K | MIT | GGUF |
| Moon-Beam-1-8B-A1B | no disponible | no disponible | MIT | BF16, GGUF, FP8, MLX, NPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un Research Preview: el bucle de dos pasadas no esta integrado en este build y requiere `loopmb.py`; el comportamiento completo del modelo no se reproduce en `mlx-lm` estandar.
- Solo soporta ingles segun el campo `language`; no se declara capacidad multilingue.
- La decodificacion voraz y las temperaturas bajas provocan bucles de repeticion en razonamiento largo, segun advierte la model card.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- No se declaran sesgos conocidos ni evaluaciones de seguridad.
- El contexto de 131K corresponde al adaptador de entrenamiento; el build MLX no declara un contexto nativo distinto y el contexto de 3M tokens pertenece a una version futura aun en entrenamiento.
- Licencia MIT heredada de inclusionAI/Ling-3.0-tiny, lo que permite uso comercial, pero el estado de investigacion desaconseja su uso en produccion sin validacion adicional.
- El repositorio tiene 0 likes y 458 descargas, lo que indica una adopcion muy limitada y escasa validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Release completo: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- GGUF del release: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- GGUF Research: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- MLX 8-bit Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
- NVFP4 Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
- NPU Q4_0 Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- Checkpoint 1 GGUF (Preview): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Moon-Beam 1 BF16: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Moon-Beam 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Moon-Beam 1 FP8: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-FP8
- Moon-Beam 1 MLX: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX
- Moon-Beam 1 NPU: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-NPU
- Dataset Tablinum-3: https://huggingface.co/datasets/tablinum/tablinum-3
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Modelo base de licencia (Ling-3.0-tiny): https://huggingface.co/inclusionAI/Ling-3.0-tiny
