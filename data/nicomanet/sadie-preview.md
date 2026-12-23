# nicomanet/sadie-preview

## Resumen

Sadie Preview es un ajuste fino (fine-tune) de `google/gemma-4-e4b-it` (revisión `4ecc2ba6`, licencia Apache 2.0) mantenido por NicomaNet Technologies. Su propósito es convertir informes largos de supervisión pública, políticas y documentación técnica en briefs ejecutivos breves (habitualmente entre 350 y 500 palabras) redactados en lenguaje llano para lectores senior. Se publica como research preview y está pensado para usarse junto al documento fuente, no como sustituto de este.

El modelo se distribuye en tres formatos: un checkpoint fusionado en `bfloat16` (raíz del repositorio, listo para `transformers` o `vLLM`), el adaptador QLoRA original de la época 2 en `adapter_epoch2/` y dos exportaciones GGUF (`f16` y `q4_k_m`, esta última de unos 5,3 GB) para `llama.cpp` y Ollama. El repositorio ocupa 36,3 GB en total y acumula 2.998 descargas y 2 likes en Hugging Face.

El modelo está marcado como archivado en diciembre de 2026: se conserva para no romper enlaces ni flujos de trabajo en portátiles y dispositivos edge, pero NicomaNet lo considera superado por `nicomanet/sadie`, construido sobre una base distinta (`meta-models/Muse-Glimmer-1.5-30B`). Las dos variantes no comparten pesos, tokenizador ni arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de `google/gemma-4-e4b-it` (revision `4ecc2ba6`), ajustada con LoRA sobre capas de atencion y MLP de lenguaje |
| Parametros totales | No disponible de forma verificada; el recuento de parametros del repo no esta verificado y no debe inferirse el tamano a partir de el |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | Entrenado hasta 131.072 tokens; evaluado con `max_model_len=40960` en vLLM 0.30.0 |
| Tipos de cuantizacion | `bfloat16` (checkpoint fusionado), `f16` GGUF, `q4_k_m` GGUF; adaptador entrenado con QLoRA NF4 de doble cuantizacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (raiz), adaptador LoRA (`adapter_epoch2/`), GGUF (`gguf/sadie-run1-f16.gguf`, `gguf/sadie-run1-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it` y se ajusta mediante Unsloth QLoRA con cuantizacion NF4 de doble cuantizacion y computo en `bfloat16`. El adaptador usa `r=16`, `alpha=32` y `dropout=0`, aplicado unicamente a las capas de atencion y MLP del modulo de lenguaje (258 modulos), con 34.881.536 parametros entrenables, el 0,58 % del modelo. Las capas de vision y audio no se modifican.

El corpus de entrenamiento consta de 908 briefs en lenguaje llano generados con Kimi K3.1 Pro y revisados estilisticamente (863 de entrenamiento y 45 de validacion, semilla de particion `20261128`), sin recorte ni descarte de muestras. La secuencia mas larga alcanza 109.090 tokens y la mediana es de 10.774 tokens. El entrenamiento usa perdida solo sobre el turno del asistente, `max_seq_length=131072`, tamano de lote efectivo 8 (`micro=1`, `grad_accum=8`), 2 epocas (216 pasos de optimizador), tasa de aprendizaje `1e-4` con decaimiento lineal a cero, 11 pasos de calentamiento, AdamW de 8 bits y `weight_decay=0.001`. La plantilla de chat es `gemma-4` con `enable_thinking=False`. La perdida de validacion cae de forma monotona desde `2.0263` antes del entrenamiento hasta `0.9196` en el paso 216.

El checkpoint resultante se identifica como `sadie-brief-e4b-20261128-e2`. El repositorio incluye un `MANIFEST.json` con tamanos exactos en bytes y sumas SHA-256 de cada artefacto, y el prompt de sistema `prompts/plain_language_brief_prompt_v7.txt` empleado en entrenamiento y evaluacion.

## Capacidades

- Generacion de texto en ingles orientada a resumenes ejecutivos y reformulacion en lenguaje llano.
- Sintesis de informes largos de supervision publica, politicas y documentacion tecnica en briefs de 350 a 500 palabras.
- Procesamiento de entradas muy largas: entrenado con secuencias de hasta 131.072 tokens, lo que permite trabajar con informes completos sin trocear.
- Capacidad multimodal heredada de la base: el pipeline declarado es `image-text-to-text`, aunque las capas de vision y audio no se ajustaron durante el entrenamiento.
- Modo conversacional con plantilla de chat `gemma-4`.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- No se documenta modo de razonamiento extendido; de hecho, la configuracion recomendada usa `enable_thinking=False`.

## Casos de uso

- Briefs ejecutivos de informes regulatorios: el modelo recibe el texto integro de un informe de la GAO o del CRS y devuelve un resumen de 350 a 500 palabras con los puntos principales, lo que resulta adecuado porque fue entrenado especificamente con ese formato y con secuencias de hasta 131.072 tokens.
- Primera pasada de revision documental en equipos juridicos o de cumplimiento: se usa junto al documento original para localizar rapidamente que hechos son relevantes y cuales quedan sin resolver, antes de que un analista humano verifique las cifras.
- Despliegue en portatiles y dispositivos edge: la exportacion `q4_k_m` de unos 5,3 GB permite ejecutar el modelo en local con `llama.cpp` u Ollama sin GPU de gran memoria, pensado para flujos de trabajo en portatil.
- Reproduccion de benchmarks de preview: el repositorio conserva pesos, adaptador, prompt v7 y manifiesto de checksums, lo que permite reproducir las evaluaciones publicadas de la version 0.1.
- Generacion de resumenes en pipelines de servidor con vLLM: el checkpoint fusionado en `bfloat16` se sirve con `max_model_len=40960` y `enforce_eager=True`, configuracion documentada por el autor.
- Analisis de documentacion tecnica extensa: la ventana de contexto de 131.072 tokens permite pasar manuales o informes completos sin dividirlos en fragmentos, manteniendo coherencia entre secciones.
- Prototipado de asistentes de lectura para lectores no tecnicos: el prompt v7 y la decodificacion determinista (`temperature=0.0`) ofrecen una linea base reproducible para experimentar con reformulacion en lenguaje llano.

## Benchmarks y rendimiento

Revision factual ciega sobre 20 informes retenidos de GAO/CRS (9 de diciembre de 2026), con auditoria oracional de las salidas de la pasada 1 (`temperature=0.0`, `enable_thinking=False`, prompt v7, informes fuente completos, 743 oraciones en 40 briefs emparejados):

| Metrica (20 pares de informes) | `sadie-preview` (Run 1) | `gemma-4-e4b-it` sin ajustar |
|---|---:|---:|
| Briefs con al menos 1 hecho alterado | 18 / 20 | 16 / 20 |
| Briefs con al menos 1 hecho inventado | 1 / 20 | 0 / 20 |
| Oraciones marcadas como alteradas | 53 | 37 |
| Oraciones marcadas como inventadas | 1 | 0 |

Evaluaciones automaticas provisionales anteriores:

| Benchmark | Resultado | Referencia |
|---|---|---|
| GovReport 20-report point sheet v1 (evaluador Opus 5.5, 60 briefs) | 43,17 % de media | 39,61 % en la base sin ajustar (+3,56 puntos); por debajo del umbral automatico de publicacion de 49,61 % |
| Executive brief 3-way benchmark (1 de diciembre de 2026, GGUF f16) | 78,00 | 67,83 en E2B sin ajustar y 67,67 en E2B ajustado |

Longitud media de los briefs en el punto de evaluacion de GovReport: 395,6 palabras (mediana 408).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repositorio no esta verificado y el autor advierte explicitamente de no inferir el tamano ni la VRAM a partir de el. Como referencia practica, la exportacion `q4_k_m` ocupa unos 5,3 GB en disco.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor documenta pruebas en servidor con `vLLM 0.30.0` en `bfloat16` y `enforce_eager=True`, pero no especifica el modelo de GPU.
- Ejecucion en GPU de consumo: no confirmada. La existencia de una exportacion `q4_k_m` de 5,3 GB y de un GGUF `f16` indica que el modelo esta pensado para pruebas locales y en CPU, pero no se detallan modelos de tarjeta concretos.
- Opciones de despliegue: `vLLM` (checkpoint fusionado en `bfloat16`), `transformers`, `llama.cpp` (GGUF `f16` y `q4_k_m`) y Ollama (etiqueta `ollama` en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| `nicomanet/sadie-preview` | `google/gemma-4-e4b-it` | 131.072 tokens de entrenamiento; 40.960 en evaluacion vLLM | Apache 2.0 | Archivado como preview | Checkpoint ligero para edge; 2.998 descargas |
| `nicomanet/sadie` | `meta-models/Muse-Glimmer-1.5-30B` | No disponible | Apache 2.0 | Activo, sustituye al preview | Mayor fidelidad en briefs regulatorios; pack de servidor Blackwell NVFP4 + DFlash-2 y pack GGUF local |
| `google/gemma-4-e4b-it` | Modelo base | No disponible | Apache 2.0 | Disponible | Sin ajuste; 39,61 % en GovReport point sheet v1 frente a 43,17 % del preview |

No se dispone de datos de benchmarks de `nicomanet/sadie` ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para dependencia factual sin supervision: el propio autor lo etiqueta como research preview y recomienda reabrir siempre el documento fuente antes de reenviar una cifra, citar una resolucion legal o actuar sobre una recomendacion.
- Los hechos alterados son frecuentes: en la revision ciega, 18 de 20 briefs contenian al menos un hecho alterado (53 oraciones marcadas), frente a 16 de 20 en la base sin ajustar. Los hechos inventados son raros (1 de 20 briefs, 1 oracion), pero existen.
- El modelo mejora la base en algunos benchmarks automaticos (43,17 % frente a 39,61 %) pero queda por debajo del umbral de publicacion de 49,61 % fijado por el autor.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El repositorio esta archivado y superado por `nicomanet/sadie`. No se deben mezclar pesos, tokenizadores ni configuraciones de servicio entre ambos: no comparten base ni arquitectura.
- Las capas de vision y audio no se ajustaron, por lo que su comportamiento multimodal no tiene garantias especificas del fine-tune.
- Aunque la licencia es Apache 2.0, el uso en produccion con fines regulatorios o legales exige verificacion humana de cada afirmacion.
- Requiere usar el prompt de sistema `plain_language_brief_prompt_v7.txt` y `enable_thinking=False` para reproducir el comportamiento evaluado; otras configuraciones pueden degradar la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nicomanet/sadie-preview
- Modelo base: `google/gemma-4-e4b-it` (revision `4ecc2ba6`)
- Modelo sucesor: `nicomanet/sadie` (base `meta-models/Muse-Glimmer-1.5-30B`)
