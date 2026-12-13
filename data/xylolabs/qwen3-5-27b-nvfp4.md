# Xylolabs/Qwen3.5-27B-NVFP4

## Resumen

Xylolabs/Qwen3.5-27B-NVFP4 es una version cuantizada en formato NVFP4 (W4A16) del modelo multimodal Qwen/Qwen3.5-27B, desarrollada por Xylolabs. El checkpoint aplica una tecnica propia de cuantizacion post-entrenamiento (Full-Hessian Block-OBS combinada con GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas) sobre las 496 proyecciones lineales del decodificador de texto, preservando de forma lossless el codificador visual completo (333/333 tensores) y las 15/15 cabezas MTP nativas del modelo original.

El objetivo es ofrecer una version de 4 bits del modelo multimodal de 27.781 millones de parametros que reduzca el espacio en disco y la VRAM necesaria para inferencia (20,559 GB en 5 shards) manteniendo una fidelidad alta respecto al modelo BF16 de referencia. Segun las mediciones del autor, la divergencia KL media en tres corpus de texto es de 0,018219, aproximadamente 1,04 veces la del Q4_K_M estandar de llama.cpp, con una tasa de acuerdo top-1 entre el 94,67% y el 95,97% segun el corpus.

Es relevante para desarrolladores que quieran desplegar Qwen3.5-27B (modelo multimodal image-text-to-text con arquitectura Qwen3.5) en GPUs con memoria limitada, manteniendo las capacidades de vision y las cabezas MTP intactas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con decodificador de texto de 64 capas, codificador visual y cabezas MTP nativas; cuantizacion NVFP4 W4A16 |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16); pesos empaquetados uint8, escala de pesos FP8 E4M3 y escala secundaria FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout ModelOpt NVFP4, 5 shards, 2.687 tensores, 20,559 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B es un transformer multimodal con decodificador de texto de 64 capas y 496 proyecciones lineales, codificador visual y cabezas MTP (multi-token prediction) nativas. Esta version cuantizada no reentrena el modelo: aplica cuantizacion post-entrenamiento sobre el checkpoint upstream en la revision `81a287ca48`. La tecnica combina Full-Hessian Block-OBS con GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas, y unifica la escala secundaria (`weight_scale_2`) de `gate_proj` y `up_proj`.

Se preservan de forma bit-exacta los 333/333 tensores del codificador visual (`model.visual.*`), los 15/15 tensores MTP nativos, `embed_tokens`, `lm_head`, las normas de atencion lineal en FP32 y `A_log`. El autor reporta una reduccion del 77,06% en el error cuadratico medio (Full-H) frente a una cuantizacion RTN del mismo tamano. El checkpoint se ofrece unicamente para ejecucion W4A16 (pesos NVFP4 dequantizados, activaciones BF16); no se ofrece W4A4. No se detalla la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF/DPO, ya que esa informacion corresponde a la model card upstream, no incluida en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Procesamiento de imagen y texto combinados (codificador visual preservado bit-exacto).
- Prediccion multi-token nativa (cabezas MTP conservadas, 15/15).
- Razonamiento y generacion de codigo: heredadas del modelo base Qwen3.5-27B (no se detallan capacidades especificas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de 27B en GPUs con VRAM limitada: al ocupar 20,559 GB en disco y usar pesos de 4 bits con activaciones BF16, permite servir Qwen3.5-27B en tarjetas donde el checkpoint BF16 no cabria, manteniendo el codificador visual intacto.
- Analisis de documentos con imagenes: al preservar bit-exacto el codificador visual, es adecuado para tareas de OCR, extraccion de datos de capturas o comprension de graficos donde la fidelidad visual es critica.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de KL y top-1 frente a BF16 y frente a Q4_K_M de llama.cpp, lo que lo hace util como referencia para pipelines de evaluacion de cuantizacion.
- Prototipado de asistentes conversacionales multimodales: el tag `conversational` y el pipeline image-text-to-text permiten construir demos de chat con imagenes usando `transformers`.
- Generacion de texto a gran escala con restricciones de memoria: para tareas de resumen o redaccion donde el coste de VRAM es el factor limitante, la version W4A16 reduce el footprint manteniendo un acuerdo top-1 superior al 94% respecto a BF16.
- Investigacion en decodificacion especulativa: la conservacion de las cabezas MTP nativas permite experimentar con decodificacion multi-token sobre un checkpoint cuantizado sin perder esas cabezas.
- Integracion en pipelines de `transformers`: la libreria declarada es `transformers` y el checkpoint usa `quantization_config` de ModelOpt, lo que facilita su carga en entornos PyTorch.

## Benchmarks y rendimiento

Mediciones del autor sobre una NVIDIA H200 (SM90) en PyTorch con `transformers 5.27.0`, pesos NVFP4 dequantizados y activaciones BF16 (W4A16), frente a referencia BF16 en GPU completa. Corpus: WikiText-2 (80x512), chat (40x512) y held-out multilingue/codigo/prosa (40x512).

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 20,559 GB | 0,019129 | 94,94% | 0,013103 | 95,97% | 0,022427 | 94,67% | 39/40 (BF16 39/40; 0 regresiones) |

Datos adicionales reportados: KL media de texto (3 corpus) de 0,018219, equivalente a 1,04x del Q4_K_M estandar de llama.cpp; reduccion del 77,06% del MSE Full-H frente a RTN del mismo tamano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 20,559 GB; con activaciones BF16 y overhead de ejecucion se requiere aproximadamente 22-24 GB de VRAM en el caso W4A16.
- GPU recomendadas: NVIDIA H200 (SM90) usada por el autor para las mediciones; tambien viable en A100 40/80 GB y H100.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo RTX 4090 de 24 GB) siempre que el overhead de ejecucion quede ajustado; en GPUs de 16 GB no cabe en este formato.
- Opciones de despliegue: `transformers` con `quantization_config` de ModelOpt (libreria declarada); no se reclama ejecucion en motores de serving externos. El autor no afirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible (el autor no publica mediciones de latencia ni throughput).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-NVFP4 | 27,78 B | no disponible | NVFP4 W4A16 | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-27B (BF16) | 27,78 B | no disponible | BF16 | apache-2.0 | Hugging Face |
| llama.cpp Q4_K_M (referencia del autor) | 27,78 B (base) | no disponible | Q4_K_M | apache-2.0 (base) | llama.cpp |

El autor compara su checkpoint con Q4_K_M de llama.cpp (1,04x en KL media) y con BF16 como referencia (acuerdo top-1 del 94-96%). No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ofrece ejecucion W4A16; no hay soporte W4A4 (activaciones FP4) en este checkpoint.
- El autor no reclama ni verifica ejecucion en motores de serving externos; todas las metricas provienen de un evaluador PyTorch in-process.
- La cuantizacion introduce divergencia respecto a BF16 (KL media 0,018219, top-1 entre 94,67% y 95,97%); no es equivalente bit-exacto al modelo original en texto.
- Riesgo de alucinacion: inherente al modelo base; no se documenta mitigacion especifica en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no listados; el corpus held-out incluye contenido multilingue pero no se especifican idiomas.
- Longitud de contexto: no disponible; conviene verificar en la model card upstream antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE del repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es un checkpoint recien publicado (13-12-2026) sin validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
