# SergiioB/Qwen4-35B-A3B-KroQ-6.25bpw

## Resumen

Qwen4-35B-A3B-KroQ-6.25bpw es una version cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4 desarrollada por Alibaba. Esta conversion la publica el autor SergiioB aplicando su metodo propio KroQ (Kronecker-Fisher Quantization, formato KRQ1 + KRZ1) a 6,25 bits por peso, manteniendo en BF16 sin perdida los embeddings, el codificador de vision y los pesos de hyper-conexion.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en hardware de consumo o semiprofesional: reduce el tamano del checkpoint sin embeddings a 28,55 GB (26,59 GiB), lo que permite ejecutarlo en configuraciones de 2x 24-32 GB de VRAM o en una unica GPU de 32 GB con contexto corto. Es relevante porque demuestra una cuantizacion de alta fidelidad (top-1 agreement del 95,66% frente a BF16, PPL macro de 3,2142 frente a 3,2107) orientada especificamente a GPUs Intel Arc Battlemage mediante el runtime xe-serve.

El checkpoint se publica bajo licencia Apache-2.0 y esta pensado para cargas de trabajo image-text-to-text, con soporte de inferencia en PyTorch XPU y con un conjunto de evaluaciones reproducibles frente a la alternativa EXL3-KFC-v2 de 6,25 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con codificador de vision e hyper-conexiones (HC) |
| Parametros totales | 18.071.240.650 (pesos completos segun metadatos del Hub); nomenclatura del modelo: 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B; no detallado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KroQ 6,25 bpw (KRQ1 en MoE enrutado, KRZ1 Zipf 6,0 bpw en lm_head, INT8-g128 en atencion); embeddings, vision y HC en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 32,3 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (image-text-to-text). Incluye un codificador de vision, embeddings de tokens y pesos de hyper-conexion, todos ellos preservados en BF16 por esta cuantizacion. La asignacion de bits por experto en la parte MoE se realiza mediante MCKP (Multiple-Choice Knapsack Problem), y la cabeza de salida (lm_head) se cuantiza con el esquema KRZ1 Zipf a 6,0 bpw usando Block-256 LDLQ. La atencion se cuantiza a INT8 con granularidad de grupo g128.

La receta de cuantizacion emplea una calibracion de 64K tokens en 6 dominios (wiki, code, math, json, es, chat) con 0/0 de solapamiento de 8-gramas respecto a la evaluacion, y termina con un pulido forward-KL en el espacio nulo de EOS sin modificar normas ni routers. El metodo KroQ (KRQ1 + KRZ1) esta implementado en el repositorio SergiioB/kroq (Apache-2.0) y el runtime de inferencia es SergiioB/xe-serve (v0.20.0+). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y procesamiento multimodal image-text-to-text (pipeline declarado en el Hub).
- Razonamiento y generacion de codigo, matematicas y JSON, evaluados en el conjunto eval6 con dominios wiki, code, math, json, es y chat.
- Capacidades multilingues: no confirmadas en la informacion disponible, aunque el dominio "es" esta presente en la evaluacion.
- Despliegue con el runtime xe-serve, con soporte de tabla PLE separada (SergiioB/Qwen4-35B-A3B-PLE) cuando esta habilitada.
- Compatibilidad con PyTorch XPU en modo streaming BF16-PLE para GPUs Intel Arc.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o multi-step reasoning.

## Casos de uso

- Despliegue multimodal en estaciones de trabajo con 2x 24-32 GB de VRAM: el checkpoint cabe en 28,55 GB sin embeddings y permite servir cargas image-text-to-text con el runtime xe-serve.
- Prototipado en una GPU Intel Arc Pro B70: la evaluacion oficial se realizo en este hardware en modo PyTorch XPU BF16-PLE streaming, por lo que es el escenario de referencia validado.
- Inferencia de contexto corto en una unica GPU de 32 GB: la model card indica explicitamente que este tier es adecuado para una GPU de 32 GB con contexto corto.
- Evaluacion comparativa de cuantizadores: el checkpoint incluye metricas de forward KL, reverse KL, PPL macro, top-1 agreement y EOS drift frente a BF16 y frente a EXL3-KFC-v2-6.25bpw, util para estudios de fidelidad de cuantizacion.
- Servicio de API local mediante xe-serve en el puerto 8080: el ejemplo de la model card levanta el modelo con huggingface-cli download y xe-serve --model, lo que facilita integrarlo en pipelines internos.
- Seleccion de tier segun presupuesto de memoria: la linea completa de 5 tiers (2,50 a 6,25 bpw) permite elegir entre 11,21 GB y 28,55 GB sin embeddings segun la VRAM disponible y la tolerancia a degradacion (top-1 del 89,37% al 95,66%).

## Benchmarks y rendimiento

Evaluacion en eval6 (3.066 tokens puntuados en 6 dominios) en Intel Arc Pro B70, modo PyTorch XPU BF16-PLE streaming, frente a una unica pasada BF16 compartida (PPL BF16 = 3,2107; ruido de repetibilidad entre pasadas BF16 = 9,1494 mnat). Estadistica apareada con bootstrap de bloque-32 (B = 2000, seed = 42) y Wilcoxon signed-rank bilateral.

| Metrica | KroQ-6.25bpw | EXL3-KFC-v2-6.25bpw | Delta (KroQ - EXL3) |
|---|---:|---:|---:|
| Tamano NoEmb | 28,55 GB | 28,62 GB | -65,57 MB |
| Forward KL vs BF16 (mnat) | 15,20 | 15,79 | -0,60 mnat (IC 95% [-2,86, +1,14], p = 0,929) |
| Reverse KL vs BF16 (mnat) | 14,87 | no disponible | no disponible |
| Macro PPL (BF16 = 3,2107) | 3,2142 | no disponible | no disponible |
| Top-1 agreement | 95,66% | no disponible | no disponible |
| EOS drift agregado (<= 0,15) | 0,0498 (PASS) | no disponible | no disponible |
| EOS por dominio | 5/6 (peor 0,179) | 3/6 | no disponible |

Forward KL por dominio (mnat) de KroQ-6.25bpw: wiki 19,55; code 16,43; math 11,76; json 11,28; es 22,89; chat 9,25.

Linea completa de tiers KroQ:

| Tier | Tamano NoEmb | Total con embeddings BF16 | Forward KL (mnat) | Top-1 | EOS agregado |
|---|---:|---:|---:|---:|---:|
| 2,50 bpw | 11,21 GB (10,44 GiB) | 12,23 GB | 105,01 | 89,37% | 0,2780 (FAIL >0,15) |
| 3,50 bpw | 16,51 GB (15,37 GiB) | 17,52 GB | 35,24 | 93,97% | 0,0773 (PASS <=0,15) |
| 4,50 bpw | 20,53 GB (19,12 GiB) | 21,55 GB | 20,87 | 95,53% | 0,0690 (PASS <=0,15) |
| 5,40 bpw | 24,27 GB (22,61 GiB) | 25,29 GB | 17,19 | 95,63% | 0,0419 (PASS <=0,15) |
| 6,25 bpw | 28,55 GB (26,59 GiB) | 29,57 GB | 15,20 | 95,66% | 0,0498 (PASS <=0,15) |

Verificaciones de integridad: desquantizacion KRQ1 en las 40 capas con 0 ULP (max_rel = 0,00e+00), lm_head KRZ1 Zipf con 0 ULP (0 discrepancias), y tensores passthrough (embeddings BF16, normas, routers, vision, HC) con SHA-256 identico al origen BF16. Las puertas de ABI del runtime (test_v3_crown_abi y xe_kroq_v4_abi_check.py) devuelven rc = 0.

## Requisitos de hardware

- VRAM estimada: 28,55 GB sin embeddings (26,59 GiB); 29,57 GB (27,54 GiB) con embeddings BF16; repo completo de 32,3 GB en disco.
- GPU recomendadas: 2x 24-32 GB (por ejemplo, configuraciones duales de 24 o 32 GB) o una unica GPU de 32 GB con contexto corto, segun la model card.
- Hardware validado: Intel Arc Pro B70, modo PyTorch XPU BF16-PLE streaming.
- GPU de consumo: el checkpoint no entra en tarjetas consumer de 24 GB; los tiers inferiores de la linea (3,50 bpw a 16,51 GB, 2,50 bpw a 11,21 GB) si son candidatos para GPUs de 16-24 GB, con la degradacion de calidad correspondiente.
- Opciones de despliegue: xe-serve v0.20.0+ (runtime propio del autor); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El formato KRQ1/KRZ1 requiere el runtime xe-serve, que evalua la tabla PLE separada cuando esta habilitada.

## Comparativa con modelos similares

| Modelo | Tamano NoEmb | Forward KL vs BF16 (mnat) | Top-1 | EOS agregado | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Qwen4-35B-A3B-KroQ-6.25bpw (este) | 28,55 GB | 15,20 | 95,66% | 0,0498 (PASS) | apache-2.0 | Hugging Face (0 descargas, 0 likes en la informacion disponible) |
| EXL3-KFC-v2-6.25bpw | 28,62 GB | 15,79 | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B-KroQ-5.40bpw | 24,27 GB | 17,19 | 95,63% | 0,0419 (PASS) | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-KroQ-4.50bpw | 20,53 GB | 20,87 | 95,53% | 0,0690 (PASS) | apache-2.0 | Hugging Face |

Segun la propia model card, KroQ-6.25bpw empata estadisticamente con EXL3-KFC-v2-6.25bpw (IC 95% cruza 0, p = 0,929) con 65,57 MB menos de tamano NoEmb, y obtiene mejor forward KL en wiki (19,55 frente a 23,54), code, json, chat y en EOS por dominio (5/6 frente a 3/6).

## Limitaciones y advertencias

- Alucinaciones: el forward KL por dominio en "es" (22,89 mnat) y "wiki" (19,55 mnat) son los mas altos, mientras que "chat" (9,25 mnat) y "json" (11,28 mnat) son los mas bajos; se espera mayor deriva respecto a BF16 en contenido factual y en espanol.
- Ruido de evaluacion: las pasadas consecutivas de BF16 en XPU difieren en 9,15 mnat; las comparativas con IC que cruza 0 y p >= 0,05 son empates estadisticos.
- Compromisos entre tiers: en 2,50 a 5,40 bpw, KroQ sacrifica fidelidad en "wiki" frente a EXL3-KFC-v2; solo en 6,25 bpw lidera en ese dominio.
- EOS por dominio: con 5/6 dominios aprobando el umbral de 0,15 y un peor caso de 0,179, existe riesgo de deriva en la generacion de fin de secuencia en un dominio concreto.
- Runtime especifico: requiere xe-serve v0.20.0+ y esta orientado a GPUs Intel Arc Battlemage con PyTorch XPU; no se documenta soporte en CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Contexto: la longitud de contexto no se publica, y el propio autor recomienda contexto corto en una GPU de 32 GB.
- Embeddings BF16 sin cuantizar (1,017 GB) hacen que el total con embeddings (29,57 GB) sea mayor que el de EXL3-KFC-v2 en los tiers donde este cuantiza embed_tokens (0,513 GB).
- Repositorio con 0 descargas y 0 likes en la informacion disponible: no hay validacion externa ni comunidad establecida; conviene verificar los receipts de integridad y el ABI antes de usarlo en produccion.
- Licencia apache-2.0 declarada en el Hub y en la model card; no se detallan restricciones adicionales ni datos sobre sesgos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-6.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador KroQ (repositorio): https://github.com/SergiioB/kroq
- Runtime de inferencia xe-serve: https://github.com/SergiioB/xe-serve
- Tabla PLE separada: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Tier 2,50 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-2.50bpw
- Tier 3,50 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-3.50bpw
- Tier 4,50 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-4.50bpw
- Tier 5,40 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-5.40bpw
