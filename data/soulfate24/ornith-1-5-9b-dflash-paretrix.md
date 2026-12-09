# Soulfate24/Ornith-1.5-9B-DFlash-Paretrix

## Resumen

Ornith-1.5-9B-DFlash-Paretrix es una coleccion de cuantizaciones GGUF del modelo Ornith-1.5-9B, desarrollada por Soulfate24 mediante su suite de cuantizacion Paretrix. No se trata de un modelo nuevo, sino de una reempaquetadura optimizada del modelo base de ornith-ai orientada a inferencia local eficiente con llama.cpp, incluyendo modulos de decodificacion especulativa (DFlash draft) y una variante MTP (multi-token prediction) para acelerar la generacion.

El modelo base cuenta con 8.953.803.264 parametros (aproximadamente 9B) y una arquitectura transformer con capacidad de vision, segun las etiquetas del repositorio. La contribucion principal de este repositorio es la aplicacion de una metodologia de cuantizacion hibrida basada en Pareto: cada nivel (rung) se planifica midiendo el impacto de mover cada clase de tensor a distintos tipos de cuantizacion, con el objetivo de que no exista una mejor relacion tamano-calidad entre las opciones medidas.

El interes actual radica en que demuestra una practica cada vez mas extendida: la cuantizacion deja de ser un simple escalado de bits y pasa a ser un proceso empirico guiado por metricas (PPL, KLD, RMS delta-p, top-p agreement) que permite obtener modelos de 9B en menos de 5 GB con degradacion controlada, aptos para GPUs de consumo como la RTX 4060 de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Ornith-1.5-9B); cuantizacion GGUF con soporte de vision y decodificacion especulativa |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las pruebas usan prefijos de 16.000 tokens con `-c 16384`) |
| Tipos de cuantizacion | GGUF hibrida: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx y niveles Paretrix propios (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el repositorio tambien declara compatibilidad con transformers |
| Tamano del repositorio | 333,0 GB |
| Modelo base | ornith-ai/Ornith-1.5-9B y ornith-ai/Ornith-1.5-9B-DFlash |
| Descargas | 16.079 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Ornith-1.5-9B (composicion del dataset, numero de tokens de entrenamiento, uso de RLHF/DPO o innovaciones como atencion lineal). Lo que si se documenta es la capa de cuantizacion: la suite Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor de forma aislada a cada tipo de cuantizacion y mide el resultado contra los logits en BF16. Con esas mediciones, un problema de mochila exacto planifica cada nivel y un duelo en el regimen de veredicto (contexto 4096, multiplicado por ocho) decide si el plan sustituye al campeon. El repositorio declara 27 dominaciones estrictas de Pareto.

El ecosistema incluye dos mecanismos de aceleracion. Por un lado, el DFlash draft oficial cuantizado en Paretrix-Balanced (858 MiB), que se usa con `--spec-type draft-dflash --spec-draft-n-max 5`. Por otro, una variante MTP (multi-token prediction) que aprovecha la propia capa MTP del modelo: `mtp-lite32K-Paretrix-Balanced.gguf` recorta la cabeza de vocabulario a los 32.768 tokens mas frecuentes mediante una tabla `d2t`, reduciendo la lectura por paso de 248K filas a 32K. Esta variante requiere llama.cpp b13009 o superior (PR #29143) y funciona de forma autonoma, sin draft DFlash o DSpark simultaneo.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Vision: el repositorio incluye la etiqueta `vision`, lo que sugiere soporte de entrada de imagenes en el modelo base.
- Decodificacion especulativa mediante draft DFlash y mediante MTP, con aceleraciones medidas de hasta x2,60 y x2,15 respectivamente.
- Cuantizacion hibrida con niveles calibrados para distintos presupuestos de VRAM.
- Compatibilidad con llama.cpp y con la libreria transformers.
- Soporte de plantilla de chat (las pruebas aplican el chat template en cada sonda).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el nivel Nano-27pc (4.793 MiB) cabe en una RTX 4060 de 8 GB junto con el draft DFlash, permitiendo generar a 101 t/s con un factor x2,19 sobre la generacion sin draft. Es adecuado para prototipado y asistentes personales en escritorio.
- Despliegue en portatiles con VRAM limitada: el nivel Femto-21pc (3.804 MiB) o Pico-24pc (4.306 MiB) permiten ejecutar un modelo de 9B en GPUs de 6-8 GB, con degradacion de KLD asumible para tareas de resumen o clasificacion.
- Servicio de chat con contexto largo: la variante MTP con KV cache `q5_1` y draft cache `q8_0` maximiza la ventana de contexto disponible con velocidad igual o superior cuando el contexto esta muy cargado, util para atencion al cliente multi-turno.
- Aceleracion de pipelines de generacion en produccion: el uso de `--spec-type draft-mtp` con `mtp-lite32K` reduce el coste por token en servidores con llama.cpp, manteniendo el modelo objetivo en un nivel de calidad superior (Quality-36pc).
- Evaluacion comparativa de cuantizaciones: investigadores pueden reproducir las mediciones de PPL, KLD y top-p agreement para estudiar el compromiso tamano-calidad en modelos de 9B.
- Procesamiento de imagenes y texto combinados: si el modelo base conserva la capacidad de vision, puede emplearse en tareas de descripcion de imagenes o extraccion de informacion de documentos escaneados en entornos locales.
- Experimentacion con decodificacion especulativa: el repositorio sirve como referencia practica para medir el impacto de distintos drafts (DFlash frente a MTP) sobre el throughput en hardware modesto.

## Benchmarks y rendimiento

Los datos publicados corresponden a metricas de cuantizacion y velocidad, no a benchmarks de capacidad (MMLU, HumanEval, GSM8K no estan disponibles).

| Nivel | MiB | PPL | Delta PPL | KLD | RMS delta-p | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 9086 | 8,9612 | +0,0426 | 0,0109 | 2,77% | 97,8% |
| Fidelity-48pc | 8212 | 8,9772 | +0,0585 | 0,0115 | 2,67% | 97,4% |
| Precision-42pc | 7224 | 9,0196 | +0,1010 | 0,0151 | 3,23% | 96,4% |
| Q6_K-imx (stock) | 7018 | 8,6603 | -0,2584 | 0,0271 | 4,02% | 95,6% |
| Quality-36pc | 6255 | 8,8420 | -0,0766 | 0,0252 | 3,76% | 95,0% |
| Q5_K_M-imx (stock) | 6194 | 8,7361 | -0,1825 | 0,0308 | 4,00% | 94,7% |
| Compact-33pc | 5766 | 8,7798 | -0,1389 | 0,0348 | 4,85% | 93,5% |
| Mini-30pc | 5277 | 8,8869 | -0,0318 | 0,0464 | 5,45% | 92,1% |
| IQ4_XS-imx (stock) | 5016 | 9,2510 | +0,3324 | 0,0705 | 6,74% | 91,0% |
| Nano-27pc | 4793 | 8,9736 | +0,0549 | 0,0606 | 6,47% | 90,6% |
| Pico-24pc | 4306 | 8,6405 | -0,2782 | 0,1213 | 8,76% | 86,9% |
| IQ3_M-imx (stock) | 4262 | 8,9775 | +0,0588 | 0,1724 | 10,73% | 84,9% |
| Femto-21pc | 3804 | 9,1593 | +0,2406 | 0,1809 | 10,99% | 82,9% |

Rendimiento de decodificacion especulativa (RTX 4060 8 GB, prefijo de 16.000 tokens, `-c 16384`, chat template, `--spec-draft-n-max 5`, media de dos barridos):

| Objetivo | Draft | Modulo | KV | Velocidad |
|---|---|---|---:|---:|
| Nano-27pc | DFlash oficial | 858 MiB | q8_0 | 101,0 t/s (x2,19) |
| Nano-27pc | DFlash oficial | 858 MiB | q5_1 | 98,5 t/s (x2,60) |
| Quality-36pc | MTP fusionado (`mtp/`) | 171 MiB | q8_0 | 62,8 t/s (x1,70) |
| Quality-36pc | mtp-lite32K | 1072 MiB | q8_0 | 79,9 t/s (x2,15) |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3.804 MiB (Femto-21pc) y 9.086 MiB (Q8_0 stock) solo para los pesos. El draft DFlash anade 858 MiB; el MTP fusionado anade 171 MiB y el mtp-lite32K ocupa unos 280 MiB de VRAM (su embedding de 796 MiB permanece en memoria host).
- GPU recomendadas: RTX 4060 de 8 GB validada en las mediciones; para los niveles superiores (Q8_0, Fidelity-48pc) se requiere una GPU de 12-16 GB o superior, como RTX 4080, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, desde el nivel Femto-21pc hasta Nano-27pc en GPUs de 6-8 GB; los niveles Compact-33pc en adelante requieren 8 GB o mas.
- Opciones de despliegue: llama.cpp (build 13024 o superior; b13009+ para MTP), llama-server, y compatibilidad declarada con transformers. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: medidos en RTX 4060 8 GB con contexto de 16.000 tokens; 101,0 t/s con DFlash sobre Nano-27pc y 79,9 t/s con mtp-lite32K sobre Quality-36pc. No hay datos para otras GPUs.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidad que permitan una comparacion justa con otros modelos de 9B. La comparacion disponible es interna, entre niveles de cuantizacion del mismo modelo:

| Alternativa | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-9B (base, BF16) | 8,95B | no disponible | MIT | Hugging Face (ornith-ai) |
| Este repositorio (GGUF Paretrix) | 8,95B | no disponible | MIT | Hugging Face (Soulfate24) |
| Cuantizaciones GGUF estandar (Q4_K_M, Q5_K_M) | 8,95B | no disponible | MIT | Ecosistema llama.cpp |

Frente a las cuantizaciones estandar, los niveles Paretrix declaran dominar estrictamente a IQ4_XS-imx y ofrecer mejor KLD que IQ3_M-imx con mayor tamano. No se conocen modelos comparables de otros autores con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento del modelo base en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos de 9B; no se han publicado evaluaciones de factualidad.
- Los niveles de cuantizacion agresiva (Pico-24pc, Femto-21pc) presentan KLD de 0,1213 y 0,1809 y top-p agreement de 86,9% y 82,9%, lo que implica degradacion perceptible en la distribucion de salida.
- El nivel Nano-27pc, aunque marcado con estrella, muestra un RMS delta-p de 6,47% y un KLD de 0,0606, superior al de IQ4_XS-imx en KLD (0,0705) pero con peor RMS; conviene validar la calidad en la tarea concreta antes de adoptarlo.
- El modulo mtp-lite32K solo funciona en llama.cpp b13009 o superior; builds anteriores rechazan su cabeza de 32K.
- La variante MTP no debe combinarse con drafts DFlash o DSpark simultaneamente.
- El repositorio ocupa 333 GB, por lo que la descarga completa es inviable en muchos entornos; conviene descargar solo el archivo del nivel deseado.
- No se especifican los idiomas soportados; el rendimiento en castellano no esta verificado.
- Licencia MIT: permite uso comercial, pero el modelo base conserva su propia licencia (MIT segun el enlace de licencia del autor original), sin garantias explicitas.
- El modelo se publico con fecha de creacion 2026-10-08 y actualizacion 2026-12-08; verificar la vigencia de los builds de llama.cpp citados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Ornith-1.5-9B-DFlash-Paretrix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Draft DFlash: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
- Suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de llama.cpp para la cabeza de 32K (MTP): https://github.com/ggml-org/llama.cpp/pull/29143
- PR de llama.cpp #31372 (build 13024): https://github.com/ggml-org/llama.cpp/pull/31372
