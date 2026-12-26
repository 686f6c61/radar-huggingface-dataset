# stealth-model/Qwen3.8-Flash-Next__Qwen4-news

## Resumen
`stealth-model/Qwen3.8-Flash-Next__Qwen4-news` es un repositorio de cuantizaciones GGUF publicado por Stealth Models que reúne, por un lado, los ficheros cuantizados de Qwen4-35B-A3B (primer Qwen 4 con pesos abiertos, liberado el 4 de diciembre de 2026 bajo Apache 2.0 según la model card) y, por otro, Qwen3.8-Flash-Next, el preview previo de la arquitectura Qwen 4. Qwen4-35B-A3B es un modelo MoE de 35.000 millones de parámetros totales con solo 3.000 millones activos por token, lo que permite ejecutarlo en equipos con 8 GB de GPU y 32 GB de RAM manteniendo velocidad gracias a que la mayor parte de los pesos reside en RAM del sistema.

El modelo incorpora una tabla n-gram de 20.000 millones de entradas (11,5 GB en la cuantización base, 21,8 GB en Q8_K_XL) que llama.cpp lee bajo demanda desde SSD, de modo que no consume VRAM. Soporta de forma nativa 1 millón de tokens de contexto, entrada de imagen y vídeo mediante un `mmproj` multimodal, y cuatro niveles de esfuerzo de razonamiento (xhigh, high, low y off). El repositorio agrupa variantes de cuantización para GPU de 8 a 48 GB y Macs de 24 a 64 GB, y ocupa 668,9 GB en total, con metadatos del Hub que suman 176.943.899.520 parámetros de pesos.

Es relevante porque, con 46,9 puntos en StealthMark 1.10.4 (43,5 en General Intelligence y 55,2 en Visual Intelligence), supera ampliamente al anterior Qwen3.6-35B-A3B (17,6) y queda cerca de Qwen3.8-27B (47,2) manteniendo un coste de inferencia ligado a sus 3B parámetros activos. La licencia declarada en el Hub es `qwen-community-1.0`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); modelo base Qwen4-35B-A3B |
| Parámetros totales | 35.000 millones (modelo base Qwen4-35B-A3B); metadatos del Hub: 176.943.899.520 parámetros de pesos |
| Parámetros activos | 3.000 millones |
| Longitud de contexto | 1.000.000 de tokens (nativo) |
| Tipos de cuantización | IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q8_K_XL; `mmproj` en Q4_K, Q5_K, Q6_K, Q8_0 y F16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (la model card indica Apache 2.0 para Qwen4-35B-A3B; el tag del Hub declara `license:other` con `qwen-community-1.0`) |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento
Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. La dispersión permite que la mayoría de los pesos permanezca en memoria del sistema y que la inferencia mantenga velocidad con un requisito de VRAM reducido: los ficheros Q4_K_XL e IQ4_XS ocupan en memoria 24,7 GB y 20,5 GB respectivamente, mientras que los parámetros activos por paso son solo 3B. El modelo añade una tabla n-gram de 20.000 millones de entradas (11,5 GB, o 21,8 GB en Q8_K_XL) que llama.cpp consulta fila a fila desde SSD, de modo que la tabla no ocupa VRAM y casi no consume RAM.

La model card indica cuatro niveles de esfuerzo de razonamiento (xhigh, high, low, off), soporte de `mmproj` para imagen y vídeo en cinco cuantizaciones (Q4_K a F16, entre 0,46 y 0,90 GB) y cálculo especulativo mediante ficheros MTP incluidos en el repositorio. El soporte en llama.cpp se añadió el 3 de diciembre de 2026 (PR #33626), por lo que se requiere un build de esa fecha o posterior. La model card no detalla número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni pérdidas de entrenamiento. Las cuantizaciones se eligieron a partir de mediciones de Unsloth de divergencia KL media frente a BF16 sobre 11 conjuntos de texto: IQ3_XXS 0,076; IQ4_XS 0,053; Q4_K_XL 0,038; Q5_K_XL 0,028; Q8_K_XL 0,017. Por debajo de IQ3_XXS la pérdida crece con rapidez (0,096 en Q2_K_XL y 0,301 en IQ1_S).

## Capacidades
- Generación de texto conversacional y razonamiento en cuatro niveles de esfuerzo (xhigh, high, low y off).
- Ventana de contexto nativa de 1.000.000 de tokens.
- Entrada multimodal de imagen y vídeo mediante proyector `mmproj` (cuantizaciones de 0,46 a 0,90 GB).
- Decodificación especulativa mediante ficheros MTP incluidos en el repositorio.
- Agentes y razonamiento multi-paso: la model card menciona modo de pensamiento y niveles de esfuerzo, no detalles de tool calling.
- Soporte de `llama-server` con `--jinja` para plantillas de chat en llama.cpp.
- Idiomas declarados: no disponibles en la model card ni en los metadatos del Hub.

## Casos de uso
- Ejecución local en equipos modestos: con una GPU de 8 a 16 GB y 32 GB de RAM, el fichero Q4_K_XL (24,7 GB en memoria, 36,2 GB de descarga) permite ejecutar un modelo de razonamiento con 35B totales y 3B activos por token, algo inviable con un MoE denso equivalente.
- Análisis de documentos extensos: el contexto nativo de 1M de tokens permite cargar manuales, expedientes o bases de código completas en una sola ventana sin troceado ni técnicas de RAG obligatorias.
- Atención al cliente y asistentes conversacionales: el modelo encaja en el pipeline `llama-server` con plantillas Jinja, y el tamaño reducido de los parámetros activos reduce el coste por turno en despliegues con CPU y GPU mixtas.
- Procesamiento de imagen y vídeo: con el `mmproj-Q8_0` (0,61 GB) se puede añadir comprensión visual sobre el mismo checkpoint sin cambiar de modelo base, útil para describir capturas, revisar fotogramas o extraer información de documentos escaneados.
- Estaciones de trabajo y Mac: las variantes IQ3_XXS, IQ4_XS, Q5_K_XL y Q8_K_XL están ajustadas a Macs de 24, 32-36, 48 y 64 GB, y a GPU de 24, 32 y 48 GB o más, lo que simplifica la elección del fichero según el hardware disponible.
- Investigación en cuantización: los KL medidos (0,017 en Q8_K_XL frente a 0,038 en Q4_K_XL) permiten estudiar la degradación de capacidad por nivel de cuantización y comprobar que el razonamiento se mantiene hasta Q4_K_XL mientras que el detalle visual es el primero en perderse.
- Despliegue heterogéneo GPU + RAM: el parámetro `--n-cpu-moe 23` de la model card permite repartir capas MoE entre GPU y RAM del sistema, útil en servidores con GPU pequeña y mucha memoria DDR.

## Benchmarks y rendimiento
Resultados de StealthMark 1.10.4 publicados en la model card (no hay resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible):

| Modelo | StealthMark total | General Intelligence | Visual Intelligence |
|---|---|---|---|
| Qwen4-35B-A3B | 46,9 | 43,5 | 55,2 |
| Qwen3.8-27B | 47,2 | no disponible | no disponible |
| Qwen3.6-35B-A3B | 17,6 | no disponible | no disponible |

Pérdida de cuantización (divergencia KL media frente a BF16 sobre 11 conjuntos de texto, menor es mejor):

| Cuantización | KL media |
|---|---|
| IQ3_XXS | 0,076 |
| IQ4_XS | 0,053 |
| Q4_K_XL | 0,038 |
| Q5_K_XL | 0,028 |
| Q8_K_XL | 0,017 |
| Q2_K_XL | 0,096 |
| IQ1_S | 0,301 |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Tabla de ficheros publicada por el autor (RAM/VRAM en memoria y tamaño de descarga):
  - GPU de 8 a 16 GB + 32 GB de RAM: `Qwen4-35B-A3B/Q4_K_XL/`, 24,7 GB en memoria, 36,2 GB de descarga.
  - GPU de 24 GB (RTX 3090, RTX 4090, RX 7900 XTX): `IQ4_XS/`, 20,5 GB en memoria, 32,0 GB de descarga.
  - GPU de 32 GB (RTX 5090): `Q5_K_XL/`, 27,8 GB en memoria, 43,2 GB de descarga.
  - 48 GB de VRAM o más: `Q8_K_XL/`, 40,5 GB en memoria, 62,3 GB de descarga.
  - Mac de 24 GB: `IQ3_XXS/`, 17,2 GB en memoria, 28,7 GB de descarga.
  - Mac de 32 o 36 GB: `IQ4_XS/`, 20,5 GB en memoria, 32,0 GB de descarga.
  - Mac de 48 GB: `Q5_K_XL/`, 27,8 GB en memoria, 43,2 GB de descarga.
  - Mac de 64 GB o más, AMD Strix Halo, NVIDIA DGX Spark: `Q8_K_XL/`, 40,5 GB en memoria, 62,3 GB de descarga.
- La tabla n-gram suma 11,5 GB (21,8 GB en Q8_K_XL) en disco y no ocupa VRAM ni apenas RAM, porque llama.cpp lee únicamente las filas necesarias.
- El `mmproj` multimodal añade entre 0,46 GB (Q4_K) y 0,90 GB (F16).
- Cabe en GPU de consumo: RTX 3090/4090 (24 GB) con IQ4_XS; RTX 5090 (32 GB) con Q5_K_XL.
- Opciones de despliegue: llama.cpp (build posterior al 3 de diciembre de 2026, PR #33626), `llama-server` con `--jinja`, `hf download` para descarga selectiva.
- Comando de referencia de la model card para 16 GB de GPU + 32 GB de RAM y 128k de contexto: `llama-server -ngl all --n-cpu-moe 23 --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU -fa on -ctk q8_0 -ctv q8_0 -c 131072 --jinja --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | StealthMark | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B | 3B | 1M | 46,9 | qwen-community-1.0 según el Hub; Apache 2.0 según la model card | GGUF en este repo |
| Qwen3.6-35B-A3B | 35B | no disponible | no disponible | 17,6 | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | no disponible | 47,2 | no disponible | no disponible |
| ISTA-DASLab IQ3_XXS de Qwen4-35B-A3B | 35B | 3B | 1M | no disponible | no disponible | GGUF alternativo, mismo nombre de cuantización que el de Unsloth |

La model card advierte de que IQ3_XXS de ISTA-DASLab y el de Unsloth comparten nombre pero son ficheros distintos, y que la evaluación de IQ3_XXS se hizo sobre el primero. No hay datos suficientes para comparar contra Llama o Mistral equivalentes.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; la model card no documenta sesgos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni tasas de alucinación; en tareas de contexto muy largo (1M tokens) y en modo de razonamiento apagado debe verificarse la salida.
- La cuantización IQ3_XXS pierde más capacidad (KL 0,076) que IQ4_XS (0,053); por debajo de IQ3_XXS la degradación es pronunciada (Q2_K_XL 0,096, IQ1_S 0,301) y la model card recomienda no usarlas para tareas de razonamiento exigente.
- El detalle visual es lo primero en degradarse en Q4_K_XL según la model card: para tareas de visión con precisión se recomienda Q5_K_XL, Q8_K_XL o directamente `mmproj-Q8_0`/`F16`.
- Hay ambigüedad de licencia: el tag del Hub declara `license:other` con `license_name: qwen-community-1.0`, mientras la model card afirma que Qwen4-35B-A3B se liberó bajo Apache 2.0. Debe revisarse el fichero de licencia enlazado antes de uso comercial.
- El repositorio ocupa 668,9 GB y los ficheros Q8_K_XL suman 62,3 GB de descarga, además de la tabla n-gram (11,5 a 21,8 GB): el almacenamiento en disco es un requisito relevante.
- Se requiere un build de llama.cpp posterior al 3 de diciembre de 2026 (PR #33626); versiones anteriores no cargarán el modelo.
- El nombre del repositorio incluye `Qwen4-news` y mezcla fichas de Qwen3.8-Flash-Next y Qwen4-35B-A3B: hay que seleccionar con cuidado el subdirectorio correcto en `hf download`.
- Idiomas soportados no declarados: no está garantizado el rendimiento en idiomas distintos de los del entrenamiento, que no se especifica.
- `mmproj` es un fichero separado: si no se pasa con `--mmproj`, el modelo no procesará imagen ni vídeo.

## Enlaces
- Hugging Face (repositorio principal): https://huggingface.co/stealth-model/Qwen3.8-Flash-Next__Qwen4-news
- Licencia enlazada en la model card: https://huggingface.co/stealth-model/Qwen4/blob/main/Qwen3.8-Flash-Next/LICENSE
- Benchmark StealthMark: https://stealthmark.ai/
- Web de Stealth Models: https://stealthmodels.com
- Página del modelo en Stealth Models: https://stealthmodels.com/benchmarks/models/qwen4-35b-a3b
- Comparativa Qwen3.8-27B frente a Qwen4-35B-A3B: https://stealthmodels.com/compare/qwen3.8-27b-vs-qwen4-35b-a3b
- Análisis de cuantizaciones y contexto por GPU: https://stealthmodels.com/quantized/qwen4-35b-a3b
- PR de soporte de Qwen 4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- GGUF IQ3_XXS alternativo de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Recursos gráficos del repositorio: https://huggingface.co/stealth-model/Qwen4/resolve/main/panels/social-card.png y https://huggingface.co/stealth-model/Qwen4/resolve/main/panels/hero.webp
