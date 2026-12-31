# shima-ai/Tamaki-3B-INT4

## Resumen

Tamaki-3B v1.0 INT4 es la variante cuantizada en 4 bits del modelo de razonamiento Tamaki-3B v1.0, desarrollado por Shima AI. Deriva de Nanbeige4.3-3B (3B parametros) y aplica una arquitectura de cache KV comprimida basada en atencion de ventana deslizante (`W=4096, S=256`), comparticion de KV entre bucles y destilacion on-policy con GRPO, lo que reduce el KV cache a 512K de contexto de 24,75 GiB a 5,68 GiB en `q4_0`, un recorte de 4,4x.

La relevancia de esta variante esta en la eficiencia de despliegue: cuantizada con NF4 double-quant de bitsandbytes y computo en BF16, ocupa 3,43 GiB en disco y 3,47 GiB de VRAM, lo que permite inferencia conversacional y de contexto largo en GPUs de consumo como una RTX 5060 Ti de 16 GB. El modelo esta orientado a razonamiento con modo thinking y contexto largo, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion de ventana deslizante híbrida y comparticion de KV entre bucles (loop-KV sharing); modelo base Nanbeige4.3-3B |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 128K verificado en RULER; arquitectura disenada con cache KV comprimida para 512K |
| Tipos de cuantizacion | INT4 / NF4 4-bit con double-quant y computo en BF16 (bitsandbytes); variantes del proyecto: BF16, FP8, INT4, NVFP4 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere `transformers` con `trust_remote_code=True` y `bitsandbytes`) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B, con 44 capas logicas en bucle. La innovacion principal es la configuracion `10G_loopshare_8KV`: mantiene 10 slots globales de KV, 23 slots de ventana deslizante (`W=4096, S=256`) y 11 slots compartidos entre bucles (Loop 1 reutiliza KV de Loop 0), reduciendo el cache KV a 512K de contexto de 24,75 GiB (configuracion stock de 44 slots globales) a 5,68 GiB en `q4_0`. Los slots globales unicos son `[1, 2, 6, 8, 9, 10, 11, 15, 38, 39]`, con mapeo de comparticion entre bucles que enlaza, entre otros, `24←2`, `26←4` y `35←13`.

El entrenamiento se estructuro en tres fases: (1-2) autodestilacion offline y online con cache de profesor Top-32 sobre A100, obteniendo `S2v2` (91,7% en RULER); (3A v2) destilacion on-policy de 15M de tokens con receta anti-colapso que combina Teacher Top-K Local Support Matching (`K=64`), rKL/fKL hibrido (`fkl_weight=0.20`), `trunc_weight=0.0`, `unclosed_weight=0.25`, enmascarado de cola por repeticion y Muon sin momento; (3B) LoRA-GRPO en BF16 con rango 32 (`47,9M` parametros entrenables, `β=0.03`, `G=8`, `B=4`, longitud de secuencia 8208) ejecutado en 144 pasos sobre una unica RTX 5060 Ti de 16 GB, con pico de 14,1/16,3 GiB de VRAM.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con parametros recomendados `T=0.6`, `top_p=0.95`, `top_k=20`.
- Razonamiento matematico y cientifico de competicion (evaluado en AIME 2026 y GPQA-Diamond).
- Contexto largo con recuperacion fiable hasta 128K (95,6% global en RULER sobre `multi_needle`, `var_tracking` y `frequent_key`).
- Formato conversacional (chat template via `apply_chat_template`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: cache KV comprimida de 4,4x que habilita contexto largo en GPU de consumo; variante INT4 pensada para despliegue con poca VRAM.

## Casos de uso

- Analisis de documentos extensos en GPU de consumo: con 3,47 GiB de VRAM y contexto verificado hasta 128K, puede ejecutarse en una RTX 5060 Ti de 16 GB para resumir o responder preguntas sobre contratos, informes o repositorios largos sin servicios en la nube.
- Razonamiento matematico asistido en local: el modo thinking y los entrenamientos GRPO/destilacion lo hacen adecuado para resolver problemas de tipo competicion en entornos sin conexion, aceptando truncamientos en presupuestos muy cortos.
- Prototipado rapido de chatbots conversacionales en ingles: su formato conversacional y su baja huella de VRAM permiten desplegar un asistente multi-turno en una unica GPU de consumo.
- Evaluacion e investigacion de tecnicas de compresion de KV cache: la configuracion `10G_loopshare_8KV` y las metricas RULER publicadas lo convierten en un banco de pruebas reproducible para estudiar comparticion de KV entre bucles y atencion deslizante.
- Fine-tuning ligero en hardware modesto: el autor demostro LoRA-GRPO en una RTX 5060 Ti de 16 GB, por lo que el modelo sirve como punto de partida para ajustes de dominio con LoRA de rango bajo en ingles.
- Extraccion de informacion en contextos largos: las tareas RULER (`multi_needle`, `var_tracking`, `frequent_key`) indican buen desempeno recuperando datos clave en secuencias de 32K a 128K, util para pipelines de extraccion sobre expedientes o logs extensos.
- Comparativa de cuantizaciones en produccion: al existir variantes BF16, FP8, INT4 y NVFP4 del mismo modelo, puede usarse para medir el compromiso entre precision y rendimiento en despliegues reales.

## Benchmarks y rendimiento

Resultados de razonamiento (comparados con modelos base y de tamano similar, segun la model card):

| Modelo | Parametros | KV @ 512K (`q4_0`) | GPQA-Diamond | AIME 2026 |
|---|---:|---:|---:|---:|
| Nanbeige4.3-3B (base) | 3B | 24,75 GiB (44G) | 89,40% | 95,08% |
| Spark X2.6-4B | 4B | no disponible | 77,10% | 89,30% |
| MiniCPM5-2B | 2B | no disponible | 70,20% | 86,50% |
| Qwen3-4B-Thinking-2507 | 4B | no disponible | 65,80% | 81,30% (AIME25) |
| LFM3-1.7B | 1,7B | no disponible | 63,37% | 68,33% |
| Tamaki-3B v1.0 (raw, con topes estrictos) | 3B | 5,68 GiB (10G) | 57,07% (113/198 @16K) | 33,33% (10/30 @48K) |
| Tamaki-3B v1.0 (solo completados) | 3B | 5,68 GiB (10G) | 69,53% (89/128; 35,4% trunc) | 66,67% (10/15; 50,0% trunc) |

Progresion en RULER de contexto largo (tres tareas, exact-length):

| Version | 32K | 64K | 128K | Global |
|---|---:|---:|---:|---:|
| Preview (`S1 step_1600`) | no disponible | no disponible | 58,3% ± 14,2% (7/12) | 58,3% ± 14,2% |
| `S2v2` (destilacion online) | 100,0% ± 0,0% (6/6) | 83,3% ± 15,2% (5/6) | 100,0% ± 0,0% (6/6) | 94,4% ± 5,4% |
| `S3v2 12M` | 100,0% ± 0,0% (15/15) | 80,0% ± 10,3% (12/15) | no disponible | 90,0% ± 5,5% (27/30) |
| Tamaki-3B v1.0 | 100,0% ± 0,0% (15/15) | 86,7% ± 8,8% (13/15) | 100,0% ± 0,0% (15/15) | 95,6% ± 3,1% (43/45) |

Velocidad de decodificacion en una RTX 5060 Ti de 16 GB (BF16, 512p+256g): B=1 con 26,8 tok/s (8,37 GiB), B=4 con 93,7 tok/s (10,08 GiB) y B=8 con 163,6 tok/s (12,39 GiB). No se publican cifras especificas de throughput para la variante INT4.

## Requisitos de hardware

- VRAM de la variante INT4: 3,47 GiB segun la model card (3,43 GiB en disco); la variante BF16 requiere 8,37 GiB para B=1 y hasta 12,39 GiB con B=8.
- GPU de consumo: cabe holgadamente en GPUs de 8 GB o superiores; validada en RTX 5060 Ti de 16 GB, donde el entrenamiento LoRA-GRPO pico a 14,1/16,3 GiB.
- Inferencia de contexto largo: 128K completo en BF16 cabe en una RTX 5060 Ti de 16 GB con 13,26 GiB de pico de VRAM.
- GPUs de centro de datos: no se publican datos especificos para A100/H100 con esta variante.
- Despliegue: la model card solo documenta `transformers` con `bitsandbytes` y `accelerate` (`trust_remote_code=True`); no se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para INT4; para BF16, 26,8 tok/s con B=1 en RTX 5060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamaki-3B v1.0 INT4 | 3B | 128K verificado; diseno para 512K | RULER global 95,6%; GPQA 57,07% raw / 69,53% completados | Apache-2.0 | Hugging Face (INT4, BF16, FP8, NVFP4) |
| Tamaki-3B v1.0 BF16 | 3B | Igual | Mismos resultados con mayor precision | Apache-2.0 | Hugging Face |
| Nanbeige4.3-3B (base) | 3B | Igual | GPQA 89,40%, AIME 95,08% | Segun su model card | Hugging Face |
| Qwen3-4B-Thinking-2507 | 4B | no disponible | GPQA 65,80%, AIME25 81,30% | Segun su model card | Hugging Face |
| MiniCPM5-2B | 2B | no disponible | GPQA 70,20%, AIME 86,50% | Segun su model card | Hugging Face |

La ventaja diferencial de Tamaki INT4 es la huella de VRAM (3,47 GiB) y la compresion de KV cache, a costa de una caida significativa en GPQA y AIME frente al base Nanbeige y a modelos como Qwen3-4B-Thinking-2507.

## Limitaciones y advertencias

- La cuantizacion INT4 degrada la precision frente a BF16; ademas, solo se documentan benchmarks de nanbeige y de la version BF16, no evaluaciones especificas de esta variante cuantizada.
- El rendimiento en razonamiento es notablemente inferior al base: 57,07% en GPQA-Diamond y 33,33% en AIME 2026 con topes estrictos; con solo completados sube a 69,53% y 66,67%, pero con un 35,4% y un 50,0% de truncamientos respectivamente.
- Riesgo de truncamiento de trazas largas: en AIME @48K se truncan la mitad de las respuestas; en seguimiento @128K solo 1 de 7 elementos truncados se recupero.
- Solo soporta ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Riesgo de colapso en destilacion debidamente mitigado segun la model card (receta anti-colapso), pero sin evaluaciones independientes publicadas.
- Licencia Apache-2.0 permite uso comercial; sin embargo, requiere `trust_remote_code=True` y `bitsandbytes`, lo que implica revisar el codigo remoto antes de produccion.
- El texto de la model card no detalla sesgos conocidos; no hay informacion disponible al respecto.
- El recuento de parametros no esta verificado y el tamano del repo (7,4 GB) incluye artefactos adicionales al peso INT4; no debe inferirse VRAM del tamano del repo.

## Enlaces

- Modelo INT4 en Hugging Face: https://huggingface.co/shima-ai/Tamaki-3B-INT4
- Modelo base BF16: https://huggingface.co/shima-ai/Tamaki-3B
- Variante FP8: https://huggingface.co/shima-ai/Tamaki-3B-FP8
- Variante NVFP4: https://huggingface.co/shima-ai/Tamaki-3B-NVFP4
- Modelo original Nanbeige: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo de comparacion Qwen3: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
