# SomeSong/Genix-2.0

## Resumen

Genix-2.0 es un modelo de generacion de texto y codigo de 7.615.616.512 parametros (7,62B) publicado por SomeSong bajo licencia Apache-2.0. No se trata de un entrenamiento desde cero: el autor declara que utiliza los pesos preentrenados completos e intactos de `Qwen/Qwen2.5-Coder-7B-Instruct` y anade una capa de adaptacion y posicionamiento orientada a nichos concretos: generacion de escenas 3D en Three.js/WebGL/Blender, agentes de terminal, tool calling con JSON estricto y exactitud en SQL y datos estructurados.

El modelo se presenta explicitamente como un challenger de Hy4.1 Flash (Tencent Hunyuan, 220B totales / 12B activos) y de GPT-6 Luna en "slices" especializados declarados por el autor, no como un modelo generalista de proposito multiple. Su interes practico esta en el autoalojamiento en una sola GPU: 15,24 GB en bfloat16 y una build GGUF Q4_K_M de 4,46 GiB permiten ejecutarlo en hardware de consumo, algo imposible con los modelos de la categoria de 200B con los que se compara.

La relevancia ahora es metodologica: el autor documenta experimentos de compresion estructurada rechazados por evidencia medida (podado de neuronas SwiGLU, podado por magnitud y eliminacion de capas) y publica un protocolo de evaluacion reproducible con intervalos de confianza. Es un caso atipico de model card que expone sus propios resultados mediocres en lugar de ocultarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, Qwen2 (`Qwen2ForCausalLM`), sin codigo de modelado personalizado |
| Parametros totales | 7.615.616.512 (7,62B); 15,24 GB en bfloat16, 4 shards |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (4,46 GiB) publicado en `SomeSong/Genix-2.0-GGUF`; bfloat16 en el repo principal |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo derivado) |

Detalles arquitectonicos adicionales declarados: 28 capas, hidden size 3.584, atencion con 28 cabezas de query y 4 cabezas KV (GQA), dimension de cabeza 128, RoPE con theta = 1.000.000, FFN intermedio de 18.944 con SwiGLU intacto y vocabulario de 152.064 tokens con `lm_head` no atado.

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-Coder-7B-Instruct sin modificaciones estructurales: transformer decoder-only con GQA (28 Q / 4 KV), RoPE a 1.000.000 de theta que sostiene la ventana de 32.768 tokens, y FFN SwiGLU de 18.944 unidades intermedias. El autor es explicito en que no hay codigo de modelado propio y que la carga se hace con `AutoModelForCausalLM` estandar de Transformers.

Sobre el entrenamiento no se publican datos de pretraining (el autor hereda los de Qwen2.5-Coder). Lo que si se documenta es un proceso de seleccion de arquitectura por evidencia: se probaron tres variantes comprimidas y todas se descartaron. El podado emparejado de neuronas SwiGLU (18.944 a 13.568, 5,997B) obtuvo 0,00 en el slice determinista de Blender Python y generaba tokens corruptos (`b bpy`, `b.clear()`); el podado por magnitud sobre las mismas 13.568 neuronas producia bucles de repeticion (`save save save ...`); y la eliminacion uniforme de 21 de 28 capas (5,984B) generaba llamadas a API de Blender alucinadas (`bpy.new_object('cube')`). Ninguna de las tres recuperaba coherencia sin entrenamiento de recuperacion en GPU, de modo que Genix-2.0 envia los pesos intactos.

El repo incluye material de adaptacion y evaluacion: `scripts/train_targeted.py` (entrenador LoRA / QLoRA de 4 bits para los slices especializados, que requiere GPU de 16-24 GB), `scripts/prepare_data.py` (convierte datos SFT de Genix-1.1-looped a pares prompt/completion), `data/targeted.jsonl` (1.904 pares de HTML completo) y `benchmark/run_head2head.py` (evaluador dual-arm con scorers deterministas). No se especifica si ya se ha ejecutado una ronda de LoRA sobre estos datos.

## Capacidades

- Generacion de codigo general en el rango de capacidad de Qwen2.5-Coder-7B-Instruct, con soporte nativo de plantilla de chat via `apply_chat_template`.
- Generacion de entregables 3D de un solo archivo: HTML completo con Three.js y WebGL, con OrbitControls y bucles de camara; scripts Python para la API `bpy` de Blender.
- Tool calling y function calling con exactitud de JSON estricto: el slice `toolcall` mide 1,000 de media sobre 5 muestras.
- Abtencion calibrada en preguntas factuales: el modelo esta orientado a declarar incertidumbre en lugar de responder (slice `calibration`, 0,550 de media).
- Exactitud en SQL y datos estructurados como objetivo declarado.
- Agentes de terminal y razonamiento multi-paso como tag declarado.
- Capacidades multilingues: limitadas a ingles segun el campo `language` de la model card.
- No se declaran capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Generacion de escenas 3D web en un solo archivo: el modelo recibe una descripcion en lenguaje natural y devuelve un HTML autocontenido con Three.js, WebGL y OrbitControls; el baseline medido en `html3d` es 0,380, de modo que el uso realista hoy es como generador de primer borrador que un desarrollador revisa, no como generador desatendido.
- Automatizacion de Blender por script: generacion de scripts Python con llamadas a `bpy` para tareas repetitivas de modelado o render; el slice `blender_py` puntua 0,625 con verificacion por AST y API, suficiente para prototipado con revision humana.
- Agentes de terminal y automatizacion de shell: los tags de terminal-agents y tool-calling junto con la exactitud JSON de 1,000 en el slice medido lo hacen adecuado para pipelines donde el modelo emite comandos o llamadas a herramientas en un esquema fijo.
- Asistentes de codigo autoalojados con requisitos de privacidad: los pesos Apache-2.0 pueden desplegarse en una unica GPU de 16 GB en bfloat16 o en una build Q4_K_M de 4,46 GiB, lo que permite uso en entornos sin salida a internet.
- Generacion y correccion de SQL en tareas de analitica: el modelo esta orientado a exactitud en datos estructurados y su ventana de 32.768 tokens permite incluir esquemas de tablas extensos en el prompt.
- Prototipado rapido de demos WebGL para validacion de concepto: 1.904 pares de entrenamiento en `data/targeted.jsonl` estan centrados en HTML completo, lo que concentra las probabilidades del modelo en ese formato.
- Base para ajuste fino LoRA/QLoRA en nichos propios: el repo incluye `scripts/train_targeted.py` con soporte de 4 bits, ejecutable en GPU de 16-24 GB, pensado para adaptar los slices donde el baseline es debil.

## Benchmarks y rendimiento

Baseline local medido por el autor con cuantizacion Q4_K_M, decodificacion greedy y limite de 256 tokens nuevos:

| Slice | n | Media | IC 95% |
|---|---:|---:|---|
| `toolcall` (exactitud JSON estricta) | 5 | 1,000 | [1,000, 1,000] |
| `blender_py` (AST + API de bpy) | 8 | 0,625 | [0,325, 0,850] |
| `calibration` (factual + abtencion) | 10 | 0,550 | [0,250, 0,850] |
| `html3d` (HTML completo + comprobacion JS) | 10 | 0,380 | [0,350, 0,425] |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparaciones cara a cara con Hy4.1 Flash o GPT-6 Luna en la informacion disponible. El autor indica expresamente que no reclama ninguna victoria sobre esos modelos hasta que existan salidas registradas del evaluador dual-arm. Los tamano de muestra (n entre 5 y 10) son muy pequenos y los intervalos de confianza son amplios en todos los slices salvo `toolcall` y `html3d`.

## Requisitos de hardware

- VRAM en bfloat16: aproximadamente 15,24 GB de pesos mas overhead de KV cache y activaciones; cabe en una GPU de 24 GB sin problemas y en una de 16 GB con margen ajustado.
- VRAM con GGUF Q4_K_M: 4,46 GiB de pesos, ejecutable en GPU de 6-8 GB o en CPU con memoria suficiente.
- GPU recomendadas: A100 40/80 GB o H100 para batches grandes y decodificacion especulativa; RTX 4090 (24 GB) para uso individual en bfloat16; RTX 3090 (24 GB) equivalente; GPUs de 8 GB o inferiores solo con cuantizacion GGUF.
- Uso en GPU de consumo: si, en la practica totalidad de RTX 3060 12 GB en adelante con Q4_K_M, y desde RTX 4080/4090 en bfloat16.
- Opciones de despliegue: Transformers (ruta documentada en la model card), llama.cpp u Ollama a traves del GGUF Q4_K_M, y vLLM o TGI por ser una arquitectura Qwen2 estandar.
- Entrenamiento de adaptacion: el autor indica que el ajuste LoRA/QLoRA requiere una GPU de 16-24 GB.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | /disponibilidad |
|---|---|---|---|---|
| Genix-2.0 (SomeSong) | 7,62B totales | 32.768 | Apache-2.0 | Hugging Face (repo principal + GGUF) |
| Qwen2.5-Coder-7B-Instruct | ~7,6B totales | 32.768 | Apache-2.0 | Hugging Face, ampliamente adoptado |
| Hy4.1 Flash (Tencent Hunyuan) | 220B totales / 12B activos | no disponible | no disponible | no disponible |
| GPT-6 Luna | no disponible | no disponible | propietario | API |

El comparador natural es Qwen2.5-Coder-7B-Instruct, del que Genix-2.0 hereda los pesos intactos: misma arquitectura, mismo contexto y misma licencia, sin datos publicados que demuestren una mejora medible sobre el modelo base en los slices declarados. Los otros dos comparadores son los que el propio autor menciona como objetivos; no se aportan resultados de confrontacion directa, solo dosieres con debilidades citadas de terceros (`HY41_FLASH_DOSSIER.md` y `LUNA_WEAKNESS_DOSSIER.md`). No hay benchmarks comparativos disponibles.

## Limitaciones y advertencias

- Generacion de HTML/Three.js poco fiable: el baseline propio es 0,380 con un intervalo de [0,350, 0,425], insuficiente para produccion sin revision humana.
- Riesgo de alucinacion en APIs: los experimentos de compresion descartados mostraron llamadas inventadas a Blender (`bpy.new_object('cube')`); el riesgo de APIs inexistentes en `bpy` y en librerias JS sigue presente.
- Sesgos: no se documentan analisis de sesgo; al heredar el preentrenamiento de Qwen2.5-Coder-7B-Instruct, arrastra los sesgos del modelo base, no evaluados en esta model card.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta medido ni garantizado.
- Abtencion calibrada incompleta: 0,550 en el slice de calibracion con un IC de [0,250, 0,850]; el modelo no distingue de forma fiable cuando debe abstenerse.
- Muestras muy pequenas: los slices van de 5 a 10 ejemplos, por lo que las cifras tienen baja potencia estadistica y no deben extrapolarse.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones heredadas de Qwen2.5-Coder-7B-Instruct, tambien Apache-2.0.
- Trazabilidad: no se documenta que adaptacion concreta se ha aplicado sobre los pesos base; el autor afirma que los pesos estan "intactos", lo que implica que las capacidades especializadas son en gran medida atribuibles al modelo base y a la configuracion de prompt.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; sin ecosistema, sin issues publicos y sin validacion independiente.
- Estado del proyecto: el entrenamiento LoRA dirigido a los slices debiles aparece como siguiente etapa pendiente, no como algo ya integrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SomeSong/Genix-2.0
- Build GGUF Q4_K_M: https://huggingface.co/SomeSong/Genix-2.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio y documentacion asociada (referenciados en la model card, sin URL publica independiente): `HY41_FLASH_DOSSIER.md`, `LUNA_WEAKNESS_DOSSIER.md`, `BENCHMARK_PLAN.md`, `benchmark/run_head2head.py`, `scripts/train_targeted.py`, `scripts/prepare_data.py`, `data/targeted.jsonl`
- Paper, blog o demo adicionales: no disponibles
