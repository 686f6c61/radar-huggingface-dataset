# ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound-24GB

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound-24GB es una versión cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, preparada por el usuario ultimaterex para que pueda ejecutarse en una única GPU de 24 GB de VRAM (probado en una RTX 3090) mediante vLLM. Se trata de una cuantización W4A16 (pesos INT4, activaciones BF16) generada con AutoRound, con grupo de 128 y calibración de 128 muestras de 2048 tokens durante 200 iteraciones. El objetivo es claro: hacer accesible un modelo MoE de gran tamaño en hardware de consumo sin renunciar a la decodificación especulativa MTP ni a la ventana de contexto extendida.

El modelo base es un MoE con 35B parámetros totales y 3B activos por token, aunque el checkpoint safetensors de esta versión reporta 6.440.814.743 parámetros almacenados (los expertos enrutados se empaquetan en INT4 y parte de los pesos se mantienen en BF16 o FP8). La cuantización preserva en BF16 los componentes críticos (routers, gates, proyecciones DeltaNet a/b, indexador QSA, hiperconexiones, expertos compartidos y normas), mantiene la torre de visión intacta en BF16 y conserva la tabla N-gram en FP8 original de Qwen, que vLLM puede descargar a NVMe.

La relevancia de esta ficha radica en que demuestra un patrón de despliegue práctico: un MoE grande con atención híbrida, MTP y visión, servido en una sola tarjeta consumer con ~200 tok/s de decodificación y hasta 128K de contexto usando KV en FP8. Es una referencia útil para quien quiera evaluar si un MoE de esta categoría cabe en su infraestructura sin recurrir a clústeres multi-GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención híbrida (DeltaNet + QSA indexer), MTP y torre de visión |
| Parámetros totales | 35B en el modelo base; 6.440.814.743 en el checkpoint safetensors cuantizado |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | 32K por defecto; hasta 64K con KV BF16 maximizado; hasta 128K con KV FP8 |
| Tipos de cuantización | INT4 W4A16 (grupo 128, simétrico, AutoRound 200 iteraciones); BF16 para routers, gates, DeltaNet a/b, QSA, hiperconexiones, expertos compartidos y normas; FP8 para tabla N-gram; MTP con expertos enrutados INT4 (grupo 32, escalas MSE-clipped) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, lo que permite un coste de cómputo por token comparable a un modelo denso de ~3B. Incorpora atención híbrida: proyecciones DeltaNet junto con un indexador QSA (atención dispersa), hiperconexiones y una tabla N-gram (PLE/Engram) que en esta versión se mantiene en FP8 y puede servirse desde disco mediante `--engram-config.disk_offload` de vLLM. También incluye una torre de visión en BF16 y una capa MTP (multi-token prediction) para decodificación especulativa.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, RLHF/DPO). La innovación técnica destacable de esta ficha es la receta de cuantización: AutoRound sobre expertos enrutados, atención y proyecciones DeltaNet en INT4 con grupo 128, dejando en BF16 los componentes sensibles a la precisión, y una capa MTP requantizada por separado con grupo 32 y escalas recortadas por MSE. El resultado mantiene una perplejidad de 3.5142 frente a 3.4645 de la referencia W4A16 g32 con atención BF16 en 2 GPUs (+1,4%), y mejora claramente sobre un redondeo simple a vecino más cercano (3.6172, +4,4%).

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto configurable de 32K a 128K tokens.
- Generación de código: el autor reporta ~200 tok/s en decodificación con MTP=1 y ~255 tok/s con MTP_N=3 en una RTX 3090.
- Razonamiento matemático: ~250 tok/s con MTP_N=3 y KV FP8 en la misma tarjeta.
- Procesamiento de imágenes: la torre de visión está incluida en BF16 y se activa configurando `--limit-mm-per-prompt '{"image":1,"video":0}'`; probada con una PNG sintética (círculo rojo, cuadrado azul, número 43) descrita correctamente. Vídeo no probado.
- Decodificación especulativa MTP con aceptación de borrador de ~80% y hasta 3 tokens por paso (`MTP_N=3`).
- Recuperación de aguja en contexto largo: 5/5 a ~59K y ~117K tokens con KV FP8.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre una RTX 3090: con MTP_N=3 y KV FP8 el modelo decodifica ~255 tok/s en código, lo que permite autocompletado y generación de funciones en un flujo interactivo sin depender de la nube. La ventana de 128K permite incluir repositorios medianos como contexto.
- Razonamiento matemático y resolución de problemas paso a paso: ~250 tok/s con MTP_N=3 en la misma tarjeta, adecuado para pipelines de verificación simbólica o generación de soluciones con validación posterior.
- Análisis de documentos largos con recuperación de información: la ventana de 128K con KV FP8 y la recuperación de aguja 5/5 a ~117K tokens permiten resumir contratos, informes o documentación técnica extensa en una sola pasada.
- Procesamiento de imágenes puntual en local: activando la torre de visión con `{"image":1,"video":0}` y ajustando el presupuesto de KV, se pueden describir capturas, diagramas o figuras en un entorno sin conectividad.
- Servicio de API compatible con OpenAI en una sola GPU: `launch.sh` expone un endpoint en el puerto 8017 con la API de vLLM, lo que facilita integrar el modelo en herramientas existentes (clientes OpenAI, LangChain, etc.) sin cambiar el código de cliente.
- Evaluación e investigación de cuantización: los scripts `quantize_qwen4.py`, `quantize_mtp.py` y `splice.py` permiten reproducir la receta y comparar configuraciones (grupo 128 vs 32, AutoRound vs RTN, KV BF16 vs FP8) sobre el mismo hardware.
- Despliegue con caché de prefijos en RAM: con `KV=fp8 OFFLOAD_GIB=8`, un prefijo de 59K tokens se recupera en 0,34 s en lugar de 7,9 s, útil para agentes que reutilizan un mismo contexto de sistema en muchas llamadas.

## Benchmarks y rendimiento

Resultados reportados por el autor en una RTX 3090 (24 GB):

| Métrica | Configuración | Valor |
|---|---|---|
| Decodificación (MTP=1) | Código | ~200 tok/s |
| Decodificación (MTP=1) | Prosa | ~168 tok/s |
| Decodificación (MTP_N=3, KV FP8) | Código | ~255 tok/s |
| Decodificación (MTP_N=3, KV FP8) | Matemáticas | ~250 tok/s |
| Decodificación (MTP_N=3, KV FP8) | Prosa | ~141 tok/s |
| Aceptación de borrador MTP | MTP=1 | ~80% |
| Prefill | Prompts de 2K–28K | 4,4K–7,2K tok/s |
| Contexto máximo | `launch.sh` (BF16 KV, 1,3 GB) | 32K (pool de 34,8K tokens) |
| Contexto máximo | `KV=bf16max` | 64K (pool de 88K tokens) |
| Contexto máximo | `KV=fp8` | 128K (pool de 172K tokens) |

Perplejidad sobre 32K tokens de documentación y código:

| Checkpoint | GPUs | PPL |
|---|---|---|
| W4A16 g32 con atención BF16 (referencia) | 2× 24 GB | 3,4645 |
| Este modelo | 1× 24 GB | 3,5142 (+1,4%) |
| Mismo layout, redondeo simple (RTN) | 1× 24 GB | 3,6172 (+4,4%) |

Recuperación de aguja con KV FP8: 5/5 a ~59K y ~117K tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19,7 GiB de pesos en GPU en modo solo texto; 20,5 GiB con imágenes activadas. El presupuesto de KV se configura por separado (1,3 GB conservador, 2,67 GB maximizado).
- GPU recomendadas: RTX 3090 (probada), Ampere o superior. Turing (2080 Ti) no funciona porque Marlin MoE requiere FP16 y QSA de Qwen4 requiere BF16.
- Cabe en GPU consumer de 24 GB: RTX 3090, 4090 (24 GB). Las configuraciones maximizadas dejan ~120 MiB libres en una 3090 sin pantalla conectada (PyTorch ve 23,8 GiB); si la tarjeta también maneja un display, hay que bajar `--kv-cache-memory`.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (soporte upstream en vllm-project/vllm#71659, aún no fusionado). El repo incluye `launch.sh` y un parche `vllm-patch/mtp.py` que crea las proyecciones del borrador MTP en meta device para evitar OOM en 24 GB.
- Variables clave: `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128` (el buffer de prefill del indexador QSA por defecto, 512 MiB, no se contabiliza al arrancar y provoca OOM en el primer prompt largo) y `--kv-cache-memory 1300000000` en lugar de `--gpu-memory-utilization`.
- Latencia y throughput: ver tabla de benchmarks. Sin MTP, la decodificación baja a ~129 tok/s y el pool de KV es mayor.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Despliegue en 24 GB |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-AutoRound-24GB | 35B (6,44B almacenados) | 3B | 32K–128K | Apache 2.0 | Sí, vLLM con parche MTP |
| Qwen/Qwen4-35B-A3B (BF16) | 35B | 3B | no disponible | Apache 2.0 | No (requiere >24 GB) |
| Qwen/Qwen4-35B-A3B-FP8 | 35B | 3B | no disponible | Apache 2.0 | No confirmado en 24 GB |
| ultimaterex/Swift-Qwen4-35B-A3B-W4A16-AutoRound | 35B | 3B | no disponible | Apache 2.0 | Sí, misma receta y tamaño |

La alternativa Swift, sobre el fine-tune de UkisAI, emplea la misma receta y ocupa el mismo espacio, pero según el autor razona con entre un 10% y un 25% menos de tokens en pruebas pequeñas y hasta un 50% menos en los benchmarks agénticos de UkisAI, a la misma velocidad en la misma tarjeta. No se dispone de datos de benchmarks estándar para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Requiere la imagen day-0 `vllm/vllm-openai:qwen4` y el soporte upstream aún no está fusionado (vllm-project/vllm#71659); no funciona con vLLM estándar sin ese parche.
- El parche `vllm-patch/mtp.py` es necesario para evitar OOM en 24 GB con MTP activado; sin él, hay que desactivar la decodificación especulativa.
- Turing (2080 Ti) no es compatible por requisitos de precisión de Marlin MoE (FP16) y QSA (BF16).
- Los ajustes maximizados de KV dejan ~120 MiB libres en una 3090 sin pantalla; con display conectado hay que reducir el presupuesto de KV o el contexto.
- La cuantización INT4 introduce una degradación medible: +1,4% de perplejidad frente a la referencia W4A16 g32 con atención BF16 en dos GPUs.
- El vídeo no está probado; solo se validó la torre de visión con una imagen sintética.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen4-35B-A3B y de los pesos MTP actualizados (commits e45bb95 / c93e56b) antes de desplegar en producción.
- El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización, por lo que la evaluación de calidad se limita a perplejidad y recuperación de aguja.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Alternativa Swift cuantizada: https://huggingface.co/ultimaterex/Swift-Qwen4-35B-A3B-W4A16-AutoRound
- Fine-tune Swift de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Pull request de soporte upstream en vLLM: https://github.com/vllm-project/vllm/pull/71659
