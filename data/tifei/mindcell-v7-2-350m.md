# Tifei/MindCell-v7.2-350M

## Resumen

MindCell v7.2 350M es un modelo de lenguaje autoregresivo desarrollado por Tifei que propone una arquitectura homogénea de un solo subcapa por bloque, sin FFN separado ni convoluciones cortas, en la que la atención local y la memoria asociativa comparten un mismo bloque residual sobre la hipersfera unitaria L2. El modelo tiene 352,6 millones de parámetros únicos (L=24, d=1024, r=1184, W=32, H_a=8, d_k=128, d_v=64) y se entrenó desde cero sobre 1.000 millones de tokens únicos de FineWeb-Edu, Cosmopedia, FineMath y Code con el tokenizador BPE de GPT-2 (V=50.304).

Su relevancia radica en el compromiso entre coste de estado y calidad: mantiene un estado persistente constante de 9,09 MiB por secuencia desde 2K hasta 64K tokens, con un pico de 1.221 MiB de VRAM en una RTX 4060 de 8 GB, lo que permite decodificación en streaming de 64K tokens en hardware de consumo. El repositorio incluye además dos checkpoints complementarios: una transferencia GDN-D de 327,2M parámetros y un modelo de chat SFT de 125M parámetros.

La evaluación publicada por el autor se limita a perplejidad y tareas de lenguaje hasta 8K tokens; el benchmark de 64K mide estabilidad de ejecución en streaming, huella de memoria y throughput, no calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer lineal de subcapa unica (MindCell): atencion local W=32 + estado asociativo WY-Delta con regla delta, QK compartido y shift=1 (read-before-write) + mezclador trilineal cubico sin activacion (u ⊙ v ⊙ (1 + d_g)); sin FFN ni ShortConv1d |
| Parametros totales | 352,6M unicos (checkpoint MindCell 350M); 327,2M (GDN-D Transfer); 123,8M (MindCell-125M SFT) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento con T=2048; evaluacion de calidad hasta 8K; ejecucion en streaming verificada hasta 64K con estado constante |
| Tipos de cuantizacion | No disponible (checkpoints en BF16/FP32 segun el estado persistente indicado) |
| Idiomas soportados | Ingles (segun la model card: `language: en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); repositorio de 3,4 GB; kernels Triton personalizados incluidos en el codigo |

## Arquitectura y entrenamiento

MindCell sustituye la pila habitual de atencion + FFN por un bloque unico sobre la esfera L2 unitaria. Cada bloque combina tres componentes: atencion local de ventana W=32 (3,00 MiB de estado), un estado asociativo WY-Delta con regla delta, QK compartido y desplazamiento shift=1 en modo lectura-antes-de-escritura (6,00 MiB de estado S mas 0,09 MiB de k_prev), y un mezclador trilineal cubico sin funciones de activacion ReLU/GELU/SiLU en el nucleo. El estado persistente total es de 9,09 MiB por secuencia y no crece con la longitud: de 2K a 64K tokens se mantiene constante.

El entrenamiento se realizo sobre 1.000 millones de tokens unicos (FineWeb-Edu, Cosmopedia, FineMath y Code) con BPE de GPT-2 (V=50.304) y T=2048, semilla 2026. No se menciona RLHF ni DPO en la informacion disponible; el checkpoint de 125M recibio un SFT ligero de instrucciones en ingles que bajo la perplejidad de validacion de 9,65 a 7,85. El autor documenta hallazgos mecanisticos: alinear W_k(0) := W_q(0) en el paso 0 reduce la perplejidad a 2K un 6,56% en 50M y un 8,66% en 125M, y conservar ShortConv1d+SiLU mejora la perplejidad a 2K pero reduce la ganancia de memoria solo-estado a 8K entre un 32,5% y un 61,1%.

## Capacidades

- Generacion de texto autoregresiva en ingles con modelado de lenguaje hasta 8K tokens evaluados.
- Decodificacion en streaming de hasta 64K tokens con estado persistente constante (9,09 MiB en MindCell, 6,09 MiB en GDN-D, 2,67 MiB en la variante 125M).
- Memoria asociativa de largo alcance mediante estado delta-rule, con ganancias medidas en intervenciones de estado a 8K (posicion 6144).
- Checkpoint de chat con SFT ligero de instrucciones en ingles (MindCell-125M).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Procesamiento de documentos largos en streaming: el estado constante de 9,09 MiB permite recorrer secuencias de 64K tokens en una GPU de 8 GB sin crecimiento de memoria, adecuado para resumen o extraccion sobre textos extensos en ingles.
- Investigacion en arquitecturas recurrentes lineales: el repositorio incluye checkpoints comparativos (Pure Gated DeltaNet, nGPT-Llama, Modern Llama, GDN+SWA) con el mismo flujo de entrenamiento de 1.000M tokens, lo que permite reproducir ablaciones controladas.
- Evaluacion de kernels Triton: los kernels personalizados de atencion lineal y regla delta pueden integrarse en pipelines propios para medir throughput y huella de memoria frente a implementaciones de referencia.
- Prototipado de asistentes conversacionales ligeros: el checkpoint MindCell-125M SFT (123,8M, estado de 2,67 MiB) sirve para experimentos de dialogo en ingles en entornos con recursos limitados.
- Despliegue en portatiles con GPU de consumo: con 1.221 MiB de pico de VRAM en RTX 4060, el modelo cabe en tarjetas de 8 GB y permite pruebas locales de inferencia a 46,8 tok/s en 64K (91,8 tok/s en GDN-D).
- Estudio de alineacion de claves de escritura: los scripts de transferencia GDN (mindcell/gdn_transfer.py) permiten replicar la inicializacion W_k(0) := W_q(0) y medir su efecto en perplejidad sobre modelos de 50M y 125M.

## Benchmarks y rendimiento

Los datos publicados comparan seis modelos de ~350M con el mismo tokenizador y flujo de 1.000M tokens:

| Modelo (350M) | Val4 ↓ | Held-out 4-Dom (444/410 estricto) ↓ | Held-out 8K Tail-256 (28 docs) ↓ | lm-eval Mix8 / Acc8 / Norm8 ↑ | LAMBADA ↑ | Estado y decodificacion a 64K en RTX 4060 |
|---|---:|---:|---:|---:|---:|---|
| MindCell (353M, 1 subcapa) | 8,537 | 10,353 / 10,264 | 26,645 | 47,75 / 45,30 / 46,03 | 19,00% | 9,09 MiB / 46,8 tok/s |
| GDN-D (327M, 2 subcapas) | 8,484 | 10,349 / 10,236 | 26,399 | 47,65 / 45,16 / 45,88 | 17,54% | 6,09 MiB / 91,8 tok/s |
| Gated DeltaNet Pure (353M) | 8,494 | 10,390 / 10,284 | 27,577 | 47,90 / 45,46 / 45,90 | 19,27% | 6,35 MiB / 65,6 tok/s |
| nGPT-Llama local (353M) | 8,326 | 10,068 / 9,967 | 34,139 (2K: 26,312) | 47,84 / 45,47 / 45,61 | 21,99% | OOM a 64K (1,5 GiB a 16K) |
| Modern Llama (353M) | 8,779 | 10,584 / 10,446 | 40,919 | 46,76 / 44,76 / 44,73 | 20,92% | OOM a 64K (1,5 GiB a 16K) |
| Gated DeltaNet + SWA (353M) | 8,909 | 10,926 / 10,810 | 29,330 | 47,16 / 44,69 / 45,26 | 17,87% | 9,35 MiB / 30,6 tok/s |

Resultados de la transferencia GDN-D frente a Pure GDN: reduccion de 25,5M parametros (-7,2%), mejora de perplejidad a 8K (26,399 frente a 27,577), ganancia de memoria solo-estado a 8K de 2,1 a 2,5 veces, entrenamiento un 21% mas rapido y decodificacion un 40% mas rapida a 64K. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM pico medida: 1.221 MiB para MindCell en decodificacion a 64K; 718 MiB para GDN-D a 64K, ambas en RTX 4060 de 8 GB.
- Estado persistente por secuencia: 9,09 MiB (MindCell 350M), 6,09 MiB (GDN-D 327M), 2,67 MiB (MindCell-125M), constante de 2K a 64K.
- GPU recomendadas: RTX 4060 o superior para el checkpoint de 350M; las variantes de atencion completa comparativas (nGPT-Llama, Modern Llama) agotan memoria a 64K incluso con 8 GB (1,5 GiB a 16K).
- Cabe en GPU de consumo: si, con 8 GB de VRAM para los checkpoints de 350M y 125M.
- Opciones de despliegue: PyTorch con los kernels Triton del repositorio; vLLM, llama.cpp, Ollama y TGI no estan documentados como soportados en la informacion disponible.
- Throughput medido (RTX 4060, 64K): 46,8 tok/s en MindCell, 91,8 tok/s en GDN-D, 65,6 tok/s en Pure GDN, 30,6 tok/s en GDN+SWA. No se informa latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento 8K Tail PPL ↓ | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| MindCell (Tifei) | 352,6M | Entrenado a 2K, streaming a 64K | 26,645 | MIT | Hugging Face + repo GitHub |
| GDN-D Transfer (Tifei) | 327,2M | Entrenado a 2K, streaming a 64K | 26,399 | MIT (mismo repo) | Hugging Face + repo GitHub |
| Gated DeltaNet Pure (referencia) | 353M | 64K en streaming | 27,577 | MIT (mismo repo) | Incluido en el repo de MindCell |
| nGPT-Llama local | 353M | Full attention, OOM a 64K en 8 GB | 34,139 | MIT (mismo repo) | Incluido en el repo de MindCell |
| Modern Llama | 353M | Full attention, OOM a 64K en 8 GB | 40,919 | MIT (mismo repo) | Incluido en el repo de MindCell |

## Limitaciones y advertencias

- La evaluacion de calidad del lenguaje llega solo hasta 8K tokens; la ejecucion a 64K demuestra estabilidad de streaming y memoria, no calidad de modelado.
- Modelo entrenado unicamente con 1.000 millones de tokens: el conocimiento factual y las capacidades de razonamiento son limitados a esta escala y corpus (predominantemente ingles academico y de codigo).
- Idiomas: solo ingles documentado; no hay datos de rendimiento en castellano ni en otros idiomas.
- La perplejidad de validacion de los checkpoints es alta (8,5-26,6 segun conjunto), lo que anticipa un riesgo elevado de alucinacion en generacion libre; el SFT de chat existe solo en la variante de 125M.
- No se documenta soporte de tool calling, function calling ni uso en agentes; los casos de uso conversacionales o de herramientas requieren validacion previa.
- El repositorio pesa 3,4 GB y los checkpoints se distribuyen como archivos .pt de PyTorch; no hay versiones GGUF cuantizadas publicadas, lo que limita el despliegue fuera de entornos PyTorch/Triton.
- Licencia MIT: permite uso comercial, pero el modelo se publica sin garantia y con 314 descargas y 1 like en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- Las etiquetas de razonamiento y los mecanismos de modo pensamiento no estan presentes en los checkpoints publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Tifei/MindCell-v7.2-350M
- Repositorio de codigo: https://github.com/DaGouzi007-dst/MindCell
