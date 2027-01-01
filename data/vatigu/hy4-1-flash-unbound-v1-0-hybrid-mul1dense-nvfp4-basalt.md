# Vatigu/Hy4.1-flash-Unbound-v1.0-HYBRID-MUL1dense-NVFP4-Basalt

## Resumen

Hy4.1-flash-Unbound-v1.0-HYBRID-MUL1dense-NVFP4-Basalt es un empaquetado cuantizado en un unico fichero `.basalt` del modelo `nokeepai/Hy4.1-flash-Unbound-v1.0`, una version abliterada y sin censura del `tencent/Hy4.1-flash` de Tencent. Lo publica el usuario Vatigu y esta pensado para el motor de inferencia basalt. No se trata de una nueva abliteracion ni de un entrenamiento: es un repack que combina expertos enrutados en NVFP4 con 430 tensores densos en EXL3 mul1 de 8 bits por peso (tipo 240) e incluye un borrador especulativo DFly2.1.

El modelo original es un MoE multimodal con 220B parametros totales, 11,3B activos, un modulo Engram de 63,5B parametros y vision SigLIP2. El pack ocupa 158.429.524.937 bytes (147,55 GiB) y necesita un commit concreto del motor basalt (`e0ddfca7e`) para cargarse. Su interes practico es que permite ejecutar en una unica GPU profesional un modelo de 220B con prefill alto (6608 t/s a 128k con KV en fp8) y unos 85,1 GiB de huella cargada en VRAM.

La relevancia inmediata es doble: por un lado demuestra una tecnica de cuantizacion hibrida (expertos NVFP4 nativos junto a densos EXL3 8bpw) que conserve paridad numerica verificada frente al BF16 (NMSE medio 3,25e-5, coseno >= 0,999981); por otro, su licencia `tencent-hy-license` y su caracter abliterado/uncensored condicionan por completo su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (hybrid) con vision SigLIP2, modulo Engram y borrador especulativo DFly2.1 |
| Parametros totales | 220B (modelo base); el pack ocupa 147,55 GiB en disco |
| Parametros activos | 11,3B (MoE) |
| Longitud de contexto | Hasta 128k evaluado en prefill; pooling KV mencionado de 4M tokens en la configuracion del motor |
| Tipos de cuantizacion | Expertos enrutados NVFP4 (tipo 40, layout v6, 41 capas x 512 expertos); 430 tensores densos en EXL3 mul1 8bpw (tipo 240); densos GGUF en Q8_0; Engram en F8_E4M3 nativo; `lm_head` en BF16 convertido a Q8_0 al cargar |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | `tencent-hy-license` (licencia `other`) |
| Formato de pesos | Unico fichero `.basalt` (16 secciones); libreria `basalt` |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` es un transformer MoE con 220B parametros totales y 11,3B activos, al que nokeep labs aplico abliteracion sobre la version BF16. Segun la model card, la arquitectura combina 41 capas de expertos enrutados (512 expertos por capa), un modulo Engram de 63,5B parametros almacenado en F8_E4M3, un proyector de vision SigLIP2 (seccion mmproj de 1.044.398.368 bytes) y un borrador especulativo DFly2.1 (1.704.241.544 bytes) para decodificacion especulativa.

Este repositorio no reentrena nada: parte del BF16 de `nokeepai/Hy4.1-flash-Unbound-v1.0`, lo convierte a GGUF con llama.cpp (`3a4d30417`), genera un pack NVFP4 stock con `basalt convert.py --nvfp4` (2093,8 s), convierte los densos con exllamav3 1.7.5 a un checkpoint EXL3 de 8bpw y ensambla un pack hibrido reemplazando los bytes Q8_0 de 430 tensores densos por blobs EXL3 mul1 (5.901.312.000 bytes descartados del GGUF reconstruido). La verificacion (`verify_hybrid_v2.json`) confirma que 12 secciones son identicas al pack NVFP4 stock, 826 entradas GGUF identicas y 430/430 blobs con sha igual al checkpoint; la paridad de kernel dense_mul1 decode arroja rel_rms 2,2-2,5e-7. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento con modo thinking (etiquetas think), codigo y matematicas.
- Capacidades multimodales de imagen a texto (`pipeline_tag: image-text-to-text`) con vision SigLIP2.
- Soporte de tool calling / function calling y razonamiento multi-paso orientado a agentes.
- Escritura creativa, roleplay y conversacion multi-turno.
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa mediante el borrador DFly2.1 incluido en el pack.
- Modelo abliterado y explicitamente sin censura (`uncensored`, `abliterated`, `nsfw`), lo que en la practica implica ausencia de filtros de rechazo en la salida.

## Casos de uso

- Evaluacion de cuantizaciones: comparar el rendimiento de prefill y calidad del hibrido NVFP4/EXL3 frente al BF16 o al pack FULL-MUL1 hermano (HumanEval-164 de 97,0% frente a sin medir) antes de fijar una cuantizacion para produccion.
- Inferencia multimodal en una sola GPU profesional: con 85,1 GiB de huella cargada cabe en una RTX PRO 6000 Blackwell y permite servir tareas de imagen a texto y texto sin sharding multinodo.
- Investigacion sobre abliteracion y seguridad: medir el efecto de la abliteracion de nokeep labs sobre tasas de rechazo, sesgo y calidad, usando el par BF16/pack como linea base.
- Generacion de codigo asistida con contexto largo: el modelo mantiene 6608 t/s de prefill a 128k con KV en fp8, lo que sirve para tareas sobre repositorios extensos con tool calling.
- Roleplay y escritura creativa sin filtros: escenario para el que el modelo base abliterado esta explicitamente etiquetado (`creative-writing`, `roleplay`, `not-for-all-audiences`).
- Prototipado de agentes multi-paso: validar pipelines de function calling y razonamiento extendido en entornos controlados (laboratorio, entornos air-gapped) donde no aplique la licencia restrictiva.
- Benchmark interno de motores de inferencia: el pack exige un commit concreto de basalt y sirve para validar kernels NVFP4, EXL3 mul1 y la ruta del drafter DFly2.1.

## Benchmarks y rendimiento

| Metrica | HYBRID-MUL1dense-NVFP4 (este pack) | FULLMUL1-8bpw-dense-EXL3-3.5bpw |
|---|---|---|
| HumanEval-164 | 159/164 = 97,0% | no ejecutado |
| Prefill 8k | 4800 t/s | 4356 t/s |
| Prefill 32k | 6729 t/s | 5245 t/s |
| Prefill 128k | 6608 t/s | 5188 t/s |
| Huella cargada | 85,1 GiB (84,7 CUDA + 0,4 RAM) | 68,16 GiB (67,8 CUDA + 0,4 RAM) |
| Tamano del pack | 147,55 GiB | 130,61 GiB |
| KV | fp8 o nvfp4 segun config; 4M tokens: 32,36 GiB fp8 vs 21,62 GiB nvfp4 | misma config KV |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, MMMU, etc.) en la informacion disponible. La unica cifra de calidad numerica documentada es NMSE medio 3,25e-5 y maximo 3,77e-5 frente al BF16 (coseno >= 0,999981) en 13 tensores muestreados. Las mediciones de prefill se hicieron en una RTX PRO 6000 Blackwell.

## Requisitos de hardware

- VRAM estimada: 85,1 GiB de huella cargada (84,7 GiB en GPU + 0,4 GiB en RAM) con la configuracion medida; sin contar el pool KV, que a 4M tokens anade 21,62 GiB en nvfp4 o 32,36 GiB en fp8.
- GPU recomendadas: RTX PRO 6000 Blackwell (es la placa medida). Los 84,7 GiB descartan GPU de 80 GiB (A100 80GB, H100 80GB, MI300X de 192 GB seria viable) salvo reduccion de la huella o uso del pack hermano de 68,16 GiB.
- No cabe en GPU de consumo (RTX 4090 de 24 GiB, RTX 5090 de 32 GiB). El pack hermano FULL-MUL1 tampoco.
- Despliegue: exclusivamente motor `basalt` en el commit `e0ddfca7e`; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI sobre el fichero `.basalt`. Existe un GGUF reconstruido embebido en el pack (2.101.936.128 bytes) generado con llama.cpp `3a4d30417`, pero su uso independiente no esta documentado.
- Latencia y throughput: prefill de 4800 / 6729 / 6608 t/s a 8k / 32k / 128k con KV en fp8. No se han publicado cifras de decodificacion.
- Nota: el repositorio pesa 158,4 GB, por lo que se necesita un disco con ese margen y memoria de sistema suficiente para la carga de las secciones en `cuda0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Unbound HYBRID-NVFP4 (este repo) | 220B / 11,3B activos | hasta 128k evaluado | HumanEval 97,0%; prefill 6608 t/s a 128k | tencent-hy-license | `.basalt` unico, motor basalt commit `e0ddfca7e` |
| Hy4.1-flash-Unbound FULLMUL1-8bpw-EXL3-3.5bpw | 220B / 11,3B activos | hasta 128k evaluado | HumanEval no ejecutado; prefill 5188 t/s a 128k | tencent-hy-license | `.basalt` unico, 130,61 GiB, motor `e0ddfca7e` + `fe59c4431` |
| nokeepai/Hy4.1-flash-Unbound-v1.0 (BF16) | 220B / 11,3B activos | no disponible | no disponible | tencent-hy-license | safetensors BF16 en HF; referencia de calidad |
| tencent/Hy4.1-flash (original) | 220B / 11,3B activos | no disponible | no disponible | tencent-hy-license | pesos originales de Tencent; sin abliterar |

Las dos alternativas internas muestran el compromiso claro: NVFP4 gana en prefill (entre un 10% y un 28% segun la longitud) a cambio de unos 17 GiB mas de VRAM y 16,94 GiB mas de fichero; EXL3 3,5bpw minimiza huella. No se dispone de datos para comparar con otros MoE de 200B+ como alternativas publicas, por lo que esa comparacion queda como no disponible.

## Limitaciones y advertencias

- Sesgos y alineacion: el modelo esta abliterado y etiquetado como `uncensored` y `nsfw`; no incorpora filtros de rechazo, por lo que puede generar contenido danino o inapropiado sin restricciones. Su uso en producto orientado al publico exige capas propias de moderacion.
- Alucinacion: no hay evaluaciones de veracidad publicadas; un MoE grande con modo reasoning puede producir razonamientos plausibles pero incorrectos, especialmente en contextos de 128k.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta verificado ni medido.
- Licencia: `tencent-hy-license`, con condiciones propias que deben revisarse antes de cualquier uso comercial o redistribucion; la cadena de derivados (Tencent -> nokeep labs -> Vatigu) anade obligaciones de atribucion.
- Acoplamiento al motor: el fichero `.basalt` solo funciona con basalt en el commit `e0ddfca7e`; un cambio de motor o de version puede romper la carga. El `lm_head` permanece en BF16 porque un head mul1 exigiria cambios en el motor y en el drafter.
- Reproducibilidad: los scripts de construccion (`extract_dense_exl3.py`, `build_hybrid_hy4flash.py`, `verify_hybrid_hy4flash.py`) residen en la maquina del autor y no se distribuyen en el repositorio.
- Trazabilidad: el pack afirma verificar 430/430 blobs frente al checkpoint EXL3, pero el checkpoint original no esta publicado; la verificacion depende de una copia local del autor.
- Adopcion: 88 descargas y 1 like en el momento de redactar esta ficha, sin revisores independientes.
- No es una nueva abliteracion: cualquier reclamacion sobre el comportamiento del modelo debe referirse al base de nokeep labs, no a este repack.

## Enlaces

- Repositorio principal: https://huggingface.co/Vatigu/Hy4.1-flash-Unbound-v1.0-HYBRID-MUL1dense-NVFP4-Basalt
- Repo hermano: https://huggingface.co/Vatigu/Hy4.1-flash-Unbound-v1.0-FULLMUL1-8bpw-dense-EXL3-3.5bpw-DFly2.1-Basalt
- Modelo base (BF16 abliterado): https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Modelo raiz original: `tencent/Hy4.1-flash`
- Autor de la abliteracion: https://nokeep.ai
- Herramientas de construccion referenciadas (no publicadas en el repo): exllamav3 1.7.5, llama.cpp `3a4d30417`, motor basalt commit `e0ddfca7e`
- Verificacion incluida en el repo: `verify_hybrid_v2.json`
