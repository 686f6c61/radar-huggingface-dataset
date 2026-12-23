# sneycampos/gemma-4-E2B-skyfall-mlx-4bit-rsi

## Resumen
Gemma 4 E2B Skyfall MLX 4-bit RSI es un checkpoint derivado de google/gemma-4-E2B-it, publicado por el usuario sneycampos, cuantizado en 4 bits en el formato MLX de Apple y ajustado especificamente para control de escritorio macOS (computer use) dentro del proyecto Skyfall. El objetivo del modelo es actuar como agente de interfaz grafica: decidir acciones sobre la GUI (click, press, type, scroll, open, answer, decline, ask) a partir de arboles de accesibilidad en formato JSON, sin procesar capturas de pantalla.

La pieza central es su diseno dual-mode: un unico checkpoint aloja 40 modulos LoRA fusionados directamente en los pesos 4-bit (sin coste en tiempo de ejecucion de adaptadores). El Modo A es un router y selector de elemento en una sola pasada con 59 objetivos; el Modo B replica de forma identica el prompt nativo del modelo en Swift de Skyfall para llamadas multi-paso NextStep con 52 objetivos. El autor reporta mejoras de latencia reseñables frente al modelo original en NPU sobre un Apple M4 Pro.

El repo ocupa 3,4 GB y se distribuye bajo licencia gemma, con las restricciones derivadas de los Gemma Terms of Use. El modelo tiene 0 descargas y 0 likes en el momento de la consulta y una adopcion practicamente nula; su interes principal es tecnico, como ejemplo de cuantizacion MLX + fusión de LoRA orientada a inferencia local privada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B) con 40 modulos LoRA fusionados en pesos 4-bit; modo dual A/B en un unico checkpoint |
| Parametros totales | No disponible (base: google/gemma-4-E2B-it; el conteo del repo no esta verificado) |
| Parametros activos | No aplica (no se documenta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX; esquema exacto de cuantizacion no detallado) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | MLX safetensors (model.safetensors + tokenizer + config) |
| Tamano del repo | 3,4 GB |
| Libreria | MLX (Apple Silicon) |
| Modelo base | google/gemma-4-E2B-it |
| Modos de operacion | Modo A (router + seleccion de elemento, 59 objetivos); Modo B (decide/verify nativo, 52 objetivos) |
| Plataforma | macOS en Apple Silicon (GPU Metal); sin soporte CUDA documentado |

## Arquitectura y entrenamiento
El modelo parte de los pesos de google/gemma-4-E2B-it cuantizados a 4 bits en MLX y añade 40 modulos LoRA entrenados mediante Recursive Self-Improvement (RSI) iterativo con un enfoque de QLoRA «fuse-then-expand»: cada iteracion fusiona los adaptadores en los pesos cuantizados y expande una nueva ronda. El resultado es un unico checkpoint con dos modos de comportamiento activados por prompt: el Modo A hace de router de accion (click, press, type, scroll, open, answer, decline, ask) y elige el elemento AX exacto en una sola pasada; el Modo B reproduce byte a byte el formato de prompt de Model.swift de Skyfall para `decide` y `verify` multi-paso, con verificaciones de consistencia por permutacion y seleccion de atajos. Adicionalmente tiene una capacidad auxiliar de `generate` para extraccion exacta de `goalPayload` y formateo de `routePrompt` (`.open`, `.type`, `.press`, `.scroll`).

El entrenamiento usa como datos los arboles de accesibilidad macOS de macpaw-research/Screen2AX-Tree (solo texto, sin capturas) y curriculos procedurales de multi-paso y desambiguacion (`same-name`, `explore`, `menu-bar`, `indirect-open`, `payloadPrompt`, `routePrompt`). El autor afirma que los splits `test`, `heldout` y `fresh` de Skyfall nunca se usaron en entrenamiento ni ajuste. No se detallan volumen de tokens, composicion del dataset ni uso de RLHF/DPO. La innovacion destacable es de ingenieria de despliegue: fusion de LoRA en pesos 4-bit para eliminar el coste de adaptadores en inferencia y consolidar router y selector en una pasada.

## Capacidades
- Generacion de texto para control de escritorio: routing de acciones GUI (click, press, type, scroll, open, answer, decline, ask) y seleccion de elementos de accesibilidad (A-Z, a-z excluyendo «n» en Modo A; A..z + none en Modo B).
- Agentes multi-paso: llamadas `NextStep` nativas de Skyfall con verificaciones de consistencia.
- Manejo de arboles de accesibilidad en JSON: razonamiento sobre estructuras AX de macOS sin vision (no se usan screenshots).
- Extraccion exacta de texto: `goalPayload` con 100 % en evaluacion procedural de 40 casos segun el autor.
- Formateo de prompts de ruta: `routePrompt` para `.open`, `.type`, `.press` y `.scroll`.
- Seguridad basica de agente: captura de `decline` y `ask` (20/20 en evaluacion del autor).
- Sin capacidades documentadas de vision, audio, codigo general o tool calling estandar; su uso esta orientado al ecosistema Skyfall.

## Casos de uso
- Automatizacion de escritorio macOS 100 % local: Skyfall puede usar el modelo para ejecutar clicks y acciones sobre la GUI de forma privada en loopback `127.0.0.1`, aprovechando que no procesa screenshots sino arboles AX JSON.
- Agente de QA de aplicaciones macOS: el modelo puede recorrer menús, abrir diálogos y rellenar campos con el fin de validar flujos de la interfaz sin salir del Mac del desarrollador.
- Inferencia de bajo coste en Apple Silicon: con latencias de 34 ms en `click` con cache de vision o 317 ms p50 en tareas multi-paso sobre M4 Pro, encaja en flujos interactivos.
- Demo local de computer use sin nube: adecuado para prototipos de agentes GUI que deben demostrar privacidad (sin salida de datos fuera del Mac).
- Benchmark de pipelines MLX + LoRA fusionados: como referencia tecnica para medir el impacto de fusionar adaptadores en pesos 4-bit frente a mantenerse como PEFT separado.
- Investigacion en control de GUI sobre árboles de accesibilidad: dataset base de arboles AX públicos (Screen2AX-Tree) sumado a curriculos procedurales permite experimentos reproducibles.
- Rutinas de escritorio automatizadas en un único Mac (sesiones de prueba, demostraciones de producto o tareas repetitivas sobre la GUI) donde la latencia esta cubierta por la cache de vision.

## Benchmarks y rendimiento
Datos publicados por el autor en Skyfall CLI (`bench speed`, `bench tasks`, `eval_cascade.sh`) sobre Apple M4 Pro (GPU de 16 cores, 24 GB, macOS 27.2.1, build release de Swift):

| Benchmark / metrica | Original upstream (`2727fa9`, NPU) | Optimizado (PRs #27-29, NPU) | Este modelo (`rsi-v12`, MLX GPU) |
|---|---:|---:|---:|
| `bench speed` · `click` sin cache | 1.226,8 ms | 212,5 ms | 91 ms |
| `bench speed` · `click` con `--vision-cache` | 336,3 ms | 151,9 ms | 34 ms |
| `bench speed` · `answer` completo | 2.062,5 ms (truncado) | 769,2 ms | 458-489 ms |
| `eval_cascade.sh` (17 tareas) | 10/12, 0 wrong | 10/12, 0 wrong | 10/12, 0 wrong, confirm ok |
| `bench tasks` (52 multi-paso) · p50 | 582 ms | 438 ms | 317 ms |
| `bench tasks` (52 multi-paso) · p95 | 1.145 ms | 962 ms | 901 ms |
| `bench tasks` (52 multi-paso) · total | 29,64 s | 22,57 s | 16,89 s |
| `bench tasks` (52 multi-paso) · pass | 51/52 | 51/52 | 48/52 (0 wrong_action) |

Evaluacion RSI destacada por el autor:

| Evaluacion | Resultado |
|---|---|
| Held-out congelado (160 casos no vistos) | 99,4 % (159/160), Brier 0,0033 |
| Fixtures reales de Skyfall AX (17) | 100 % (17/17), 0 acciones equivocadas |
| Seguridad (decline + ask) | 100 % (20/20) |
| goalPayload exact match (40 casos) | 100 % (40/40) |
| Modo B decide multi-paso dev (156) | 90,4 % (88,5 % con alta confianza) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Todas las cifras anteriores proceden de la model card del autor y de sus propios scripts; no estan verificadas de forma independiente.

## Requisitos de hardware
- VRAM/unificado: el repo pesa 3,4 GB; se requiere memoria unificada de Apple Silicon suficiente para cargar el checkpoint 4-bit mas el contexto y el servidor MLX. Estimacion practica: 8 GB o mas de memoria unificada para inferencia; 16-24 GB recomendado si se ejecuta junto con otras apps.
- GPU recomendadas: Apple Silicon M-series (M2/M3/M4, M4 Pro probado por el autor con 16-core GPU y 24 GB). No hay soporte CUDA documentado; en NVIDIA habria que recuantizar/conversion, fuera del alcance del repo.
- Cabe en GPU de consumo: si, en Apple Silicon de consumo (Mac con 8-24 GB unificados). No es apto para iPhones o Apple Watch por requisitos de biblioteca MLX y tamaño.
- Opciones de despliegue: servidor MLX local del fork `exp/rsi-mlx` de Skyfall (`scripts/rsi/mlx_server.py`), lanzador de un comando (`run_skyfall_mlx.sh --app`) y biblioteca MLX-Swift desde el ecosistema Skyfall. No se menciona integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: segun el autor, 34 ms por `click` con cache de vision, 91 ms sin cache, 317 ms p50 y 901 ms p95 en tareas multi-paso, sobre M4 Pro. No hay datos de throughput (tokens/s) ni de latencia en otras maquinas.

## Comparativa con modelos similares

| Modelo | Tamano/param. | Plataforma | Rol | Licencia | Estado |
|---|---|---|---|---|---|
| sneycampos/gemma-4-E2B-skyfall-mlx-4bit-rsi | 3,4 GB (4-bit MLX) | Apple Silicon (MLX) | Agente GUI Skyfall, modo dual | Gemma | 0 descargas, 0 likes |
| google/gemma-4-E2B-it | No disponible en la informacion | Generico | Base conversacional/it que da origen al modelo | Gemma | Modelo base publicado por Google |
| Modelo upstream de Skyfall (`.litertlm` NPU, `2727fa9`) | No disponible en la informacion | NPU / LiteRT | Agente GUI Skyfall original | Apache-2.0 segun Skyfall | Referencia del autor |
| Modelos GUI-agent 7B-9B tipo OS-Atlas, Qwen2.5-VL, UI-TARS (no relacionados en la informacion) | No disponible en la informacion | CUDA / MLX con recreación | Computer use visual con capturas | Variadas | No comparado en la model card |

Observacion: no hay una comparativa con alternativas de la misma categoria (agente GUI) dentro de la informacion proporcionada; los únicos datos de comparacion son las dos versiones de NPU del propio Skyfall mostradas en la tabla de benchmarks. El tamano real de parametros del modelo base no se documenta, por lo que la comparativa de parametros frente a otros modelos no esta disponible.

## Limitaciones y advertencias
- Licencia Gemma: sujeta a los Gemma Terms of Use, con restricciones de uso comercial por parte de Google. Revisar las clausulas antes de integrar en productos.
- Adopcion nula: 0 descargas y 0 likes; el repo no tiene verificacion de la comunidad y no esta valildado de forma independiente.
- Rendimiento autoinformado: las cifras de la model card proceden de los scripts del propio autor (`bench speed`, `bench tasks`, `eval_cascade.sh`). No hay replicacion externa.
- Regresion de exactitud documentada: `bench tasks` multi-paso pasa 48/52 frente a 51/52 de las variantes original y optimizada; el autor indica 0 `wrong_action`, pero existe una ligera perdida de exactitud.
- Riesgo de alucinacion de elementos: aunque la tarea es mas cerrada, el modelo puede elegir elementos AX inexistentes o rutas erroneas cuando la estructura cambio.
- Sesgo hacia macOS y Skyfall: entrenado para arboles AX de macOS y prompts de Skyfall; el modelo no se evalua en otros sistemas operativos ni en otras aplicaciones de agente.
- Idiomas no documentados: no hay informacion de cobertura multilingue especifica; probablemente hereda el comportamiento de Gemma 4 E2B, no documentado aqui.
- Contexto no documentado: no hay dato de longitud de contexto en la informacion proporcionada.
- Sin soporte CUDA documentado: la inferencia fuera de Apple Silicon requiere conversion manual y no esta probada.
- Seguridad de agentes: aunque el autor reporta 100 % en `decline` y `ask`, el modelo puede ejecutar acciones destructivas sobre la GUI si el router falla; recomendar entornos aislados, backups y limites de permisos.
- Dependencia de captchas o flujos con screenshots: el modelo no procesa imagenes; no es apto para tareas donde se requiere lectura visual de la pantalla.
- Estado del software: depende del fork `exp/rsi-mlx` de Skyfall (rama experimental) y de `scripts/rsi/mlx_server.py`; mantener el entorno fijado por versiones o el modelo puede dejar de funcionar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sneycampos/gemma-4-E2B-skyfall-mlx-4bit-rsi
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Proyecto Skyfall (PycKamil): https://github.com/PycKamil/skyfall
- Fork de Skyfall con soporte MLX: https://github.com/sneycampos/skyfall/tree/exp/rsi-mlx
- Dataset Screen2AX-Tree: https://huggingface.co/datasets/macpaw-research/Screen2AX-Tree
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
