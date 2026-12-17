# Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix

## Resumen

Tess-4.5-26B-A3B-Tenstorrent-Tensix es una cuantizacion de los pesos de migtissera/Tess-4.5-26B-A3B (a su vez un fine-tune de thinkingmachines/Inkling-2-Mini) realizada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo original es un transformer de mezcla de expertos (MoE) con 26.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura A3B del identificador.

El problema que resuelve es la falta de pesos nativos en formatos block-floating-point (bfloat4_b y bfloat8_b) que las NPU Tensix consumen directamente a traves de tt-metal y ttnn. La cuantizacion híbrida asigna bfloat4_b a las proyecciones gate/up de los expertos enrutados y bfloat8_b al resto de matrices grandes (down de expertos, proyecciones de atencion y LM head), manteniendo embeddings, normalizaciones, convoluciones y pesos del router en bf16, y sesgos del router y consultas de bucle en fp32.

Es relevante porque demuestra un flujo de cuantizacion reproducible (el repositorio tensix-bfp-gptq) con una perdida media de KL de 0,0102 frente a los pesos F32 descomprimidos y una tasa de coincidencia top-1 del 95,56 % en fragmentos de 512 tokens de WikiText-2, empaquetando el modelo en unos 20,041 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con bucle "inkling2-loop" |
| Parametros totales | 26B (segun el identificador del modelo) |
| Parametros activos | ~3B (segun el identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point: bfloat4_b (expertos gate/up), bfloat8_b (down de expertos, atencion, LM head), bf16 (embeddings, normas, convoluciones, router), fp32 (sesgos del router y loop queries) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso aceptable de Thinking Machines Lab para modelos derivados de Inkling-2-Mini) |
| Formato de pesos | safetensors con valores bf16 almacenados sobre rejilla block-floating-point Tensix, indexados en export.json |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26B de parametros totales y aproximadamente 3B activos por token, derivado de thinkingmachines/Inkling-2-Mini mediante fine-tuning por migtissera. El tag "inkling2-loop" sugiere un mecanismo de bucle iterativo en la arquitectura original; la model card no detalla su funcionamiento interno ni los datos de entrenamiento, numero de tokens ni si se aplico RLHF o DPO.

La aportacion de esta ficha es la cuantizacion especifica para Tensix: cada tensor de top.safetensors y layers-00 a layers-23 se almacena como valores bf16 sobre la rejilla block-floating-point objetivo (bfloat4_b o bfloat8_b), con precision por tensor declarada en export.json. La asignacion de precision es heterogenea: las proyecciones gate/up de expertos enrutados usan bfloat4_b (4 bits de bloque), mientras que las proyecciones down, atencion y LM head usan bfloat8_b (8 bits de bloque). Los embeddings, normalizaciones, convoluciones y pesos del router permanecen en bf16, y los sesgos del router y las consultas de bucle en fp32 para preservar precision en los puntos sensibles del enrutamiento. El resultado empaquetado ocupa 20,041 GB, con KL media de 0,0102 frente a F32 y coincidencia top-1 del 95,56 % en tres fragmentos de 512 tokens de WikiText-2 (posiciones 256-510).

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Razonamiento y generacion de codigo presumibles por su origen en Inkling-2-Mini, aunque no se documentan benchmarks especificos en la informacion disponible.
- Inferencia en NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal, ttnn y tt-forge.
- Carga por capas: tensores individuales accesibles desde layers-00 a layers-23 y top.safetensors, con precision por tensor en export.json.
- Verificacion de round-trip: la model card muestra un ejemplo en el que ttnn.to_torch(w_tt).float() coincide exactamente con el tensor original en bf16.
- Soporte de tool calling, agentes, multi-step reasoning, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Wormhole o Blackhole: el modelo esta cuantizado especificamente para las rejillas bfloat4_b y bfloat8_b de Tensix, de modo que se carga directamente en DRAM de la NPU mediante ttnn.as_tensor con layout TILE_LAYOUT, sin conversion previa en el host.
- Investigacion en cuantizacion block-floating-point: el repositorio tensix-bfp-gptq y el export.json permiten reproducir la asignacion de precision por tensor y medir el impacto de bfloat4_b en expertos gate/up frente a bfloat8_b en atencion y LM head.
- Evaluacion de perdida de fidelidad en MoE: con una KL media de 0,0102 y coincidencia top-1 del 95,56 % en WikiText-2, sirve como referencia para estudiar cuanto degrada la cuantizacion a 4 bits de bloque el enrutamiento de expertos.
- Prototipado de pipelines tt-forge: al estar empaquetado en 20,041 GB, cabe en configuraciones de memoria de NPU Tensix de gama alta y permite validar flujos de compilacion y ejecucion end-to-end con un modelo de 26B.
- Generacion de texto en entornos de inferencia de bajo consumo: al reducir el peso empaquetado a ~20 GB frente a los ~52 GB del repositorio completo, facilita despliegues con restricciones de memoria en nodos Tensix.
- Base para fine-tuning o destilacion sobre pesos cuantizados: los tensores se almacenan como bf16 sobre la rejilla objetivo, lo que permite inspeccionar y comparar la representacion cuantizada con el modelo base migtissera/Tess-4.5-26B-A3B.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida media KL frente a F32 | 0,0102 |
| Coincidencia top-1 | 95,56 % |
| Conjunto de evaluacion | WikiText-2, tres fragmentos de 512 tokens (posiciones 256-510) |
| Tamano empaquetado | 20,041 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparativa completa, que no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM/DRAM de NPU: aproximadamente 20,041 GB para los pesos empaquetados en bfp4; el repositorio completo ocupa 52,2 GB.
- GPU/NPU recomendadas: Tenstorrent Wormhole y Blackhole (Tensix), unicas plataformas soportadas por esta cuantizacion segun los tags tt-metal, ttnn y tt-forge.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible; los pesos estan en rejillas block-floating-point Tensix y no en formatos estandar como GGUF o safetensors bf16 convencionales.
- Opciones de despliegue: tt-metal y ttnn (ejemplo en la model card con ttnn.open_device, ttnn.as_tensor, ttnn.TILE_LAYOUT y ttnn.DRAM_MEMORY_CONFIG); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs Tess-4.5-26B-A3B-Tenstorrent-Tensix | 26B totales, ~3B activos | no disponible | safetensors BFP (bfloat4_b/bfloat8_b) | Apache 2.0 | Tenstorrent Tensix |
| migtissera/Tess-4.5-26B-A3B | 26B totales, ~3B activos | no disponible | no disponible | no disponible | GPU generica |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | GPU generica |

La comparativa se limita a los tres modelos referenciados en la informacion disponible; no se han publicado datos de rendimiento en tareas para ninguno de ellos en los datos proporcionados, por lo que no es posible comparar MMLU, HumanEval u otras metricas.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida media de KL de 0,0102 y una coincidencia top-1 del 95,56 %; el 4,44 % restante implica divergencias de token que pueden acumularse en generaciones largas.
- Los pesos estan en rejillas block-floating-point Tensix y no son directamente utilizables en GPU o CPU sin el flujo de conversion adecuado; la model card solo documenta carga via ttnn.
- La licencia Apache 2.0 se complementa con la Model Acceptable Use Policy de Thinking Machines Lab para modelos derivados de Inkling-2-Mini, lo que anade restricciones de uso mas alla de Apache 2.0.
- No se documentan idiomas soportados, longitud de contexto, sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se dispone de datos de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Modelo origen del fine-tune: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Politica de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
- BENCHMARKS.md: referenciado en la model card como ./BENCHMARKS.md (no incluido en la informacion proporcionada)
