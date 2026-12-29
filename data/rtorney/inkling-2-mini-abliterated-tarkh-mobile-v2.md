# RTorney/Inkling-2-Mini-Abliterated-Tarkh-Mobile-v2

## Resumen

Inkling-2-Mini-Abliterated-Tarkh-Mobile-v2 es una variante sin censura del modelo Inkling-2-Mini de thinkingmachines, publicada por RTorney (Ruben Torney) el 29 de diciembre de 2026. Se trata de un MoE disperso con transformer en bucle (24 capas fisicas que se ejecutan como 48 capas logicas mediante 3 iteraciones del bloque [6..18)), con 128 expertos enrutados y top-8 activos, sin poda de expertos.

El modelo aplica una abliteration de rechazos mediante tres mecanismos: un sidecar de direccion (`TSTEER01`, 163 KiB) que permite activar y desactivar el modo sin censura en tiempo de ejecucion, y pesos standalone con la ortogonalizacion de rechazo integrada mediante un solver Rank-3 ALM-TVQ sobre 3.097 tensores que escriben en el flujo residual. La cuantizacion propietaria TARKH001 (TVQ1.5 / TVQ2 / TVQ2.5 / TVQ4) esta preempaquetada para ARM64 (NEON / SDOT / i8mm), x86-64 (AVX2), Android, iOS, macOS, Linux y Raspberry Pi 5.

Es relevante ahora porque demuestra que es posible servir un MoE de ~20B parametros con cuantizacion agresiva en dispositivos sin GPU (moviles, Raspberry Pi 5 de 8 y 16 GB), y porque documenta con auditoria reproducible el problema tecnico de la abliteration en transformers con bucle, donde la direccion de rechazo rota entre iteraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped sparse MoE (transformer en bucle): 24 capas fisicas -> 48 capas logicas via 3 iteraciones de [6..18), 128 expertos enrutados con top-8 |
| Parametros totales | No disponible explicitamente; vocabulario de 200.058 tokens y 2.304 dimensiones residuales (dato derivado de la auditoria) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TARKH001: TVQ1.5, TVQ2, TVQ2.5 y TVQ4 (expertos TVQ1.5/TVQ2/TVQ2.5/TVQ4 y densos TVQ4 segun tier); checkpoint base en BF16+NVFP4 mixto |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tarkh` nativo (TARKH001) y sidecar `.steer` (TSTEER01); el checkpoint upstream esta en safetensors |

Tiers disponibles en el repo (tamano total del repositorio: 23,4 GB):

| Archivo | Tamano (GiB) | Precisicion | Hardware objetivo |
|---|---:|---|---|
| `Inkling-2-Mini-Abliterated-Tarkh-v2-S.tarkh` | 5,786 | TVQ1.5/TVQ2 expertos, TVQ4 densos | Moviles de 8-12 GB, Raspberry Pi 5 8-16 GB |
| `Inkling-2-Mini-Abliterated-Tarkh-v2.tarkh` | 6,633 | TVQ2 expertos, TVQ4 densos | Moviles de 12 GB, Pi 5 16 GB, portatiles |
| `Inkling-2-Mini-Abliterated-Tarkh-v2-L.tarkh` | 9,361 | TVQ2.5/TVQ4 expertos | Gama alta de 16 GB, portatiles, escritorio |
| `Inkling-2-Mini-Tarkh-v2.steer` | 163 KiB | Vector TSTEER01 (18/48 capas logicas) | Compatible con los tiers stock v2-S, v2 y v2-L |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un transformer con bucle que reutiliza el bloque de capas fisicas 6 a 18 en tres iteraciones, lo que da 48 capas logicas con 24 conjuntos de pesos fisicos. En cada capa hay un MoE con 128 expertos enrutados y activacion top-8; no se ha aplicado poda de expertos en esta variante. El checkpoint upstream oficial no es BF16 puro: segun la auditoria del autor, esta en precision mixta BF16+NVFP4 (18,185 GiB en total: 9,492 GiB NVFP4, 4,983 GiB FP8, 0,119 GiB de escalas NVFP4 en expertos enrutados, 3,590 GiB de densos/vision/embeddings/atencion en BF16 y 0,001 GiB en F32). Todos los empaquetados Tarkh v2.1 derivan de ese checkpoint mixto.

La innovacion principal de esta variante es el metodo de abliteration. El autor documenta que un unico vector de rechazo extraido de la primera iteracion no funciona en un transformer con bucle, porque la direccion de rechazo rota entre iteraciones: el coseno entre las direcciones de las capas 13, 23 y 41 es de +0,121, +0,144 y +0,208 respectivamente. Un vector unico deja 4 de 20 rechazos en prompts limite. La solucion combina un analisis SVD de direcciones biproyectadas por capa (18 de las 48 capas logicas, cubriendo las tres iteraciones) con un solver Rank-3 ALM-TVQ en GPU que ortogonaliza los 3.097 tensores que escriben en el flujo residual (`o_proj`, `down` de expertos enrutados y `model.llm.embed.weight`) contra el subespacio ortonormal de las tres iteraciones (3 de 2.304 dimensiones residuales, el 0,13%). Se conservan intactos el 100% de los codebooks PV-Tuned v2.1 y las escalas por fila. La probabilidad de rechazo de calibracion baja del 83,2% al 0,81% con un KL de los prompts inofensivos de 0,0207.

## Capacidades

- Generacion de texto autoregresiva con vocabulario de 200.058 tokens.
- Ejecucion en dispositivos sin GPU: ARM64 con kernels NEON, SDOT e i8mm, y x86-64 con AVX2.
- Seleccion esporadica de expertos (top-8 sobre 128) para reducir el coste de inferencia por token.
- Modo sin censura conmutable en vivo mediante el sidecar `TSTEER01` (`--steer ... --steer-strength 1.0`) o fijado en los pesos de los tiers standalone.
- Cuantizacion en cuatro niveles (TVQ1.5, TVQ2, TVQ2.5, TVQ4) para adaptar el consumo de memoria al dispositivo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Vision u otras modalidades: no disponibles en esta variante (el checkpoint upstream incluye tensores de vision en BF16, pero la variante no declara soporte).

## Casos de uso

- Asistentes locales en movil Android o iOS: con el tier v2-S (5,786 GiB) el modelo cabe en telefonos de 8-12 GB y se ejecuta solo en CPU, sin depender de la nube ni de GPUs dedicadas, lo que permite privacidad total del texto procesado.
- Despliegue en Raspberry Pi 5 de 8 o 16 GB: los tiers v2-S y v2 estan empaquetados para NEON/SDOT/i8mm, lo que permite servir generacion de texto en placas de bajo coste para prototipos, domotica o procesos en el borde.
- Prototipado de aplicaciones de escritorio en Linux, macOS o Windows sobre x86-64: el formato TARKH001 con AVX2 y los tamaños de 6-9 GiB permiten cargarlo en portatiles sin GPU dedicada para tareas de texto en local.
- Investigacion sobre abliteration y alineacion: el repositorio incluye auditoria reproducible (SHA-256 de payload, metricas de deriva de cuantizacion y sidecar reversible) que permite estudiar el efecto de eliminar la negativa en transformers con bucle.
- Evaluacion de cuantizacion extrema en MoE: la comparativa de los tres tiers (TVQ1.5 a TVQ2.5/TVQ4) permite medir el impacto de la precision en la deriva de logits y en la perplejidad con un conjunto de prueba fijo.
- Escenarios de generacion creativa o redaccion sin filtros de negativa: para casos donde la negativa del modelo base bloquea contenido legitimo, el sidecar permite activar modo sin censura sin recomprimir pesos.
- Benchmarking de inferencia en el borde: el autor reporta N=140 por 3 rollouts cerrados y verificacion en Raspberry Pi 5, lo que sirve como referencia metodologica para comparar kernels ARM64.

## Benchmarks y rendimiento

La model card incluye metricas de deriva de cuantizacion en modo teacher-forced (1 paso, 457 posiciones por 200.058 tokens de vocabulario) comparando cada tier con el mismo tamano stock de Tarkh v2.1. El autor advierte de que estas metricas no prueban la calidad de generacion en bucle cerrado; para eso remite a la seccion 4 (N=140 por 3 rollouts) y a la verificacion en Raspberry Pi 5, cuyos datos no aparecen en la informacion proporcionada.

| Tier | Variante | Proyeccion eliminada | Cos repack medio | Fwd KL (media / P95 / P99) | Rev KL / JSD | Top-1 / Top-5 | PPL delta |
|---|---|---:|---:|---:|---:|---:|---:|
| v2-S (5,786 GiB) | Sidecar en vivo | runtime | identico al stock | 0,01073 / 0,04941 / 0,09431 | 0,01100 / 0,00267 | 97,37% / 100,00% | +2,05% (3,561 vs 3,490) |
| v2-S (5,786 GiB) | Rank-3 ALM-TVQ integrado | 94,19% | 0,99449 | 0,04089 / 0,15358 / 0,34822 | 0,04325 / 0,00961 | 94,31% / 99,78% | +4,41% (3,644 vs 3,490) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia segun tier: 5,786 GiB (v2-S), 6,633 GiB (v2), 9,361 GiB (v2-L). Son pesos cuantizados; hay que anadir el espacio de activaciones, la cache KV (tamano no disponible) y el runtime de Tarkh.
- Hardware objetivo declarado: moviles Android e iOS de 8 a 16 GB, Raspberry Pi 5 de 8 y 16 GB, portatiles y sobremesa x86-64. El modelo esta disenado para CPU sin GPU (`cpu-only`, `no-gpu`).
- GPUs recomendadas: no se especifican; la orientacion del proyecto es ARM64 y x86-64 en CPU. El checkpoint upstream ocupa 18,185 GiB y podria cargarse en GPU, pero el autor no publica requisitos de VRAM para esa ruta.
- Opciones de despliegue: runtime Tarkh (repositorio `RubenTorney/tarkh`), con formato nativo `.tarkh` y sidecar `.steer`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se menciona verificacion en Raspberry Pi 5 y 140 rollouts cerrados por 3, sin cifras en el extracto.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTorney/Inkling-2-Mini-Abliterated-Tarkh-Mobile-v2 | No disponible (MoE 128 expertos, top-8, 24 capas fisicas -> 48 logicas) | No disponible | Deriva de cuantizacion publicada; sin benchmarks estandar | Apache-2.0 | Hugging Face, formato .tarkh |
| RTorney/Inkling-2-Mini-Tarkh-Mobile-v2 (stock v2-S/v2/v2-L) | No disponible | No disponible | Referencia de comparacion de la auditoria | No disponible en la informacion | Hugging Face |
| thinkingmachines/Inkling-2-Mini (upstream) | No disponible | No disponible | Checkpoint BF16+NVFP4 de referencia, 18,185 GiB | No disponible en la informacion | Hugging Face, safetensors |

## Limitaciones y advertencias

- La abliteration elimina la negativa del modelo, pero no garantiza seguridad: el contenido generado queda bajo responsabilidad del desplegador. Los filtros de la aplicacion no deben asumirse.
- La auditoria reporta deriva de cuantizacion medible: un incremento de perplejidad del 2,05% con sidecar y del 4,41% con pesos integrados en v2-S. Puede haber perdida de calidad en tareas sensibles.
- Las metricas teacher-forced no demuestran calidad en generacion en bucle cerrado; la documentacion remite a rollouts completos que no figuran en el extracto.
- Precision minima muy agresiva en el tier v2-S (TVQ1.5/TVQ2 en expertos), lo que puede afectar a razonamiento y matematicas.
- El formato `.tarkh` es propietario y solo lo consume el runtime Tarkh; no hay conversiones publicadas a GGUF ni safetensors en el repositorio.
- No hay datos sobre sesgos, idiomas, contexto maximo ni rendimiento en tareas estandar. El vocabulario de 200.058 tokens sugiere cobertura amplia, pero no se documenta oficialmente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 29 de diciembre de 2026: es una publicacion muy reciente y sin validacion de la comunidad.
- La licencia Apache-2.0 la hereda del upstream; el autor del empaquetado no añade restricciones, pero conviene verificar la licencia del checkpoint base y del runtime Tarkh antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RTorney/Inkling-2-Mini-Abliterated-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version stock Tarkh Mobile v2: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile-v2
- Runtime Tarkh (GitHub): https://github.com/RubenTorney/tarkh
- Sitio del autor: https://rubentorney.com
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
