# vcruz305/Cyber-Frost-35B-SAGE-REXL3-2.70bpw

## Resumen

Cyber-Frost-35B SAGE REXL3 2.70 bpw es una cuantizacion EXL3/REXL3 de solo texto del modelo Blackfrost-AI/Cyber-Frost-35B, un modelo MoE de 35B parametros derivado de Qwen/Qwen4-35B-A3B y orientado a ciberseguridad (red-team y purple-team), codigo, razonamiento y uso de herramientas. La publica el usuario vcruz305 en colaboracion con Blackfrost AI, y esta pensada para ejecutarse en GPUs de consumo de 16 GB y 24 GB con contexto largo.

La arquitectura es un transformer hibrido de 40 capas que combina Gated DeltaNet (atencion lineal) con QSA (atencion completa dispersa) y un MoE de 256 expertos enrutados con top-8 mas un experto compartido, ademas de una cabeza especulativa MTP integrada y una tabla n-gram hasheada PLE en BF16 sin cuantizar. El pack ocupa 12,83 GiB en GPU para los pesos de texto, con un sidecar de 38,15 GiB que reside en RAM o se transmite desde NVMe.

El interes practico esta en el metodo de cuantizacion SAGE (mixed-precision propietario, no publicado) aplicado a EXL3: con 2,70 bits por peso mantiene un 92,63% de acuerdo top-1 y una KLD media de 0,0575 frente al checkpoint BF16 de origen, lo que permite desplegar un MoE de 35B con contexto nativo de 262.144 tokens en tarjetas de 16-24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: transformer hibrido de 40 capas (Gated DeltaNet + QSA sparse full-attention), MoE con 256 expertos enrutados top-8 + 1 compartido, cabeza MTP especulativa |
| Parametros totales | 6.886.295.296 (segun safetensors del repo cuantizado) |
| Parametros activos | no disponible (el modelo base se denomina 35B-A3B; el numero exacto de parametros activos no se detalla en la informacion) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1M en GPUs de 24 GB o superiores |
| Tipos de cuantizacion | EXL3 / REXL3 a 2,70 bpw con metodo SAGE (mixed-precision propietario); packs hermanos a 3,89 bpw y 5,64 bpw |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3); 2 shards de tronco + parche MTP + `ngram_embedding.safetensors` en BF16 |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de 40 capas: 30 capas usan Gated DeltaNet (atencion lineal con estado recurrente de ~0,10 GiB por slot que no crece con el contexto) y 10 capas usan QSA, una atencion completa dispersa que mantiene una cache KV clasica con `num_key_value_heads=2` y `head_dim=256`, mas una capa MTP. El enrutado MoE activa 8 de 256 expertos mas uno compartido por token. La tabla n-gram hasheada (PLE) se mantiene en BF16 sin cuantizar como sidecar de 38,15 GiB.

La cuantizacion aplica EXL3 con el metodo SAGE a 2,70 bits por peso sobre los pesos de texto, alcanzando 12,83 GiB residentes en GPU. Frente al checkpoint BF16 fuente se reporta un 92,63% de acuerdo top-1 en decodificacion greedy y una KLD media de 0,0575 (logits en float64, vocabulario completo). No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y codigo (etiquetas del repo: coding, reasoning).
- Uso de herramientas y function calling (tool-use).
- Orientacion a ciberseguridad: red-team y purple-team.
- Capacidades multilingues (etiqueta multilingual, aunque el idioma principal es en).
- Cabeza MTP especulativa integrada para decodificacion especulativa.
- Tabla n-gram PLE para modelado de secuencias largas.
- Solo texto: no se declaran capacidades de vision ni audio.

## Casos de uso

- Analisis de seguridad y red-team: el modelo puede generar hipotesis de ataque, revisar configuraciones y redactar informes de vulnerabilidades, apoyandose en su orientacion especifica a ciberseguridad.
- Purple-team y formacion: simulacion de escenarios defensivos y ofensivos en entornos controlados, con contexto de 262K tokens para incorporar documentacion extensa.
- Asistencia a la programacion: generacion y revision de codigo con soporte de tool calling, integrable en flujos de desarrollo.
- Auditoria de codigo en pipelines: analisis de repositorios completos gracias a la ventana de contexto larga y a la atencion lineal de bajo coste.
- Agentes multi-paso: razonamiento encadenado con llamadas a herramientas para tareas de investigacion o automatizacion.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 16 GB (RTX 4080/5070 Ti/5080) con contexto de ~83K-131K en Q4, permite prototipado local sin infraestructura de datacenter.
- Procesamiento de documentos largos: con hasta 1M tokens en GPUs de 24 GB, adecuado para resumen y consulta sobre corpus extensos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo top-1 (greedy) vs BF16 | 92,63% |
| KLD media vs BF16 | 0,0575 |
| Pack hermano 3,89 bpw (top-1 / KLD) | 95,11% / 0,0256 |
| Pack hermano 5,64 bpw (top-1 / KLD) | 96,16% / 0,0148 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos de texto residentes en GPU: 12,83 GiB (13,78 GB); 13,80 GB en disco.
- Sidecar n-gram BF16: 38,15 GiB (40,96 GB), en RAM o transmitido desde NVMe, 0 bytes de VRAM.
- Estado GDN/conv y scratch fijo: ~1,75 GiB (un slot activo); +0,42 GiB si se empareja con DFlash2.
- 16 GB (RTX 4080/5070 Ti/5080): contexto maximo ~83K-131K en Q4 y ~54K-85K en Q8.
- 24 GB (RTX 4090/3090): 1M+ en Q4, ~717K en Q8, ~370K en FP16.
- 32 GB (RTX 5090): 1M+ en Q8/Q4, ~730K en FP16.
- 48 GB+ (RTX 6000 Ada/L40S/DGX Spark): 1M+ en FP16/Q8/Q4.
- Cache KV por token: 7.744 B (Q4), 12.012 B (Q8), 23.232 B (FP16), incluyendo el plano QSA de 704 B/token.
- Despliegue: libreria exllamav3 (formato EXL3); otras opciones como vLLM, llama.cpp u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia |
|---|---|---|---|---|
| Cyber-Frost-35B SAGE 2,70 bpw | 6,89B (repo) | 262K nativo / 1M | EXL3 2,70 bpw | apache-2.0 |
| Cyber-Frost-35B SAGE 3,89 bpw | mismo base | 262K nativo / 1M | EXL3 3,89 bpw | apache-2.0 |
| Cyber-Frost-35B SAGE 5,64 bpw | mismo base | 262K nativo / 1M | EXL3 5,64 bpw | apache-2.0 |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE no esta publicado, lo que dificulta su reproducibilidad y auditoria.
- La cuantizacion a 2,70 bpw introduce degradacion respecto al BF16 (92,63% top-1, KLD 0,0575); para tareas sensibles puede convenir el pack de 3,89 o 5,64 bpw.
- El sidecar n-gram de 38,15 GiB requiere RAM abundante o almacenamiento NVMe rapido; sin el, el comportamiento puede diferir.
- Modelo orientado a ciberseguridad: existe riesgo de uso indebido en actividades ofensivas; debe desplegarse con controles y en entornos autorizados.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Idiomas: principal soporte en ingles; el rendimiento en castellano no esta garantizado.
- Solo texto: no admite vision ni audio.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes derivados.
- El modelo es una cuantizacion de terceros; la responsabilidad sobre el comportamiento final recae en el despliegue.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-2.70bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack hermano 3,89 bpw: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-3.89bpw
- Pack hermano 5,64 bpw: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-5.64bpw
- DFlash2 (decodificacion especulativa): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
