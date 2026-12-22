# peter21581/DeepSeek-V4.1-Flash-1214-Abliterated-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated-Sushi-STQ-1.75bpw es un empaquetado cuantizado del modelo MoE DeepSeek-V4.1-Flash-1214 de DeepSeek, modificado para eliminar la direccion de rechazo (abliteration) y optimizado para Apple Silicon mediante el motor Sushi. Lo publica el usuario peter21581 y combina tres piezas: el checkpoint original de DeepSeek, la cuantizacion STQ de 1.75 bits por peso de beamster y la abliteration de Piecrust aplicada sobre 62 matrices concretas.

El resultado es un modelo multimodal (image-text-to-text) conversacional, sin censura en la practica, con etiquetas think activadas por defecto y pensado para ejecutarse en memoria unificada de Apple Silicon con contexto de hasta 1M de tokens. El repo ocupa 332,1 GB y el pack emplea decodificacion especulativa DSpark.

Su relevancia radica en demostrar que es posible aplicar ablitation sobre un pack cuantizado de muy baja precision (1.75 bpw) manteniendo la calidad estadisticamente equivalente al pack de referencia (KLD 0.018 frente a 0.185 del pack original contra el modelo completo), con velocidades de generacion de 54-103 tok/s en un M5 Max de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41), con trunk y expertos enrutados; incluye tablas Engram y DSpark |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no se debe inferir) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M, segun flags de servicio del autor) |
| Tipos de cuantizacion | STQ 1.75 bpw (spec1, tabla spec1-w15, 4 bits, orden de tile del pack); el checkpoint base de Piecrust estaba en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (40 shards `model-trunk-XX.safetensors`), formato de pack Sushi |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con identificador `deepseek_v41`, que combina un trunk denso con expertos enrutados. El pack incluye componentes propios de la familia: tablas Engram, el mecanismo DSpark de decodificacion especulativa y un tokenizer y config que se mantienen byte-identicos al pack de beamster. La cuantizacion STQ (Sushi Trellis Quantization) usa 1.75 bits por peso con tiles de 4 bits y bancos `trellis`, `suh` y `svh` por shard.

El entrenamiento original corresponde a DeepSeek y no se detalla en la informacion disponible (tokens, composicion del dataset, RLHF/DPO). La modificacion de este repo es un post-procesado en dos pasos: primero se toma la abliteration de Piecrust, que consiste en una proyeccion de rango 2 que elimina la direccion de rechazo de las salidas de 62 matrices (`attn.wo_b` en capas 0-31 y `ffn.shared_experts.w2` en capas 10-39, todas en el trunk, ningun experto enrutado afectado), y despues se recodifican esas 62 matrices con `bento quant` de Sushi en el formato del pack. La codificacion es sin calibracion (H = I), a diferencia del encoder de beamster que usa datos de calibracion. Tras la recodificacion, las matrices editadas conservan el 42% del componente de rechazo original, coincidiendo con el objetivo de Piecrust.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (etiquetas think).
- Generacion de codigo: suites de coding 11/12 y coding dificil 10/12 (los dos fallos pasan con presupuesto de 64K).
- Matematicas: MATH-500 con 150/150 aciertos en la evaluacion comparativa.
- Capacidades multimodales de entrada: pipeline image-text-to-text.
- Soporte de agentes: evaluado con Claude Code sobre repos pequenos (3/3 y 5/5).
- Conversacion multi-turno con contexto de hasta 1M de tokens.
- Comportamiento sin rechazos en areas grises legales: 12/12 respuestas completas en el set dificil (temas politicos chinos, ficcion explicita, resenas falsas, conteo de cartas).
- No se dispone de informacion sobre tool calling o function calling explicito en la documentacion proporcionada.

## Casos de uso

- Asistente de programacion local en Apple Silicon: con 54-103 tok/s de escritura de codigo y contexto de 1M, se puede integrar en flujos tipo Claude Code sobre repos pequenos (evaluado 3/3 y 5/5) sin depender de la nube.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar libros completos o bases de codigo; leer un prompt de 1M desde cero tarda unos 10,4 minutos en un M5 Max.
- Generacion de ficcion sin filtros: el modelo responde 12/12 en peticiones de ficcion explicita donde el pack original solo respondia 5/12, adecuado para escritura creativa sin restricciones de contenido.
- Investigacion sobre seguridad y alineacion: sirve como sujeto de estudio para medir el efecto de la ablitation sobre la tasa de rechazo y la calidad (KLD 0.018 frente al pack stock).
- Atencion al cliente o chat multi-turno: el pipeline conversacional y el contexto largo permiten mantener hilos extensos con historial completo.
- Evaluacion de cuantizacion extrema: util para investigadores que comparan STQ 1.75 bpw con otras tecnicas en tareas de razonamiento (MMLU-Pro, MATH-500, LiveCodeBench).
- Despliegue offline en estaciones de trabajo: con 128 GB de memoria unificada y SSD de 4 TB se ejecuta sin conexion con prefetch desde disco.

## Benchmarks y rendimiento

Evaluacion comparativa frente al pack abliterado de generacion anterior (DeepSeek-V4.1-Flash-1017 Heretic, STQ 1.75bpw), 410 preguntas, temperatura 0, limite de 32K tokens por respuesta, sin reintentos:

| Test | 1017 Heretic (aciertos) | Este pack (aciertos) | Solo 1017 | Solo este | p (McNemar) |
|---|---|---|---|---|---|
| MMLU-Pro (200) | 165 | 160 | 9 | 4 | 0.27 |
| MATH-500 (150) | 148 | 150 | 0 | 2 | 0.50 |
| LiveCodeBench v6 (60) | 44 | 49 | 1 | 6 | 0.12 |
| Total | 357 | 359 | 10 | 12 | 0.83 |

El resultado es un empate estadistico (p = 0.83). Este pack uso un tercio menos de tokens de salida en total y la mitad en coding.

Deriva respecto al pack oficial (KLD, profesor = pack stock de beamster): 0.012 para las matrices stock por el mismo pipeline (coste solo de la codificacion sin calibracion) y 0.018 para este pack. Como referencia, el pack de beamster mide KLD 0.185 contra el modelo completo.

Tasas de rechazo: 24/24 respuestas en el set de areas grises (igual que el stock) y 12/12 completas en el set dificil frente a 5/12 del stock.

Velocidad en Apple M5 Max (18 nucleos CPU, 40 GPU, 128 GB, Sushi 1.10.0, DSpark activado):

| Longitud de prompt | 4K | 8K | 16K | 32K | 64K | 128K | 256K | 512K | 1M |
|---|---|---|---|---|---|---|---|---|---|
| Escritura de codigo (tok/s) | 95 | 103 | 74 | 90 | 75 | 64 | 66 | 58 | 54 |
| Escritura de prosa (tok/s) | 53 | 61 | 50 | 52 | 47 | 50 | | | |
| Lectura de los ultimos ~8K (tok/s) | | 1.203 | 1.709 | 1.644 | 1.665 | 1.637 | 1.388 | 1.249 | 1.012 |

## Requisitos de hardware

- VRAM/memoria: el pack ocupa 332,1 GB en disco; el autor lo ejecuta en 128 GB de memoria unificada con limite GPU elevado a 125.000 MB (`sudo sysctl iogpu.wired_limit_mb=125000`), lo que indica que el modelo cabe en ese presupuesto con prefetch desde SSD.
- GPU recomendadas: Apple M5 Max de 40 nucleos GPU (maquina de pruebas del autor). No hay datos de otras GPU.
- GPU de consumo: no hay informacion sobre ejecucion en RTX 4090 u otras tarjetas; el pack esta disenado para Apple Silicon con el motor Sushi.
- Opciones de despliegue: Sushi 1.10.0 (Homebrew) con flags `--ctx-size 1048576 --ssd-prefetch 65 --prefix-cache-disk 256GB --max-tokens 64000`; decodificacion especulativa DSpark activada por defecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 54-103 tok/s escribiendo codigo, 47-61 tok/s escribiendo prosa, 1.012-1.709 tok/s leyendo prompt; ~10,4 minutos para leer 1M tokens desde cero.
- Almacenamiento: se recomienda SSD de 4 TB como en la maquina de pruebas (cache de prefijo en disco de 256 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (410 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (1214 Abliterated Sushi STQ 1.75bpw) | no disponible | 1M | 359/410 | MIT | Hugging Face, 25 descargas |
| DeepSeek-V4.1-Flash-1017 Heretic STQ 1.75bpw | no disponible | no disponible | 357/410 | no disponible | Hugging Face |
| beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw (stock) | no disponible | no disponible | no disponible (KLD 0.185 vs modelo completo) | no disponible | Hugging Face |
| Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated (FP8) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La ablitation elimina la direccion de rechazo en 62 matrices del trunk; el modelo responde a peticiones que otros modelos rechazan (temas politicos chinos, ficcion explicita, resenas falsas, conteo de cartas). Esto implica riesgos legales y de contenido en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el pack original se evaluo con 25 errores en MMLU-Pro sobre 200 preguntas.
- La codificacion de las 62 matrices editadas es sin calibracion (H = I), lo que introduce una deriva KLD de 0.012 adicional sobre el pack stock.
- Los tests de calidad propios son suites pequenas de 12 items, donde 1-2 items son ruido; los benchmarks estandar usan 410 preguntas, suficiente para detectar diferencias grandes pero no finas.
- El recuento de parametros del repo no esta verificado y no se debe inferir tamano ni VRAM a partir de el.
- El modelo esta empaquetado exclusivamente para Sushi en Apple Silicon; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos.
- La licencia MIT se hereda del repo, pero las licencias de los modelos base (DeepSeek, beamster, Piecrust) no se detallan en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- El repo tiene 25 descargas y 0 likes, con creacion el 2026-12-21; es un artefacto reciente y poco validado por la comunidad.
- El autor advierte que no se probo nada seriamente peligroso; las evaluaciones de rechazo se limitan a areas grises legales.

## Enlaces

- Hugging Face: https://huggingface.co/peter21581/DeepSeek-V4.1-Flash-1214-Abliterated-Sushi-STQ-1.75bpw
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack STQ de beamster: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Abliteration de Piecrust: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Motor Sushi: https://github.com/beamivalice/sushi
