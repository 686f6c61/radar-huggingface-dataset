# PatriotOSS/Patriot-Nemotron-Cascade-3-30B-A3B-GGUF

## Resumen

Patriot-Nemotron-Cascade-3-30B-A3B-GGUF es una coleccion de cuantizaciones GGUF del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por PatriotOSS. El modelo base es un hibrido de 52 capas que combina 23 capas Mamba-2, 23 capas MoE (128 expertos enrutados, top-6, activacion relu2) y solo 6 capas de atencion, con 31.577.940.288 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B).

La relevancia de esta publicacion radica en el proceso de cuantizacion: las anchuras de matriz del modelo base (hidden_size 2688, moe_intermediate_size 1856, moe_shared_expert_intermediate_size 3712) no son divisibles por 256, lo que provoca que los presets K-quant e I-quant estandar de llama.cpp generen 134 avisos de fallback sobre 401 tensores e inviertan la asignacion de precision en el backbone hibrido. PatriotOSS resuelve esto con formatos nativos de bloque 32 (cero fallbacks), una matriz de importancia de 128 expertos y proteccion Q8_0 en el backbone recurrente y de atencion.

Se ofrecen cuatro niveles de cuantizacion (IQ4_NL, MXFP4_MOE, Q5_0 y Q8_0) con tamaños de 16,75 GiB a 31,28 GiB, todos con plantilla de chat oficial byte a byte y verificados con llama.cpp stock a partir de la build b13468. El modelo esta orientado a codigo agentico, uso de herramientas y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 + MoE + atencion (52 capas: 23 Mamba-2, 23 MoE, 6 de atencion) |
| Parametros totales | 31.577.940.288 (31,6B) |
| Parametros activos | Aproximadamente 3B (top-6 sobre 128 expertos enrutados) |
| Longitud de contexto | 1M configurada en el modelo base; 256K asignados en FP16 medidos en RTX 4060 de 8 GB |
| Tipos de cuantizacion | IQ4_NL (imatrix), MXFP4_MOE (nativo), Q5_0 (imatrix, Q5_1 en blk.1,3 down), Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con backbone Mamba-2 y capas MoE intercaladas. Las dimensiones clave son hidden_size 2688, moe_intermediate_size 1856 y moe_shared_expert_intermediate_size 3712, con 128 expertos enrutados y seleccion top-6 mediante activacion relu2. Solo 6 de las 52 capas son de atencion, lo que reduce el coste de atencion cuadratico a favor de la recurrencia lineal de Mamba-2. La longitud de contexto configurada en el modelo base es de 1M tokens.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card de esta publicacion se centra en el proceso de cuantizacion y no documenta el entrenamiento del modelo base. Como innovacion tecnica destacable en la cuantizacion, PatriotOSS emplea una matriz de importancia de 4 dominios y 128 expertos (204.800 tokens con -c 2048 --parse-special, 128/128 expertos activos en las 23 capas MoE) para IQ4_NL y Q5_0, y protege el backbone siempre activo (ssm_in, ssm_out, attn_q/k/v/output, ffn_up_shexp, ffn_down_shexp, output y token_embd) a Q8_0, manteniendo en F32 los tensores ssm_conv1d, ssm_a, ssm_d, ssm_dt, ssm_norm, attn_norm, ffn_gate_inp y exp_probs_b.bias.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y modo de pensamiento (tag reasoning; la model card no detalla la sintaxis exacta de las etiquetas think).
- Codigo agentico (tag agentic-coding).
- Uso de herramientas y function calling (tag tool-use).
- Razonamiento multi-paso para agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y revisar codigo en un equipo con GPU de 8 GB (RTX 4060) usando el tier IQ4_NL, con 33-40,7 tok/s en decodificacion de un solo flujo y 54,8 tok/s agregados en 4 flujos concurrentes.
- Agente de codigo con tool calling: las etiquetas agentic-coding y tool-use indican soporte para invocar funciones; se integraria en pipelines de CI/CD o entornos de desarrollo para tareas de edicion y refactorizacion automatizada.
- Razonamiento de contexto largo: con hasta 256K tokens asignados en FP16 sobre 8 GB de VRAM, es adecuado para analisis de repositorios completos o documentos extensos en una sola pasada.
- Servidor de inferencia multiusuario en hardware modesto: con 54,8 tok/s agregados en 4 flujos concurrentes y 1.040-1.344 tok/s de prefill a 32,8K, puede atender varias sesiones simultaneas en una unica GPU de 24 GB con el tier MXFP4_MOE.
- Despliegue en portatiles o estaciones sin GPU dedicada: el tier MXFP4_MOE (16,75 GiB) cabe en 32 GB de RAM unificada o en una GPU de 16 GB con 7 capas MoE en CPU.
- Evaluacion e investigacion de arquitecturas hibridas Mamba-2/MoE: los cuatro tiers permiten estudiar el impacto de la cuantizacion en el backbone recurrente frente al de atencion, con divergencia KL de codigo medida (0,0212 en IQ4_NL frente a 0,0924 en un IQ3_S ingenuo).
- Generacion de codigo con requisitos de fidelidad alta: el tier Q5_0 (21,09 GiB) ofrece KLD de 0,0110 y 96,18% de acuerdo top-1 frente a Q8_0, adecuado para entornos donde la precision importa mas que la huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento publicados son de inferencia y de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Prefill a 32,8K (RTX 4060 8 GB) | 1.040-1.344 tok/s |
| Decodificacion un flujo | 33-40,7 tok/s |
| Decodificacion 4 flujos concurrentes | 54,8 tok/s agregados |
| IQ4_NL en RTX 4060 8 GB | 1.285 tok/s prefill, 39 tok/s generacion |
| KLD de codigo IQ4_NL vs Q8_0 | 0,0212 (4,36x menor que IQ3_S ingenuo, 0,0924) |
| KLD de codigo MXFP4_MOE vs Q8_0 | 0,0423 (2,18x menor que IQ3_S ingenuo) |
| KLD de codigo Q5_0 vs Q8_0 | 0,0110 |
| Acuerdo top-1 IQ4_NL / MXFP4_MOE / Q5_0 | 95,10% / 93,66% / 96,18% |
| Smoke gate | 10/10 PASS en IQ4_NL, MXFP4_MOE y Q5_0 |

## Requisitos de hardware

- VRAM estimada: 16,75 GiB (MXFP4_MOE), 17,60 GiB (IQ4_NL), 21,09 GiB (Q5_0) y 31,28 GiB (Q8_0). El backbone en GPU ocupa 1.900,2 MiB (1,856 GiB) estaticos; token_embd en Q8_0 ocupa 357,0 MiB en CPU.
- GPU recomendadas: RTX 4060 de 8 GB (medido, con 32 GB de RAM del sistema), GPU de 16 GB (MXFP4_MOE con 7 capas MoE en CPU), GPU de 24 GB (IQ4_NL y MXFP4_MOE en VRAM completa; Q5_0 en Linux/headless), GPU de 48 GB o mas para Q8_0.
- Cabe en GPU consumer: si, en RTX 4060 de 8 GB con los cuatro tiers, aunque Q8_0 solo pasa un smoke funcional paginando sobre SSD.
- Opciones de despliegue: llama.cpp stock (build b13468 o superior), con soporte de endpoints compatible; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 1.040-1.344 tok/s de prefill a 32,8K, 33-40,7 tok/s de decodificacion en un flujo y 54,8 tok/s agregados en 4 flujos, medidos en RTX 4060 de 8 GB con Windows 11.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Patriot-Nemotron-Cascade-3-30B-A3B (esta ficha) | 31,6B totales, ~3B activos | 1M configurado | OpenMDW-1.1 | GGUF | Hibrido Mamba-2 + MoE + atencion, cuantizacion con cero fallbacks |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,6B totales, ~3B activos | 1M configurado | No disponible en la informacion | Pesos del modelo base | Modelo base sin cuantizar del que derivan estos GGUF |
| IQ3_S ingenuo (ablacion control) | 31,6B totales, ~3B activos | 1M configurado | No disponible | GGUF | 16,70 GiB, 134 fallbacks, KLD de codigo 0,0924 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; el modelo esta orientado a codigo y razonamiento, pero no se aportan evaluaciones de fiabilidad factual.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados. El contexto de 1M es la configuracion del modelo base; en los tiers cuantizados el contexto asignado medido es de hasta 256K en FP16 sobre 8 GB de VRAM.
- Restricciones de licencia: OpenMDW-1.1; es necesario revisar los terminos completos en el enlace de licencia antes de uso comercial.
- Caveats para produccion: los presets genericos de llama.cpp (Q4_K_M, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K) producen fallbacks e inversiones de precision en este modelo por la falta de divisibilidad por 256 de las anchuras de matriz; deben usarse los tiers publicados. El tier Q8_0 solo se ha verificado con un smoke funcional en 8 GB de VRAM paginando sobre SSD, no como configuracion de produccion. La model card indica que el modelo requiere llama.cpp b13468 o superior.
- La model card original esta truncada en la informacion proporcionada, por lo que puede haber detalles adicionales no recogidos aqui.

## Enlaces

- Hugging Face: https://huggingface.co/PatriotOSS/Patriot-Nemotron-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio Patriot Shield: https://github.com/PatriotOSS/patriot-shield
