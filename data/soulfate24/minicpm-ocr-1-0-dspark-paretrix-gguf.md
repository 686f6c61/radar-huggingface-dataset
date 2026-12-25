# Soulfate24/MiniCPM-OCR-1.0-DSpark-Paretrix-GGUF

## Resumen

MiniCPM-OCR-1.0-DSpark-Paretrix-GGUF es una cuantizacion en formato GGUF del modelo de vision-lenguaje openbmb/MiniCPM-OCR-1.0, orientada al reconocimiento optico de caracteres, el analisis de documentos y la transcripcion de paginas. El repositorio lo mantiene el usuario Soulfate24 dentro de su suite Paretrix, un conjunto de herramientas de cuantizacion empíricas y basadas en activaciones para modelos GGUF, que en este caso se aplica tanto al modelo objetivo como al modulo de decodificacion especulativa DSpark.

El modelo resuelve dos tareas concretas sobre imagenes de documentos: reconocimiento de texto, tablas y formulas, y transcripcion de paginas completas. Se distribuye en varios niveles ("rungs") de compromiso entre tamano y fidelidad, desde Q8_0 (774 MiB) hasta Femto-21pc (323 MiB), de modo que el desarrollador elige el punto de la curva precision-tamano que le conviene segun su presupuesto de memoria y su tolerancia a degradacion.

Es relevante ahora porque combina una arquitectura multimodal pequena (752.167.744 parametros en los pesos completos segun los metadatos del Hub) con cuantizaciones que caben holgadamente en GPUs de consumo, junto a un borrador de decodificacion especulativa de 109 MiB que acelera la transcripcion hasta un factor x1.12 en KV q8_0 sobre una RTX 4060 de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje multimodal (imagen a texto); libreria minicpm-ocr; arquitectura interna (transformer, MoE, hibrida) no detallada en la informacion disponible |
| Parametros totales | 752.167.744 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita para el modelo base; las pruebas del borrador usan prefijo de 16.000 tokens y ventana `-c 16384`, y el borrador "lite32K" hace su readout sobre 32.768 tokens |
| Tipos de cuantizacion | GGUF-Q8_0 (stock), Fidelity-48pc, Precision-42pc, Q6_K-imx (stock), Q5_K_M-imx (stock), Quality-36pc, Compact-33pc, IQ4_XS-imx (stock), Mini-30pc, IQ3_M-imx (stock), Nano-27pc, Pico-24pc, Femto-21pc; borrador en Paretrix-Balanced y BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el borrador BF16 se incluye como `dspark-lite32K-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base es un sistema vision-lenguaje de openbmb para image-text-to-text con ~752 M de parametros en los pesos completos, especializado en OCR, analisis de documentos, reconocimiento de tablas y reconocimiento de formulas. La model card no describe la arquitectura interna (tipo de encoder visual, numero de capas, atencion, composicion del dataset). Los modelos base declarados son openbmb/MiniCPM-OCR-1.0 y openbmb/MiniCPM-OCR-1.0-DSpark, y la relacion es "quantized".

El valor tecnico diferencial esta en el proceso de cuantizacion. Paretrix es un planificador de cuantizacion empirical y activation-aware: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure), cada clase tensorial se mueve de forma aislada a cada tipo y se mide contra los logits de referencia BF16; despues un problema exacto de mochila ("knapsack") planifica cada nivel de la escalera a partir de esas mediciones, y un "duelo" en el regimen de veredicto (ctx 4096x3, build 12420) decide si el plan sustituye al campeon. La metrica de control es KLD, complementada con variacion de PPL, RMS de la diferencia de probabilidad y top-p.

El modulo DSpark es un borrador de decodificacion especulativa entrenado originalmente por openbmb para la tarea de transcripcion de paginas. Paretrix incluye ademas `dspark-lite32K`, un borrador "Lite" de 109 MiB podado y reentrenado por Soulfate24 con el script `16_dspark-generator.py` a partir del oficial, usando las respuestas del propio modelo a prompts de texto y un readout sobre los 32.768 tokens que escribe con mas frecuencia, con deslizamiento de ventana de 512 entradas por capa.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Analisis y reconstruccion de estructura de documentos (parsing).
- Reconocimiento de tablas.
- Reconocimiento de formulas matematicas.
- Transcripcion de paginas completas, tarea para la que openbmb entreno el borrador DSpark.
- Entrada multimodal imagen más texto y salida de texto (pipeline image-text-to-text).
- Uso conversacional (tag `conversational`, plantilla de chat aplicada en las pruebas).
- Decodificacion especulativa con borrador (`--spec-type draft-dspark` en llama-server).
- Capacidad de razonamiento, codigo, agentes o tool calling: no disponible en la informacion.
- Capacidad de audio o de thinking mode: no disponible en la informacion.

## Casos de uso

- Digitalizacion de archivo administrativo: extraccion de texto de expedientes escaneados en un pipeline por lotes con llama-server y el prompt de transcripcion. La cuantizacion Compact-33pc (487 MiB) o Mini-30pc (446 MiB) permite procesos afinados en una GPU de 8 GB con latencia baja y espacio para procesar miles de paginas.
- Facturas y albaranes: reconocimiento de tablas y formulas para extraer lineas, importes e impuestos por bloques, validando despues la consistencia aritmetica. El tag `table-recognition` cubre esta tarea y el modelo se comporta bien con paginas densas.
- Extraccion de notacion matematica: conversion de formulas impresas de articulos o apuntes a texto plano o LaTeX para su posterior alimentacion a motores de algebra. Conceptualizado como OCR con salida de texto, el tag `formula-recognition` indica que el modelo esta ajustado para esta tarea.
- Aceleracion de servidores de OCR en produccion: con `Quality-36pc` (528 MiB) y el borrador `dspark-lite32K` de 109 MiB se miden 248,6 t/s (x1.12 sobre el objetivo solo) a KV q8_0 sobre una RTX 4060 de 8 GB, con `--spec-draft-n-max 4`, para de-servir peticiones de transcripcion a bastante mayor cadencia.
- Ejecucion en portatil o estacion sin GPU dedicada: los niveles Mini (446 MiB) a Pico (364 MiB) y Femto (323 MiB) dejan el modelo en un tamano equivalente a un modelo de chat pequeno, lo que facilita usarlo en CPU con llama.cpp para digitalizar lotes de fotos y documentos en un entorno de escritorio. A cambio de un coste de calidad mayor (KLD de 0,05 a 0,31).
- Verificacion de OCR competitivo en un unico modelo: Quality-36pc (KLD 0,0178, top-p 92,5 por ciento) o Compact-33pc (KLD 0,0305, top-p 90,6 por ciento) se sientan en el limite de 0,045 KLD, lo que recomienda esos niveles como punto de partida para nuevas integraciones.
- Evaluacion de cuantizaciones para investigadores: el repositorio permite reproducir la curva PPL/KLD por tamano (de Q8_0 con KLD 0,0014 a Femto-21pc con 0,3136) y comparar el comportamiento de distintos tipos de cuantizacion en un mismo modelo multimodal.

## Benchmarks y rendimiento

Los datos publicados son de calidad de cuantizacion sobre BF16 de referencia y de velocidad del borrador especulativo, no de tareas estandar de OCR:

| Modelo | MiB | PPL | Delta PPL | KLD | RMS Delta p | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 774 | 15,3214 | +0,0821 | 0,0014 | 0,98% | 98,0% |
| Fidelity-48pc | 704 | 15,3345 | +0,0952 | 0,0027 | 1,36% | 97,4% |
| Precision-42pc | 611 | 15,3745 | +0,1351 | 0,0055 | 1,98% | 96,0% |
| Q6_K-imx (stock) | 600 | 15,3864 | +0,1471 | 0,0064 | 2,13% | 95,7% |
| Q5_K_M-imx (stock) | 554 | 15,5728 | +0,3335 | 0,0145 | 3,25% | 93,2% |
| Quality-36pc | 528 | 15,5348 | +0,2955 | 0,0178 | 3,58% | 92,5% |
| Compact-33pc | 487 | 15,5880 | +0,3487 | 0,0305 | 4,60% | 90,6% |
| IQ4_XS-imx (stock) | 486 | 15,5595 | +0,3202 | 0,0483 | 5,63% | 88,8% |
| Mini-30pc | 446 | 15,6881 | +0,4487 | 0,0528 | 5,90% | 87,5% |
| IQ3_M-imx (stock) | 438 | 16,3886 | +1,1493 | 0,1470 | 9,88% | 81,1% |
| Nano-27pc | 405 | 16,1149 | +0,8756 | 0,0883 | 7,83% | 84,0% |
| Pico-24pc | 364 | 17,2935 | +2,0541 | 0,1777 | 11,04% | 78,2% |
| Femto-21pc | 323 | 19,1170 | +3,8777 | 0,3136 | 14,60% | 70,6% |

Rules de recomendacion declaradas: nivel con estrella (recomendado) es, entre los que quedan por debajo de 0,045 KLD, el cuyo top-p queda mas cerca de 91,5 por ciento. Quality-36pc es el nivel marcado como recomendado e indicado con estrella en la model card.

Rendimiento de decodificacion especulativa medido sobre Quality-36pc, RTX 4060 de 8 GB, prefijo de 16.000 tokens (`-c 16384`), plantilla de chat en todas las pruebas:

| Objetivo (nivel recomendado) | Borrador | Modulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| MiniCPM-OCR-1.0 Quality-36pc | borrador oficial, entrenado para transcripcion de paginas | 206 MiB | 149,8 t/s, x0,70 | 131,1 t/s, x0,78 |
| MiniCPM-OCR-1.0 Quality-36pc | `dspark-lite32K`, oficial podado y reentrenado | 109 MiB | 237,4 t/s, x1,07 | 210,2 t/s, x1,23 |

Notas de esas mediciones: `--spec-draft-n-max 5` para el borrador oficial y `--spec-draft-n-max 4` para el Lite, que rinde mejor en ese punto (248,6 t/s, x1,12 en KV q8_0; 218,7 t/s, x1,28 en KV q5_1). El borrador oficial acepta el 7,7 por ciento de los tokens redactados en las pruebas de chat y ralentiza al modelo, por lo que solo se recomienda con peticiones de transcripcion. Una barrido por celda, comparando cada velocidad contra el objetivo solo al mismo tipo de KV, sobre el build 13415 (b13415 con los PR #31802 y #34380). No se han publicado resultados frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde los ~323 MiB del nivel Femto-21pc hasta los ~774 MiB del Q8_0 solo para pesos, mas la cache KV. Segun el borrador y la configuracion medida con 16.000 tokens de prefijo, la cache KV en q8_0 o q5_1 suma centenas de MiB, por lo que los niveles recomendados (Quality-36pc, Compact-33pc) caben sin problema en una GPU de 4-8 GB.
- GPU recomendadas: las pruebas oficiales se realizaron en una RTX 4060 de 8 GB, con 237,4-248,6 t/s. Los niveles Fidelity-48pc y Q8_0 se usarian en GPUs mas grandes, mientras que un modelo de 774 MiB tambien cabe en una RTX 4050 de 6 GB o incluso 4 GB de VRAM dejando poco margen para el KV largo.
- Cabe en GPU de consumidor: si, con claridad. Un modelo de ~0,5-0,8 GiB de pesos es compatible incluso con las inferiores de la generacion actual.
- Opciones de despliegue: llama.cpp y llama-server (build 13415 probado; los PR #31802 y #34380 se emplean para la decodificacion especulativa DSpark). Otros motores no se mencionan en la informacion disponible.
- Latencia y throughput: en las condiciones de la model card, speedups de x1,07 y x1,12 en KV q8_0 y x1,23 y x1,28 en KV q5_1 con el borrador Lite; throughputs absolutos de 237,4-248,6 t/s (q8_0) y 210,2-218,7 t/s (q5_1) sobre una RTX 4060. No se publican latencias para CPU ni para otros backends.

Comando de referencia:

```
llama-server -m model-Paretrix-Quality-36pc.gguf -md dspark-lite32K-Paretrix-Balanced.gguf --spec-type draft-dspark --spec-draft-n-max 4
llama-server -m model-Paretrix-Quality-36pc.gguf -md dspark-Paretrix-Balanced.gguf --spec-type draft-dspark --spec-draft-n-max 5
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-OCR-1.0-DSpark-Paretrix-GGUF (Q8_0 / Quality-36pc) | 752.167.744 (completos) | no disponible | KLD 0,0014 (Q8_0); 0,0178 (Quality-36pc); 248,6 t/s aprox. con borrador Lite | apache-2.0 | Hugging Face, 6517 descargas |
| MiniCPM-OCR-1.0-DSpark-Paretrix-GGUF (Compact-33pc) | 752.167.744 (completos) | no disponible | KLD 0,0305; 487 MiB de pesos | apache-2.0 | mismo repositorio |
| openbmb/MiniCPM-OCR-1.0-DSpark | no disponible | no disponible | borrador oficial: 7,7 por ciento de aceptacion en pruebas de chat, x0,70 en q8_0 | no disponible | Hugging Face |
| openbmb/MiniCPM-OCR-1.0 (modelo base en BF16) | 752.167.744 (completos) | no disponible | referencia de las mediciones de KLD; tamano y calidad sin cuantizar | apache-2.0 segun el repositorio quantizado | Hugging Face |

Otros modelos de OCR de tamano comparable no se describen en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos no documentados en la model card; la cuantizacion puede ampliar diferencias respecto a BF16, especialmente en los niveles con KLD alto (Pico-24pc 0,1777, Femto-21pc 0,3136).
- Riesgo de alucinacion: el modelo produce texto generado; los niveles bajos degradan la fidelidad (PPL de 19,1170 frente a 15,32 del Q8_0 base), lo que puede manifestarse como caracteres, cifras o filas de tabla incorrectas. Se recomienda extraer con al menos un nivel <=0,045 KLD.
- El borrador DSpark oficial solo conviene con peticiones de transcripcion de paginas: en pruebas de chat acepta el 7,7 por ciento de los tokens y ralentiza al modelo (x0,70). Si el trafico es conversacional, use el borrador `dspark-lite32K` o prescinda de el.
- La model card advierte de que el borrador oficial se entreno para una unica tarea (transcripcion de paginas). No se documenta su comportamiento en otros tipos de prompt.
- Limite de idioma: los idiomas declarados son en y zh; no se garantiza calidad en castellano ni en otros idiomas. Occidente de Europa, en concreto, no aparece como idioma soportado.
- Longitud de contexto: no se declara un valor para el modelo; el experimento usa 16.000 tokens de prefijo y el readout del borrador Lite cubre 32.768 tokens. Los documentos mas largos requieren verificar experimentalmente.
- Licencia apache-2.0: permite uso comercial, modificacion y redistribucion con atribucion. Debe conservarse el aviso de licencia y los avisos de copyright de openbmb y del autor de la cuantizacion.
- Al ser una cuantizacion de terceros (Soulfate24) y no el original de openbmb, la correccion de errores no se garantiza por parte del autor original; referirse al repositorio base.
- Los niveles con estrelas y el ranking de recomendacion dependen de la regla propia de Paretrix (top-p cerca de 91,5 por ciento entre los niveles bajo 0,045 KLD); no sustituyen una evaluacion sobre el corpus propio.
- El repositorio ocupa 9,6 GB en total y contiene todos los niveles, por lo que descargar el repo completo no es igual a descargar un solo fichero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/MiniCPM-OCR-1.0-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Borrador oficial: https://huggingface.co/openbmb/MiniCPM-OCR-1.0-DSpark
- Suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Seccion de la regla de niveles: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-the-mod-3-ladder
- Benchmarks de la suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Dominaciones Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
- llama.cpp: https://github.com/ggml-org/llama.cpp
