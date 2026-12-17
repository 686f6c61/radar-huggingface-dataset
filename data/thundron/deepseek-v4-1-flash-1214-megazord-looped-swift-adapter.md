# thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter

## Resumen

DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter es un adaptador LoRA de ~31,5 millones de parametros (~63 MB en BF16, ~120 MiB en FP32) desarrollado por el usuario thundron sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Su proposito es introducir profundidad recurrente (recurrent-depth / looped transformer) en las capas L24-L37 del modelo base, permitiendo reejecutar el bloque central un numero variable de veces (T=1, T=2 o T=3) para mejorar la calidad de la generacion sin modificar los pesos originales ni los expertos enrutados.

La innovacion principal es que preserva de forma bit-exacta la salida en T=1 respecto al modelo base, mantiene congeladas las capas de lectura L38-L39 y todos los 384 expertos enrutados MXFP4, de modo que la decodificacion especulativa DSpark de 5 tokens del modelo original sigue funcionando sin reentrenar el drafter. Ademas, incorpora un mecanismo adaptativo de "phase latch" que decide dinamicamente cuando escalar de T=1 a T=2/T=3 en funcion de senales libres del propio modelo (divergencia entre streams en L35 y entropia de logits).

El adaptador esta orientado a la libreria MLX (Apple Silicon) y se distribuye bajo licencia MIT, la misma que el modelo base. Su relevancia radica en que demuestra una via de compresion de razonamiento (reduccion media del 14,67% en problemas multi-paso) mediante tecnicas de looped transformer y trazas concisas verificadas, con resultados estadisticamente significativos en validacion held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank-16) sobre transformer con profundidad recurrente (looped) en capas L24-L37; capas L38-L39 congeladas |
| Parametros totales | ~31,5 M (adaptador); parametros del modelo base no disponibles |
| Parametros activos | No aplica (no es MoE el adaptador; el base tiene 384 expertos MXFP4 congelados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en BF16 ~63 MB y FP32 ~120 MiB) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | MLX (libreria mlx); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El adaptador introduce un bucle recurrente sobre las capas L24-L35 del modelo base (denominado "core") mediante LoRA de rango 16 aplicado a atencion y expertos compartidos, junto con un WorkspaceEntry convexo ligado al stream (entry_rank=128, b_init_scale=12.0). Las capas L36-L37 ("coda") tambien reciben LoRA de rango 16, mientras que L38-L39 permanecen estrictamente congeladas para preservar la salida bit-exacta en T=1 y no romper la decodificacion especulativa DSpark de 5 tokens. Los 384 expertos enrutados MXFP4 del modelo base se mantienen congelados con KLD=0,000 respecto al original.

El entrenamiento utiliza una mezcla de trazas concisas verificadas en sandbox del propio DeepSeek-V4.1-Flash-1214 (561 filas verificadas que cubren Codeforces stdin/stdout, DAPO-Math con \boxed{}, KodCode py_assert, trazas de ejecucion con estado y retencion solo-KL), con seleccion Best-of-2 de la respuesta correcta mas corta (14,67% de compresion media de razonamiento en problemas multi-paso) y descontaminacion a nivel de token con 13-gramas (decontam_receipt.json). Los objetivos de entrenamiento incluyen Dual Progressive Margin (Pass 2 < Pass 1 < Pass 0), Partial-Span Anchor Dropout (0,35), CoT Clause Elision (0,35 x 0,20) y Top-128 Teacher KL Anchor (lam_kl=0,1).

El componente Milestone 1.5 anade un "phase_latch" adaptativo armonico con umbrales calibrados (tau_entropy_bal=1,3389, tau_entropy_fast=1,9229, tau_hc_div_bal=0,6581, tau_s2_bal=0,2519) que decide el escalado T=1 a T=2/T=3 usando senales libres del modelo (divergencia inter-stream en L35 con hc_mult=4 y EMA de entropia de logits con ema_alpha=0,08, warmup W=512, latch duro 2048), vinculadas a los IDs de control del base (etiquetas think con ID 128821 y tokens de salida [128822, 128825, 128806, 128840, 1]).

## Capacidades

- Generacion de texto y razonamiento con profundidad recurrente configurable (T=1, T=2, T=3) sobre el modelo base DeepSeek-V4.1-Flash-1214.
- Razonamiento conciso: compresion media del 14,67% en longitud de trazas de razonamiento en problemas multi-paso (Best-of-2).
- Preservacion bit-exacta de la salida T=1 respecto al modelo base, lo que permite usar el adaptador como drop-in sin regresion en modo estandar.
- Compatibilidad con decodificacion especulativa DSpark de 5 tokens del modelo base sin reentrenar el drafter.
- Escalado adaptativo T=1 a T=3 mediante phase_latch basado en entropia de logits y divergencia inter-stream.
- Capacidades heredadas del modelo base (generacion, codigo, matematicas, tool calling, agentes): no detalladas en la informacion disponible.
- Soporte multilingue: no disponible.
- Capacidades de vision, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico con trazas comprimidas: el adaptador reduce la longitud de las cadenas de razonamiento un 14,67% de media en problemas multi-paso, lo que abarata la inferencia en tareas tipo DAPO-Math donde el coste por token de salida es dominante.
- Generacion de codigo competitivo: entrenado sobre trazas verificadas de Codeforces (stdin/stdout) y KodCode (py_assert), el adaptador mejora la NLL en validacion held-out (T=3 vs stock T=1: 36 victorias frente a 4 derrotas, p<0,000001) en problemas de programacion con entrada/salida estandar.
- Servicio en dos etapas con cascade zero-label: se sirve la etapa 1 en T=1 puro (velocidad completa de DSpark) y solo se escala a T=3 + LoopCD (omega=0,3) cuando el finish_reason es "length", atrapando los casos que el modelo base no logra cerrar.
- Despliegue en Apple Silicon: al estar empaquetado en MLX con ~63 MB en BF16, es adecuado para prototipado local en Macs con chip Apple, integrandose en pipelines de investigacion sobre looped transformers.
- Experimentacion academica en recurrent-depth: el adaptador sirve como referencia reproducible de como anadir profundidad recurrente a un transformer preentrenado con LoRA de rango 16 sin tocar los expertos enrutados.
- Evaluacion de compresion de CoT: la receta de entrenamiento (CoT Clause Elision, Partial-Span Anchor Dropout) permite estudiar el trade-off entre longitud de razonamiento y precision en tareas de ejecucion con estado.

## Benchmarks y rendimiento

Resultados de validacion held-out multi-brazo (N=40 filas estratificadas de validacion):

| Brazo | Mean Val NLL (menor mejor) | Delta NLL vs stock T=1 | Mean KL vs stock T=1 |
|---|---:|---:|---:|
| Stock base (T=1, bit-exacto) | 0,4361 | 0,0000 | 0,0000 |
| Control 1-pass mismo LoRA (T=1, control=True) | 0,4259 | -0,0102 | 0,0035 |
| Looped T=2 (omega=0,0) | 0,4300 | -0,0062 | 0,0150 |
| Looped T=3 (omega=0,0) | 0,4237 | -0,0125 | 0,0101 |
| Looped T=3 + LoopCD (omega=0,3) | 0,4261 | -0,0100 | 0,0128 |

Significancia pareada (test de signos exacto de dos colas sobre N=40 filas):

| Comparacion | Victorias / Derrotas | p-valor exacto |
|---|---:|---:|
| T=3 vs stock T=1 | 36 / 4 | 0,000000 |
| T=3 vs control 1-pass mismo LoRA | 29 / 11 | 0,006427 |
| T=3 + LoopCD (omega=0,3) vs stock T=1 | 33 / 7 | 0,000042 |
| T=3 + LoopCD (omega=0,3) vs control 1-pass | 14 / 26 | 0,080690 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: ~63 MB en BF16 y ~120 MiB en FP32; a esto hay que sumar la memoria del modelo base DeepSeek-V4.1-Flash-1214, cuyo tamano no esta disponible.
- GPU recomendadas: no disponible para el modelo base; el adaptador esta empaquetado en MLX, orientado a Apple Silicon (M-series).
- Compatibilidad con GPU consumer: no disponible (depende del modelo base, no del adaptador).
- Opciones de despliegue: libreria MLX (unica soportada de forma nativa segun la informacion disponible); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. En T=1 la salida es bit-exacta al base, por lo que la latencia coincide con la del base; en T=2/T=3 el coste de inferencia se multiplica aproximadamente por el numero de pasadas del bucle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter | ~31,5 M (adaptador) | no disponible | NLL 0,4237 en T=3 (N=40) | MIT | Hugging Face |
| thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter (Milestone 1+1.5) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch (Milestone 2) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-GSQ-RCO-GGUF (Milestone 3) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | NLL 0,4361 en T=1 (N=40) | MIT | Hugging Face |

Los tres primeros son variantes de la misma pila Megazord de 6 tecnicas del mismo autor; el cuarto es el modelo base sobre el que se aplica el adaptador. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta disenado exclusivamente para MLX (Apple Silicon); no se indica soporte para CUDA, vLLM, llama.cpp ni otros runtimes.
- El modelo base DeepSeek-V4.1-Flash-1214 no tiene ficha publica detallada en la informacion disponible; sus sesgos, alucinaciones y limitaciones de contexto o idioma no se pueden evaluar aqui.
- El bucle T=2/T=3 multiplica el coste computacional por el numero de pasadas; solo es ventajoso cuando la mejora de calidad (NLL) justifica el coste.
- El escalado adaptativo phase_latch usa umbrales calibrados para el modelo base; cambios en el base o en la tokenizacion pueden invalidar los umbrales.
- El adaptador se entrena sobre trazas verificadas de dominios concretos (Codeforces, DAPO-Math, KodCode, ejecucion con estado); su mejora fuera de esos dominios no esta documentada.
- La licencia MIT permite uso comercial, pero el modelo base tiene su propia licencia (MIT segun la model card) que debe verificarse en su repositorio.
- Los resultados de validacion son sobre N=40 filas estratificadas; el tamano de muestra es pequeno y las mejoras en LoopCD frente al control 1-pass no alcanzan significancia (p=0,080690).
- No se han publicado evaluaciones estandar (MMLU, HumanEval, GSM8K) que permitan comparar con modelos de terceros.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Milestone 1+1.5 Adapter: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter
- Milestone 2 Dense-Writer Patch: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch
- Milestone 3 All-6-Tier GSQ-RCO-GGUF: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- Repositorio del autor en Hugging Face: https://huggingface.co/thundron
