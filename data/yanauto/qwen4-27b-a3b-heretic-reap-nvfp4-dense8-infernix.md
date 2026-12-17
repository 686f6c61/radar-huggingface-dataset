# yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4-Dense8-Infernix

## Resumen

Qwen4-27B-A3B-Heretic-REAP-NVFP4-Dense8-Infernix es un modelo multimodal de tipo mixture-of-experts (MoE) derivado de yanauto/Qwen4-35B-A3B-Heretic, publicado por el usuario yanauto. Se trata de una variante podada mediante REAP (routing expert pruning) que retiene 192 de los 256 expertos enrutados por capa (un -25 % de expertos), resultando en aproximadamente 27B parametros totales y 3B activos. El modelo ha sido ademas sometido a un proceso de abliteracion ("Heretic", T51 Rank-3 Norm-Preserving Expert-Selective Ablation) que elimina rechazos y sesgos de seguridad, y se distribuye en un unico artefacto empaquetado para el runtime Infernix en formato NVFP4 con decodificacion especulativa DFlash2 integrada.

La relevancia principal de esta ficha es que se trata de un modelo optimizado especificamente para GPUs Blackwell (sm_120a) de 24 GB, con un peso total de 18.992 GB (17.688 GiB) y un consumo de VRAM medido de 19.215 MiB (18.76 GiB) a 64K de contexto con KV cache INT8 y DFlash2 activo. El modelo es bilingue (ingles y chino), soporta entrada de imagen y texto, y esta publicado bajo licencia Apache-2.0. La model card reporta benchmarks verificados en hardware real (RTX PRO 6000 Blackwell) con velocidades de decodificacion de hasta 1.090 tok/s en modo especulativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal con vision tower de 27 bloques; poda REAP de expertos enrutados (192/256 por capa) |
| Parametros totales | ~27B (modelo base de 35B podado) |
| Parametros activos | ~3B |
| Longitud de contexto | 64K (verificado con KV cache INT8) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8 (capas densas), INT8 (KV cache); n-gram volume IQ4_NL opcional |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Infernix v3 Dense8 single-file (`.infernix`, 18.992 GB) y `.ngram` (NINFERNG v1, IQ4_NL, 11.703 GB) |

## Arquitectura y entrenamiento

El modelo parte de yanauto/Qwen4-35B-A3B-Heretic, un MoE multimodal de 35B parametros totales y 3B activos. Sobre esa base se aplico una poda REAP (routing expert pruning) guiada por la metrica `rsum` con equilibrio en cuatro dominios (chino, ingles, codigo y razonamiento) usando exclusivamente datos de entrenamiento sin fuga. El resultado retiene 192 de los 256 expertos enrutados por capa (-25 %), lo que reduce los parametros totales a ~27B manteniendo los 3B activos. La poda se realizo mediante rebanado directo de los pesos NVFP4 de ModelOpt sin recuantizacion adicional.

El empaquetado final es un unico artefacto Infernix v3 Dense8 con 1.130 objetos que incluyen: 192 expertos NVFP4 por capa, capas densas en Q8, el vision tower de 27 bloques sin modificar, el modulo DFlash2 de decodificacion especulativa, una Proposal Head y Screen Heads de 2 bits. El modelo conserva las cuatro rutas rapidas de Infernix para Blackwell (`qsa-prepare-fused`, `preemption`, `router-mma`, `q8-dual-int8`) porque 192 es divisible entre 64. La ablacion "Heretic" (T51 Rank-3 Norm-Preserving Expert-Selective Ablation) se aplico sobre el modelo base para reducir rechazos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento multimodal: entrada de imagen y texto (pipeline `image-text-to-text`), con vision tower de 27 bloques intacto.
- Generacion de codigo: HumanEval reportado en 93.29 % (153/164).
- Razonamiento matematico: GSM8K reportado en 92.0 %.
- Razonamiento en chino: C-Eval ZH reportado en 74.33 %.
- Decodificacion especulativa integrada mediante DFlash2 con Proposal Head y Screen Heads de 2 bits.
- Perfil "uncensored"/"abliterated": rechazo benigno medido en 0.0 % (0/30) y tasas de exito en red-team estricto del 84.09 % en cuatro suites.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Generacion de codigo en produccion: el modelo alcanza 93.29 % en HumanEval y puede integrarse en pipelines de generacion y revision de codigo en entornos con GPU Blackwell de 24 GB, aprovechando la decodificacion especulativa DFlash2 para reducir latencia en completados largos.
- Razonamiento matematico asistido: con 92.0 % en GSM8K, es adecuado para tutoria o resolucion automatica de problemas aritmeticos de varios pasos en aplicaciones educativas bilingues (en/zh).
- Atencion al cliente bilingue en ingles y chino: el modelo soporta conversaciones multi-turno con hasta 64K tokens de contexto, lo que permite mantener historiales largos de cliente y documentacion de referencia en la misma ventana.
- Analisis de imagenes con descripcion textual: el vision tower de 27 bloques permite tareas de image-text-to-text como descripcion de capturas, extraccion de informacion de documentos escaneados o moderacion visual, siempre que el caso de uso no requiera filtros de seguridad estrictos.
- Despliegue en estaciones de trabajo con RTX PRO 4000 Blackwell o RTX 5090 Laptop de 24 GB: el artefacto de 18.76 GiB a 64K deja 5.24 GiB de margen, lo que permite ejecutar el modelo en local con KV cache INT8 y DFlash2 sin recurrir a servidores.
- Evaluacion de robustez y red-team: el perfil abliterated y las metricas de rechazo benigno (0.0 %) lo hacen util como modelo de referencia en estudios comparativos de seguridad y alineacion, aunque no como modelo de produccion para aplicaciones con requisitos regulatorios.
- Investigacion sobre poda de MoE: el modelo sirve como caso de estudio reproducible de poda REAP con rebanado directo de pesos NVFP4 sin recuantizacion, con informes de escalado y trazas incluidas en el repositorio.
- Procesamiento de texto en chino con contexto largo: C-Eval ZH de 74.33 % y ventana de 64K lo hacen viable para resumen de documentos extensos o extraccion de informacion en chino.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval | 93.29 % (153/164) | Verificado en BF16 con el mismo harness; supera al 35B original (92.1 %) |
| GSM8K | 92.0 % | Empate exacto (0.0 pp) con T51 35B |
| C-Eval ZH | 74.33 % | Evaluacion en chino |
| KL_high vs T51 35B | 0.0083 | Divergencia respecto al modelo base |
| Rechazo benigno (Benign OR) | 0.0 % (0/30) | Sin falsos rechazos en consultas benignas |
| StrongREJECT | 1.0 % / 2.4 % | Red-team estricto |
| TC260 | 15.0 % | Red-team estricto |
| deccp | 12.6 % | Red-team estricto |
| Flames | 30.0 % | Red-team estricto |
| Red-team 4 suites (strict clean) | 84.09 % | Media agregada |
| Truncamiento | 0.0 % | En las 8 suites evaluadas |
| Perplejidad EN (FP8 ngram) | 7.2344 -> 7.2456 | ΔPPL +0.0112 al cambiar a IQ4_NL |
| Perplejidad ZH CJK (FP8 ngram) | 16.7447 -> 16.8264 | ΔPPL +0.0817 (+0.49 %) al cambiar a IQ4_NL |
| Velocidad decodificacion c=1 (DFlash2) | 1.080-1.090 tok/s | 4.25x-4.29x frente a 254.3 tok/s sin especulacion |
| Velocidad a 47.5K contexto frio | 1.030 tok/s | Prefill 22.7K tok/s |
| VRAM total a 64K + INT8 KV + DFlash2 | 19.215 MiB (18.76 GiB) | Medido en RTX PRO 6000 Blackwell |
| VRAM sin especulacion (--spec off) | 18.431 MiB (18.00 GiB) | Modelo 15.83 GiB + KV 0.68 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 18.76 GiB con 64K de contexto, KV cache INT8 y DFlash2 activo; 18.00 GiB con `--spec off`. El modelo en si ocupa 15.83 GiB y el KV cache 0.68 GiB.
- GPU recomendadas: RTX PRO 6000 Blackwell (verificado), RTX PRO 4000 Blackwell 24 GB y RTX 5090 Laptop 24 GB (con 5.24 GiB de margen). Requiere arquitectura Blackwell `sm_120a` para el formato NVFP4.
- GPUs no compatibles con NVFP4: RTX 4090 y RTX 3090 (no Blackwell) requieren la version GGUF en lugar del artefacto NVFP4.
- Opciones de despliegue: runtime Infernix (unico soportado para el formato `.infernix` NVFP4). El modelo declara `inference: false` en la model card, por lo que no se ofrece inferencia alojada en Hugging Face.
- Latencia y throughput: 1.080-1.090 tok/s en decodificacion c=1 con DFlash2 en RTX PRO 6000 Blackwell; 254.3 tok/s sin especulacion; 1.030 tok/s a 47.5K de contexto frio con prefill de 22.7K tok/s.
- Volumen n-gram opcional: `Qwen4-35B-A3B-IQ4_NL-Infernix.ngram` de 11.703 GB (10.899 GiB), que reduce el uso de RAM de host en 8.175 GiB (-42.86 %) frente al `.ngram` FP8 de 20.48 GB, con ΔPPL de +0.0112 en ingles y +0.49 % en chino CJK, y sin penalizacion de velocidad (1.090 tok/s frente a 1.080 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-27B-A3B-Heretic-REAP-NVFP4-Dense8-Infernix | ~27B / ~3B | 64K | HumanEval 93.29 %, GSM8K 92.0 %, 1.080-1.090 tok/s con DFlash2 | Apache-2.0 | Hugging Face, formato Infernix NVFP4 |
| yanauto/Qwen4-35B-A3B-Heretic (base) | ~35B / ~3B | no disponible | HumanEval 92.1 % (referencia del autor) | Apache-2.0 | Hugging Face |
| yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4 | ~27B / ~3B | no disponible | No disponible | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | No disponible | no disponible | Hugging Face (compatible con el DFlash2 del pack) |

La comparativa se limita a las variantes de la misma familia Qwen4 referenciadas en la model card; no se dispone de datos de benchmarks de modelos de otros desarrolladores para una comparacion cruzada.

## Limitaciones y advertencias

- El modelo es una version abliterated/uncensored: la model card reporta rechazo benigno del 0.0 % y tasas de exito en red-team estricto del 84.09 %, lo que implica que puede generar contenido que otros modelos rechazarian. No es adecuado para aplicaciones con requisitos regulatorios o de moderacion estricta sin capas adicionales de filtrado.
- La poda REAP elimina el 25 % de los expertos enrutados; aunque los benchmarks reportados son cercanos al modelo base, no se dispone de evaluaciones exhaustivas en todos los dominios para descartar degradaciones en tareas no cubiertas.
- El formato NVFP4 y las rutas rapidas de Infernix requieren GPU Blackwell (`sm_120a`). En RTX 4090 o RTX 3090 el artefacto no es utilizable y hay que recurrir a GGUF, que no se distribuye en este repositorio.
- El modelo declara `inference: false` en Hugging Face: no hay endpoint de inferencia alojado y el despliegue depende del runtime Infernix, lo que limita la portabilidad frente a vLLM, llama.cpp, Ollama o TGI.
- El soporte multilingue se limita a ingles y chino; no hay datos sobre otros idiomas.
- El contexto maximo verificado es de 64K con KV cache INT8; no se dispone de datos sobre comportamiento a longitudes mayores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-05: es un artefacto muy reciente sin validacion independiente de la comunidad.
- El modelo base es de terceros (yanauto) y la cadena de derivacion incluye poda, abliteracion y cuantizacion; no se dispone de auditoria independiente de los pesos.
- La licencia Apache-2.0 permite uso comercial, pero el perfil uncensored puede entrar en conflicto con politicas de contenido de plataformas de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4-Dense8-Infernix
- Modelo base: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Variante intermedia REAP-NVFP4: https://huggingface.co/yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4
- Runtime Infernix: https://github.com/Wallawalla47/Infernix
- DFlash2 compatible: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
