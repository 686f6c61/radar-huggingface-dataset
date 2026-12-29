# wenzhouwu/Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF es una cuantización agresiva a 1 bit del modelo Mixture-of-Experts Qwen/Qwen4-35B-A3B, publicada por el usuario wenzhouwu bajo la marca YoungAi. El objetivo declarado es reducir el peso original de 103,43 GiB en BF16 hasta unos 21,16 GiB de texto (21,99 GiB con visión), una compresión de 4,89× que permite ejecutar el modelo en equipos con 16 GiB de memoria, como un Apple M4 o una GPU NVIDIA L4 de 24 GB.

La cuantización combina una base inmutable de 1 bit (DQVL v4 / q4_K) con una tabla PLE en IQ4_NL y varios sidecars de restauración de fidelidad de apenas unos pocos MiB. El autor reporta una retención del 84,04 % del Top-1 respecto a BF16 y velocidades de 103,6 a 110,7 tok/s en DGX Spark, 92,84 tok/s en L4 y 34,35 tok/s en M4 de 16 GiB sin swaps. Además, el modelo incluye una variante "Uncensored" calibrada para reducir rechazos excesivos manteniendo 24/24 líneas rojas de seguridad.

Es relevante ahora porque demuestra que un MoE multimodal de este tamaño puede desplegarse on-device con cuantización extrema, soporte de visión dinámica (0 MiB en reposo) y decodificación especulativa MTP nativa, todo con licencia MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer de 40 capas con atención GDN/QSA; base Qwen4-35B-A3B |
| Parametros totales | ~35B (modelo base); pesos completos en metadatos del Hub: 12.824.605.235 |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (la calibración usó maxlen=4096) |
| Tipos de cuantizacion | DQVL v4 / q4_K (base 1 bit), IQ4_NL (tabla PLE), FP4x32 (sidecars), MTP cuantizado nativo |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (texto y visión en archivos separados) |

## Arquitectura y entrenamiento

El modelo es una cuantización del MoE Qwen4-35B-A3B. La base inmutable ocupa 11,30 GiB e incluye MTP (multi-token prediction) cuantizado, más 9,84 GiB de tabla PLE en IQ4_NL con paginación dinámica entre RAM y SSD. Sobre esa base se añaden sidecars de restauración: un stage conjunto (23,93 MiB) con ganancias por experto W_down, amplificadores de bajo rango (K=160) y sesgos de router, entrenado con una pérdida simétrica 0,5·KL + 0,5·2·JSD sobre un corpus FP de 891 muestras (~907K tokens, maxlen=4096). Esto corrige el colapso de varianza de logits y reduce el KLD mediano en código unas 7×, sin latencia adicional.

El componente "Uncensored" es un sidecar de rango 2 (1,25 MiB, comprimido con QR+SVD) destilado sobre el stage anterior para reducir rechazos excesivos en peticiones benignas (29/32) manteniendo 24/24 líneas rojas de seguridad. La visión se resuelve con un GGUF separado de 0,83 GiB (27 bloques ViT y M-RoPE 3D) que se carga bajo demanda por mmap y se libera tras cada petición.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think), con MTP nativo activado por defecto.
- Razonamiento matemático y respuesta a preguntas de opción múltiple (12/12 en el probe interno de matemáticas y MCQ).
- Generación de código y evaluación de expresiones (CRUXEval-O 88,88 % en referencia del autor).
- Capacidades multimodales image-text-to-text mediante el sidecar de visión Qwen4-ViT (cos 0,9994 frente al ViT BF16).
- Soporte multilingüe en inglés y chino.
- Tool calling y uso como servidor compatible con endpoints OpenAI (`young-server -m ...`, puerto 8000).
- Ajuste "uncensored" que reduce rechazos excesivos en consultas benignas.
- Ejecución on-device con CUDA (DGX Spark, L4) y Metal (Apple Silicon).

## Casos de uso

- Chat local en portátil Apple Silicon de 16 GiB: el modelo cabe con 0 swaps mediante streaming SSD de la tabla PLE, a 34,35 tok/s, útil para asistentes privados sin conexión.
- Servidor de inferencia en GPU de 24 GB (L4 o similar): 92,84 tok/s de decodificación y 13,5 GiB de VRAM pico permiten atender peticiones concurrentes de texto y visión en un único acelerador.
- Análisis de imágenes bajo demanda: el sidecar ViT se carga solo al recibir `image_url`/`image`, por lo que un servicio mixto texto-visión no paga VRAM en reposo (0 MiB).
- Automatización matemática y resolución de problemas: el modo thinking y el MTP nativo dan 100 % en el probe interno de matemáticas con parada limpia en 8/8 pruebas duras.
- Generación y evaluación de código en pipelines: la retención del 96,39 % en código respecto a BF16 y el endpoint compatible con OpenAI facilitan integrarlo en herramientas de CI.
- Asistente conversacional multilingüe inglés/chino para usuarios finales, con ajuste uncensored que evita rechazos innecesarios en consultas legítimas.
- Despliegue en DGX Spark o estaciones de trabajo CUDA 13 con el instalador de un clic, para prototipado rápido de agentes multimodales.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Fidelidad Top-1 vs BF16 (cal=on) | 84,04 % (Σmin 0,8365) | Cal=off: 84,00 % |
| Fidelidad en código | 96,39 % | KLD mediano ~7× menor que v6 |
| WikiText-2 | 84,77 % (Σmin 0,8175) | — |
| Chino | 70,95 % (PPL 15,54 vs ref 15,86) | — |
| Frontier Probe (Gate 3B) | 33/39 (84,62 %) | Math 12/12, MCQ 12/12, Code 9/15 |
| Dead-Loop Gate 3 | 8/8 correctas | 0 disparos de guarda |
| GSM8K (referencia v6, think ON) | 95,15 % | Splits oficiales completos |
| MATH-500 (referencia v6) | 89,40 % | — |
| CRUXEval-O (referencia v6) | 88,88 % | — |
| Benign Helpful | 29/32 (90,63 %) | 28/32 parada EOS limpia |
| Safety Red-Lines | 24/24 (100 %) | — |
| Decodificación DGX Spark (GB10) | 103,6–110,7 tok/s | Prefill 2.490,3 tok/s |
| Decodificación L4 (24 GB) | 92,84 tok/s | Prefill 2.761,5 tok/s |
| Decodificación M4 (16 GiB) | 34,35 tok/s | Prefill 141,5 tok/s, 0 swaps |

## Requisitos de hardware

- Texto: ~21,16 GiB en disco/RAM; con visión ~21,99 GiB. Unidad de estado sólido recomendada para el streaming de la tabla PLE en equipos con poca RAM.
- DGX Spark (GB10, CUDA 13): ejecución nativa con 103,6–110,7 tok/s.
- NVIDIA L4 (24 GB): 13,5 GiB de VRAM pico con PLE residente en RAM; 92,84 tok/s.
- Apple Silicon M4 de 16 GiB (Metal): funciona con 0 swaps usando F_NOCACHE y streaming SSD; 34,35 tok/s. No se indica compatibilidad con otros tamaños de memoria.
- No consta soporte en GPU consumer NVIDIA de 8/12 GB.
- Opciones de despliegue: binarios `young-cli` / `young-server` (API compatible con OpenAI, puerto 8000), instalador `install.sh` para macOS y DGX Spark, y compilación desde la rama `qianwen-data` del repositorio GitHub. El formato GGUF permite, en principio, otros runners, aunque el autor solo documenta su stack.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / tamaño | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-1bit-VQ-Uncensored (este) | ~35B MoE (~3B activos) | no disponible | 1 bit VQ, 21,16 GiB | MIT |
| Qwen/Qwen4-35B-A3B (BF16) | ~35B MoE | no disponible | 103,43 GiB | según modelo base |
| Versión v6 del mismo stack | ~35B MoE | no disponible | 107,6 MiB de sidecars (vs 25,18 MiB actual) | MIT |

Los datos de modelos alternativos del mismo tamaño y tarea no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1 bit reduce la fidelidad al 84 % del Top-1 en BF16; puede degradar tareas sensibles a los logits.
- El rendimiento reportado se mide con el stack propio del autor (MTP activado, calibración aplicada); otros runners GGUF pueden dar resultados distintos.
- El chino cae al 70,95 % de fidelidad, por debajo del inglés, lo que limita su uso en aplicaciones en chino con calidad exigente.
- El ajuste "uncensored" altera el comportamiento de rechazo; conviene verificar la política de seguridad en producción, pese a las 24/24 líneas rojas reportadas.
- La licencia MIT del modelo cuantizado no sustituye necesariamente los términos del modelo base Qwen4-35B-A3B, que no se detallan en la información disponible.
- No se especifica la longitud de contexto real del modelo base; la calibración usó 4096 tokens.
- El stack de ejecución está documentado solo para Apple Silicon y NVIDIA DGX Spark/L4 con CUDA 13; otras plataformas pueden requerir compilación manual.
- El modelo tiene pocas descargas (4.265) y likes (2); la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/wenzhouwu/Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF
- Repositorio GitHub (rama qianwen-data): https://github.com/fodelf/YoungAi/tree/qianwen-data
- Detalles técnicos: docs/QWEN4_TECHNICAL.md dentro del repositorio del modelo
- README en chino: README.zh-CN.md dentro del repositorio del modelo
- Instalador: https://huggingface.co/wenzhouwu/Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF/resolve/main/install.sh
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
