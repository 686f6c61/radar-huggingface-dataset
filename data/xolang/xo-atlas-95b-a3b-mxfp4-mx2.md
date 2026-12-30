# xolang/xo-atlas-95b-a3b-mxfp4-mx2

## Resumen
Xo-Atlas-95B-A3B-MXFP4-MX2 es una edicion cuantizada en precision mixta del modelo Xo-Atlas-95B-A3B, derivado a su vez de mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el autor xolang, desarrollador del ecosistema xollm, y su objetivo es ejecutar localmente un modelo MoE de 95,2 mil millones de parametros en portatiles Apple Silicon de 48 GB y en GPUs de consumo con 16 GB de VRAM mas 32 GB de RAM del sistema, sin uso de swap.

La variante combina dos formatos de cuantizacion: un 4-bit OCP MXFP4 para los expertos "calientes" (los mas activados) y un 2-bit Lloyd-Max MX2 para los expertos de cola larga. El resultado reduce el peso del modelo de unos 50 GiB a 35,4 GiB. Incluye ademas un modulo MTP de 1 capa para decodificacion especulativa y un engram opcional de 51,5 GiB transmitido desde NVMe SSD.

Es relevante porque, pese a la cuantizacion agresiva, el autor informa de 6/6 en tareas de programacion en su suite atlus-h2h y de una reduccion del 58 % en tokens generados frente al modelo base sin ajustar, gracias a LoRA fusionados que estabilizan la terminacion de las etiquetas think. No obstante, requiere un runtime propietario (xollm) y no es cargable en mlx-lm, llama.cpp, Ollama o vLLM.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) con enrutamiento dinamico DTop-p |
| Parametros totales | 95,2B (segun model card; recuento sin verificar) |
| Parametros activos | ~3,3B con DTop-p (top_k=6, min_k=2, top_p=0,55); 6,7B en el modelo base con 10 expertos activos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit OCP MXFP4 (gs=32, escalas E8M0) en 160 expertos calientes + 2-bit Lloyd-Max MX2 (gs=64, escalas FP16) en 352 expertos frios; columna vertebral en 4-bit |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license ("other") |
| Formato de pesos | safetensors (MLX), mas mtp.safetensors |
| Tamano del repositorio | 38,0 GB (peso reportado: 35,4 GiB) |
| Libreria | mlx |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-30 |

## Arquitectura y entrenamiento
El modelo base es un MoE de 95,2 mil millones de parametros totales con 512 expertos enrutados por capa. Xo-Atlas aplica DTop-p, un esquema de enrutamiento dinamico que comprime los expertos activos por token de 10 a aproximadamente 3-4 (unos 3,3B de parametros activos) mediante compactacion indirecta de grupos (vkCmdDispatchIndirect en Vulkan, MTLComputeCommandEncoder en Metal). La cuantizacion es por sensibilidad: los 160 expertos mas frecuentemente activados (88,0 % de la masa de probabilidad del router) se mantienen en 4-bit MXFP4, mientras los 352 expertos de cola larga pasan a 2-bit MX2.

Sobre el modelo base se fusionaron 312 LoRA de la columna vertebral (Spine LoRA) antes de cuantizar, con el objetivo de corregir los bucles circulares de razonamiento del modelo original. Segun la model card, el modelo base sin ajustar llega a consumir 8.277 tokens (57,8 s) en atlus-h2h y falla 2 de 6 tareas de programacion por agotar el presupuesto de tokens antes de emitir codigo final. Con los LoRA fusionados, la generacion baja a 3.306-3.476 tokens (-58 %) y el rendimiento en programacion pasa de 4/6 a 6/6, con una latencia extremo a extremo 2,5 veces menor y sin sobrecarga de LoRA en tiempo de ejecucion. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Incorpora un modulo MTP de 1 capa (K=2 con adaptador entrenado) para decodificacion especulativa sin perdida, con verificacion de un solo paso (n=3), instantanea de estado Gated DeltaNet y rollback si se rechaza el borrador. Existe un engram opcional de 51,5 GiB (formato DSV1MX20, 72 B por fila, 2-bit MX2) que se transmite desde NVMe SSD con menos de 100 MB de sobrecarga en RAM/VRAM.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento prolongado (etiquetas think) y presupuesto configurable via xollm.
- Programacion: el autor reporta 6/6 tareas de codigo en Python y Go compiladas y verificadas con pruebas unitarias (ring buffer concurrente con go test -race, parser recursivo, matcher de regex por programacion dinamica, ordenamiento topologico con deteccion de ciclos, cache LRU O(1), fusion de intervalos).
- Matematicas y combinatoria: tareas de aritmetica modular, autovalores de matrices, probabilidad condicional y similares, con verificacion numerica exacta.
- Tareas factuales (4 tareas en la suite del autor, sin detalle adicional).
- Enrutamiento MoE dinamico por token (DTop-p).
- Decodificacion especulativa nativa con MTP (K=2).
- Memoria factual opcional mediante engram transmitido desde SSD.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible (no se menciona en la informacion proporcionada).
- Capacidades multilingues: no disponible.
- Vision: la torre de vision fue eliminada en la cuantizacion (campo vision_tower.* retirado).

## Casos de uso
- Generacion de codigo en local con verificacion unitaria: el modelo resuelve tareas de programacion en Python y Go con pruebas automatizadas, por lo que encaja en flujos de desarrollo asistido en portatil (M4/M5 Pro con 48 GB) sin depender de la nube.
- Asistente de razonamiento matematico: soporta tareas de aritmetica modular, algebra lineal y probabilidad con verificacion numerica exacta, util como apoyo en investigacion y docencia con datos que no pueden salir del dispositivo.
- Agentes de larga duracion con control de bucles: xollm incluye guardas de presupuesto de las etiquetas think y de repeticion, adecuadas para ejecuciones agenticas prolongadas sin consumo desmedido de tokens.
- Recall factual sobre corpus privados: el engram opcional de 51,5 GiB transmite memoria condicional desde NVMe SSD con menos de 100 MB de RAM/VRAM, lo que permite consultar conocimiento factual sin cargar todo el corpus en memoria.
- Despliegue en estaciones de trabajo Windows/Linux con GPU de consumo: con 16 GB de VRAM y 32 GB de RAM (RTX 3080 Ti, 4070 Ti Super, 4080, 5080) el modelo se reparte entre VRAM y RAM fijada, con asignacion automatica mediante VK_EXT_memory_budget.
- Inferencia acelerada con decodificacion especulativa: el modulo MTP K=2 permite acelerar el muestreo en entornos donde la latencia por token es critica, con verificacion en un solo paso.
- Prototipado de modelos MoE de gran escala en Apple Silicon: util para investigadores que quieran evaluar tecnicas de cuantizacion por sensibilidad y enrutamiento dinamico en hardware de consumo.

## Benchmarks y rendimiento

| Hardware / configuracion | Huella | Puntuacion | Codigo | Matematicas | Facts | Rendimiento |
|---|---|---|---|---|---|---|
| Apple M5 Ultra (96 GB) — xo-atlas-95b-a3b-mxfp4 + Engram FP8 | ~50 GiB RAM + 189 GiB SSD | 15/15 | 6/6 | 5/5 | 4/4 | 149-154 tok/s (172 pico) |
| Apple M5 Ultra (96 GB) — xo-atlas-95b-a3b-mxfp4-mx2 + engram-mx2 | 35,4 GiB RAM + 51,5 GiB SSD | 13/15 | 6/6 | 4/5 | 3/4 | 149,6 tok/s |
| Apple M5 Pro (48 GB) — xo-atlas-95b-a3b-mxfp4-mx2 + engram-mx2 | 35,4 GiB RAM + 51,5 GiB SSD | 13/15 | 6/6 | 4/5 | 3/4 | 81,4 tok/s (0 MB swap) |
| Apple M5 Pro (48 GB) — xo-atlas-95b-a3b-mxfp4-mx2 (autonomo) | 35,4 GiB RAM | 11/15 | 6/6 | 3/5 | 2/4 | 85,0 tok/s (92 pico, 0 MB swap) |
| Windows/Linux Vulkan (16 GB VRAM + 32 GB RAM) | 12-14 GiB VRAM + 22-24 GiB RAM fijada | Verificado | — | — | — | Asignacion automatica via VK_EXT_memory_budget |

La suite atlus-h2h se ejecuta con temperatura 0,0, max_tokens=4096 y correccion programatica sin LLM-as-judge. Incluye 6 tareas de programacion compiladas y con pruebas unitarias y 5 tareas de matematicas de competicion. No hay datos publicados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: 35,4 GiB de peso del modelo. En Apple Silicon, el modelo completo cabe en RAM unificada de 48 GB. En Windows/Linux con Vulkan, usa 12-14 GiB de VRAM mas 22-24 GiB de RAM del sistema fijada.
- GPUs compatibles: RTX 3080 Ti, RTX 4070 Ti Super, RTX 4080 y RTX 5080 (16 GB de VRAM con 32 GB de RAM del sistema). En Apple Silicon, M4/M5 Pro de 48 GB y superiores (M5 Ultra de 96 GB para la configuracion completa con Engram FP8).
- GPU de consumo: si cabe en portatiles Apple Silicon de 48 GB y en GPUs Vulkan de 16 GB con 32 GB de RAM del sistema, pero no en GPUs consumer con menos de 16 GB de VRAM ni en equipos con menos de 32 GB de RAM.
- Opciones de despliegue: solo xollm (https://github.com/xo-lang/llm), con binarios precompilados para Windows x86_64 Vulkan y macOS arm64 Metal incluidos en bin/. No es cargable en mlx-lm, llama.cpp, Ollama, LM Studio ni vLLM.
- Latencia y throughput: 85,0 tok/s en M5 Pro 48 GB en modo autonomo (92 tok/s pico, 0 MB swap); 81,4 tok/s con engram-mx2; 149,6 tok/s en M5 Ultra 96 GB con engram-mx2; 149-154 tok/s (172 pico) en M5 Ultra con Engram FP8.
- En el modelo base sin ajustar, la model card reporta 57,8 s para 8.277 tokens en atlus-h2h; tras el ajuste, la latencia extremo a extremo se reduce 2,5 veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en atlus-h2h | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xo-Atlas-95B-A3B-MXFP4-MX2 | 95,2B totales / ~3,3B activos | no disponible | 11-13/15 (6/6 codigo) | mistral-5-ecosystem-open-weight-license | Solo con xollm |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos (sin DTop-p) | no disponible | 4/6 codigo, con bucles de razonamiento y 2,4x mas tokens | misma licencia de ecosistema | mlx-lm y otros runtimes MLX |
| Xo-Atlas-95B-A3B-MXFP4 (con engram FP8) | 95,2B totales / ~3,3B activos | no disponible | 15/15 (6/6 codigo) | mistral-5-ecosystem-open-weight-license | Solo con xollm |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia clave frente al modelo base es la eliminacion de los bucles de razonamiento, con una reduccion del 58 % en tokens generados y la recuperacion de 2 tareas de codigo, a cambio de requerir un runtime dedicado. Frente a la variante MXFP4 completa, la MX2 reduce el peso de ~50 GiB a 35,4 GiB y pierde 2 puntos en la suite (15/15 frente a 13/15 con engram-mx2, 11/15 en modo autonomo).

## Limitaciones y advertencias
- Requiere el runtime propietario xollm. El propio modelo no puede cargarse en mlx-lm, llama.cpp, Ollama, LM Studio ni vLLM, lo que limita la portabilidad y la integracion con ecosistemas estandar.
- Dependencia de la decodificacion especulativa nativa y de las guardas de bucles del runtime: parte de las mejoras de latencia y de terminacion dependen de funciones especificas de xollm.
- Los parametros totales (95,2B) y los activos no estan verificados; la model card advierte explicitamente que el recuento no debe usarse para inferir tamano de pesos ni VRAM.
- La cuantizacion a 2-bit en 352 expertos de cola larga puede degradar tareas poco representadas en la masa del router; en la suite del autor se pierden 2 puntos frente a la version MXFP4 completa.
- Existen senales de alucinacion y de bucles circulares en el modelo original; los LoRA y las guardas reducen el problema, pero no se documenta una evaluacion exhaustiva fuera de la suite atlus-h2h.
- Riesgo de evaluacion sesgada: la unica suite publicada es atlus-h2h, de 15 tareas y mantenida por el mismo autor del runtime y del modelo, sin LLM-as-judge pero con tamano de muestra reducido (6 tareas de codigo, 5 de matematicas, 4 factuales).
- La licencia es "mistral-5-ecosystem-open-weight-license" (campo license: other); no se proporcionan los terminos completos en la informacion disponible, por lo que deben revisarse antes de un uso comercial.
- No hay informacion sobre idiomas soportados, longitud de contexto ni sesgos, y la torre de vision fue eliminada en la cuantizacion.
- El engram opcional ocupa 51,5 GiB adicionales en SSD y introduce una dependencia de almacenamiento NVMe con tasas de lectura adecuadas.
- Tiene 0 descargas y 0 likes y se creo el 30 de diciembre de 2026; no hay validacion independiente de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xolang/xo-atlas-95b-a3b-mxfp4-mx2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime xollm: https://github.com/xo-lang/llm
- Suite de benchmarks atlus-h2h: https://github.com/xo-lang/llm/blob/main/bench/atlus-h2h/main.xo
- Engram opcional: https://huggingface.co/xolang/xo-atlas-engram-mx2
- Variante MXFP4 completa: https://huggingface.co/xolang/xo-atlas-95b-a3b-mxfp4
- Licencia: LICENSE.md en la misma ficha de Hugging Face (enlace relativo)
