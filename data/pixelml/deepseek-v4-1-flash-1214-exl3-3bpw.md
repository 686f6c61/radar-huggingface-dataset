# PixelML/DeepSeek-V4.1-Flash-1214-EXL3-3bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3bpw es una cuantizacion EXL3 de 3 bits por peso de los expertos enrutados (routed experts) del modelo DeepSeek-V4.1-Flash-1214, un MoE de 763.000 millones de parametros desarrollado por DeepSeek-AI. La cuantizacion la publica PixelML y esta pensada para ejecutar el modelo en hardware de consumo profesional: 4x CMP 170HX (64 GB) y 2x DGX Spark. El checkpoint base corresponde a la revision `8108c1f4` del modelo 1214.

El pack solo cuantiza los tensores de expertos enrutados (40 capas x 384 expertos, 46.080 tensores EXL3), mientras que el resto de componentes (atencion y expertos compartidos en FP8, embeddings en BF16, cabeza de salida, normas, vision y MTP) se copian tal cual del original. El repo ocupa 223,0 GB en 46 shards, pero requiere descargar aparte unos 203 GB adicionales de tablas Engram del repo base para poder cargarse.

Su relevancia radica en que reduce un MoE de 763B a un tamano manejable en GPUs de 64 GB con cuantizacion de 3 bits, aunque la calidad frente a la fuente FP8/MXFP4 no esta medida y requiere un build de vLLM con plugin EXL3 que soporte DeepSeek-V4.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) con expertos enrutados cuantizados EXL3 |
| Parametros totales | 763B (modelo base DeepSeek-V4.1-Flash-1214) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3 bits por peso (K=3, codebook MUL1, greedy beam 16) en expertos enrutados; FP8 en atencion y expertos compartidos; BF16 en embeddings, cabeza, normas, vision y MTP |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), 46 shards, 223,0 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE de 763B con 40 capas y 384 expertos enrutados por capa. Esta cuantizacion aplica EXL3 con K=3 y codebook MUL1 sobre los 46.080 tensores de expertos enrutados, usando codificacion greedy con beam 16 y sin calibracion (Hessian identidad). El resto de los tensores se conserva en su formato original: atencion y expertos compartidos en FP8, embeddings, cabeza, normas, vision y MTP en BF16.

El proceso se ejecuto en 8x H100 (un grupo de shards por GPU) en aproximadamente 6,0 horas GPU usando el script `tools/quantize_experts_exl3.py` de sfxnz, con un ajuste para permitir 3 bits (el script rechaza por defecto cualquier valor distinto de 2). Los ajustes de 3 bits y el pin de ExLlamaV3 provienen de diffbot. La calidad de la cuantizacion frente a la fuente FP8/MXFP4 no esta medida. Las tablas Engram (n-gramas) no estan incluidas en el repo y deben descargarse del repo base en la revision fijada.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base DeepSeek-V4.1-Flash-1214 (no se detallan capacidades especificas en la informacion disponible).
- Soporte de vision y MTP (multi-token prediction) conservados en BF16 segun la model card.
- Capacidades de tool calling, agentes y multilingues: no disponibles en la informacion proporcionada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Inferencia local en GPUs de 64 GB: el pack esta disenado para 4x CMP 170HX (64 GB) y 2x DGX Spark, permitiendo ejecutar un MoE de 763B en hardware de consumo profesional.
- Despliegue con vLLM y plugin EXL3: integrable en stacks de inferencia que ya usen packs EXL3 de V4.1-Flash, reutilizando el mismo layout y `quantization_config`.
- Evaluacion de cuantizacion de 3 bits en MoE: util para investigar el impacto de EXL3 sin calibracion sobre expertos enrutados frente a la fuente FP8/MXFP4.
- Sustitucion directa de packs 1017: al compartir `config.json` y nombres de tensores con PixelML/DeepSeek-V4.1-Flash-1017-EXL3-3bpw, los runtimes que cargan ese pack pueden cargar este.
- Servicio de chat con plantilla del modelo base: usa `encoding/` o `chat_template.jinja` copiados del repo base para formatear prompts.
- Prototipado de pipelines con vision y MTP: los componentes de vision y multi-token prediction se conservan en BF16, lo que permite mantener esas capacidades tras la cuantizacion de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad frente a la fuente FP8/MXFP4 no esta medida.

## Requisitos de hardware

- VRAM estimada: 223,0 GB para los 46 shards del pack mas ~203 GB de tablas Engram del repo base (unos 426 GB en total en disco).
- Hardware objetivo declarado: 4x CMP 170HX (64 GB) y 2x DGX Spark.
- Cuantizacion de 3 bits en expertos enrutados para reducir el peso de un MoE de 763B.
- Despliegue: requiere un build de vLLM con plugin EXL3 que soporte DeepSeek-V4.1; vLLM estandar no lo carga. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| PixelML/DeepSeek-V4.1-Flash-1214-EXL3-3bpw | 763B MoE | EXL3 3-bit (expertos) | no disponible | MIT | Revision 1214, requiere tablas Engram del repo base |
| PixelML/DeepSeek-V4.1-Flash-1017-EXL3-3bpw | 763B MoE | EXL3 3-bit | no disponible | MIT | Revision 1017, mismo layout y config |
| diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000 | 763B MoE | EXL3 3-bit | no disponible | MIT | Ajustes de 3 bits y pin de ExLlamaV3 reutilizados |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 763B MoE | FP8/MXFP4 | no disponible | MIT | Fuente sin cuantizar de los expertos |

## Limitaciones y advertencias

- La calidad de la cuantizacion de 3 bits frente a la fuente FP8/MXFP4 no esta medida; no hay benchmarks publicados.
- La cuantizacion se hizo sin calibracion (Hessian identidad), lo que puede degradar la calidad respecto a una cuantizacion calibrada.
- Las tablas Engram (~189 GiB FP8) no estan en el repo y deben descargarse del repo base en la revision `8108c1f4`; usar tablas de 1017 o de V4.1-Flash original daria un checkpoint distinto.
- Requiere un build de vLLM con plugin EXL3 que soporte DeepSeek-V4.1; vLLM estandar no lo carga.
- El script de cuantizacion rechaza por defecto bits distintos de 2; se modifico para permitir 3, lo que anade un paso manual no estandar.
- Licencia MIT, igual que el modelo base; la cuantizacion no anade restricciones.
- Sesgos, riesgo de alucinacion y limitaciones de idioma del modelo base no se detallan en la informacion disponible.
- El repo tiene 0 descargas y 1 like en el momento de la consulta; es un pack reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/PixelML/DeepSeek-V4.1-Flash-1214-EXL3-3bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision base fijada: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Pack 1017 relacionado: https://huggingface.co/PixelML/DeepSeek-V4.1-Flash-1017-EXL3-3bpw
- Repo de cuantizacion (sfxnz): https://github.com/sfxnz/DeepSeek-V4.1-Flash-EXL3-vLLM-2x-DGX-Spark/tree/3de914682d0880c8e478712a60ada930339c22e4
- Pack de diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000/tree/6062be5f0f43c50ba562ef4e7087d4fc83eea36c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3/tree/5be886578ec80324c2c715269387be2058724b6e
