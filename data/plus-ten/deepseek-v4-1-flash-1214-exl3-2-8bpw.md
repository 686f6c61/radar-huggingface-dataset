# Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw es una cuantización de precisión mixta en formato EXL3 del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revisión `1589ebaa`), publicada por el usuario Plus-Ten. No es un modelo entrenado desde cero, sino un empaquetado de pesos orientado a reducir el coste de inferencia: mantiene los modelos originales en FP8/FP4 y recomprime los expertos enrutados de la arquitectura MoE a una media de 2,778 bits por parámetro, con anchos individuales por experto en pasos de medio bit.

El pack ocupa 203,2 GB y aplica una asignación de bits guiada por la contribución de cada experto a la potencia de salida enrutada en posiciones de decodificación, de modo que los expertos más activos conservan más precisión. El resultado medido con la misma herramienta frente al checkpoint original es un KL de 0,0143 en respuestas finales y un 97,31 % de coincidencia de top token, cifras que mejoran a la alternativa Mia-AiLab EXL3 v3 de 2,9 bpw (KL 0,0181, 97,06 %) con un pack unos 10 GB menor.

Su relevancia ahora está en que permite desplegar una arquitectura MoE de gran escala con menos memoria por token decodificado (alrededor de 3,05 GB de pesos de expertos por paso) y con un impacto medido moderado sobre la distribución de salida del modelo original. Es un artefacto de cuantización para inferencia, no un modelo nuevo, y su uso está sujeto a la licencia MIT declarada en el repositorio, además del contexto de uso del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer (checkpoint `deepseek_v41`), con expertos enrutados, experto compartido, indexer, mHC y drafter DSpark (MTP) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse el tamano a partir de el) |
| Parametros activos | no disponible (se sabe que se enrutan 6 de 384 expertos por capa en 40 capas, pero no el parametro total activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 de precision mixta: expertos enrutados a 2,5/3/3,5/4 bits (up) y 3/3,5/4 bits (down), media 2,778 bits; atencion a 4 bits (5 en capas 19 y 34); experto compartido a 4 bits (5 en capa 39); indexer wq_b y cabeza de salida a 6 bits; drafter a 4 bits; router, compressor, indexer wk/weights_proj/k_norm, mHC, normas, attention sinks, embeddings, torre de vision y cabezas del drafter sin cuantizar |
| Idiomas soportados | ingles (en), coreano (ko) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, para exllamav3); tamano del repo 204,8 GB (pack de 203,2 GB) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de tipo `deepseek_v41`. En cada una de las 40 capas se enrutan 6 de 384 expertos, lo que da 15.360 expertos enrutados en total; ademas hay un experto compartido por capa, matrices de atencion (`wq_a`, `wq_b`, `wkv`, `wo_a`, `wo_b`), un indexer con `wk`, `weights_proj` y `k_norm`, componentes mHC, attention sinks y un drafter DSpark con modulo de prediccion multi-token (`mtp.0`–`mtp.2`, con atencion, proyeccion principal, experto compartido y 128 expertos enrutados). El pack tambien incluye una torre de vision en el checkpoint de referencia y tablas Engram en las capas 1 y 14, que esta cuantizacion deja fuera y lee de los shards originales 47 y 48.

La innovacion de este pack es el reparto de bits. Para cada experto `e` de la capa `l` se calcula un peso de error igual al peso de la capa multiplicado por la cuota del experto en la potencia de salida enrutada en posiciones de decodificacion (`P_e`), y se estima el coste en bytes que un paso de decodificacion lee, proporcional a su frecuencia de activacion. Un solver elige un par (up, down) de la rejilla (up ≥ 2,5; down ≥ 3) con un presupuesto fijo de bytes de decodificacion y reparte el resto de forma voraz. Los anchos resultantes: 13.269 expertos up a 2,5 bits, 1.343 a 3, 517 a 3,5 y 231 a 4 (media 2,600); en down, 12.371 a 3 bits, 1.827 a 3,5 y 1.162 a 4 (media 3,135). La media global almacenada es 2,778 bits y la ponderada por decodificacion 2,861 bits; por capa, la ponderada por decodificacion oscila entre 2,67 y 3,29 bits. Todo el detalle por capa esta en `config.json` (`quantization_config.widths`) y en `quantization_report.json`.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni proceso de RLHF/DPO: esta ficha describe una cuantizacion de un checkpoint ya entrenado.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo de pensamiento: la evaluacion del pack distingue tokens de "thinking" (263.911 tokens) de respuestas finales (50.662 tokens), lo que confirma que el modelo base produce cadenas de razonamiento internas; la model card menciona "thinking" sin detallar etiquetas.
- Codigo y matematicas: no hay benchmarks publicados en la informacion disponible que lo confirmen de forma especifica.
- Capacidades multimodales: el checkpoint base incluye una torre de vision que el pack conserva sin cuantizar; no se detalla que tareas de vision soporta.
- Function calling y agentes: no disponible (no se menciona soporte explicito en la informacion proporcionada).
- Idiomas: ingles, coreano y chino, segun los metadatos del repositorio.
- Prediccion multi-token: el drafter DSpark (`mtp.0`–`mtp.2`) se conserva cuantizado a 4 bits, lo que sugiere soporte de decodificacion especulativa en el runtime del modelo base.
- Compatibilidad de inferencia: los pesos estan en formato EXL3, pensado para exllamav3 (`LinearEXL3`, fp16 en pesos y activaciones, sumas en fp32, sin prefill INT8).

## Casos de uso

- Servicio de chat multi-turno en ingles, coreano y chino: el modelo conserva el comportamiento conversacional y el modo de razonamiento del checkpoint original, con una degradacion medida de KL 0,0218 sobre todos los tokens del asistente, adecuada para respuestas finales de calidad.
- Razonamiento con cadena de pensamiento en produccion: puede activarse el modo de pensamiento para tareas de analisis, con la advertencia de que la coincidencia de top token baja al 93,81 % en esos tokens frente al 97,31 % en respuestas finales.
- Despliegue en un unico nodo de GPU de gran memoria: al ocupar 203,2 GB el pack entra en configuraciones como 4xH100 80 GB o 2xB200, reduciendo el coste de memoria frente al checkpoint FP8/FP4 original.
- Inferencia de baja latencia en hardware de un solo chip: la model card reporta evaluacion en una GB10, lo que indica que el pack esta pensado para ejecutarse en GPUs compactas de gran capacidad de memoria, si bien no se aportan cifras de throughput.
- Evaluacion y benchmarking de tecnicas de cuantizacion: el repositorio incluye la herramienta `tools/kl/evalkl_dsv41.py` y los datos de KL por token, utiles como referencia reproducible para comparar packs EXL3 del mismo checkpoint.
- Fine-tuning o investigacion sobre el modelo base no aplicable directamente a este pack (el formato EXL3 no esta pensado para entrenamiento); en su lugar, uso como destino de servir con exllamav3 en pipelines de generacion.
- Procesamiento de documentos multimodales: la torre de vision se conserva sin cuantizar, por lo que el modelo puede recibir entradas de imagen si el runtime del modelo base las soporta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son las metricas de fidelidad de la cuantizacion frente al checkpoint original, medidas por el autor del pack con `tools/kl/evalkl_dsv41.py` sobre 66 prompts (333.615 tokens), vocabulario completo de 129.280 ids, teacher-forced y con TF32 desactivado:

| Tokens evaluados | Cantidad | KL (original vs pack) | Mismo top token |
|---|---:|---:|---:|
| Respuestas finales | 50.662 | 0,0143 | 97,31 % |
| Pensamiento | 263.911 | 0,0233 | 93,81 % |
| Todos los tokens del asistente | 314.807 | 0,0218 | 94,37 % |
| Todas las posiciones (prompt incluido) | 333.549 | 0,0336 | 93,75 % |

Comparativa con la herramienta y las filas comunes frente a Mia-AiLab EXL3 v3 2,9 bpw:

| Metrica | Este pack | Mia 2.9 bpw | Diferencia |
|---|---:|---:|---:|
| KL en respuestas finales | 0,0143 | 0,0181 | -21 % |
| KL en pensamiento | 0,0233 | 0,0292 | -20 % |
| KL en todos los tokens del asistente | 0,0218 | 0,0274 | -20 % |
| KL en todas las posiciones | 0,0336 | 0,0410 | -18 % |
| Mismo top token, respuestas finales | 97,31 % | 97,06 % | +0,25 puntos |
| Anchos de expertos / tamano del pack | 2,778 bits / 203,2 GB | 2,90 bits / 213 GB | -0,122 bits / -9,8 GB |

Colas de KL y PPL por token en el conjunto evaluado:

| Conjunto | Mediana, este pack / Mia | p99, este pack / Mia | Peor 1 %, este pack / Mia | PPL original / este pack / Mia |
|---|---|---|---:|---:|---:|
| Respuestas finales | 9,29e-07 / 1,14e-06 | 0,235 / 0,305 | 0,415 / 0,544 | 1,223 / 1,233 / 1,236 |
| Pensamiento | 6,68e-03 / 8,38e-03 | 0,220 / 0,280 | no disponible | no disponible |

Comprobaciones de referencia del original: NLL media menos entropia de +0,0120 ± 0,0026 nats y top-1 hit menos probabilidad top media de -0,29 puntos. Los datos de la tarjeta de Mia (KL 0,0101 y top-1 97,13 %) no son comparables al haberse obtenido con otra herramienta y otros datos.

## Requisitos de hardware

- El pack ocupa 203,2 GB en disco (repo de 204,8 GB) y el rango de bits de los expertos es 2,5–4 bits. No se ha publicado una cifra de VRAM concreta para inferencia.
- Advertencia: el tamano del repositorio no equivale a la VRAM necesaria; las tablas Engram se leen de los shards originales 47 y 48, lo que anade requisitos de almacenamiento y E/S durante la carga.
- La evaluacion del autor se realizo en una sola GB10, lo que indica que el objetivo es ejecucion en GPUs compactas de alta capacidad de memoria por chip. No se detallan otras GPU recomendadas.
- No cabida conocida en GPU consumer: no disponible. Con 203,2 GB de pesos, no cabe en GPUs consumer convencionales de 24 GB (como RTX 4090) sin paralelismo multi-GPU o particionado en host.
- Opciones de despliegue: el pack esta declarado como EXL3 y la medicion usa exllamav3 (`LinearEXL3`, fp16 en pesos y activaciones, sumas fp32, sin prefill INT8). No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros backends.
- Latencia y throughput: no disponible. Si se documenta el coste de decodificacion en terminos de memoria leida: con 6 de 384 expertos activos en cada una de 40 capas, un token decodificado lee 3,05 GB de pesos de expertos enrutados, frente a 2,96 GB si todos los expertos tuvieran el mismo ancho medio.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del pack | Anchura de expertos | KL respuestas finales | Mismo top token | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---|---|
| Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | Cuantizacion EXL3 de un MoE | 203,2 GB | 2,778 bits almacenados / 2,861 ponderados por decodificacion | 0,0143 | 97,31 % | MIT | Hugging Face, 405 descargas y 2 likes a fecha de la ficha |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | Cuantizacion EXL3 del mismo checkpoint | 213 GB | 2,90 bits uniformes capa a capa; atencion y experto compartido a 5 bits | 0,0181 | 97,06 % | no disponible en la informacion | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Checkpoint original en FP8/FP4 | no disponible | original | referencia | referencia | no disponible en la informacion | Hugging Face, revision `1589ebaa` |

No hay otras alternativas documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion y no un modelo nuevo: cualquier comportamiento del modelo base se conserva solo de forma aproximada. La divergencia medida incluye una KL de 0,0233 en tokens de pensamiento y un 6,19 % de desacuerdo en top token en esos tokens, mayor que en respuestas finales, por lo que las cadenas de razonamiento pueden desviarse mas del original.
- El repositorio no ofrece informacion sobre sesgos, alucinacion ni evaluaciones de seguridad del modelo base. Al ser un pack cuantizado, los sesgos del original se trasladan sin mitigacion anadida.
- El rango de idiomas declarado se limita a ingles, coreano y chino; no se garantiza comportamiento equivalente en castellano u otros idiomas.
- La longitud de contexto es no disponible; no debe asumirse a partir del modelo base sin confirmar su configuracion.
- Las tablas Engram de las capas 1 y 14 no estan incluidas: el pack requiere los shards 47 y 48 del repositorio original para funcionar. Si esos ficheros no estan accesibles, la inferencia puede fallar o quedar incompleta.
- La licencia declarada es MIT, pero se aconseja revisar tambien los terminos del checkpoint base y del runtime exllamav3 antes de uso comercial; la informacion disponible no detalla los de estos ultimos.
- El recuento de parametros del repositorio no esta verificado; no se deben estimar parametros activos ni VRAM a partir de el.
- Las metricas del autor (KL, top token, colas) proceden de 66 prompts, no cubren todas las tareas posibles y se limitan a una sola configuracion de evaluacion en GB10.
- No se han publicado benchmarks de capacidades (razonamiento, codigo, matematicas, vision), ni cifras de latencia o throughput, lo que dificulta la comparacion con despliegues alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision `1589ebaa`)
- Alternativa comparada: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw (revision `d6b31ba`)
- Herramienta de evaluacion de KL citada en la model card: `tools/kl/evalkl_dsv41.py` (sha256 `9d9fb157d4d1…`)
- Reporte de cuantizacion: `quantization_report.json` dentro del repositorio del modelo
