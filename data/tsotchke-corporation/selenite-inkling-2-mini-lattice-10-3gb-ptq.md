# Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-10.3GB-PTQ

## Resumen
Selenite-Inkling-2-Mini-Lattice-10.3GB-PTQ es una cuantización pura post-training (PTQ, cero tokens de QAT y cero actualizaciones de gradiente) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por Tsotchke Corporation. Empaqueta 26.388.646.440 parámetros en un repositorio autónomo de 10,32 GB, lo que supone un 80,5 % (5,12×) menos que la referencia BF16 uniforme (52,777 GB) y un 47,2 % (1,89×) menos que el archivo mixto NVFP4/MXFP8 upstream (19,526 GB).

El modelo mantiene intactos los 422 tensores del codificador de visión y los 3.072 expertos MoE, y emplea una representación propietaria denominada TCVQ-256 (256 estados por bloque, tipo GGML_TYPE_GEOREFINE_TCVQ256) documentada en la familia de repositorios Lattice. Con cero entrenamiento posterior, alcanza una divergencia KL de 0,015763 respecto a BF16 en el conjunto raw_64k (96,033 % de coincidencia Top-1) y un 88,41 % en HumanEval frente al 89,02 % de BF16.

Su relevancia radica en que ofrece la mayor fidelidad multimodal dentro del segmento zero-QAT de la familia (10,32 GB), sirviendo como base limpia para trabajos posteriores de QAT y permitiendo ejecutar el modelo completo (texto + visión) en GPUs de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture of Experts (Inkling2Loop) y torre de visión; cuantización TCVQ-256 |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (la evaluación raw_64k y el ejemplo de ejecución usan hasta 64k y 4k; el resto no se concreta) |
| Tipos de cuantizacion | PTQ puro con TCVQ-256 (GGML_TYPE_GEOREFINE_TCVQ256), 0 tokens de QAT |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para transformers (código remoto, modeling_selenite_inkling2.py); variante GGUF en repo hermano (mmproj en q6) |

## Arquitectura y entrenamiento
El modelo es una cuantización del checkpoint thinkingmachines/Inkling-2-Mini (commit fcd43a4241eb71e9f56f5f4d4bb125438cc613d9). La arquitectura subyacente es un Mixture of Experts con 3.072 expertos y una torre de visión de 422 tensores; el identificador de arquitectura de Hugging Face es inkling2_loop y el pipeline es image-text-to-text. El modelo base upstream se distribuye originalmente en precisión mixta NVFP4/MXFP8 (19,526 GB de archivo de modelo, 26.388.646.440 parámetros) y se evalúa cargado en BF16 como referencia.

La compresión aplicada es puramente post-training: no hay tokens de QAT ni actualizaciones de gradiente, y las métricas se miden contra el profesor BF16. El repositorio detalla artefactos de 10,32 GB con un KL de 0,015763 y Top-1 del 96,033 % en raw_64k, y PPL de 8,965 frente a 8,628 del profesor en replies_64k (+3,9 %). La familia incluye variantes con QAT (14,99M tokens) y un build GGUF con el mismo esquema TCVQ256 para ejecución nativa en C++, CUDA y Metal mediante georefine-llamacpp.

## Capacidades
- Generación de texto y razonamiento conversacional (pipeline conversational).
- Comprensión de imágenes: pipeline image-text-to-text con plantilla de chat multimodal tipo jinja.
- Capacidad de código: 88,41 % (145/164) en HumanEval en la versión PTQ.
- Capacidad matemática: el ejemplo de la model card evalúa 17 × 23, pero no se publican benchmarks de matemáticas.
- Razonamiento multivuelta con ventana de contexto de 64k tokens (según la evaluación raw_64k).
- Cuantización PTQ utilizable como base limpia para QAT posterior.
- Multilingüe: limitado al inglés según el campo language.
- No se documentan tool calling, function calling ni modo de razonamiento explícito con etiquetas think.

## Casos de uso
- Inferencia multimodal en GPU de consumo: con 13,5 GB medidos en la ruta AutoModelForImageTextToText, cabe en una GPU de 16 GB y permite descripción de imágenes, VQA y OCR ligero en estaciones de trabajo sin hardware de centro de datos.
- Atención al cliente con imágenes adjuntas: el modelo puede analizar capturas de pantalla o tickets y responder en inglés manteniendo contexto largo gracias a las pruebas a 64k tokens.
- Generación asistida de código en pipelines de desarrollo: con un 88,41 % en HumanEval, es viable como asistente de autocompletado o revisión de código en herramientas locales.
- Despliegue nativo en C++/CUDA/Metal con georefine-llamacpp: el build GGUF hermano permite ejecutar texto (11,21 GiB pico) o texto + visión con mmproj (12,20 GiB pico) en entornos sin PyTorch.
- Prototipado de investigación en cuantización: al ser zero-QAT y estar calibrado sobre el profesor BF16, sirve como línea base reproducible para comparar técnicas de QAT con 14,99M tokens u otras estrategias.
- Evaluación de fidelidad y benchmarking: el repositorio publica métricas de KL, Top-1 y PPL que permiten validar infraestructura de inferencia antes de producción en inglés.

## Benchmarks y rendimiento

| Benchmark | PTQ (este repo) | BF16 / profesor | Notas |
|---|---:|---:|---|
| raw_64k KL | 0,015763 | 0 (referencia) | Top-1 96,033 % vs. BF16 |
| replies_64k PPL | 8,965 | 8,628 | +3,9 % respecto al profesor |
| HumanEval | 88,41 % (145/164, p=1,0) | 89,02 % | Diferencia de 0,61 puntos |

| Variante de la familia | Tamaño | QAT | raw_64k KL (Top-1) | replies_64k PPL |
|---|---:|---:|---:|---:|
| Lattice | 9,41 GB | 14,99M | 0,019364 (95,67 %) | 7,222 |
| Lattice-PTQ | 9,42 GB | 0 | 0,022121 (95,32 %) | 9,026 |
| Lattice-10.3GB | 10,30 GB | 14,99M | 0,014509 (96,22 %) | 7,801 |
| Lattice-10.3GB-PTQ (este) | 10,32 GB | 0 | 0,015763 (96,03 %) | 8,965 |

No se han publicado resultados de MMLU ni GSM8K en la información disponible.

## Requisitos de hardware
- Memoria en transformers (AutoModelForImageTextToText, VLM completo): ~13,5 GB; GPU recomendada de 16 GB o superior.
- Memoria en transformers (AutoModelForCausalLM, solo texto): ~12,9 GB; omite los 422 tensores de visión; GPU de 16 GB o superior.
- georefine-llamacpp con GGUF de texto (-ngl 99 -c 4096): 11,21 GiB (11.479 MiB) pico medido con nvidia-smi; GPU de 12 GB o superior.
- georefine-llamacpp con GGUF + mmproj (VLM): 12,20 GiB (12.497 MiB) pico; GPU de 16 GB o superior.
- Cabe en GPU de consumo de 16 GB (RTX 4080, RTX 4090) en cualquiera de las rutas; en 12 GB solo con la ruta nativa GGUF de texto.
- Despliegue: transformers 5.28.0.dev0 o superior con soporte Inkling2Loop, código remoto y jinja2 >= 3.1.6; georefine-llamacpp (C++/CUDA/Metal) para GGUF.
- Latencia y throughput no se publican; el arranque exige al menos 12 GB de VRAM según la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Benchmark principal | Licencia | Tamaño |
|---|---:|---|---|---|---|---|
| Selenite-Inkling-2-Mini-Lattice-10.3GB-PTQ (este) | 26,38B | PTQ TCVQ-256 | hasta 64k en evaluación | KL 0,015763; HumanEval 88,41 % | Apache 2.0 | 10,32 GB |
| Selenite-Inkling-2-Mini-Lattice (QAT) | 26,38B | QAT | no disponible | KL 0,019364; PPL 7,222 | no disponible en la info | 9,41 GB |
| Inkling-2-Mini (upstream NVFP4/MXFP8) | 26,39B | NVFP4/MXFP8 | no disponible | referencia BF16 | no disponible en la info | 19,526 GB |
| Selenite-Inkling-2-Mini-Lattice-GGUF | misma base | GGUF TCVQ256 | no disponible | bit-exact TCVQ256 | no disponible en la info | 4 GGUF + mmproj |

## Limitaciones y advertencias
- El modelo es solo en inglés; no se garantiza rendimiento en castellano u otros idiomas.
- La cuantización PTQ introduce pérdida medible: KL 0,015763 y degradación de PPL del 3,9 % en replies_64k respecto al profesor BF16.
- El repositorio es muy reciente (creado y actualizado el 1 de enero de 2027), con 0 descargas y 0 likes; no hay validación comunitaria independiente.
- Requiere código remoto (trust_remote_code) con modeling_selenite_inkling2.py, lo que implica ejecutar código no auditado por defecto.
- La tokenización estratégica TCVQ-256 es propietaria y depende de georefine-llamacpp para la ruta nativa; el formato no es estándar y reduce la portabilidad.
- Riesgo de alucinación esperable en un modelo de 26B con 3.072 expertos; no se publican evaluaciones de seguridad ni de sesgo.
- Aunque la licencia es Apache 2.0, el modelo base está limitado al inglés y procede de un checkpoint upstream cuya licencia no figura explícitamente en la información disponible; conviene revisar las condiciones del base_model.
- Cargar el modelo con transformers dequantiza al vuelo, por lo que la VRAM real (13,5 GB) supera ampliamente el tamaño del repo (10,32 GB).

## Enlaces
- Repositorio: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-10.3GB-PTQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante QAT: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice
- Variante PTQ 9,42 GB: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-PTQ
- Variante QAT 10,3 GB: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-10.3GB
- Variante GGUF: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-GGUF
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
