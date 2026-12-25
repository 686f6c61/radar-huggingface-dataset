# OSMIA1/OPO-IA-Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

OPO-IA-Muse-Glimmer-1.5-30B-Uncensored-GGUF es una reedición cuantizada en formato GGUF del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por OSMIA1 como re-upload del trabajo de AtomicChat. Se trata de una edición experimental con una edición de dirección de rechazo (abliteration) aplicada sobre los pesos del modelo base, orientada a eliminar respuestas de negativa en un modelo conversacional de aproximadamente 27.850 millones de parámetros.

El modelo conserva el pipeline `image-text-to-text` del original, por lo que soporta entrada de imagen y texto. La versión actual, reconstruida el 19 de diciembre de 2026, extrae la dirección de rechazo en la fila residual 32 a partir de prompts dañinos y benignos en inglés, y la aplica con intensidad 1,1 a todos los writers; según la model card, con ello no se produce ningún rechazo en el conjunto de pruebas retenido, ni en esfuerzo de razonamiento `low` ni en `xhigh`, manteniendo el MMLU del modelo original.

Su relevancia práctica radica en que ofrece pesos GGUF listos para `llama.cpp` con 14 niveles de cuantización (desde Q8_0 de 29,61 GB hasta IQ2_XXS de 7,96 GB) y un proyector de visión BF16 de 3,85 GB para uso con imágenes en CUDA. El repositorio ocupa 214,8 GB y acumula 10.694 descargas desde su creación el 21 de diciembre de 2026, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS; los ficheros de baja precision usan importance matrix (imatrix) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`); proyector de vision en BF16 para CUDA; adaptador LoRA de rango 1 para los GGUF estandar |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B` (tipo de transformer, atencion, entrenamiento o datos de preentrenamiento). La informacion disponible solo indica que es un modelo multimodal con pipeline `image-text-to-text` y aproximadamente 27,85 mil millones de parametros.

La intervencion especifica de esta edicion es una abliteration aplicada en la fila residual 32: se calcula una direccion de rechazo a partir de prompts dañinos y benignos en ingles y se aplica de forma identica a todos los writers con intensidad 1,1. La primera version usaba direcciones por capa con intensidad 1,0 y seguia rechazando en esfuerzo de razonamiento `xhigh`; la reconstruccion del 19 de diciembre de 2026 corrige ese comportamiento. Segun la model card, la edicion esta horneada en todos los ficheros cuantizados manteniendo los mismos niveles de cuantizacion que la version estandar, y se ofrece ademas un adaptador LoRA de rango 1 para los GGUF estandar.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta `conversational`).
- Comprension de imagen y texto combinados (`image-text-to-text`), con proyector de vision BF16 para CUDA.
- Razonamiento con niveles de esfuerzo configurables: `low` y `xhigh` (este ultimo denominado Extra High en Atomic Chat).
- Modo de pensamiento con etiquetas think, segun los tags del repositorio y la referencia al esfuerzo de razonamiento.
- Decodificacion especulativa soportada (tags `speculative-decoding` y `dflash2`).
- Comportamiento sin rechazos tras la edicion de abliteration: segun la model card, ningun rechazo en los prompts de prueba retenidos en `low` ni en `xhigh`.
- Compatibilidad con endpoints (`endpoints_compatible`) y ejecucion en `llama.cpp` y Atomic Chat.
- No se documentan capacidades de tool calling, agentes, audio ni otros idiomas distintos del ingles en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Muse-Glimmer 1.5 30B estandar, ya que la model card reporta que mantiene el MMLU del original tras la edicion.
- Evaluacion de cuantizaciones en produccion: los 14 niveles GGUF con metricas de acuerdo top-1 y divergencia KL permiten elegir el compromiso tamano/precision adecuado (por ejemplo, Q4_K_M con 94,752 % de acuerdo top-1 y 0,02527 de KL frente a Q2_K con 86,516 % y 0,16359).
- Despliegue local en estaciones de trabajo con GPU de consumo: los ficheros IQ3_S (12,52 GB) e IQ2_M (9,85 GB) caben en GPUs de 16 GB y 12 GB respectivamente, con velocidades de generacion reportadas de 63,6 y 70,5 tok/s en el entorno de prueba de AtomicChat.
- Asistentes conversacionales sin filtros de negativa: para prototipos internos donde se necesita que el modelo no rehuse peticiones legitimas que un modelo alineado rechazaria por exceso de cautela, con la advertencia de los riesgos descritos mas abajo.
- Analisis de imagenes con descripcion y dialogo: usando el proyector de vision BF16 (3,85 GB) en CUDA se pueden procesar imagenes junto con instrucciones de texto, por ejemplo para extraccion de informacion de capturas o documentos.
- Aceleracion con decodificacion especulativa: los tags `speculative-decoding` y `dflash2` indican soporte para tecnicas de draft-and-verify en `llama.cpp`, util para reducir latencia en generacion interactiva.
- Integracion via API: la compatibilidad con endpoints y la mencion a AI/ML API en la model card permiten servir el modelo como endpoint gestionado sin infraestructura propia.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.); solo indica cualitativamente que la edicion mantiene el MMLU del modelo original. Los datos cuantitativos disponibles son metricas de fidelidad de cuantizacion y rendimiento de inferencia:

| GGUF | GB en disco | Acuerdo top-1 | Divergencia KL media | Prompt tok/s | Generacion tok/s |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,61 | 96,896 % | 0,00821 | 2648,7 | 53,1 |
| Q6_K | 22,87 | 96,848 % | 0,00944 | 1961,1 | 57,8 |
| Q5_K_M | 19,81 | 96,084 % | 0,01283 | 2167,7 | 60,6 |
| Q4_K_M | 16,94 | 94,752 % | 0,02527 | 2256,0 | 69,3 |
| IQ4_XS | 15,22 | 94,911 % | 0,02357 | 2693,9 | 81,7 |
| Q3_K_M | 13,68 | 91,147 % | 0,06522 | 2025,1 | 76,5 |
| IQ3_S | 12,52 | 92,064 % | 0,05725 | 2182,3 | 63,6 |
| IQ3_XXS | 11,14 | 89,974 % | 0,08991 | 2224,4 | 71,1 |
| Q2_K | 10,69 | 86,516 % | 0,16359 | 1501,3 | 94,6 |
| IQ2_M | 9,85 | 86,064 % | 0,17517 | 1791,0 | 70,5 |
| IQ2_S | 9,13 | 82,979 % | 0,25937 | 1790,8 | 72,1 |
| IQ2_XS | 8,71 | 81,171 % | 0,31001 | 1848,4 | 74,6 |
| IQ2_XXS | 7,96 | 75,721 % | 0,49812 | 2394,3 | 81,1 |

No se especifica el hardware empleado en estas mediciones. Tampoco se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8 GB (IQ2_XXS, 7,96 GB en disco) y 30 GB (Q8_0, 29,61 GB) segun cuantizacion, mas overhead de contexto KV; el proyector de vision BF16 anade 3,85 GB en CUDA si se procesan imagenes.
- GPU recomendadas: no disponibles de forma explicita; por tamano de pesos, las cuantizaciones Q8_0/Q6_K requieren GPUs de 32-48 GB (A100 40/80 GB, H100, L40S), Q4_K_M/IQ4_XS caben en 24 GB (RTX 4090, A6000), y las cuantizaciones de 3 bits o menos caben en GPUs de consumo de 12-16 GB.
- Cabe en GPU de consumo: si, con IQ3_S (12,52 GB), IQ3_XXS (11,14 GB), Q2_K, IQ2_M, IQ2_S, IQ2_XS e IQ2_XXS en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080/4090 con margen amplio).
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), Atomic Chat, y servido via AI/ML API segun la model card; compatible con endpoints.
- Latencia y throughput: segun la tabla del autor, la generacion oscila entre 53,1 tok/s (Q8_0) y 94,6 tok/s (Q2_K), y el procesamiento de prompt entre 1501,3 tok/s (Q2_K) y 2693,9 tok/s (IQ4_XS). El hardware de la medicion no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPO-IA-Muse-Glimmer-1.5-30B-Uncensored-GGUF | 27,85 B | No disponible | Sin benchmarks academicos; metricas GGUF propias (Q4_K_M: 94,752 % acuerdo top-1) | Apache 2.0 | Hugging Face, GGUF para llama.cpp |
| meta-models/Muse-Glimmer-1.5-30B | 27,85 B | No disponible | MMLU igual al de la edicion uncensored segun la model card | No disponible (modelo base) | Hugging Face (modelo base) |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 27,85 B | No disponible | Mismas metricas GGUF que esta reedicion | Apache 2.0 segun el repo de origen | Hugging Face |
| AtomicChat/Muse-Glimmer-1.5-30B-GGUF (estandar) | 27,85 B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos sobre otros modelos de la misma categoria (30B multimodal) en la informacion proporcionada; la comparativa se limita a las variantes de la misma familia Muse-Glimmer.

## Limitaciones y advertencias

- Es una edicion sin censura deliberada: la abliteration elimina la direccion de rechazo, por lo que el modelo puede producir contenido dañino, ilegal o inapropiado. No se recomienda su uso en produccion de cara al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como cualquier modelo cuantizado, las cuantizaciones bajas agravan el deterioro (IQ2_XXS pierde un 24,3 % de acuerdo top-1 y su divergencia KL alcanza 0,49812).
- La edicion se calculo con prompts en ingles; su comportamiento en otros idiomas no esta documentado y los idiomas soportados figuran como no disponibles.
- El repositorio ocupa 214,8 GB; el uso practico requiere descargar un unico fichero GGUF, no el repositorio completo.
- La model card original esta en parte en arabe y en ingles; esta ficha se basa en la traduccion de su contenido a la informacion disponible.
- Licencia Apache 2.0 declarada en los metadatos, pero la edicion sin censura puede entrar en conflicto con politicas de uso de la plataforma de despliegue o con la normativa aplicable (por ejemplo, la Ley de IA de la UE si se destina a usos de alto riesgo).
- No se documentan limites de contexto, tool calling ni capacidades de agentes; no deben asumirse.
- La version anterior de la edicion seguia rechazando en esfuerzo `xhigh`; verificar el fichero descargado corresponde a la reconstruccion del 19 de diciembre de 2026.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/OSMIA1/OPO-IA-Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Repo de origen AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- GGUF estandar: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repo OSM-IA asociado: https://huggingface.co/OSMIA1/OSM-IA-Muse-Glimmer-1.5-30B
- Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_muse_glimmer_1_5_30b_uncensored&utm_content=btn_atomic
- Codigo Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- API AI/ML: https://aimlapi.com/lp/muse-glimmer-1-5-30b-uncensored?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_muse_glimmer_1_5_30b_uncensored&utm_content=bullet_api
- Discord del autor: https://discord.gg/hKrYsatX9X
