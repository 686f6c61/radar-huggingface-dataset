# qwegnai/ERNIE-5.5-Flash-Base-QWP-Mixed

## Resumen

ERNIE-5.5-Flash-Base-QWP-Mixed es un pack de pesos cuantizado del modelo base `baidu/ERNIE-5.5-Flash-Base-BF16`, publicado por el usuario `qwegnai` en Hugging Face. Se trata de un checkpoint preentrenado (no instruct) de arquitectura MoE con 280.000 millones de parametros totales y 14.000 millones activos por token, comprimido a 81,61 GiB mediante una combinacion de cuantizacion vectorial esferica (SHVQ) en los expertos enrutados y cuantizacion HQ8 en el tronco denso, atencion y cabeza de salida.

La relevancia del pack radica en que permite cargar el modelo completo de forma residente en memoria unificada de un Mac con 128 GB de Apple Silicon, manteniendo un contexto nativo de 1.048.576 tokens con 0 fallos de SSD. El pack utiliza el contenedor propietario QWP1 y solo es cargable en el motor de inferencia Qwegn (Swift + Metal 4), no en safetensors, GGUF ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 43 capas de backbone (1 FFN densa + 42 Latent-MoE), 37 capas HCA (Heavily Compressed Attention) y 6 capas MLA-DSA, mHC de 4 streams, lm_head MultiMax |
| Parametros totales | 280B |
| Parametros activos | 14B (+0,36B de capa compartida ECHO) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | HQ8_G32 (tronco), SHVQ15_G64 (w1/w3 expertos), SHVQ3_G64 (w2 expertos); 2,52 bits/param global, 2,26 bpw en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | ernie-5.5-flash-base-model-license-v1.0 (other) |
| Formato de pesos | QWP1 (contenedor propietario Qwegn); no safetensors, no GGUF, no MLX |

## Arquitectura y entrenamiento

El modelo base es un MoE de 43 capas con 512 expertos enrutados por capa, enrutamiento dual-split sigmoide top-10 mas 1 experto compartido, y `moe_latent_size=2048`. La activacion es `SituAndMul` con `beta=4.0` y `linear_beta=25.0`. La atencion combina 37 capas HCA con compresion KV 128:1, anillo SWA de 128 tokens y YaRN con `theta=160.000`, junto con 6 capas MLA-DSA de RoPE desacoplado con `index_topk=2048` y transformada Walsh-Hadamard H_128. El modelo incorpora 4 streams mHC con Sinkhorn-20 (`hc_eps=1e-6`, `hc_head`), una cabeza `MultiMax` con vocabulario de 201.216 tokens y una capa compartida ECHO en la capa 43.

El pack aplica rotacion ortonormal Walsh-Hadamard y codebooks SHVQ 4D esfericos sobre cada tensor de experto enrutado en las capas 1-42, mientras que el tronco denso, atencion, router, experto compartido y cabeza MultiMax permanecen en HQ8_G32. La fidelidad offline frente al oraculo BF16 en 64 posiciones con vocabulario completo es de 0,1757 nats/token de KL media, 0,9323 de KL maxima y 79,69% de acuerdo top-1. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva en modo base (no instruct); requiere prompting few-shot o fine-tuning para tareas de instruccion.
- Razonamiento y generacion de codigo y matematicas como capacidades del modelo base, sin datos especificos de benchmark publicados en la informacion disponible.
- Contexto largo nativo de 1M tokens con recuperacion verificada de 3/3 needle passkeys a 18,7K, 147,6K y 296K.
- Decodificacion especulativa integrada ECHO (`--mtp-drafts 1`) en el motor Qwegn.
- Soporte de cache de prefijo caliente (673,9x, 12 ms) y archivo `.qwcache`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Procesamiento de documentos extensos: el modelo puede ingerir hasta 1M tokens en una sola pasada, lo que permite analizar libros completos, expedientes legales o bases de codigo sin trocear, gracias a la ventana nativa de 1.048.576 tokens y a la recuperacion verificada de agujas a 296K.
- Investigacion en arquitecturas MoE de gran escala: el pack permite ejecutar un MoE de 280B en hardware de consumo Apple Silicon, util para estudiar enrutamiento, latentes y comportamiento de atencion comprimida sin acceso a clusters.
- Fine-tuning ligero sobre modelo base: al ser un checkpoint base, se puede partir de el para adaptar a dominios concretos (juridico, biomedico) con LoRA o ajuste completo en entornos con memoria unificada amplia.
- Evaluacion de cuantizacion: la fidelidad KL frente a BF16 (0,1757 nats/tok, 79,69% top-1) permite comparar esquemas SHVQ frente a otras alternativas de compresion en tareas de generacion real.
- Generacion de codigo offline en estaciones de trabajo: con 14B activos y decodificacion ECHO a 52,55 tok/s en CLI, es viable para autocompletado y generacion en local sin conexion.
- Servidor de inferencia local con contexto largo: `qwg serve` con cache de prefijo caliente (12 ms) y throughput de 53,6 tok/s permite servir conversaciones multi-turno con historial extenso en un unico Mac de 128 GB.
- Prototipado de pipelines de recuperacion aumentada: la combinacion de contexto 1M y recall 3/3 a 296K lo hace adecuado para RAG de corpus grandes sin reindexado agresivo.

## Benchmarks y rendimiento

Resultados medidos en Apple M5 Max (128 GB UMA, GPU Apple10 NAX de 40 nucleos, macOS 26.2+) con `--kv-mode q4 --temperature 0 --prefill-chunk-size 4096`:

| Metrica | Resultado |
|---|---|
| Prefill CLI 4,4K | 1.420,5 tok/s GPU (1.408,9 wall) |
| Prefill CLI 17,2K | 1.138,8 tok/s (ECHO) |
| Prefill CLI 18,7K | 1.024,2 tok/s |
| Prefill CLI 147,6K | 902,0 tok/s |
| Prefill CLI 296K | 480,3 tok/s |
| TTFT en frio / cache caliente / `.qwcache` | 167 ms / 12 ms (673,9x) / 0,29 s (78,59x) |
| Decode serial (d=0) | 35,81 tok/s (100% SHA-256 exacto) |
| Decode ECHO especulativo (d=1, CLI) | 52,55 tok/s (100% SHA-256 exacto) |
| `llmprobe --bench-only` (servidor, ECHO d=1) | 53,6 tok/s mediana (54,5 pred) |
| KL offline 64 posiciones vs BF16 | 0,1757 nats/tok (p95 0,6654, max 0,9323, 79,69% top-1) |
| Recall 3 agujas a 18,7K / 147,6K / 296K | 3/3 en los tres casos |
| Residencia 1M UMA (KV q4) | 100% residente (85,07 GiB RAM, 0 SSD misses) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 81,61 GiB de pesos mas overhead; 80,67 GiB de RAM base y 85,07 GiB con contexto de 1M y KV q4.
- Hardware recomendado: Apple Silicon con 128 GB de memoria unificada (medido en M5 Max); no cabe en GPUs consumer de 24 GB ni en Apple Silicon de 64 GB.
- Cabe en consumer GPU: no; el pack esta disenado para Mac de 128 GB UMA.
- Opciones de despliegue: exclusivamente el motor Qwegn (v0.52.0+ recomendado, v0.18.0+ minimo) en Swift + Metal 4; no compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: prefill 1.420,5 tok/s a 4,4K; decode 35,81 tok/s serial y 52,55 tok/s con ECHO d=1; TTFT en frio 167 ms y cache caliente 12 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Base-QWP-Mixed (este pack) | 280B total / 14B activos | 1.048.576 | ernie-5.5-flash-base-model-license-v1.0 | QWP1, solo Qwegn |
| baidu/ERNIE-5.5-Flash-Base-BF16 (origen) | 280B total / 14B activos | 1.048.576 | misma licencia | safetensors BF16, 533,59 GiB |
| Alternativas MoE de ~280B con 14B activos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos en la informacion proporcionada. La unica comparativa directa es frente al checkpoint BF16 de origen, del que este pack ocupa 81,61 GiB frente a 533,59 GiB (-451,98 GiB) con una fidelidad KL de 0,1757 nats/tok.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no responde de forma fiable a instrucciones sin few-shot o fine-tuning.
- Dependencia total del motor Qwegn: el contenedor QWP1 no carga en safetensors, GGUF ni MLX, lo que limita el despliegue a Apple Silicon con Swift + Metal 4.
- Licencia `other` (ernie-5.5-flash-base-model-license-v1.0): hay que revisar el archivo LICENSE antes de cualquier uso comercial.
- Riesgo de alucinacion propio de un modelo base sin alineacion; no se documentan mitigaciones.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- La cuantizacion SHVQ a 2,52 bits/param introduce una divergencia medible frente a BF16 (79,69% de acuerdo top-1, KL max 0,9323), que puede afectar a tareas sensibles a precision.
- El pack esta pensado para 128 GB UMA; en configuraciones menores el modelo no cabe y el rendimiento se degrada por paginacion.
- No se documentan sesgos conocidos, pero al ser un checkpoint base hereda los del modelo de origen, no detallados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/ERNIE-5.5-Flash-Base-QWP-Mixed
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Base-BF16
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
