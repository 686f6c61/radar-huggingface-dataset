# yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw es una cuantizacion EXL3 de 1,93 bits por peso del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario yash456k. El objetivo declarado del checkpoint es ejecutar un modelo de etiqueta "30B" en GPU de consumo de 8 GB (en concreto, RTX 4060 Laptop con 16 GB de RAM) mediante streaming de pesos por PCIe y un asistente de decodificacion especulativa (DFlash-2) de 439 MiB.

La cuantizacion emplea el esquema SC-QAD (quantization-aware distillation segun la nomenclatura del autor) con ExLlamaV3 como libreria y formato de pesos safetensors. Los metadatos del Hub registran 5.204.654.464 parametros de pesos completos, un tamano de repositorio de 10,4 GB y licencia Apache-2.0, heredada del modelo base.

Su relevancia es practica: demuestra que un modelo de ~5,2 mil millones de parametros cuantizado a ~1,93 bpw puede alcanzar entre 98,9 y 191,6 tokens/s en tareas de codigo y edicion de ficheros sobre una GPU de 8 GB, con un pico de memoria de motor de ~1,33 GiB a 16K y recuperacion exacta en una prueba de aguja en pajar de 256K (261.888 tokens, solo recuperacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura base del modelo Muse-Glimmer 1.5; detalles no disponibles) |
| Parametros totales | 5.204.654.464 (metadatos del Hub para el checkpoint cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 261.888 tokens verificados en recuperacion (Needle-in-a-Haystack exacto); configuracion objetivo habitual 4K-16K en 8 GB |
| Tipos de cuantizacion | EXL3 SC-QAD a 1,93 bits por peso (target del repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria exllamav3); existe un pack derivado de fichero unico en formato .basalt |

## Arquitectura y entrenamiento

La ficha corresponde a un checkpoint cuantizado, no a un entrenamiento desde cero. El modelo base es meta-models/Muse-Glimmer-1.5-30B, del que no se dispone en la informacion proporcionada datos de arquitectura interna, numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF/DPO.

El proceso de cuantizacion es SC-QAD aplicado sobre EXL3 (ExLlamaV3), con un objetivo de 1,93 bits por peso. El autor etiqueta el modelo con los descriptores "tool-calling" y "agentic", lo que indica que el base model esta orientado a uso de herramientas y flujos de agente. Como innovaciones tecnicas relevantes del ecosistema de despliegue, la model card describe:

- Decodificacion especulativa con un asistente DFlash-2 de 439 MiB (Win8GB), con verificacion greedy exacta y `--spec 16`.
- Streaming de pesos por PCIe con 429,6 MiB a 4K y 543-555 MiB a 16K (espera expuesta de 3,11 ms en codigo y 5,14 ms en chat).
- Cero lectura desde SSD durante las peticiones (0,70 GiB de lecturas totales del proceso Linux en 191 peticiones cronometradas, con embeddings en mmap).
- El runner `load_plan.cpp` de Basalt-Ada fuerza 1 sesion de texto activa en paquetes EXL3: VRAM adicional reduce el staging por PCIe y amplia el contexto en tarjeta, no anade sesiones concurrentes.

## Capacidades

- Generacion de texto, chat multi-turno y codigo en Python (HumanEval+ ejecutado sobre el modelo).
- Edicion guiada de ficheros y reescritura de JSONL (191,6 y 172,0 tok/s a 4K; 196,9 y 140,2 tok/s a 16K).
- Tool calling y funcionamiento agentico (etiquetas del autor `tool-calling`, `agentic`; hay un "synthetic tool transcript" en las pruebas de humo).
- Recuperacion de informacion en contextos largos: Needle-in-a-Haystack exacto a 261.888 tokens en modo solo recuperacion.
- Decodificacion especulativa con asistente DFlash-2 y verificacion greedy exacta.
- No se dispone de evidencia de capacidades de vision, audio ni de modo de razonamiento con etiquetas think.

## Casos de uso

- Autocompletado y generacion de codigo Python en local: sobre una RTX 4060 Laptop de 8 GB mantiene 98,9 tok/s ponderados en tareas Python frescas a 4K (101,1 de mediana, pico de 149,8), suficiente para completado interactivo en editor.
- Edicion de ficheros y reescritura de JSONL en pipelines de datos: 191,6 y 172,0 tok/s a 4K, y 196,9 y 140,2 tok/s a 16K, con memoria de motor de ~1,33 GiB a 16K y 0 GB de streaming desde disco durante las peticiones.
- Evaluacion de calidad de codigo en produccion: HumanEval+ marca 151/164 estricto a 16K (159/164 base a 74,8 tok/s con KV int8; 160/164 a 81,0 tok/s con KV nvfp4), util como generador de codigo en POC con validacion posterior.
- Asistentes de chat locales en portatil: 39,3 tok/s en chat plano con greedy exacto a 4K (44,4 tok/s en dev), operando con 1,33 GiB de RSS de motor y 1.460 MiB RSS en ejecuciones a 4K.
- Agentes de tool calling en entorno de desarrollo: el perfil "synthetic tool transcript" logra 35,44 tok/s de decodificacion y 11,49 tok/s por peticion en prefijos nuevos de 128 IDs, adecuado para bucles de agente de corta duracion.
- Recuperacion documental a gran escala en memoria baja: la prueba de aguja en pajar a 261.888 tokens devuelve resultado exacto con `--kv nvfp4-int8 --kv-resident host`, para cargas de recuperacion donde no se necesita generacion larga.

## Benchmarks y rendimiento

Datos declarados en la model card (RTX 4060 Laptop 8 GB + 16 GB RAM, Windows 11 + WSL2, `--kv int8`, `--spec 16`, commit 55bcc17 salvo indicacion):

| Metrica | Resultado |
|---|---|
| Python fresco held-out (12 x 2, 4K) | 98,9 tok/s ponderado (mediana 101,1; pico 149,8; x1,96 neto) |
| Python fresco dev (4 tareas, 4K) | 115,5 tok/s ponderado (4/4 >= 100 tok/s) |
| Edicion de fichero / JSONL guiados (4K) | 191,6 / 172,0 tok/s (196,9 / 140,2 a 16K) |
| Chat plano, greedy exacto (12 x 2, 4K) | 39,3 tok/s (x2,17 neto; 44,4 dev) |
| HumanEval+ (164 tareas, 16K) | 151/164 estricto; 159/164 base a 74,8 tok/s KV int8; 160/164 a 81,0 tok/s KV nvfp4 |
| Prefill 16K | 51,4 s -> 26,2 s (~314 a ~616 tok/s, x1,96 sin pausas; 65,3 s vs 30,0 s con pausas) |
| Needle-in-a-Haystack 256K | Exacto a 261.888 tokens (`--kv nvfp4-int8 --kv-resident host`) |
| Staging PCIe de pesos | 429,6 MiB a 4K (3,11 ms en codigo, 5,14 ms en chat); 543-555 MiB a 16K |
| RSS pico del motor (16K, tope WSL 4,5/5 GiB) | 1.359 MiB (~1,33 GiB); 3.611 MiB de RAM libre minima Windows |
| Streaming de expertos desde disco | 0 GB durante peticiones (0,70 GiB totales en 191 peticiones) |

Prueba de humo publica con prefijos nuevos de 128 IDs:

| Prefijo | Decode tok/s | Request tok/s |
|---|---:|---:|
| Cold Python LRU | 35,80 | 5,42 |
| Transcript sintetico de herramienta | 35,44 | 11,49 |
| Edicion de fichero Python | 93,71 | 51,36 |
| Reescritura JSONL | 119,74 | 9,70 |
| Prosa creativa | 16,68 | 15,95 |

No se han publicado en la informacion disponible resultados de benchmarks estandarizados (MMLU, GSM8K, etc.) frente a modelos de referencia, solo HumanEval+ y las mediciones de velocidad indicadas.

## Requisitos de hardware

- VRAM: configuración objetivo de 8 GB (RTX 4060 Laptop con 16 GB de RAM del sistema); pico medido de 7.445,33 MiB de toda la GPU en NVML en la ejecucion a 16K.
- Memoria del motor: 1.359 MiB (~1,33 GiB) de RSS pico a 16K con tope WSL de 4,5/5 GiB; 1.460 MiB de RSS en ejecuciones a 4K; 3.611 MiB de RAM libre minima en Windows.
- GPU recomendadas: RTX 4060 Laptop 8 GB validada; el autor referencia "8 GB RTX 40-series" y el build de Basalt-Ada se compila con `CMAKE_CUDA_ARCHITECTURES=89`. A100/H100 no estan probados en la documentacion disponible.
- Opciones de despliegue: ExLlamaV3 1.7.6 con runner Python en Windows (CPython 3.12 x64, CUDA 12.8, Torch 2.9.0); runner nativo Basalt-Ada (`muse-exl3-ada`, comando `basalt serve`); TabbyAPI con el par asistente+modelo sin verificar en Windows ni Linux.
- Latencia y throughput: 98,9 tok/s ponderado en Python fresco a 4K, 39,3 tok/s en chat plano, prefill de 16K en 26,2 s (~616 tok/s) con `--prompt-int8` activado. Las primeras peticiones pueden dominar en solicitudes cortas: el primer batch LRU tardo 20,16 s.
- Ajustes documentados: `--kv int8`, `--spec 16`, `--max-context 4096`, `--max-running 1`, `--prompt-cache 1`, `--vram-reserve-mib 64`; para 256K, `--kv nvfp4-int8 --kv-resident host`.
- Concurrencia: 1 sesion de texto activa por diseno en paquetes EXL3.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw | 5.204.654.464 (metadatos) | EXL3 SC-QAD, 1,93 bpw, safetensors | Hasta 261.888 tokens verificados; 4K-16K objetivo en 8 GB | Apache-2.0 | 185 descargas, 2 likes en Hugging Face |
| yash456k/Muse-Glimmer-1.5-30B-EXL3-1.93bpw-Basalt | Mismo base | Pack de fichero unico .basalt para Basalt-Ada | Igual que el target | Apache-2.0 | Publicado en Hugging Face, referenciado por la model card |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | Pesos base sin cuantizar | no disponible | Apache-2.0 (heredada) | Modelo base referenciado; no se aportan especificaciones en la informacion |
| yash456k/Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB | no disponible (asistente de 439 MiB) | EXL3, asistente de decodificacion especulativa | no disponible | no disponible | Usado junto al target en modo DFlash-2 |

No se dispone en la informacion proporcionada de resultados de benchmark frente a otros modelos cuantizados de tamano comparable.

## Limitaciones y advertencias

- Es una cuantizacion de 1,93 bits por peso: el autor confirma que un shortlist K=256 puede fallar al ganador nativo, y la verificacion con cabeza aproximada solo garantiza coincidencia en los primeros 16 IDs greedy en la prueba de humo.
- Fijado a 1 sesion de texto activa en EXL3 (`load_plan.cpp`): no sirve para servir a multiples usuarios concurrentes.
- La mayoria de mediciones son en entorno Windows 11 + WSL2 con una RTX 4060 Laptop 8 GB; no hay datos de latencia en Linux, A100, H100 ni de integracion verificada con TabbyAPI.
- Incluye pausas termicas en el portatil: el propio autor cuantifica los ratios "excluyendo pausas de refrigeracion", por lo que los rendimientos sostenidos son inferiores a los picos declarados.
- En solicitudes cortas, el primer batch (compilacion + prefill) domina el tiempo, con 20,16 s en el primer batch LRU.
- La recuperacion a 261.888 tokens solo se verifico en modo recuperacion, no de generacion.
- Idiomas soportados no disponibles en la informacion; los benchmarks cubren basicamente Python, JSONL y chat en ingles.
- Riesgo de alucinacion estandar de cualquier modelo generativo; no hay evaluacion publicada en la ficha sobre sesgos ni tasas de alucinacion.
- Licencia Apache-2.0 heredada del base: uso comercial permitido en principio, pero conviene verificar los terminos del modelo base meta-models/Muse-Glimmer-1.5-30B, cuyos metadatos no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pack Basalt: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-EXL3-1.93bpw-Basalt
- Asistente Win8GB DFlash-2: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB
- Runner Basalt-Ada: https://github.com/Yash456k/Basalt-Ada
- Documentacion EXL3 de Muse-Glimmer en Basalt-Ada: https://github.com/Yash456k/Basalt-Ada/blob/muse-exl3-ada/docs/models/museglimmer-exl3.md
- Repositorio EXL3 ToolCal: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal
- Guia de configuracion Windows 8 GB: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal/blob/main/exl3_8gb_turbo/README.md
- Guia de reproduccion: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal/blob/main/REPRO.md
- Prueba de humo publica: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw/blob/main/results/rtx4060_8gb_turbo/public_repro_smoke.json
