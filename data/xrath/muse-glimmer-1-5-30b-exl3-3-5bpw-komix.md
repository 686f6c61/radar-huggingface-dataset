# xrath/Muse-Glimmer-1.5-30B-EXL3-3.5bpw-KoMix

## Resumen

Muse-Glimmer-1.5-30B-EXL3-3.5bpw-KoMix es una cuantizacion EXL3 (ExLlamaV3) de 3,5 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario xrath. El objetivo no es otro que reducir el peso del modelo a unos 11,29 GiB de pesos cargados en VRAM manteniendo la calidad del original en BF16, con especial atencion al coreano: el calibrado se ha hecho con un corpus mixto coreano-ingles (`cal_ko_mix`) y tecnicas YAQA de escalado de salida, en lugar de los corpus predominantemente anglosajones que degradan la morfologia y fonologia coreanas a baja precision.

El paquete incluye ademas una guarda opcional de 417 KB (`ko_guard/`) que suprime intrusiones de caracteres chinos simplificados y kana japones en respuestas en coreano, y un cargador automatico para TabbyAPI sin modificar el codigo fuente. El modelo base es un transformer multimodal image-text-to-text con atencion de ventana deslizante en 39 de sus 52 capas, lo que permite ventanas de contexto de hasta 128K tokens con solo 0,86 GiB de KV cache en Q8. La licencia es Apache 2.0 y los idiomas declarados son coreano e ingles.

Su relevancia practica es que demuestra que una cuantizacion de 3,5 bpw bien calibrada puede igualar estadisticamente (McNemar z = -0,73) a una cuantizacion QAT NVFP4 oficial en el benchmark coreano KoBALT-700, con un coste de VRAM apto para GPUs consumer de 16 GB y para DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), 52 capas, 39 con sliding window attention (window=2048), 13 capas de atencion completa con 2 KV heads y head_dim=128 |
| Parametros totales | 8.086.698.368 (segun metadatos del Hub; el nombre del modelo indica 30B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (KV Q8 ~0,86 GiB; KV FP16 ~1,63 GiB) |
| Tipos de cuantizacion | EXL3 3,5 bpw efectivos (3,4997 bpw), codebook `mul1`, `head_bits=6`, `vision_bits=6`, todos los tensores con K <= 6 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base, meta-models/Muse-Glimmer-1.5-30B, es un transformer multimodal de 52 capas con atencion hibrida: 39 capas emplean sliding window attention con ventana de 2048 tokens y solo 13 capas de atencion completa escalan con la longitud de contexto. Esto explica que una ventana de 128K consuma apenas 0,86 GiB de KV cache en Q8 (1,63 GiB en FP16). El pipeline declarado es image-text-to-text, por lo que el modelo acepta imagenes y texto como entrada y genera texto.

Esta version concreta no es un reentrenamiento, sino una cuantizacion EXL3 de 3,5 bpw efectivos. El proceso combina tres tecnicas: un conjunto de calibracion mixto de 320 filas por 2048 tokens (`cal_ko_mix`) que equilibra coreano e ingles; asignacion de bits guiada por sensibilidad con `sc_optimize.py` (`-ks 0.5`, que reduce un 22,3% la KLD predicha frente a la asignacion por extremos); y escalado de salida YAQA con Fisher bilateral (`--out_scales yaqa`). Ademas, se fija `-hb 6` en `lm_head` para que todos los tensores cuantizados queden con K <= 6, lo que alinea el modelo con la ruta rapida `int8_sq` GEMV de ExLlamaV3 en Blackwell (que se corta en K = 6) y evita una penalizacion de decodificacion de aproximadamente el 9% observada con cabezales de 8 bits, ahorrando 0,31 GiB de VRAM.

El paquete incluye una guarda coreana de 417 KB basada en Hidden-State Gated Rank-1 que actua sobre los estados ocultos para suprimir caracteres chinos simplificados y kana japoneses no solicitados en salidas en coreano, sin anadir latencia ni perturbar prompts en ingles, chino, japones o codigo. Tambien se ofrece un drafter EXL3 DFlash-2 complementario para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Comprension de imagenes (pipeline image-text-to-text).
- Razonamiento de multiples pasos y modo de esfuerzo configurable (`effort=high` en los benchmarks).
- Generacion de codigo y manejo de prompts tecnicos (la guarda no perturba prompts de codigo).
- Decodificacion especulativa mediante el drafter DFlash-2 complementario, con aceleracion de decodificacion de mas de 2x en modo usuario unico.
- Contexto largo de hasta 128K tokens con coste de KV reducido.
- Soporte de cuantizacion de la torre de vision a 6 bits (`vision_bits=6`).
- Compatibilidad con TabbyAPI mediante un cargador automatico (`sitecustomize.py`) sin modificar el codigo fuente.
- Guarda opcional de intrusion de CJK/kana en salidas coreanas con cero sobrecoste de latencia.

## Casos de uso

- Asistencia conversacional en coreano de baja latencia: el modelo cabe en 16 GB de VRAM (11,29 GiB de pesos) y la guarda elimina las intrusiones de hanzi o kana que aparecen en cuantizaciones estandar, lo que lo hace adecuado para chatbots de atencion al cliente en coreano.
- Procesamiento de documentos largos en coreano e ingles: con 128K de contexto y solo 0,86 GiB de KV en Q8, se pueden resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en entornos con GPU de 16 GB.
- Evaluacion linguistica y correccion morfologica en coreano: el calibrado especifico mejora la morfologia un 9,52%p frente a la cuantizacion estandar de 3,5 bpw, por lo que es util en herramientas de correccion o generacion de texto academico coreano.
- Despliegue en DGX Spark o estaciones con RTX 50xx: la alineacion con la ruta rapida `int8_sq` de Blackwell (K <= 6) evita la penalizacion de decodificacion del 9% y aprovecha el ahorro de 0,31 GiB.
- Servidor de inferencia con TabbyAPI: el cargador automatico via `PYTHONPATH` permite servir el modelo sin parchear el codigo de TabbyAPI, integrable en un stack de API compatible con OpenAI.
- Aceleracion de decodificacion en produccion: emparejado con el drafter DFlash-2 EXL3 (1,35-2,06 GiB adicionales), el consumo total queda en 13,5-14,2 GiB con mas de 2x de velocidad en decodificacion de usuario unico.
- Generacion de codigo y tareas tecnicas en ingles: la guarda no perturba prompts de codigo y la KLD en ingles se mantiene en 0,0187 con top-1 del 100%.

## Benchmarks y rendimiento

### Divergencia KL de logits frente a BF16 (meta-models/Muse-Glimmer-1.5-30B)

| Modelo | VRAM de pesos cargados | KO mean_KL | KO med_KL | KO p95_KL | KO top1 | EN mean_KL | EN top1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| EXL3 estandar 2,5 bpw | ~8,8 GiB | 0,1487 | 0,0807 | 0,5079 | 82,9% | 0,1007 | 89,2% |
| EXL3 estandar 3,0 bpw | ~9,8 GiB | 0,0607 | 0,0465 | no disponible | 87,8% | 0,0465 | 94,6% |
| EXL3 estandar 3,5 bpw | ~11,6 GiB | 0,0323 | 0,0196 | no disponible | 92,7% | 0,0198 | 100,0% |
| Esta 3,5 bpw KoMix+YAQA (-hb 6) | 11,29 GiB | 0,0161 (-50,2%) | 0,0115 | 0,0485 | 93,9% | 0,0187 | 100,0% |

### Precision linguistica coreana: KoBALT-700 (effort=high, T=1,0, top_p=0,95, top_k=64, max_tokens=65536)

| Modelo | Precision (700 items) | vs BF16 | vs NVFP4 QAT | trunc / no_ans | Mean Tok | L1 / L2 / L3 | Foneticas | Morfologia |
|---|---:|---:|---:|:---:|---:|:---:|---:|---:|
| BF16 original (+ CJK Guard) | 505/700 = 72,14% | — | +2,00%p | 1 / 3 | 8.603 | 96,7 / 83,6 / 48,7 | 40,32% | 52,38% |
| QAT NVFP4 oficial (+ CJK Guard) | 491/700 = 70,14% | -2,00%p | — | 1 / 3 | 8.096 | 93,4 / 84,1 / 45,6 | 40,32% | 45,24% |
| Esta 3,5 bpw KoMix+YAQA (+ CJK Guard) | 484/700 = 69,14% | -3,00%p | -1,00%p (z=-0,73) | 0 / 0 | 7.829 | 96,2 / 82,7 / 42,6 | 38,71% | 50,00% |
| EXL3 estandar 3,5 bpw (sin guarda) | 478/700 = 68,29% | -3,85%p | -1,85%p | 1 / no disponible | 7.324 | no disponible / no disponible / 42,0 | 38,71% | 40,48% |
| EXL3 2,7 bpw KoMix+YAQA (+ CJK Guard) | 471/700 = 67,29% | -4,86%p | -2,86%p | 3 / 7 | 8.056 | 94,0 / 80,5 / 41,3 | 25,81% | 45,24% |

La prueba de McNemar emparejada frente a NVFP4 QAT oficial da z = -0,73, sin diferencia estadisticamente significativa, con 11,29 GiB de pesos cargados. La morfologia coreana (50,00%) supera a la cuantizacion estandar de 3,5 bpw (40,48%) en +9,52%p y a NVFP4 QAT (45,24%) en +4,76%p. La fonetica (38,71%) recupera +12,90%p frente a 2,7 bpw y queda a un item de BF16.

### Auditoria de intrusion CJK/kana en coreano (56 prompts)

- Coreano casual/conversacional (`ko_casual`): 0/6 (0,0%).
- Todos los 56 prompts coreanos con la guarda activada: 0 intrusiones de chino simplificado o kana; 4/56 contienen unicamente terminos hanja tradicionales propios del dominio (medicina tradicional coreana e historia de Asia Oriental), frente a la cuantizacion estandar sin guarda que inyecta hanzi a mitad de palabra en prosa coreana general.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,29 GiB de pesos cargados; con drafter DFlash-2 EXL3 (1,35-2,06 GiB) y KV Q8 de 128K (~0,86 GiB) el total queda en 13,5-14,2 GiB.
- GPUs recomendadas: cualquier GPU con 16 GB o mas de VRAM; el autor destaca compatibilidad con DGX Spark y GPUs Blackwell (RTX 50xx, GB10, RTX PRO 6000), donde la ruta `int8_sq` GEMV de ExLlamaV3 aprovecha la restriccion K <= 6.
- Cabe en GPU consumer: si, en GPUs de 16 GB (por ejemplo RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB, RTX 5080 16 GB) y en GPUs de 24 GB con margen amplio.
- Opciones de despliegue: ExLlamaV3 (API Python), TabbyAPI (con cargador automatico via `sitecustomize.py`), y el drafter DFlash-2 EXL3 para decodificacion especulativa.
- Latencia y throughput: no se publican cifras absolutas; el autor indica mas de 2x de aceleracion en decodificacion de usuario unico con el drafter DFlash-2 y una penalizacion de aproximadamente el 9% en decodificacion en Blackwell si se usan cabezales de 8 bits en lugar de 6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento coreano (KoBALT-700) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta 3,5 bpw KoMix+YAQA (-hb 6) | 8,09B segun metadatos (nombre 30B) | 128K | 69,14% | Apache 2.0 | Hugging Face, EXL3 |
| EXL3 estandar 3,5 bpw del mismo base | idem | 128K | 68,29% (sin guarda) | Apache 2.0 | Hugging Face, EXL3 |
| QAT NVFP4 oficial del mismo base | idem | 128K | 70,14% | Apache 2.0 | Hugging Face, NVFP4 |
| BF16 original del mismo base | idem | 128K | 72,14% | Apache 2.0 | Hugging Face, BF16 |
| EXL3 2,7 bpw KoMix+YAQA | idem | 128K | 67,29% | Apache 2.0 | Hugging Face, EXL3 |

No se dispone de datos de modelos de otros autores en la informacion proporcionada para una comparativa cruzada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar calibrado principalmente para coreano e ingles, el comportamiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion: no se publican mediciones de alucinacion; como cualquier cuantizacion de 3,5 bpw, la divergencia KL frente a BF16 no es cero (mean_KL 0,0161 en coreano, 0,0187 en ingles).
- Limitaciones de contexto e idioma: solo se declaran coreano e ingles; la ventana de 128K depende de la configuracion de KV (Q8 ~0,86 GiB, FP16 ~1,63 GiB) y de que el backend soporte la atencion hibrida con sliding window.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantias; el modelo base tambien declara Apache 2.0.
- Caveats para produccion: la discrepancia entre el nombre del modelo (30B) y los parametros de metadatos del Hub (8.086.698.368) no se aclara en la informacion disponible y conviene verificarla antes de dimensionar infraestructura. La guarda coreana es opcional y debe activarse explicitamente (`ko_guard/`). El beneficio de la ruta rapida `int8_sq` de Blackwell depende de mantener K <= 6 en todos los tensores. El drafter DFlash-2 es un repositorio separado y anade entre 1,35 y 2,06 GiB de VRAM. El modelo tiene 7 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/xrath/Muse-Glimmer-1.5-30B-EXL3-3.5bpw-KoMix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter complementario DFlash-2 EXL3: https://huggingface.co/xrath/Muse-Glimmer-1.5-30B-assistant-EXL3
