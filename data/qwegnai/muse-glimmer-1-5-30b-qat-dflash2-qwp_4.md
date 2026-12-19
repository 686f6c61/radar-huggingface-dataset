# qwegnai/Muse-Glimmer-1.5-30B-QAT-DFlash2-QWP_4

## Resumen

Muse-Glimmer-1.5-30B-QAT-DFlash2-QWP_4 es un paquete de borrador especulativo (speculative drafter) de 5 capas, denominado DFlash-2, publicado por el usuario qwegnai para el motor de inferencia Qwegn. No es un modelo de lenguaje completo, sino un componente auxiliar que acelera la decodificación del modelo cuantizado `qwegnai/Muse-Glimmer-1.5-30B-QAT-QWP_4`, que a su vez deriva de `meta-models/Muse-Glimmer-1.5-30B`. El borrador emplea difusión por bloques (block diffusion) con bloques de 16 tokens y se distribuye en el contenedor propietario QWP1.

El paquete ocupa 1,8 GB en el repositorio y contiene 81 tensores con 2.772.159.744 parámetros, de los cuales el 92,20 % (2.555.904.000 parámetros) está cuantizado en formato Tile16_W4A8_G256 y el 7,80 % (216.255.744 parámetros) permanece en BF16. Reutiliza los tensores `embed_tokens` y `lm_head` del modelo objetivo, por lo que su tamaño efectivo es reducido en comparación con el modelo base de 30B.

Su relevancia es práctica: en Apple Silicon (probado en un M5 Max de 40 núcleos con NAX) eleva el rendimiento de 21,95 tok/s en decodificación serial a 170,59 tok/s con `d=15` y KV en `f16`, un factor de 7,77×, con latencia p50 de 37 ms y 6,38 tokens por ronda. La ficha se centra en este componente y en su modelo objetivo asociado, ya que el repositorio no documenta el modelo base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo de difusión por bloques (block diffusion), 5 capas, sobre transformer con atención de ventana deslizante |
| Parametros totales | 2.772.159.744 (borrador DFlash-2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (sliding_window=2048 en el borrador) |
| Tipos de cuantizacion | Tile16_W4A8_G256 (4 bits pesos / 8 bits activaciones, grupo 256) en el 92,20 % de los parámetros; BF16 en el 7,80 % restante |
| Idiomas soportados | No disponible |
| Licencia | other (hereda los términos de `meta-models/Muse-Glimmer-1.5-30B`, ver LICENSE y USAGE_POLICY.md) |
| Formato de pesos | QWP1 (contenedor propietario de Qwegn), 81 tensores, 1.750.800.846 bytes (1,631 GiB) |

## Arquitectura y entrenamiento

El componente es un borrador especulativo DFlash-2 de 5 capas con `hidden_size=6656`, `intermediate_size=19968`, configuración de atención 32Q/8KV con `head_dim=128` y ventana deslizante de 2048 tokens. La decodificación especulativa se realiza por difusión de bloques con `block_size=16` (equivalente a `d=15` borradores por ronda), núcleo de convolución de tamaño 2, grupo de convolución 16, `selector_rank=256` y `selector_top_k=16`. La alineación de taps usa `tap_layer_offset: +1`, mapeando `target_layer_ids: [1, 13, 25, 37, 49]` a las capas físicas `[2, 14, 26, 38, 50]` del modelo objetivo, con `embed_tokens` en bruto y `unitNormEps: 0.0`.

No se documenta en la información disponible el proceso de entrenamiento del borrador (número de tokens, composición del dataset, uso de RLHF/DPO). Sí se indica que el paquete se descubrió automáticamente junto a `Muse-Glimmer-1.5-30B-QAT-QWP_4` al pasar `--mtp-backend dflash2 --mtp-drafts 15`, y que reutiliza `embed_tokens` y `lm_head` del objetivo. La verificación de paridad con el objetivo se realizó con `llmprobe --full`, reportando 100 % de fidelidad de motor, 36/36 en corrección, 3/3 de determinismo byte-exacto, 36/36 en logprobs y 0 asignaciones en estado estacionario. El soporte de ejecución es Metal 4 con INT8 NAX y respaldo en Metal 3.

## Capacidades

- Aceleración de decodificación especulativa mediante borrador DFlash-2 de 5 capas con bloques de 16 tokens.
- Generación de hasta 15 borradores por ronda (`d=15`), con 6,38 tokens aceptados por ronda en el caso medido.
- Reutilización de `embed_tokens` y `lm_head` del modelo objetivo, sin necesidad de pesos duplicados.
- Compatibilidad con modos de KV cache `f16`, `q8` y `q4`.
- Integración con el motor Qwegn en Apple Silicon (Metal 4 INT8 NAX, con fallback a Metal 3).
- Descubrimiento automático junto al modelo objetivo mediante el flag `--mtp-backend dflash2`.
- No dispone de capacidades propias de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: esas capacidades residen en el modelo objetivo `Muse-Glimmer-1.5-30B`, no en este borrador.
- Idiomas soportados: no disponible.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: el borrador se carga junto a `Muse-Glimmer-1.5-30B-QAT-QWP_4` y multiplica el throughput por 7,77× (de 21,95 a 170,59 tok/s) en un M5 Max, lo que hace viable la generación interactiva de un modelo de 30B en un portátil.
- Servidores de desarrollo con presupuesto de memoria ajustado: el borrador añade solo 1,631 GiB de pesos y unos 2,12 GiB de RSS adicionales (de 13,80 a 15,92 GiB), por lo que cabe en máquinas con 32 GB de memoria unificada.
- Evaluación de calidad de decodificación especulativa: la verificación con `llmprobe --full` (36/36 de corrección, determinismo byte-exacto y logprobs coincidentes) permite usar el paquete como referencia para validar implementaciones de decodificación especulativa.
- Despliegue de asistentes de código en local: el ejemplo de la model card (`--prompt "Write a Swift LRU cache."`) muestra el uso típico de generación de código con el modelo objetivo, donde el borrador reduce la latencia p50 de 45 ms a 37 ms.
- Modo sin visión ni thinking: los flags `--no-load-vision --no-thinking` permiten ejecutar el objetivo con el borrador en escenarios de solo texto, ahorrando memoria y evitando el coste de las etiquetas think.
- Comparación de configuraciones de KV cache: el paquete permite medir el compromiso entre precisión y velocidad (`f16` a 170,59 tok/s, `q8` a 145,20 tok/s, `q4` a 158,16 tok/s) para elegir la configuración adecuada en producción.
- Investigación sobre difusión por bloques aplicada a decodificación especulativa: los parámetros documentados (`block_size=16`, `conv_kernel_size=2`, `selector_rank=256`, `selector_top_k=16`) sirven como referencia reproducible para experimentos con borradores de este tipo.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son los del borrador DFlash-2 medidos en un Apple M5 Max de 40 núcleos con NAX y KV en `f16`, comparados con la decodificación serial del modelo objetivo:

| Configuracion | Throughput | Latencia (p50) | Tokens / ronda | RSS | Speedup |
|---|---:|---:|---:|---:|---:|
| Baseline serial (`d=0`) | 21,95 tok/s | 45 ms | 1,00 | 13,80 GiB | 1,00× |
| DFlash-2 (`d=15`, `f16` KV) | 170,59 tok/s | 37 ms | 6,38 | 15,92 GiB | 7,77× |
| DFlash-2 (`d=15`, `q4` KV) | 158,16 tok/s | 37 ms | 5,93 | 15,81 GiB | 7,21× |
| DFlash-2 (`d=15`, `q8` KV) | 145,20 tok/s | 37 ms | 5,43 | 15,85 GiB | 6,62× |
| `llmprobe` predecible (`f16`, `d=15`) | 490,7 tok/s | — | 7,65–7,83 | 15,92 GiB | 8,07× |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica de calidad reportada es la paridad con el objetivo: 100 % de fidelidad de motor, 36/36 de corrección, 3/3 de determinismo byte-exacto y 36/36 de coincidencia en logprobs.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,631 GiB para los pesos del borrador (1.750.800.846 bytes) y un RSS total de 15,92 GiB con el modelo objetivo cargado y KV en `f16` (frente a 13,80 GiB en modo serial).
- GPU recomendadas: Apple Silicon con Metal 4 e INT8 NAX (el caso medido es un M5 Max de 40 núcleos). Existe respaldo para Metal 3.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos 32 GB de memoria unificada; no hay datos para GPUs NVIDIA o AMD.
- Opciones de despliegue: motor Qwegn (`qwg pull`, `qwg run`) con los flags `--kv-mode f16|q8|q4`, `--mtp-backend dflash2` y `--mtp-drafts 15`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 37 ms de latencia p50 y 170,59 tok/s con `d=15` y KV en `f16`; hasta 490,7 tok/s en entradas predecibles con `llmprobe`.
- Almacenamiento: el repositorio ocupa 1,8 GB.

## Comparativa con modelos similares

No se dispone de información sobre borradores especulativos comparables (EAGLE, Medusa, n-gram drafting u otros) en los datos proporcionados, por lo que la comparación con alternativas no está disponible. Como referencia del propio ecosistema, el paquete se compara con la decodificación serial del modelo objetivo (`d=0`), que rinde 21,95 tok/s frente a los 170,59 tok/s del borrador con `d=15` en `f16`.

## Limitaciones y advertencias

- El paquete es un borrador especulativo, no un modelo autónomo: no puede generar texto por sí solo y requiere `Muse-Glimmer-1.5-30B-QAT-QWP_4` y el motor Qwegn.
- Dependencia de software propietario: el contenedor QWP1 y la librería `qwegn` no son formatos estándar (safetensors, GGUF), lo que limita la portabilidad fuera del ecosistema Qwegn.
- Soporte de hardware restringido: solo se documenta Apple Silicon con Metal 4/Metal 3; no hay datos de rendimiento en NVIDIA, AMD ni CPU.
- Licencia `other` heredada de `meta-models/Muse-Glimmer-1.5-30B`: es necesario revisar `LICENSE` y `USAGE_POLICY.md` antes de cualquier uso comercial, ya que las condiciones no están detalladas en la información disponible.
- El rendimiento reportado (7,77×) se midió en un único hardware (M5 Max de 40 núcleos) y con KV en `f16`; el factor de aceleración depende de la tasa de aceptación de borradores y puede degradarse en dominios impredecibles (el caso `llmprobe` predecible alcanza 8,07×, pero no se reportan casos adversos).
- El borrador añade unos 2,12 GiB de RSS sobre el baseline serial, lo que puede ser crítico en equipos con memoria unificada justa.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática del borrador; estas propiedades dependen del modelo objetivo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; se trata de un artefacto reciente y sin validación comunitaria independiente.
- No se documenta el proceso de entrenamiento del borrador, por lo que no es posible evaluar su robustez fuera de las condiciones verificadas con `llmprobe`.

## Enlaces

- Repositorio del borrador: https://huggingface.co/qwegnai/Muse-Glimmer-1.5-30B-QAT-DFlash2-QWP_4
- Modelo objetivo: https://huggingface.co/qwegnai/Muse-Glimmer-1.5-30B-QAT-QWP_4
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor Qwegn: https://github.com/qwegnai/qwegn
