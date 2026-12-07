# ZachWangAMD/Muse-EAGLE4-FP8

## Resumen

Muse-EAGLE4-FP8 es un modelo borrador (*draft model*) para decodificacion especulativa de tipo EAGLE-4, publicado por el usuario ZachWangAMD sobre el borrador original `amd/Muse-Spark-Open-EAGLE4` de AMD. No es un modelo generativo autonomo: se acopla a un modelo objetivo grande (`amd/Muse-Spark-Open-816B-A42B-Quark-MXFP4`, un MoE de 816.000 millones de parametros totales y 42.000 millones activos) y propone tokens candidatos que el objetivo verifica en paralelo, acelerando la generacion sin alterar la distribucion de salida.

La aportacion concreta de esta version es la cuantizacion en FP8 (A8W8) de las siete capas lineales del decodificador del borrador mediante AMD Quark, manteniendo en bf16 las cabezas y las normas. Con 2.755.887.104 parametros y un repo de 4,6 GB, el resultado es un borrador que ocupa aproximadamente la mitad que su equivalente en bf16 y que, segun la model card, conserva la tasa de aceptacion del original (5,18 frente a 5,21 tokens aceptados por paso) con una velocidad de salida practicamente identica (234,8 frente a 233,6 tok/s) sobre 8 GPU AMD Instinct MI350X.

Su relevancia es doble: por un lado demuestra que la cuantizacion FP8 de un borrador EAGLE-4 es viable sin degradar la aceleracion; por otro, documenta el flujo completo con herramientas del ecosistema AMD (Quark para cuantizar, SGLang sobre ROCm para servir), un terreno con mucha menos literatura practica que el equivalente en CUDA. La licencia Muse Model License y la dependencia obligatoria del modelo objetivo limitan su uso a despliegues que ya sirvan dicho objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador EAGLE-4 (capa decodificadora unica con atencion y MLP, cabeza de clasificacion rank-128, estado 2, epoca 6) sobre embeddings del modelo objetivo |
| Parametros totales | 2.755.887.104 |
| Parametros activos | no disponible (no es MoE; el modelo objetivo si es MoE 816B-A42B) |
| Longitud de contexto | no disponible (heredada del modelo objetivo; no especificada en la model card) |
| Tipos de cuantizacion | FP8 E4M3 A8W8: pesos por tensor, activaciones por tensor estaticas (calibradas); `fc`, `lm_head`, `efficient_lm_head`, `efficient_lm_head_down_proj` y normas en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Muse Model License (`muse-model-license`), con Usage Policy adicional |
| Formato de pesos | safetensors (`model.safetensors`, 4,64 GB) + `config.json` con `quantization_config` (`quant_method: quark`) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo EAGLE-4, no un transformer completo. Consta de una unica capa decodificadora con atencion propia (`midlayer.self_attn.{q,k,v,o}_proj`) y MLP (`midlayer.mlp.{gate,up,down}_proj`), alimentada por estados ocultos del modelo objetivo (capas 1, 29 y 57) y por los embeddings de tokens del propio objetivo, de los que toma prestada la tabla de embeddings. La cabeza de clasificacion es de rango 128 y corresponde al estado 2, epoca 6, de la revision `79087bda063c0c9aae63ca39f1a51791f64c19a2`. Al no incluir embeddings propios, el borrador no puede generar texto de forma independiente.

El entrenamiento original del borrador no se detalla en la informacion disponible; lo que si se documenta es el proceso de cuantizacion. Se cuantizaron exclusivamente las siete capas lineales del decodificador con AMD Quark (commit `807bbe486d`, version `0.15+807bbe486d`, API eager: `ModelQuantizer.quantize_model`, `freeze`, `export_safetensors`) sobre una reconstruccion en PyTorch puro que reproduce la salida del borrador en SGLang con un 0,72 % de error relativo. La calibracion uso 112 secuencias (184.101 tokens) de entradas reales del borrador: estados ocultos de las capas 1/29/57 del objetivo y embeddings de tokens, capturados del objetivo servido con SGLang sobre prompts cualitativos de SPEED-Bench mas las completaciones greedy del objetivo. En el conjunto reservado (16 secuencias, 28.916 tokens), el borrador FP8 coincide con el bf16 en el token top-1 en el 97,58 % de las posiciones, con un error relativo del 4,6 % en la salida del borrador.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo objetivo verifica, acelerando la inferencia sin modificar la distribucion final de tokens.
- Aceleracion de generacion de texto en el objetivo `amd/Muse-Spark-Open-816B-A42B-Quark-MXFP4`; no tiene capacidades generativas propias.
- Integracion con SGLang mediante el harness EAGLE-4 (`eagle-harness` 0.1.0) y el flag `--speculative-draft-model-quantization quark`.
- Ejecucion sobre ROCm en GPU AMD Instinct (validado en MI350X); no se documenta soporte para CUDA ni para otras plataformas.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido por si mismo: esas capacidades, si existen, pertenecen al modelo objetivo.
- Capacidades multilingues: no disponibles (dependen del objetivo y no se detallan).

## Casos de uso

- Servicio de inferencia de alto rendimiento sobre el objetivo Muse-Spark-Open-816B-A42B: sustituir el borrador bf16 por esta version FP8 reduce el peso del borrador en memoria aproximadamente a la mitad y libera VRAM en el nodo de inferencia para cache KV o mayor concurrencia, con una tasa de aceptacion practicamente identica (5,18 frente a 5,21).
- Despliegue multi-GPU en clústeres AMD: el escenario validado (8 x MI350X, TP 4 / EP 4) sirve como referencia para dimensionar nodos ROCm con SGLang y EAGLE-4 en produccion.
- Reduccion de TPOT en aplicaciones interactivas: con 4,21 ms por token de salida en el benchmark publicado, encaja en asistentes de chat o autocompletado donde la latencia por token es critica.
- Generacion de documentos largos: con hasta 4.096 tokens de salida en las pruebas y aceleracion sostenida, es adecuado para pipelines de redaccion o resumen por lotes sobre el objetivo.
- Evaluacion comparativa de cuantizacion de borradores: sirve como caso de referencia reproducible (`repro/REPRODUCE.md` con versiones, digests e hashes) para equipos que quieran medir el impacto de FP8 en sus propios borradores EAGLE-4.
- Investigacion en decodificacion especulativa sobre ROCm: permite estudiar el equilibrio entre precision del borrador y ahorro de memoria sin cambiar de stack de software.

## Benchmarks y rendimiento

Resultados publicados en la model card: 8 x AMD Instinct MI350X, TP 4 / EP 4, SGLang + harness EAGLE-4, decodificacion greedy, concurrencia 1, SPEED-Bench qualitative (110 prompts, hasta 4.096 tokens de salida), arbol de servicio EAGLE-4 12/8/32.

| Borrador | Longitud de aceptacion | Tokens de salida/s | TPOT (ms) |
|---|---:|---:|---:|
| bf16 (`amd/Muse-Spark-Open-EAGLE4`) | 5,21 | 233,6 | 4,23 |
| FP8 (este modelo) | 5,18 | 234,8 | 4,21 |

Fidelidad frente al borrador bf16 en el conjunto reservado de calibracion (16 secuencias, 28.916 tokens): 97,58 % de coincidencia en el token top-1 y 4,6 % de error relativo en la salida del borrador. Los resultados a 1K de entrada / 8K de salida (SPEED-Bench `throughput_1k`, concurrencia 4 a 256) estan pendientes de publicacion segun el autor. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K, que en cualquier caso corresponderian al modelo objetivo y no al borrador.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 4,64 GB; en inferencia hay que sumar el estado del harness, los buffers de atencion y la cache KV del modelo objetivo, que domina el consumo total. El borrador en si cabe con holgura en una GPU de 8-16 GB, pero no funciona sin el objetivo.
- GPU validadas: 8 x AMD Instinct MI350X con paralelismo TP 4 / EP 4. El objetivo de 816B-A42B en MXFP4 requiere un nodo multi-GPU de ese orden; el borrador no reduce ese requisito.
- GPU de consumo: no se documenta soporte en GPU consumer (Radeon, RTX). El stack declarado es ROCm + SGLang, sin mencion a llama.cpp, Ollama ni TGI.
- Despliegue: SGLang con el harness EAGLE-4 (`eagle-harness` 0.1.0) y `--speculative-draft-model-quantization quark`. Requiere aplicar el parche `repro/patches/eagle_harness-optional-params.patch`, porque el loader publicado reporta como faltantes los parametros opcionales `k_scale`/`v_scale` que SGLang asigna a un borrador cuantizado.
- Latencia y throughput: 4,21 ms por token (TPOT) y 234,8 tokens/s de salida en el escenario medido con concurrencia 1. No hay datos publicados de concurrencia alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptacion / velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-EAGLE4-FP8 (este) | 2,76 B | no disponible | 5,18 / 234,8 tok/s | Muse Model License | Hugging Face, requiere objetivo Muse-Spark-Open-816B |
| amd/Muse-Spark-Open-EAGLE4 (bf16) | no disponible | no disponible | 5,21 / 233,6 tok/s | Muse Model License | Hugging Face, mismo objetivo |
| Otros borradores EAGLE-4 para objetivos distintos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con borradores EAGLE de otros ecosistemas (por ejemplo, variantes para Llama o Qwen) no es posible con los datos disponibles: la aceptacion depende del par borrador-objetivo y del arbol de servicio, no solo del borrador.

## Limitaciones y advertencias

- Dependencia total del objetivo: el borrador toma sus embeddings del modelo `amd/Muse-Spark-Open-816B-A42B-Quark-MXFP4` y no genera texto por si solo; no es reutilizable con otro objetivo sin reentrenamiento.
- Licencia restrictiva: Muse Model License con Usage Policy adicional; hay que revisar `LICENSE.md` y `USE_POLICY.md` antes de cualquier uso comercial.
- Soporte de plataforma limitado: validado solo en ROCm con GPU AMD Instinct MI350X y SGLang; requiere un parche no incluido en el loader publicado del harness.
- Cobertura de benchmarks incompleta: faltan los resultados de throughput a concurrencia alta y no hay evaluaciones de calidad propias (no aplican al ser un borrador).
- Riesgo de alucinacion y sesgos: no evaluables en el borrador; heredados del modelo objetivo, cuya model card no forma parte de la informacion disponible.
- Idiomas y contexto: no especificados; dependen del objetivo.
- Adopcion muy baja (52 descargas, 0 likes) y autoria individual, no oficial de AMD pese a partir de un modelo de AMD: conviene validar el comportamiento en el propio stack antes de llevarlo a produccion.
- La cuantizacion es estatica (activaciones calibradas con 112 secuencias); distribuciones de entrada muy distintas de las de calibracion podrian reducir la tasa de aceptacion, aunque el conjunto reservado mostro una coincidencia del 97,58 % en top-1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZachWangAMD/Muse-EAGLE4-FP8
- Modelo base (borrador bf16): https://huggingface.co/amd/Muse-Spark-Open-EAGLE4
- Modelo objetivo: https://huggingface.co/amd/Muse-Spark-Open-816B-A42B-Quark-MXFP4
- AMD Quark (herramienta de cuantizacion): https://github.com/amd/quark
- Reproducibilidad: `repro/REPRODUCE.md` y `repro/patches/eagle_harness-optional-params.patch` dentro del repositorio del modelo
- Licencia: `LICENSE.md` y `USE_POLICY.md` en el repositorio del modelo
