# Theunixroot/Qwen3.5-4B-Exp007-GTX1050-GGUF

## Resumen

Theunixroot/Qwen3.5-4B-Exp007-GTX1050-GGUF es una cuantizacion GGUF de precision mixta del modelo Qwen3.5-4B, disenada especificamente para ejecutarse integramente en GPU dentro de un presupuesto de VRAM inferior a 2 GB en una NVIDIA GeForce GTX 1050 (arquitectura Pascal, sm_61). El autor, Theunixroot, parte de los pesos BF16 de unsloth/Qwen3.5-4B-GGUF y aplica una receta de cuantizacion por capas optimizada mediante un bucle autonomo de optimizacion auditado, cuyo objetivo es minimizar la divergencia KL respecto a BF16 sujeto a restricciones fisicas de VRAM, velocidad de generacion y solapamiento top-1.

El modelo base Qwen3.5-4B es un transformer hibrido que combina 24 capas Gated DeltaNet (atención lineal) con 8 capas de atención GQA, con embeddings atados entre token_embd y lm_head. Esta cuantizacion conserva esa estructura y anade una variante con el bloque nativo de prediccion multi-token (MTP) para decodificacion especulativa. El resultado son dos ficheros GGUF de aproximadamente 1,4-1,5 GiB que caben en GPUs consumer muy modestas, un caso de uso poco habitual en el ecosistema de modelos de 4B parametros.

La relevancia de esta ficha radica en su caracter de experimento reproducible: el autor publica el codigo, los evaluadores y un informe tecnico en Typst, y documenta el coste total del bucle de optimizacion (0,9867 EUR). No obstante, se trata de una cuantizacion de 2 bits con perdida de precision no despreciable respecto a BF16, y su adopcion en produccion debe valorarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet + 8 capas GQA (32 capas de tronco) |
| Parametros totales | 4.205.751.296 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens verificados en el entorno objetivo (-c 2048); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ2_XXS base con mezcla por capas: Q3_K (embeddings atados/lm_head), Q4_K (attn_v, attn_output, ssm_out), IQ3_XXS (ffn_down de capas extremas); variante MTP con Q4_K y Q2_K en blk.32.* |
| Idiomas soportados | en, es, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida con 32 capas de tronco: 24 capas Gated DeltaNet (un mecanismo de atencion lineal recurrente) y 8 capas de atencion GQA. Los embeddings estan atados, de modo que token_embd.weight se comparte con lm_head. La cuantizacion incluye ademas un bloque MTP (blk.32.*) en la variante correspondiente, con proyecciones nextn.eh_proj, nextn.enorm, nextn.hnorm y nextn.shared_head_norm, que habilita decodificacion especulativa nativa.

El proceso de cuantizacion parte de los pesos BF16 de unsloth/Qwen3.5-4B-GGUF y aplica una matriz de importancia (imatrix_qwen35_4b.dat) calculada sobre 96 fragmentos de 512 tokens con mezcla de prosa WikiText, codigo C++/CUDA/Python y conversaciones con formato chat/JSON. La receta Exp 007 protege selectivamente las proyecciones de salida recurrentes (ssm_out, attn_v, attn_output) con Q4_K y las ffn_down de las capas extremas (0-6 y 25-31) con IQ3_XXS, siguiendo un patron de sensibilidad en forma de U. La variante MTP aplica Q4_K a las proyecciones criticas de fusion y atencion del bloque blk.32 y Q2_K al resto, ahorrando unos 21 MiB para mantener el contexto de 2048 tokens con cache KV en f16 dentro de los 2 GB fisicos. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, espanol y chino.
- Razonamiento de multiples pasos y respuesta a instrucciones con formato chat (etiquetas im_start).
- Generacion de codigo en C++, CUDA y Python, segun la composicion del dataset de calibracion de la imatrix.
- Decodificacion especulativa nativa mediante el bloque MTP en la variante MTP-IQ2_XXS-mix (tipo draft-mtp), que acelera la generacion sin salir de la GPU.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada; depende de las capacidades del modelo base Qwen3.5-4B, no documentadas aqui.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible; la pipeline es text-generation.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware legacy con VRAM limitada: el modelo permite ejecutar un LLM de 4B parametros integramente en GPU en una GTX 1050 de 2 GB (sm_61), un escenario donde la mayoria de cuantizaciones de 2 bits no caben con contexto de 2048 tokens y cache KV en f16.
- Asistente conversacional local en espanol, ingles o chino: con 2048 tokens de contexto y generacion a 18-22 tok/s, es adecuado para chat multi-turno de sesiones cortas en equipos de gama baja.
- Generacion de codigo asistida en entornos sin GPU moderna: la calibracion con fragmentos de C++/CUDA/Python sugiere un rendimiento razonable en tareas de autocompletado y explicacion de codigo, aunque con la perdida de precision propia de 2 bits.
- Prototipado y evaluacion de tecnicas de cuantizacion: el repositorio incluye la receta exacta (recipe_exp007.json), la imatrix y los artefactos JSON, lo que permite reproducir y comparar el proceso en otros modelos hibridos.
- Despliegue en llama.cpp con decodificacion especulativa: la variante MTP permite usar draft-mtp para acelerar la generacion en GPUs Pascal, util en servidores de bajo coste o entornos embebidos.
- Educacion e investigacion sobre cuantizacion mixta: el informe tecnico en Typst y el bucle de optimizacion auditado sirven como material docente para estudiar el compromiso entre VRAM, velocidad y divergencia KL.
- Servicio de generacion de texto de bajo throughput: con llama-server y -fa on, puede servir peticiones concurrentes ligeras en un unico equipo de 2 GB de VRAM.

## Benchmarks y rendimiento

Resultados del autor sobre 12 divisiones disjuntas de WikiText-2 (512 tokens) frente a Qwen3.5-4B-BF16, en GTX 1050 2 GB con Docker CUDA 12.6:

| Modelo | Metodo | Tamano (MiB) | PPL dev | KLD dev vs BF16 | SameTop | PPL heldout | KLD heldout | tg128 (tok/s) | VRAM pico |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B Baseline | IQ2_XXS uniforme + embd Q3_K | 1310,83 | no disponible | 0,6493 | 65,52 % | no disponible | 0,8541 | 18,76 | 1752 MiB |
| Exp 007 (publicado) | PTQ mixta con imatrix (0,99 EUR) | 1447,70 | 15,7895 | 0,4382 (-32,5 %) | 69,64 % | 9,7664 | 0,6206 | 18,44-18,58 | 1860-1877 MiB |
| Ternary-Bonsai-2-4B | QAT TPU + Hadamard PQ2_0 | 1215,59 | 20,0573 | 0,4697 | 70,16 % | 10,3491 | 0,5609 | 32,10 (67,8 con MTP sm_61) | 1897 MiB |

La ablacion controlada del bloque MTP (solo blk.32.*, tronco Exp 007 invariante) mantiene KLD dev = 0,438178, SameTop = 69,641 % y PPL dev = 15,7895 en todas las variantes, con una velocidad de 21,7-21,9 tok/s para el fichero MTP a -c 2048 f16 sin desbordamiento por PCIe.

## Requisitos de hardware

- VRAM estimada: 1860-1877 MiB en pico para el fichero estandar; 1491,35 MiB de pesos para el fichero MTP, con pico similar al mantenerse dentro de los 2 GB fisicos.
- GPU verificada: NVIDIA GeForce GTX 1050 2 GB (Pascal GP107, sm_61, 112 GB/s GDDR5) bajo Windows WDDM y CUDA 12.6.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM y soporte de las instrucciones requeridas por llama.cpp; el autor la valida en sm_61, y GPUs mas modernas (RTX 4090, A100, H100) pueden ejecutarla sobradamente, aunque el interes de la receta es el extremo bajo.
- Cabe en GPU consumer: si, en GTX 1050 2 GB y modelos con VRAM igual o superior.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con -fa on), Docker con CUDA 12.6; Ollama y vLLM no estan documentados en la informacion proporcionada.
- Latencia y throughput: tg128 de 18,44-18,58 tok/s en decodificacion estandar y 21,7-21,9 tok/s con draft-mtp; el modelo Ternary-Bonsai-2-4B alcanza 32,10 tok/s (67,8 con MTP) como referencia comparativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD dev vs BF16 | tg128 (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Exp007 (este) | 4,2 B | 2048 verificado | 0,4382 | 18,44-18,58 (21,7-21,9 con MTP) | apache-2.0 | Hugging Face, GGUF |
| Qwen3.5-4B Baseline IQ2_XXS uniforme | 4,2 B | 2048 | 0,6493 | 18,76 | apache-2.0 | Hugging Face, GGUF |
| Ternary-Bonsai-2-4B (QAT TPU) | 4 B aprox. | no disponible | 0,4697 | 32,10 (67,8 con MTP) | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Cuantizacion de 2 bits con perdida: la PPL dev de 15,7895 y la KLD de 0,4382 frente a BF16 implican degradacion medible en la calidad de generacion; no es equivalente al modelo original.
- Sesgos conocidos: no documentados en la informacion proporcionada; al heredarse del modelo base Qwen3.5-4B, pueden persistir sesgos de genero, culturales o linguisticos no evaluados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; la cuantizacion agresiva puede incrementar la tasa de respuestas incorrectas en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: el contexto verificado es de 2048 tokens; no se documenta soporte mas alla de en, es y zh, ni la calidad en espanol mas alla de la presencia en la lista de idiomas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor enlaza la licencia del modelo base Qwen3.5-4B; conviene verificar los terminos del modelo original antes de desplegar en produccion.
- Dependencia de hardware concreto: la receta esta optimizada y verificada para sm_61 con 2 GB de VRAM; en GPUs con mas memoria puede no ser la cuantizacion mas eficiente y conviene evaluar variantes de mayor precision.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un experimento de investigacion, no un artefacto con validacion comunitaria.
- Advertencia de integracion: en llama.cpp, el bloque MTP se almacena como blk.32.*, no como mtp.*; las reglas de --tensor-type deben ordenarse antes de las reglas generales de atencion para que la cuantizacion sea correcta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen3.5-4B-Exp007-GTX1050-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Modelo base con MTP (GGUF): https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Repositorio del estudio: https://github.com/TheUnixRoot/AI-infra-study/tree/main/b3_3_qwen35_4b_mix
- Informe tecnico en Typst (Web y PDF): https://theunixroot.github.io/AI-infra-study/docs/campus/curso3/b3-1d-qwen35-4b-mix-mtp-informe/
