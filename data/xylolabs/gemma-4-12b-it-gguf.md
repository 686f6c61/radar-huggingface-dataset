# Xylolabs/gemma-4-12B-it-GGUF

## Resumen

Xylolabs/gemma-4-12B-it-GGUF es una coleccion de cuantizaciones GGUF del modelo google/gemma-4-12B-it, publicada por Xylolabs para su uso con llama.cpp y otros runtimes compatibles. El modelo base es un transformer de 11.907.350.576 parametros (aproximadamente 12B) desarrollado por Google, orientado a generacion de texto conversacional y con soporte multimodal a traves de proyector separado (vision y audio).

La aportacion de Xylolabs no es el modelo en si, sino el proceso de cuantizacion: pesos de precision mixta construidos con Full-Hessian Block-OBS e Intra-Block GPTQ sobre calibracion "Gemma-4-chat CLEAN", con el objetivo de minimizar la divergencia KL respecto al modelo BF16 de referencia. Se ofrecen tres niveles de cuantizacion (Q3_K_M-imat, IQ4_XS y Q5_K_M) mas dos proyectores multimodales (BF16 y Q8_0).

El interes practico es que permite ejecutar un modelo de casi 12B parametros en hardware con memoria limitada, manteniendo una fidelidad medible frente al original. La ficha describe las especificaciones del paquete GGUF y de su modelo base cuando la informacion esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12B-it); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (aprox. 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M-imat (6,023 GB), IQ4_XS (6,376 GB), Q5_K_M (8,414 GB); proyectores mmproj BF16 (0,175 GB) y Q8_0 (0,159 GB) |
| Idiomas soportados | en, ko (segun metadatos del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores multimodales en GGUF |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-12B-it, un transformer de aproximadamente 12B parametros afinado para instrucciones. La model card del repositorio no detalla la arquitectura interna (tipo de atencion, capas, dimensiones ocultas) ni los datos de entrenamiento del modelo original, por lo que esos datos se consideran no disponibles en la informacion proporcionada. El paquete incluye proyectores multimodales separados (mmproj) para vision y audio, lo que confirma que el modelo base es multimodal.

La innovacion tecnica de esta publicacion esta en el pipeline de cuantizacion: pesos de precision mixta generados mediante Full-Hessian Block-OBS combinado con Intra-Block GPTQ, calibrados sobre el conjunto "Gemma-4-chat CLEAN". Segun la model card, el 2026-12-07 se actualizaron Q5_K_M, IQ4_XS y Q3_K_M-imat mediante un proceso de dos pasadas (2-pass) de OBS+GPTQ. La fidelidad se mide como divergencia KL media frente al GGUF BF16 del mismo modelo, evaluada sobre tres particiones de texto equitativas (wiki, chat, held).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento e instrucciones: el sufijo -it indica ajuste por instrucciones del modelo base.
- Vision: soportada mediante el proyector mmproj (BF16 o Q8_0) con llama-mtmd-cli.
- Audio: el proyector mmproj se describe como "vision and audio projector", por lo que se anuncia soporte de entrada de audio.
- Tool calling / function calling: no confirmado en la informacion disponible para el modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Multilingue: metadatos limitados a ingles (en) y coreano (ko).
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere despliegue en infraestructura de inferencia gestionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantizacion IQ4_XS (6,376 GB) permite cargar el modelo en GPUs con 8-12 GB de VRAM usando llama.cpp con -ngl 99, adecuado para prototipado y uso personal.
- Servicio de chat con memoria ajustada: Q3_K_M-imat (6,023 GB) esta pensado explicitamente para entornos con memoria limitada, manteniendo 7/7 respuestas validas en la evaluacion del autor; util para asistentes desplegados en contenedores con presupuesto de VRAM reducido.
- Analisis de imagenes en local: combinando Q5_K_M con mmproj-Q8_0 en llama-mtmd-cli se puede hacer descripcion de imagenes, extraccion de texto o respuesta a preguntas visuales sin salir del equipo.
- Procesamiento de audio: el proyector multimodal permite transcribir o interpretar entradas de audio en pipelines de llama.cpp, util para prototipos de asistentes por voz.
- Evaluacion de calidad de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv con divergencia KL y coincidencia top-1, lo que permite a un equipo elegir el nivel de cuantizacion segun su tolerancia a la perdida de fidelidad.
- Integracion en pipelines CI/CD de pruebas de modelos: al ser GGUF y compatible con llama.cpp, se puede automatizar la carga y ejecucion de baterias de prompts en runners con GPU modesta para regresion de calidad.
- Fine-tuning ligero o destilacion sobre respuestas: el modelo cuantizado puede usarse como generador de datos o evaluador local en flujos de anotacion, aunque la licencia apache-2.0 del paquete debe verificarse contra la del modelo base.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (divergencia KL media frente al BF16 y respuestas validas), no benchmarks de tareas estandar como MMLU o HumanEval.

| Cuantizacion | Tamano (GB) | KL media | Respuestas validas |
|---|---:|---:|---:|
| Q3_K_M-imat | 6,023 | 1,057277 | 7/7 |
| IQ4_XS | 6,376 | 0,746079 | 7/7 |
| Q5_K_M | 8,414 | 0,334839 | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q3_K_M-imat ~6,0 GB de pesos; IQ4_XS ~6,4 GB; Q5_K_M ~8,4 GB. Anadir ~0,16-0,18 GB si se usa el proyector multimodal y margen para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para Q5_K_M; GPUs de 8 GB pueden alojar IQ4_XS o Q3_K_M-imat con contexto corto.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM segun cuantizacion; con menos VRAM puede hacerse offload parcial a CPU (-ngl ajustado).
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli para multimodal), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio, servidores basados en llama.cpp). La etiqueta endpoints_compatible sugiere soporte en endpoints gestionados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-GGUF (este) | ~11,9B | no disponible | apache-2.0 | GGUF | Cuantizaciones Q3_K_M-imat, IQ4_XS, Q5_K_M con KL medida |
| google/gemma-4-12B-it (base) | ~11,9B | no disponible | no disponible en esta ficha | safetensors (presumible) | Modelo original BF16, referencia de fidelidad |
| Otras cuantizaciones GGUF de gemma-4-12B-it | ~11,9B | no disponible | segun autor | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: incluso Q5_K_M presenta una KL media de 0,334839 frente al BF16; Q3_K_M-imat alcanza 1,057277, lo que puede degradar respuestas en tareas sensibles.
- Idiomas: los metadatos solo declaran ingles y coreano; el rendimiento en castellano no esta verificado y podria ser inferior.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; debe consultarse la model card del modelo base.
- Alucinacion: no hay datos publicados sobre tasas de alucinacion; como modelo generativo, el riesgo persiste y requiere validacion en produccion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Licencia: el paquete GGUF declara apache-2.0, pero el modelo base google/gemma-4-12B-it puede tener terminos propios; conviene verificar la licencia del modelo original antes de uso comercial.
- Tool calling y agentes: no confirmados; no asumir su disponibilidad sin probar.
- Proyector multimodal: requiere llama-mtmd-cli y el fichero mmproj correspondiente; sin el, el modelo funciona solo como texto.
- Fecha de publicacion: el repositorio esta fechado en 2026, por lo que la informacion de benchmarks externos puede no estar consolidada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- BENCHMARKS.md (referenciado en la model card, dentro del repo): https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (referenciado en la model card): https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF/blob/main/accuracy-by-size.csv
- Repositorio del pipeline de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
