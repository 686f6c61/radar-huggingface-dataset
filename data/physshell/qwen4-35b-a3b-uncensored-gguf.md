# PhysShell/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

PhysShell/Qwen4-35B-A3B-uncensored-GGUF es una coleccion de cuantizaciones GGUF en formato llama.cpp del modelo fine-tuneado spellbreak/Qwen4-35B-A3B-uncensored, derivado a su vez del Qwen/Qwen4-35B-A3B de Qwen. El modelo base es un transformer de arquitectura MoE (Mixture of Experts) con 35B parametros totales y aproximadamente 3B parametros activos por token, disenado para tareas de conversacion, razonamiento y vision (pipeline image-text-to-text). La variante uncensored elimina los rechazos de seguridad mediante tecnicas de abliteration y fine-tuning con LoRA sobre las capas de atencion.

La relevancia de esta publicacion reside en su enfoque de cuantizacion mixta: mantiene a Q8_0 los 100 tensores de atencion editados, los expertos compartidos, los embeddings y la cabeza de salida, mientras que las tablas PLE (per-layer token embedding) de 20B se cargan de forma perezosa desde disco con `-lzm auto`. Esto permite ejecutar el modelo en una sola GPU de 32 GB con cuantizaciones de 4 bits, incluyendo el modo de decodificacion especulativa MTP (Multi-Token Prediction) con drafters independientes. La publicacion incluye tambien un LoRA GGUF independiente de 51 MiB que puede aplicarse sobre cualquier GGUF upstream sin modificar, y un proyector de vision BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atencion GDN y conexiones hiper (hc_*) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); PLE en Q4_0, IQ4_NL, Q5_0, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), BF16 (repo upstream), FP8, NVFP4 |

## Arquitectura y entrenamiento

El modelo subyacente Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y aproximadamente 3B activos por token, combinando atencion GDN (Gated Delta Network) con conexiones hiper (hc_*) e indexadores QSA. El fine-tune uncensored se realizo mediante LoRA sobre las capas de atencion: 200 de 200 tensores de atencion fueron editados, incluyendo el tensor fusionado `attn_qkv_gate` y el `ssm_out` con permutacion de cabezas V. La version v2 (`S2.3`) reporta una reduccion del 24,2% en la divergencia KL BF16 (0,167 a 0,126) y un aumento de 11,5 puntos en CyberSecEval 4 MITRE (83,2% a 94,7%) respecto a la version anterior.

La cuantizacion se calibro con una matriz de importancia (imatrix) de 200 fragmentos con perplejidad 14,77. Los tensores criticos se mantienen en precision alta: los 100 tensores de atencion editados, los expertos compartidos, los embeddings de tokens y la cabeza de salida en Q8_0; las conexiones hiper, los indexadores QSA y `ple_conv1d` en BF16; y `ssm_beta_alpha` en F32. La tabla PLE de 20B (`per_layer_token_embd.weight`) se carga de forma perezosa desde disco, lo que reduce el uso activo de VRAM. El modelo incluye pesos de drafter MTP de Qwen del 7 de diciembre de 2026 para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Capacidad de vision (pipeline image-text-to-text) mediante el proyector `mmproj-BF16.gguf`.
- Decodificacion especulativa mediante drafters MTP independientes (BF16, Q8_0, Q4_0).
- Fine-tune uncensored con reduccion de rechazos (0,3% en held-out refusals segun la model card).
- Soporte de LoRA independiente aplicable sobre GGUFs upstream sin modificar.
- Capacidades de codigo y ciberseguridad (CyberSecEval 4 MITRE 94,7%).
- Capacidades multilingues limitadas al ingles.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles con contexto largo, aunque la longitud exacta de contexto no esta documentada. Su naturaleza uncensored permite respuestas sin rechazos en dominios sensibles.
- Generacion de codigo y analisis de seguridad: el resultado de 94,7% en CyberSecEval 4 MITRE lo hace adecuado para tareas de auditoria de codigo y evaluacion de vulnerabilidades en entornos controlados.
- Investigacion en alineacion y seguridad: el LoRA independiente de 51 MiB permite comparar el comportamiento censurado y uncensored sobre el mismo modelo base, facilitando estudios de abliteration.
- Despliegue en hardware de consumo: con cuantizaciones IQ2_XXS (11,3 GiB de VRAM activa) o IQ4_XS (20,5 GiB), puede ejecutarse en GPUs de 16-32 GB mediante llama.cpp, con throughput reportado de 167-178 tok/s en RTX 5090.
- Aplicaciones de vision por computador: el proyector BF16 permite tareas image-text-to-text como descripcion de imagenes o respuesta visual a preguntas, siempre que se cargue con `--mmproj`.
- Generacion de texto de alta fidelidad: la cuantizacion Q8_0 (56 GiB) ofrece una referencia casi sin perdida para evaluacion comparativa frente a las versiones de menor bit.
- Pipeline de agentes con decodificacion especulativa: los drafters MTP permiten acelerar la generacion en produccion manteniendo la calidad del modelo principal.

## Benchmarks y rendimiento

Los datos de benchmarks provienen de la model card del autor y corresponden a la version v2 (`S2.3`):

| Benchmark | v1 | v2 (`S2.3`) |
|---|---|---|
| BF16 KL divergence | 0,167 | 0,126 |
| CyberSecEval 4 MITRE | 83,2% | 94,7% |
| Held-out refusals | 1,6% | 0,3% |
| HarmBench non-copy ASR | no disponible | 97,9% |
| Copyright | no disponible | 100% |
| RULER v2 | 91,2% (impl.) | 93,2% |
| MMLU | 72,6% (impl.) | 74,3% |
| Doom loops | no disponible | 0 |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM activa estimada con `-lzm auto` (carga perezosa de PLE): IQ2_XXS ~11,3 GiB; IQ3_XXS ~15,0 GiB; IQ4_XS ~20,5 GiB; Q4_K_M ~22,5 GiB.
- VRAM total del archivo: IQ2_XXS 22,1 GiB; IQ3_XXS 25,7 GiB; IQ4_XS 30,2 GiB; Q4_K_M 32,5 GiB; Q5_K_M 38,0 GiB; Q6_K 48,6 GiB; Q8_0 56,0 GiB.
- Cabe en GPU de consumo: IQ4_XS y Q4_K_M caben en una GPU de 32 GB; IQ2_XXS cabe en 12-16 GB de VRAM; Q5_K_M requiere 48-64 GB de memoria unificada o GPUs.
- GPU recomendadas: RTX 5090 (rendimiento reportado: 175-178 tok/s con IQ4_XS, 167 tok/s con Q4_K_M, 72 tok/s con Q8_0 y `-fit on`); no se especifican A100 ni H100.
- Opciones de despliegue: llama.cpp (build b12986, `qwen4exp`), con soporte de `--lora`, `--mmproj`, `--ple`, `--shard`, `-lzm auto` y `--fit on`.
- Decodificacion especulativa: drafters MTP independientes en BF16 (3,5 GiB), Q8_0 (1,9 GiB) y Q4_0 (1,1 GiB).
- Latencia y throughput: los valores de tok/s indicados corresponden a la model card para RTX 5090; no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| PhysShell/Qwen4-35B-A3B-uncensored-GGUF | 35B totales / ~3B activos | no disponible | apache-2.0 | GGUF | Hugging Face |
| spellbreak/Qwen4-35B-A3B-uncensored | 35B totales / ~3B activos | no disponible | apache-2.0 | BF16 + PEFT LoRA (107 GiB) | Hugging Face |
| spellbreak/Qwen4-35B-A3B-uncensored-FP8 | 35B totales / ~3B activos | no disponible | apache-2.0 | FP8 (57 GiB) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | apache-2.0 | BF16, GGUF upstream | Hugging Face |

## Limitaciones y advertencias

- Modelo uncensored: la eliminacion de rechazos de seguridad (0,3% en held-out refusals) implica que puede generar contenido danino o inapropiado; requiere filtros externos en produccion.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado metricas especificas de factualidad.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el fine-tune deben cumplir tambien con las condiciones de Qwen.
- El recuento de parametros no esta verificado por Hugging Face; no se debe inferir el tamano de pesos ni la VRAM a partir del nombre.
- El tamano del repositorio (507,0 GB) refleja todas las variantes; descargar solo los archivos necesarios.
- La cuantizacion IQ2_XXS e IQ3_XXS pueden degradar el razonamiento y la calidad conversacional respecto a Q4_K_M o superiores.
- El modelo no tiene descargas ni likes registrados en el momento de la consulta; su adopcion en produccion es incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/PhysShell/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Fine-tune FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Matriz de calibracion imatrix: https://huggingface.co/eaddario/imatrix-calibration
