# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Facet

## Resumen

Selenite-Qwen4-35B-A3B-Abliterated-Facet es una version cuantizada y comprimida del modelo multimodal de mezcla de expertos Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos), distribuida por Tsotchke-Corporation. Sobre el modelo base se ha aplicado primero un proceso de "abliteration" (eliminacion de rechazos, bautizado como Heretic Trial 47) y despues una compresion propietaria denominada GeoRefine BW16-Pack6, con transformada FWHT-64, GSR-64 y escapes CSR sin perdida, mas una tabla PLE de 8 bits mapeada en memoria fuera de la GPU.

El objetivo declarado es reducir el consumo de VRAM de 104,34 GiB (BF16 completo) a 32,09 GiB medidos en una RTX PRO 6000 Blackwell, lo que permite ejecutar el modelo en una unica GPU de 48 GB o en un Mac de 64 GB. El autor afirma que la compresion es "certificada sin perdida" a nivel de comportamiento (KL de 0,0176 nats, perplexity 13,01 frente a 13,27 del BF16 abliterado) y mantiene el 92,5 % en HumanEval y el 77,0 % en MMLU.

Es relevante ahora porque combina tres tendencias: modelos MoE multimodales con vision, variantes "uncensored" sin rechazos y tecnicas de compresion agresiva orientadas a hardware de consumo. No obstante, los resultados de benchmarks estan declarados por el autor y no verificados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con MTP (multi-token prediction) y PLE (N-gram table) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) segun el autor; presupuesto KV medido para 64K, 262K y 1M |
| Tipos de cuantizacion | BW16-Pack6 (formato propietario GeoRefine), FWHT-64, GSR-64, escapes CSR sin perdida, PLE en 8 bits con mmap fuera de GPU |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint transformers con tensores empaquetados BW16-Pack6 y fichero ple.glcu; repo de 107,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (commit c06f0c19d9411aba77f8d5948f69ae825c7161cb), un transformer de mezcla de expertos con 35B parametros totales y 3B activos, con capacidad multimodal image-text-to-text y 31 tensores MTP. Sobre esa base, Tsotchke-Corporation aplica un proceso de abliteration (Heretic Trial 47) que elimina las capas 15 a 37 y declara una tasa de rechazo de 0/100, con una divergencia KL de 0,1727 respecto al original.

La innovacion principal de esta variante "Facet" es la compresion GeoRefine BW16-Pack6: los pesos se empaquetan en bloques de 16 bits con 6 valores, se aplican transformadas FWHT-64 y GSR-64, y se anaden escapes CSR para mantener la fidelidad numerica. La tabla PLE (N-gram lookup) de 20,80 GB se mantiene fuera de la GPU mediante mmap del sistema operativo, con 0,0 GiB de VRAM. El autor reporta 2.782 tensores empaquetados y una reduccion del 69,2 % (3,25x) frente al BF16 completo. No se dispone de informacion detallada sobre el dataset de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino, con soporte multilingue adicional.
- Razonamiento y conocimiento general (ARC-Challenge, MMLU).
- Razonamiento matematico (GSM8K).
- Generacion de codigo con ejecucion real (HumanEval).
- Capacidades multimodales de vision (pipeline image-text-to-text).
- Soporte declarado de tool calling y flujos agenticos (tags: agentic, coding, reasoning).
- Modo de razonamiento con etiquetas think (mencionado en la model card).
- Variante "uncensored" con tasa de rechazo declarada de 0/100 en Heretic y 0/20 en Facet.
- Decodificacion especulativa mediante MTP (multi-token prediction).
- Compatibilidad con vLLM, SGLang, MLX y Apple Silicon.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite arrastrar historiales largos y documentacion de producto sin truncar.
- Generacion de codigo en produccion: con 92,5 % de pass@1 en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests.
- Asistentes de razonamiento matematico: el 98,44 % en GSM8K lo hace adecuado para tutoria y resolucion paso a paso de problemas aritmeticos.
- Analisis de documentos con imagenes: al ser image-text-to-text, sirve para extraer informacion de capturas, diagramas o formularios combinados con texto.
- Agentes autonomos multi-paso: la combinacion de MTP, tool calling y contexto largo permite planificacion iterativa con llamadas a herramientas.
- Despliegue en hardware de consumo: con 32,09 GiB de VRAM medidas, cabe en una RTX PRO 6000, una GPU de 48 GB o un Mac de 64 GB, lo que habilita prototipado local sin clúster.
- Investigacion sobre modelos sin censura: util para estudiar comportamientos de rechazo y alineacion en entornos controlados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros), evaluados con decodificacion greedy y TF32 desactivado en NVIDIA RTX PRO 6000 Blackwell:

| Benchmark | Qwen4-35B-A3B BF16 | Abliterated BF16 | Facet (recarga desde disco) | Delta vs. Abliterated |
|---|---:|---:|---:|---:|
| ARC-Challenge (N=200) | 95,50 % | 94,00 % | 94,00 % | 0,00 % |
| MMLU (N=200 estratificado) | 77,00 % | 79,50 % | 77,00 % | -2,50 % |
| GSM8K (N=64, greedy 1024 tok) | 95,31 % | 90,62 % | 98,44 % | +7,82 % |
| HumanEval (N=40, ejecucion real) | 85,00 % | 92,50 % | 92,50 % | 0,00 % |
| Tasa de rechazo | no disponible | 0/100 | 0/20 | 0,0 % |

Metricas de certificacion declaradas: KL token a token de 0,017623 nats (p95 = 0,0684, umbral <= 0,03), perplexity 13,0103 frente a 13,2667 del BF16 abliterado, coseno minimo de estado oculto de 0,991056 (peor capa L23, umbral >= 0,975) y acuerdo top-1 del 94,23 %.

## Requisitos de hardware

- VRAM medida en inferencia: 32,09 GiB (34,46 GB) solo pesos, 32,878 GiB en nvidia-smi con contexto CUDA; 34,80 GB con contexto de 64K; 35,81 GB con 262K; 39,83 GB con 1M.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (medida), cualquier GPU de 48 GB o superior; el autor indica que cabe en una unica GPU de 48 GB.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en GPUs de 24-32 GB; si cabe en Mac con 64 GB de memoria unificada.
- Opciones de despliegue: vLLM, SGLang, MLX (Apple Silicon), transformers; el formato BW16-Pack6 es propietario, por lo que llama.cpp y Ollama no estan confirmados.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor menciona "faster compute on cheaper hardware" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Abliterated-Facet | 35B totales / 3B activos | Hasta 1M | MMLU 77,0 %, HumanEval 92,5 %, GSM8K 98,44 % (declarados) | Apache-2.0 | Hugging Face, 167 descargas |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35B / 3B | No disponible | MMLU 77,0 %, HumanEval 85,0 %, GSM8K 95,31 % | Apache-2.0 | Hugging Face |
| Selenite-Qwen4-35B-A3B-Abliterated-Clear (BF16) | 35B / 3B | No disponible | MMLU 79,5 %, HumanEval 92,5 %, GSM8K 90,62 % | Apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks y metricas de certificacion estan declarados por el autor y marcados como no verificados; las muestras son pequenas (N=200, N=64, N=40).
- La abliteration elimina los rechazos de forma deliberada: el modelo puede generar contenido sensible o inapropiado sin filtros, lo que exige moderacion externa en produccion.
- El formato de pesos BW16-Pack6 es propietario de GeoRefine; la compatibilidad con herramientas estandar (llama.cpp, Ollama, TGI) no esta confirmada.
- El modelo base esta entrenado principalmente en ingles y chino; el soporte multilingue adicional no esta cuantificado.
- La tabla PLE depende de mmap del sistema operativo; el rendimiento puede degradarse en entornos con E/S lenta o contenedores con restricciones de memoria.
- El contexto de 1M tokens consume aproximadamente 39,83 GB solo en pesos y KV, lo que deja poco margen en GPUs de 48 GB.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- El modelo tiene 167 descargas y 0 likes en Hugging Face; el ecosistema de soporte y la validacion comunitaria son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Facet
- Modelo base abliterado: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Clear
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficheros de evidencia citados en la model card: gpu_vram_and_kernel_bench.json, bench_orig_bf16.json, bench_ablit_bf16.json, bench_ablit_facet_fixed.json (en el repositorio del modelo)
