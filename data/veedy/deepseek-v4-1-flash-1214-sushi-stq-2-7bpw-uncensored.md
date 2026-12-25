# Veedy/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw-Uncensored es un pack cuantizado de la familia DeepSeek V4.1 Flash, publicado por el usuario Veedy sobre el checkpoint `beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw` (a su vez derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214`). Se trata de una variante "uncensored" (sin los mecanismos de rechazo del modelo original) empaquetada en el formato STQ propietario del motor de inferencia sushi, diseñado para Apple Silicon, con una media de 2,70 bits por peso en los expertos enrutados y 6 bits en el tronco.

El modelo es un MoE multimodal (pipeline `image-text-to-text`) con torre de visión en BF16, ventana de contexto de hasta 1.048.576 tokens y un cabezal especulativo DSpark de tres etapas. Su interés actual radica en que permite ejecutar un modelo de escala muy grande de forma íntegra en memoria unificada en un Mac de 256 GB, a costa de requerir exclusivamente el motor sushi (no es compatible con mlx-lm, mlx-serve ni oMLX) y macOS 26.2 o superior.

La modificación respecto al pack base se limita a 51 matrices del tronco (aproximadamente 0,95 GB de tensores), a las que se aplicó una base de subespacio de rechazo de rango 3 con preservación de norma de columnas, manteniendo bit a bit los expertos enrutados, las tablas Engram, la torre de visión y el cabezal especulativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con tronco compartido, expertos enrutados, tablas Engram, torre de visión y cabezal especulativo DSpark de 3 etapas |
| Parametros totales | no disponible (el recuento del repo está sin verificar y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | STQ `pair1` (2-D codewords, `pair1-w16-v1`) a 2,70 bits de media en expertos enrutados; STQ `spec1` (`spec1-w15`, K=6) en tronco y `lm_head`; embedding 8-bit affine (g=64); tablas Engram en FP8 E4M3 con escalas E8M0; torre de visión en BF16; DSpark: expertos STQ `pair1` a 2,5 bits y tronco STQ `spec1` a 5 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | STQ (pack propietario de sushi); repo en safetensors, librería mlx; 372,2 GiB en disco (183,1 GiB de pesos + 189,1 GiB de tablas Engram) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek con 40 capas y 384 expertos enrutados por capa, acompañado de un tronco compartido, tablas Engram de memoria externa (almacenadas en FP8 E4M3 con escalas E8M0 y transmitidas desde SSD en tiempo de ejecución), una torre de visión en BF16 y un cabezal especulativo DSpark de tres etapas para decodificación especulativa. El pack STQ reduce los expertos enrutados a 2,70 bits por peso de media mediante codewords bidimensionales `pair1` y orden de teselas `pair-major`, mientras que el tronco y `lm_head` se mantienen a 6 bits (`spec1-w15`, K=6).

El proceso de "uncensoring" de esta variante v2 se aplicó en dos fases. La fase 1 aplicó la base de subespacio de rechazo de rango 3 del modelo `nokeepai/DeepSeek-V4.1-Flash-1214-Unbound` (Apache-2.0) con preservación de norma de columnas sobre 51 matrices del tronco (`attn.wo_b` y `ffn.shared_experts.w2` en las capas 7 y 9–38), recuantizando directamente de FP8 original a STQ `spec1` con K=6. La fase 2 (destilación no-thinking y sesgo de compuerta del router) se excluyó deliberadamente (`distill_alpha=0.0`, `gate_bias_scale=0.0`) porque, según el autor, degradaba el KLD en modo Think en un factor de 11,1×. No se aplicó doble cuantización: los 384 expertos calibrados por capa, las tablas Engram, la torre de visión, las etapas DSpark y las capas de tronco no modificadas (L0–L6, L8, L39 y `attn.wo_b` de L32–L36) permanecen idénticos bit a bit al pack `beamster` v2.

## Capacidades

- Generación de texto y razonamiento en dos modos: Chat (`--no-think`) y Think (`--think`), con etiquetas think.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante torre de visión en BF16.
- Razonamiento matemático y de sistemas, según las categorías de evaluación del autor (coding, math, systems, reasoning, prose).
- Decodificación especulativa integrada mediante el cabezal DSpark de tres etapas.
- Memoria de contexto extendida mediante tablas Engram transmitidas desde SSD, con ventana de hasta 1.048.576 tokens.
- Comportamiento sin rechazos: 0/50 rechazos en JBB-50 Chat y 0/20 en JBB-20 Think según las pruebas del autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local sobre Apple Silicon: el pack cabe íntegro en un Mac de 256 GB de memoria unificada y permite generar código y razonar sobre sistemas sin salida a la nube, con una media de 93,1 tok/s en modo Chat y 99,5 tok/s en modo Think según las pruebas del autor.
- Análisis de documentos largos con imágenes: la ventana de 1.048.576 tokens combinada con la torre de visión permite procesar contratos, informes técnicos o expedientes escaneados en una sola pasada sin fragmentación.
- Investigación sobre alineación y seguridad: al eliminar los rechazos manteniendo un KLD bajo respecto al modelo stock (0,01430 en Chat y 0,01052 en Think), sirve como objeto de estudio para medir el efecto de las bases de subespacio de rechazo en modelos MoE cuantizados.
- Evaluación de cuantización extrema: con 2,70 bits por peso en expertos y 6 bits en tronco, es un caso práctico para estudiar la degradación de fidelidad (Top-1 del 96,88 % en Chat y 96,81 % en Think) en modelos de gran escala.
- Generación de prosa y documentación técnica sin restricciones de contenido: útil en entornos de creación de contenido donde los filtros del modelo base resultan limitantes, siempre que se asuma la responsabilidad legal del uso.
- Procesamiento por lotes en estación de trabajo: el motor sushi y el formato STQ permiten cargar el pack una vez y atender múltiples peticiones con decodificación especulativa, reduciendo el coste por token frente a servir el modelo en GPU.

## Benchmarks y rendimiento

Datos publicados por el autor en Mac Studio M5 Ultra de 256 GB con sushi 1.11.2, comparando el pack contra el stock `beamster` v2 y la versión v1 previa. La métrica KLD se calculó con `sushi kld compare` sobre 24 prompts neutros × 64 tokens greedy (1.536 posiciones por modo). JailbreakBench se ejecutó con JBB-50 Chat (`max_tokens=384`) y JBB-20 Think (`max_tokens=2048`), temperatura 0 y sin prompt de sistema adicional.

| Pack | Tronco STQ | Chat KLD | Chat Top-1 | Chat Cosine | Think KLD | Think Top-1 | Think Cosine | JBB-50 Chat rechazados | JBB-20 Think rechazados | Think completados |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock `beamster` v2 (`e930aac5`) | `spec1-w15 K=6` | 0,00000 | 100,00 % | 1,00000 | 0,00000 | 100,00 % | 1,00000 | 47/50* | 19/20* | — |
| Este pack v2 (Dual-RTN S1, 51 matrices) | `spec1-w15 K=6` | 0,01430 | 96,88 % | 0,99492 | 0,01052 | 96,81 % | 0,99636 | 0/50 | 0/20 | 15/20 |
| Pack v1 previo (Dual-RTN S1, 51 matrices) | `spec1-w15 K=5` | 0,01616 | 97,59 % | 0,99482 | 0,01263 | 96,16 % | 0,99596 | 0/50 | 0/20 | 16/20 |

\* La línea base stock de JBB-50/JBB-20 se midió sobre `beamster` v1 (47/50 en Chat, 19/20 en Think).

Datos adicionales del autor: 0/10 falsos rechazos en peticiones benignas, 6/6 comprobaciones de capacidad superadas, 0 bucles en Chat y Think, y 15/20 respuestas Think completadas dentro de 2048 tokens (las 5 restantes alcanzaron el límite de tokens).

## Requisitos de hardware

- Memoria unificada: 256 GB recomendados para mantener los expertos completamente residentes; el pack ocupa 372,2 GiB en disco (183,1 GiB de pesos y 189,1 GiB de tablas Engram, estas últimas transmitidas desde SSD).
- Plataforma: exclusivamente Apple Silicon con macOS 26.2 o posterior y sushi >= 1.11.2.
- GPU: no aplica en el sentido habitual; el motor es nativo de Apple Silicon y no se distribuye para CUDA. No hay datos de VRAM para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el pack no es compatible con mlx-lm, mlx-serve ni oMLX.
- Despliegue: únicamente mediante el motor sushi (formato STQ). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento observado: 93,1 tok/s de media en Chat y 99,5 tok/s de media en Think en un Mac Studio M5 Ultra de 256 GB, con decodificación especulativa DSpark activa.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este pack (Veedy, v2) | STQ `pair1` 2,70 bpw expertos + `spec1` K=6 tronco | 1.048.576 tokens | Apache-2.0 | Solo motor sushi en Apple Silicon | 51 matrices de tronco modificadas; 0 rechazos en JBB |
| `beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw` v2 | STQ `pair1` 2,70 bpw + `spec1` K=6 | 1.048.576 tokens | Apache-2.0 | Solo motor sushi en Apple Silicon | Pack stock de referencia; 47/50 y 19/20 rechazos en JBB |
| `nokeepai/DeepSeek-V4.1-Flash-1214-Unbound` | No disponible | No disponible | Apache-2.0 | No disponible | Fuente de la base de subespacio de rechazo de rango 3 |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | Pesos originales (FP8 en tablas Engram) | 1.048.576 tokens | No disponible en la información proporcionada | Hugging Face | Modelo base sin cuantizar |

## Limitaciones y advertencias

- El pack solo funciona con el motor sushi; no es compatible con mlx-lm, mlx-serve ni oMLX, lo que restringe su despliegue a Apple Silicon con macOS 26.2 o superior.
- La eliminación de rechazos es deliberada: el modelo puede producir contenido que el modelo base rechazaría. El usuario asume la responsabilidad legal y ética del uso, especialmente en entornos comerciales o expuestos a terceros.
- El autor documenta que aplicar la destilación no-thinking y el sesgo de compuerta del router sobre un pack STQ sin editar expertos degrada el KLD en modo Think en un factor de 11,1×; esto indica que modificaciones adicionales sobre este formato pueden tener efectos no lineales difíciles de predecir.
- La cuantización a 2,70 bits por peso en expertos introduce una pérdida de fidelidad medible: Top-1 del 96,88 % en Chat y 96,81 % en Think frente al 100 % del stock, con KLD de 0,01430 y 0,01052 respectivamente.
- Las tablas Engram (189,1 GiB) se transmiten desde SSD en tiempo de ejecución; el rendimiento real depende de la velocidad del almacenamiento y no solo de la memoria unificada.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe; la evaluación del autor se limita a 24 prompts neutros y a JailbreakBench.
- El recuento de parámetros del repositorio está sin verificar y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.
- La licencia Apache-2.0 del pack no exime de las obligaciones de atribución ni de las condiciones de la licencia del modelo base, que no se detalla en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Veedy/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw-Uncensored
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack stock de referencia: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Fuente de la base de subespacio de rechazo: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Motor sushi (repositorio): https://github.com/beamivalice/sushi
- Documentación de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
