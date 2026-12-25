# sfxnz/DeepSeek-V4.1-Flash-1214-EXL3

## Resumen
DeepSeek-V4.1-Flash-1214-EXL3 es una cuantizacion de 3 bits (2,78 bits por peso) del modelo DeepSeek-V4.1-Flash-1214 publicado por sfxnz en Hugging Face. No es un modelo entrenado desde cero: es un repack EXL3 del checkpoint BF16 original de DeepSeek, re-codificado mediante trellis MCG con precision mixta por experto (K en {2, 3, 4}). El objetivo es reducir los ~510,3 GB del formato nativo MXFP4/MXFP8 a unos 411,1 GB de repositorio para que el modelo quepa en un nodo doble de NVIDIA DGX Spark (GB10) con tensor-parallel 2.

La relevancia practica es la inferencia local de un MoE de ~307,6 mil millones de parametros totales en hardware de escritorio de gama alta (dos Spark con memoria unificada), manteniendo una ventana de KV en FP8 sin perdida de mas de 2,27 millones de tokens. La model card reporta un KL de 0,018067 nats/token frente al modelo nativo, lo que indica que la cuantizacion introduce una deriva pequena pero medible.

El pack esta pensado para vLLM con una imagen personalizada (ExLlamaV3 no carga packs EXL3 con K mixto por experto en sus wheels estandar) y para servir como API compatible con OpenAI en `http://<head>:8000/v1`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (decodificacion especulativa MTP/DSpark; 40 capas backbone, 384 expertos por capa) |
| Parametros totales | 307.617.885.394 (~307,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona ventanas de KV empaquetadas de 4x500K y pruebas de 65K y 128K) |
| Tipos de cuantizacion | EXL3 MCG trellis, 3 bits, 2,78 bpw medios (K por experto en {2, 3, 4}); cabezal LM preservado en BF16 y servido como MXFP8 online por defecto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3); repo de 411,1 GB |

## Arquitectura y entrenamiento
El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de mezcla de expertos con 40 capas de backbone y 384 expertos por capa, mas un cabezal `lm_head` en BF16. La cuantizacion EXL3 de sfxnz solo re-codifica los expertos enrutados (backbone), dejando el resto de tensores no enrutados en sus tipos originales MXFP8/MXFP4/BF16, y los expertos del drafter DSpark/MTP intactos. Las tablas Engram se mantienen en NVMe en tiempo de servicio.

El proceso de cuantizacion usa ExLlamaV3 v1.7.4 con `scaled_hessian=True` y `sigma_reg=0.010`, sobre 534.456 tokens de calibracion en dos etapas: las capas 20-39 se calibran a traves de las capas 0-19 ya cuantizadas (Hessians en manifold). El resultado son 2,779991 bpw medios en los expertos enrutados. No se indica en la informacion disponible si el modelo base fue entrenado con RLHF, DPO u otro metodo de alineamiento posterior.

## Capacidades
- Generacion de texto conversacional y razonamiento, con modo de pensamiento activado en las pruebas de rendimiento (Thinking On).
- Matemáticas y resolución de problemas: 97% en GSM8K segun el model-index.
- Tool calling y function calling: 24/24 argumentos exactos en la verificacion declarada.
- Recuperacion en contexto largo: needle retrieval 9/9 y 4/4 en pruebas concurrentes a 65K.
- Capacidades de vision: el pipeline es image-text-to-text y la card menciona warmup de vision y un resultado "vision PASS"; los detalles de arquitectura de vision no estan disponibles.
- Multilingue: no disponible.
- Servicio como API compatible con OpenAI via gateway DeepSeek.

## Casos de uso
- Atencion al cliente automatizada en entorno on-premise: el pack permite desplegar un MoE de 307 B con ventana de KV empaquetada de hasta 3,0 millones de tokens (con 8 GiB de KV FP8), suficiente para historiales multi-turno muy largos sin salir del nodo local.
- Asistente con acceso a herramientas en produccion interna: los 24/24 en exact-args y el soporte de tool calling lo hacen adecuado para orquestar llamadas a APIs internas con argumentos estrictos.
- Analisis de documentos extensos: recuperacion needle 9/9 y pruebas de contexto 65K/128K permiten tareas de busqueda sobre contratos, informes o codigo con ventanas de un solo digito de cientos de miles de tokens.
- Codigo y matematicas en pipelines de revision: 97% en GSM8K y el ir de razonamiento lo hacen util para verificacion de pasos logicos y pruebas de comportamiento en CI/CD interno.
- Despliegue en hardware de escritorio de gama alta: el caso de diseno explicito es servir en 2x NVIDIA DGX Spark (GB10) con arranque frio de 50,7-54,8 s y decodificacion de 39,6 tok/s en C1.
- Inferencia local en entornos con requisitos de confidencialidad: licencia MIT y pesos descargables permiten ejecutar sin enviar datos a terceros, aunque el modelo base hereda las consideraciones de DeepSeek.
- Investigacion sobre cuantizacion de MoE: el pack documenta el metodo per-expert mixed-K con metricas KL frente al modelo nativo, util como referencia reproducible.

## Benchmarks y rendimiento
Resultados declarados por el autor (model-index; no verificados):

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| GSM8K | Accuracy | 97,0% | no |
| MMLU (4x57 panel) | Accuracy | 94,74% | no |
| Tool calling y contexto largo | Tools exact args | 24/24 | no |
| Tool calling y contexto largo | Needle retrieval | 9/9 | no |
| Tool calling y contexto largo | Teacher-forced NLL | 0,147926 | no |

Rendimiento de servicio medido en 2x DGX Spark (Round 48, preset sm_121a):

| Metrica | Round 48 | Baseline e23-1214 |
|---|---|---|
| Decode C1 (T=0,8, Thinking On) | 39,6 tok/s, TTFT 317,8 ms | pendiente |
| Decode C2 / C3 / C4 (agregado) | 59,6 / 69,7 / 73,1 tok/s | pendiente |
| Cold prefill 4K / 16K / 64K / 128K | 2.951,2 / 4.398,4 / 4.999,5 / 4.960,8 tok/s | 2.711,1 / 3.721,0 / 4.272,8 tok/s, 128K N/A |
| Short-prompt TTFT | 172,5 ms mediana | 138-170 ms |
| Packed KV pool (4x500K) | 3,50-3,75 GiB (swap=0) | 6,0 GiB (2,28M tokens) |
| Cold startup (incluye vision) | 50,70-54,82 s | 100,1 s |
| KL servido vs nativo 1214 (n=102.503) | 0,018067 nats/token; dnll +0,003078; top1 0,9598 | mismo pack |

## Requisitos de hardware
- Dos nodos NVIDIA DGX Spark (GB10) en tensor-parallel 2, unidos por cable directo ConnectX RoCE (por defecto `HEAD_IP=10.100.8.1`, `WORKER_HOST=spark2`, interfaz `enp1s0f1np1`).
- ~450 GB de disco libre por nodo: los dos shards Engram ocupan ~95 GiB cada uno.
- 8 GiB de KV en FP8 recomendados por la receta, suficientes para 3.038.615 tokens; en las pruebas se uso un pool de 6,0 GiB.
- No cabe en GPU consumer (RTX 4090, etc.): con 307,6 B de parametros y 411,1 GB de pesos, es inviable con 24-48 GB de VRAM.
- Opciones de despliegue: vLLM con la imagen `dsv41-flash-exl3-sm121:e23-1214` (obligatoria; las wheels estandar no cargan EXL3 con K mixto por experto). No hay soporte documentado para llama.cpp, Ollama o TGI.
- Latencia y throughput reportados: ver seccion de benchmarks.
- Variables relevantes: `DSV41_LMHEAD_MXFP8=1` (por defecto) o `0` para BF16 sin perdida; `KV_CACHE_MEMORY=8589934592`; `HF_XET_HIGH_PERFORMANCE=1` con Hugging Face xet activado.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base, MXFP4/MXFP8 nativo) | 307,6 B | no disponible | Referencia KL 0 (nativo); MMLU 94,74, GSM8K 97 | MIT | Hugging Face `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| DeepSeek-V4.1-Flash-1214-EXL3 (este) | 307,6 B (2,78 bpw en expertos enrutados) | no disponible (hasta 3,0M tokens de KV) | KL 0,018067 nats/token frente al nativo | MIT | Hugging Face, 411,1 GB |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de otros desarrolladores no esta disponible en la informacion suministrada.

## Limitaciones y advertencias
- Cuantizacion a 3 bits: la KL de 0,018067 nats/token y el dnll de +0,003078 suponen una perdida de calidad medible aunque baja; los benchmarks declarados no estan verificados.
- El pack solo carga con la imagen vLLM personalizada del autor; las wheels oficiales de vLLM y ExLlamaV3 no soportan K mixto por experto.
- Los pesos de vision y los tensores no enrutados dependen del checkpoint base, con requisitos de disco y memoria en NVMe (Engram shards de ~95 GiB).
- Restricciones geograficas y de accesibilidad de la ruta Zero Data Retention (no disponible en la informacion); la licencia MIT permite uso comercial, pero el modelo base y la verificacion de la cuantizacion son responsabilidad del desplegador.
- Riesgo de alucinacion no cuantificado; el model-index no incluye pruebas de fidelidad factual.
- Idiomas soportados no documentados; no hay garantia de rendimiento en castellano.
- Sesgos conocidos: no disponibles.
- Los resultados de rendimiento se midieron con un preset especifico (sm_121a, Round 48, `swap=0`); otros entornos pueden dar cifras inferiores.
- No se proporciono enlace a benchmark independiente ni a paper del pack; los datos proceden de la model card del autor.

## Enlaces
- Hugging Face: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de despliegue (receta 2x DGX Spark): https://github.com/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3-2.78bpw-vLLM-2x-DGX-Spark
- Revision del pack: 72eafca558ce82ae241ee81e9937a64e843ce26c
- Revision del modelo base: 8108c1f477ea07125394e8be34696f6f9b13cfe
