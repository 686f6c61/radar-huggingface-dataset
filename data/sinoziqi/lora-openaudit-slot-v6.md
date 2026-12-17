# sinoziqi/lora-openaudit-slot-v6

## Resumen

`lora-openaudit-slot-v6` es un adaptador LoRA (rsLoRA) en formato MLX desarrollado por el usuario `sinoziqi` para el modelo base `mlx-community/gemma-4-26b-a4b-it-4bit`, una variante MoE de Gemma 4 con 26.000 millones de parametros totales y 4.000 millones activos, cuantizada a 4 bits. El adaptador ocupa unos 71 MB (74.393.164 bytes) y se especializa en la extraccion estructurada y literal de estadisticos, tamanos de muestra, tablas y metadatos de diseno experimental a partir de texto cientifico en ingles, Markdown y tablas LaTeX.

La propuesta tecnica es un diseno neuro-simbolico con separacion estricta de responsabilidades: el adaptador neural actua como un extractor neutral de JSON (sin autoridad de veredicto) y la verificacion numerica se delega a un kernel simbolico en Python puro llamado `truthlens-openaudit`, que aplica comprobaciones como GRIM, GRIMMER, `stat-verify`, `clinical-verify` o `contingency-2x2-verify` con precision arbitraria de 50 digitos. El adaptador cubre diez "tracks" de extraccion (estadisticos en prosa, tablas clinicas, leaderboards de benchmarks de IA, tablas SEM/CFA, ANCOVA, contexto de RNG, tablas multi-modelo, dispersion SEM vs SD, tablas CFA fusionadas y tablas de contingencia 2x2).

Es relevante para equipos que construyen pipelines de auditoria cientifica reproducible o verificacion de literatura: en lugar de confiar en que el LLM calcule o juzgue cifras, el modelo solo transcribe y estructura, y el codigo determinista valida. El autor publica ademas diagnosticos espectrales que justifican mantener dos adaptadores especialistas de 71 MB en paralelo (slot-v6 y table-v1) en lugar de fusionarlos en un unico adaptador de rango 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador MLX rsLoRA sobre Gemma-4-26B-A4B-it-4bit (base MoE transformer, 30 capas densas) |
| Parametros totales | 25.233,053 M en el modelo base; adaptador con 18,586 M entrenables (0,074%) |
| Parametros activos | 4B (modelo base MoE, segun model card) |
| Longitud de contexto | no disponible (la model card indica `max_seq_length = 2304` durante entrenamiento) |
| Tipos de cuantizacion | Base en 4 bits (MLX); adaptador en safetensors, cuantizable segun base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `adapters.safetensors` (MLX, 74.393.164 bytes, SHA-256 `84e976305963b7d7d44574014c504fa364b7362cf1cdf22389ffba07698eafc7`) |
| Rango LoRA | 16 (`alpha = 32.0`, escala efectiva 8.0) |
| Modulos objetivo | 205 modulos lineales LoRA / 410 tensores (`self_attn.{q,k,v,o}_proj`, `mlp.{gate,up,down}_proj`) |
| Libreria | MLX (Apple Silicon) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base Gemma 4 en configuracion MoE (26B totales, 4B activos) cuantizado a 4 bits para MLX. La adaptacion usa rsLoRA de rango 16 con `alpha = 32.0` y escala efectiva `alpha / sqrt(r) = 8.0`, aplicada a los 205 modulos lineales LoRA de las 30 capas densas del transformer: proyecciones de atencion (`q`, `k`, `v`, `o`) y de MLP (`gate`, `up`, `down`). Solo se entrenan 18,586 millones de parametros (0,074% del total), lo que da un artefacto final de unos 71 MB.

El entrenamiento reportado en la model card es corto: 224 iteraciones de micro-batch con `grad_accum = 4`, `lr = 2.0e-5`, `max_seq_length = 2304` y `mask_prompt = true`. La perdida de validacion baja de 1,330 a 0,004. No se detallan el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO; la model card solo menciona suites de evaluacion "descontaminadas" (0 leaks exactos, 0 leaks de 14-gramas).

La innovacion destacable no es la arquitectura del adaptador en si, sino el contrato neuro-simbolico: el adaptador no calcula estadisticos ni emite juicios normativos, solo extrae JSON literal; toda la verificacion la realiza el kernel `truthlens-openaudit` con aritmetica de 50 digitos. El autor tambien publica diagnosticos espectrales (coseno medio de delta de pesos 0,006906 entre los dos adaptadores; error de truncamiento Frobenius medio 32,93% al fusionar) que justifican el despliegue dual de especialistas en vez de un merge de rango 16.

## Capacidades

- Extraccion estructurada de estadisticos en prosa, OCR/PDF con ruido y LaTeX: tripletas t, F, chi-cuadrado, r, z, grados de libertad de Welch fraccionarios, p-valores en notacion cientifica, medias y desviaciones tipicas.
- Extraccion de tablas clinicas multi-fila con herencia de N por brazo, subgrupos k/n_sub e intervalos de confianza al 95%.
- Extraccion de leaderboards de benchmarks de IA con categorias anidadas y reconciliacion de macro-promedios.
- Extraccion de tablas SEM/CFA/PLS-SEM (cargas factoriales estandarizadas, CR, AVE) con rechazo de tablas de regresion, odds ratio o correlacion.
- Extraccion de estructura ANCOVA (grados de libertad ajustados por covariable), medidas repetidas y disenos crossover intrasujeto.
- Triaje de contexto RNG: deteccion factual de simulaciones Monte Carlo, jitter visual y semillas PRNG explicitas.
- Extraccion de tablas de regresion/ANOVA multi-modelo (Model 1/2/3) sin fuga entre columnas.
- Desambiguacion de dispersion Mean +/- SEM frente a Mean +/- SD a partir de cabeceras, leyendas y notas al pie.
- Extraccion de tablas CFA con celdas fusionadas (`\multirow`) y filas de resumen.
- Extraccion de tablas de contingencia 2x2 (conteos a, n1, c, n2, b, d), p-valores de Fisher/chi-cuadrado y odds ratios.
- Salida en JSON estricto y neutral, sin calculo de estadisticos ni juicios normativos.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Auditoria de articulos cientificos: el adaptador extrae en JSON los estadisticos reportados en la seccion de resultados y el kernel `truthlens-openaudit` aplica GRIM y GRIMMER para detectar inconsistencias numericas antes de publicacion o replicacion.
- Revision sistematica automatizada: extraccion masiva de tamanos de muestra, medias, SD y p-valores de cientos de PDFs para construir bases de datos de meta-analisis, manteniendo trazabilidad literal de cada cifra.
- Verificacion de ensayos clinicos: extraccion de tablas de lineas base y respondedores por brazo con herencia de N y subgrupos k/n, seguida de comprobaciones de coherencia de intervalos de confianza.
- Control de calidad de tablas SEM/CFA: comprobacion de que las cargas factoriales, CR y AVE reportados cumplen las relaciones algebraicas esperadas, rechazando tablas que no correspondan a modelos de medicion.
- Analisis de reproducibilidad en simulaciones: triaje automatico de si un estudio declara simulacion Monte Carlo, jitter visual y semilla PRNG, para evaluar reproducibilidad computacional.
- Auditoria de leaderboards de benchmarks de IA: extraccion de tablas anidadas y reconciliacion de promedios macro para detectar discrepancias entre categorias y totales.
- Extraccion de tablas de contingencia epidemiologicas: conversion de tablas 2x2 y odds ratios a JSON verificable para recalculo simbolico de Fisher y chi-cuadrado.
- Integracion en pipelines de revision editorial: uso como primer paso de un flujo de pre-chequeo estadistico en revistas o repositorios de preprints.

## Benchmarks y rendimiento

La model card menciona una evaluacion ciega independiente sobre `STAREXAM-PAPER2-120` (N = 120, suite adversarial balanceada 60/60, 57 corpus) y diagnosticos espectrales entre adaptadores, pero no reproduce las cifras de acierto por track en el texto disponible. Los unicos numeros concretos publicados son:

| Metrica | Valor |
|---|---|
| Coseno medio de delta de pesos (205 capas, slot-v6 vs table-v1) | 0,006906 (min -0,012425, max 0,268694) |
| Energia de merge SVD exacto de rango 16 | 88,42% medio (min 72,47%) |
| Error de truncamiento Frobenius relativo medio | 32,93% (max 52,47%) |
| Dilucion empirica Track 11 (merged-v1 vs dual) | 93,75% vs 100,0% (-6,25 pp) |
| Memoria unificada pico en despliegue dual | 14,411 GB |
| Perdida de validacion (entrenamiento) | 1,330 -> 0,004 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa unos 71 MB, pero requiere cargar el modelo base `Gemma-4-26B-A4B-it-4bit` en MLX.
- Memoria unificada pico reportada en despliegue dual (slot-v6 + table-v1): 14,411 GB, lo que encaja en equipos Apple Silicon con 16 GB o mas (M1/M2/M3/M4 Pro/Max/Ultra).
- Al ser MLX y estar orientado a Apple Silicon, el despliegue natural es en Mac con chip de la serie M; no se documenta soporte para CUDA, vLLM, TGI ni llama.cpp.
- No se proporcionan cifras de latencia ni throughput.
- El modelo base esta cuantizado a 4 bits, lo que reduce el requisito de memoria frente a una version en 16 bits.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros adaptadores de extraccion estadistica. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| lora-openaudit-slot-v6 | 18,586 M entrenables sobre base 26B-A4B | no disponible | MIT | MLX safetensors | Especialista en extraccion estadistica, requiere kernel simbolico externo |
| lora-openaudit-table-v1 | no disponible | no disponible | no disponible | MLX safetensors | Adaptador hermano para Track 11 (notas al pie de tabla), despliegue dual |
| Gemma-4-26B-A4B-it-4bit | 26B totales / 4B activos | no disponible | no disponible | MLX 4-bit | Modelo base generalista sin especializacion en extraccion |

No se conocen alternativas equivalentes de extraccion neuro-simbolica de estadisticos en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; textos en otros idiomas no estan cubiertos.
- El adaptador no calcula ni valida estadisticos: cualquier verificacion depende de ejecutar `truthlens-openaudit` aguas abajo. Sin ese kernel, la salida es solo una transcripcion estructurada.
- Entrenamiento muy corto (224 iteraciones), lo que puede limitar la generalizacion a dominios o formatos no vistos.
- Dependencia fuerte de MLX y Apple Silicon; no hay pesos en GGUF ni soporte documentado para CUDA/vLLM.
- La model card no reproduce los textos de evaluacion ni las cifras de acierto por track, por lo que el rendimiento real en holdout no es verificable desde la informacion publicada.
- Riesgo de alucinacion en la extraccion literal si el texto de entrada es ruidoso (OCR/PDF), aunque el diseno mitiga el riesgo de calculo erroneo al no permitir juicios numericos.
- Licencia MIT en el adaptador; la licencia del modelo base Gemma 4 debe verificarse por separado antes de uso comercial.
- El despliegue dual con `lora-openaudit-table-v1` requiere el Bridge `openaudit-local` v1.5.3 y enrutado lexico determinista; no es un unico artefacto autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/sinoziqi/lora-openaudit-slot-v6
- Adaptador hermano: https://huggingface.co/sinoziqi/lora-openaudit-table-v1
- Kernel de verificacion simbolica: https://github.com/Ziqi/truthlens-openaudit
- Modelo base: https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit
