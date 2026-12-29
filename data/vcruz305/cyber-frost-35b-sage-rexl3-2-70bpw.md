# vcruz305/Cyber-Frost-35B-SAGE-REXL3-2.70bpw

## Resumen

Cyber-Frost-35B-SAGE-REXL3-2.70bpw es una cuantizacion EXL3/REXL3 mixta de Blackfrost-AI/Cyber-Frost-35B, un modelo MoE de Qwen (Qwen/Qwen4-35B-A3B) afinado para ciberseguridad, red-team, purple-team, programacion, razonamiento y tool-use. Lo publica el usuario vcruz305 en colaboracion con Blackfrost AI, con licencia Apache 2.0 y pesos en safetensors cuantizados a 2,70 bits por peso.

El modelo hereda una arquitectura `Qwen4MoeForConditionalGeneration` de 40 capas hibridas Gated DeltaNet y QSA (atencion dispersa completa), 256 expertos enrutados con top-8, un experto compartido y una cabeza MTP para decodificacion especulativa. El cuantizado reduce la parte residida en GPU a 12,83 GiB, lo que permite ejecutar el modelo en GPUs de 16 GB y de 24 GB con contexto muy largo. Es relevante porque demuestra un metodo de cuantizacion especifico (SAGE, no publicado) aplicado a un modelo de ciberseguridad con 92,63 % de acuerdo top-1 y KLD media de 0,0575 frente al checkpoint BF16 original.

La model card indica que la arquitectura es de tipo MoE, pero no declara parametros totales ni activos cifrados; solo la referencia al base Qwen4-35B-A3B. La ficha destaca tanto la calidad medida como el coste de memoria por contexto, con tablas de KV cache para 131K a 1M tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration` (qwen4_moe): 40 capas, hibrida Gated DeltaNet + QSA sparse full-attention, MoE |
| Parametros totales | no disponible (el ID del base es Qwen4-35B-A3B, pero no se confirman cifras) |
| Parametros activos | no disponible (256 expertos enrutados top-8 + 1 compartido) |
| Longitud de contexto | hasta 1M tokens (1.048.576) segun la tabla de la model card; 131K, 262K y 524K documentados |
| Tipos de cuantizacion | EXL3 / REXL3 a 2,70 bits por peso; KV cache en Q4, Q8/INT8 o BF16/FP16; n-gram table sin cuantizar en BF16 |
| Idiomas soportados | ingles y multilingue (segun tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3); 2 shards de trunk + parche MTP + `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

La model card describe el modelo como una variante `Qwen4MoeForConditionalGeneration` de 40 capas con atencion hibrida: 30 capas Gated DeltaNet (atencion lineal con estado recurrente y convolucional fijo de ~0,10 GiB por slot) y 10 capas QSA de atencion dispersa completa, mas 1 capa MTP. La parte MoE usa 256 expertos enrutados con top-8 y un experto compartido. Incluye una cabeza MTP para decodificacion especulativa y una tabla hashed n-gram embeddable sin cuantizar en BF16, aparte de los pesos troncales cuantizados.

El cuantizado usa el metodo SAGE, descrito por el autor como propio y no publicado. Segun la model card, el tronco ocupa 13.781.122.620 bytes (12,83 GiB) resididos en GPU, mientras que el sidecar `ngram_embedding.safetensors` son 40.960.917.784 bytes (38,15 GiB) en BF16 que se streamean desde NVMe o RAM de host, con 0 bytes de VRAM dedicada. El total en safetensors en disco es de 54.758.956.948 bytes. La cuantizacion se midio con acuerdo top-1 del 92,63 % y KLD media de 0,0575 contra el checkpoint BF16 de Blackfrost-AI/Cyber-Frost-35B.

No hay informacion disponible sobre el dataset de entrenamiento, numero de tokens, composicion, ni si se empleo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Razonamiento y resolucion de problemas, orientado a escenarios tecnicos.
- Programacion, segun los tags y el proposito declarado del modelo (coding).
- Tool calling / function calling y uso en agentes con razonamiento multi-paso.
- Capacidades de ciberseguridad: red-team y purple-team, segun los tags y la model card.
- Multilingue (ingles y otros idiomas soportados segun tags).
- Cabeza MTP de decodificacion especulativa y soporte de pair con Blackfrost-AI/Cyber-Frost-35B-DFlash2.
- No se declaran capacidades de vision ni audio; el modelo es solo texto (text-only).

## Casos de uso

- Automatizacion de pruebas de red-team: el modelo puede generar planes de ataque y payloads controlados dentro de un laboratorio de purp-le-team, aprovechando el foco declarado en ciberseguridad y el soporte de tool-use.
- Agentes de analisis de seguridad con multiples pasos: con tool calling y contexto de hasta 1M tokens, puede coordinar consultas a escaneres y APIs en cada paso de una investigacion.
- Revision de codigo en pipelines de CI/CD: el modelo puede revisar diffs y sugerir cambios antes del merge, dado el enfoque de coding y su disponibilidad como EXL3 para servidores con GPU.
- Asistentes tecnicos con contexto documental extenso: el KV cache Q4 de 1M tokens (7,56 GiB) y la arquitectura hibrida permiten cargar documentacion larga de seguridad o especificaciones.
- Generacion de informes de analisis: puede redactar resumenes tecnicos y notas de laboratorio a partir de conversaciones largas con el modelo.
- Investigacion en cuantizacion y despliegue: sirve como caso practico para medir calidad (top-1 agreement, KLD) y consumo de memoria de EXL3 en GPUs de 16-24 GB.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas estandar como MMLU, HumanEval o GSM8K. Solo se publican metricas de fidelidad de la cuantizacion frente al checkpoint BF16:

| Metrica | Valor |
|---|---:|
| Top-1 Agreement (greedy) | 92,63 % |
| Mean KLD (float64, vocabulario completo) | 0,0575 |

Los hermanos de pack, segun la model card, son `Cyber-Frost-35B-SAGE-REXL3-5.64bpw` (96,16 % Top-1 / 0,0148 KLD) y `Cyber-Frost-35B-SAGE-REXL3-3.89bpw` (95,11 % Top-1 / 0,0256 KLD).

## Requisitos de hardware

- VRAM de pesos: 12,83 GiB (13,78 GB) resididos en GPU; el sidecar `ngram_embedding.safetensors` (38,15 GiB) va en host/NVMe y consume 0 bytes de VRAM.
- VRAM total estimada (pesos + KV cache + ~1,75 GiB de estado GDN/conv y scratch, un slot): alrededor de 15,5 GiB a 131K con KV en Q4; 22,1 GiB a 1M con KV en Q4; 17,4 GiB a 131K en FP16.
- GPU recomendadas: RTX 4080, RTX 5070 Ti y RTX 5080 (16 GB, max ~83K-131K en Q4 y ~54K-85K en Q8); RTX 4090 y RTX 3090 (24 GB, 1M+ en Q4, ~717K en Q8, ~370K en FP16); RTX 5090 (32 GB, 1M+ en Q8/Q4); RTX 6000 Ada, L40S y DGX Spark (48 GB+, 1M+ en FP16 con n-gram en RAM y DFlash2).
- Cabe en GPU consumer: si, desde 16 GB (RTX 4080/5070 Ti/5080) con contexto reducido; con 24 GB (RTX 4090/3090) se alcanza 1M tokens en cuantizacion Q4.
- Opciones de despliegue: libreria `exllamav3`/EXL3; la model card enlaza una receta de serving para DGX Spark y RTX 4090 en GitHub; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Base | Calidad (Top-1 / KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-SAGE-REXL3-2.70bpw | 2,70 bpw | Blackfrost-AI/Cyber-Frost-35B | 92,63 % / 0,0575 | Apache 2.0 | Hugging Face (97 descargas) |
| Cyber-Frost-35B-SAGE-REXL3-3.89bpw | 3,89 bpw | Blackfrost-AI/Cyber-Frost-35B | 95,11 % / 0,0256 | no disponible en la informacion | Hugging Face (sibling) |
| Cyber-Frost-35B-SAGE-REXL3-5.64bpw | 5,64 bpw | Blackfrost-AI/Cyber-Frost-35B | 96,16 % / 0,0148 | no disponible en la informacion | Hugging Face (sibling) |
| Blackfrost-AI/Cyber-Frost-35B (BF16) | BF16 | Qwen/Qwen4-35B-A3B | referencia | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El metodo SAGE es un cuantizacion mixta propia del autor y no esta publicado; no es posible reproducirlo ni auditarlo a partir de la informacion disponible.
- La cuantizacion a 2,70 bpw introduce una deriva medible frente al BF16 (92,63 % de acuerdo top-1, KLD media 0,0575); para tareas sensibles a precision conviene evaluar el pack 3.89bpw o 5.64bpw.
- El sidecar de n-gram de 38,15 GiB en BF16 debe residir en RAM de host o NVMe; en equipos con menos de 64 GB de RAM y almacenamiento lento el rendimiento puede degradarse.
- El modelo es solo texto: no tiene capacidades de vision ni audio.
- El foco declarado en red-team y purple-team implica un riesgo de uso dual; aunque la licencia es Apache 2.0, conviene aplicar politicas de uso responsable y filtros antes de exponerlo a usuarios externos.
- Los idiomas declarados son ingles y multilingue, pero no se documenta el rendimiento por idioma; el espanol no esta verificado.
- No hay benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.
- Los parametros totales y activos no se han verificado; el recuento del repositorio no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-2.70bpw
- Modelo base Blackfrost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack 5.64 bpw: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-5.64bpw
- Pack 3.89 bpw: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-3.89bpw
- Pair DFlash2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Receta de serving para DGX Spark y RTX 4090: https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-recipe
