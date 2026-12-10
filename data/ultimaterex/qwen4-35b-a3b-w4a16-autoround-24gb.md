# ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound-24GB

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound-24GB es una cuantización comunitaria del modelo Qwen4-35B-A3B, publicado por el usuario ultimaterex. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 35.000 millones de parámetros nominales y 3.000 millones activos por token. Esta versión aplica cuantización de pesos INT4 con activaciones en BF16 (esquema W4A16) mediante AutoRound, con el objetivo de que el modelo quepa y funcione en una única GPU de 24 GB, en concreto una RTX 3090.

La relevancia de esta ficha radica en que demuestra que un MoE de 35B puede servirse en hardware de consumo con velocidades de decodificación superiores a 200 tok/s gracias a la decodificación especulativa MTP (multi-token prediction) y a una gestión agresiva de la memoria KV. El autor documenta con detalle el proceso de cuantización, los parches necesarios en vLLM y las mediciones de perplexidad y throughput, lo que la convierte en una referencia útil para quienes despliegan modelos grandes en una sola tarjeta.

El repositorio tiene un tamaño de 42,9 GB, incluye la torre de visión en BF16 y una tabla n-gram en FP8 que vLLM mantiene en disco NVMe. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención QSA, proyecciones DeltaNet, hiperconexiones y capa MTP |
| Parámetros totales | 35B nominales (6.440.814.743 tensores reales en safetensors del repo cuantizado) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | 32K por defecto; hasta 128K con KV en FP8 y `--max-model-len 131072` |
| Tipos de cuantización | W4A16 INT4 (grupo 128, simétrico, AutoRound 200 iteraciones); MTP con INT4 grupo 32; routers, gates, normas y expertos compartidos en BF16; tabla n-gram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), más `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos. Incorpora mecanismos propios de la familia Qwen4: atención QSA (con un indexador disperso), proyecciones DeltaNet, hiperconexiones y una capa de predicción multi-token (MTP) que actúa como cabecera de borrador para decodificación especulativa. La model card del cuantizador no detalla la composición del dataset de entrenamiento ni el número de tokens, por lo que esos datos no están disponibles en la información proporcionada.

La cuantización se realizó con AutoRound (200 iteraciones, calibración de 128 × 2048 muestras) sobre los expertos enrutados, la atención y las proyecciones DeltaNet, dejando en BF16 los routers, gates, proyecciones a/b de DeltaNet, el indexador QSA, las hiperconexiones, los expertos compartidos y las normas. La tabla n-gram (PLE/Engram) se copia sin cambios en FP8 desde Qwen/Qwen4-35B-A3B-FP8 y vLLM la mantiene en disco mediante `--engram-config.disk_offload`. La capa MTP se recuantizó a INT4 con grupo 32 y escalas recortadas por MSE. La torre de visión permanece en BF16. El autor incluye los scripts `quantize_qwen4.py`, `quantize_mtp.py` y `splice.py` para reproducir el proceso.

## Capacidades

- Generación de texto y razonamiento general, con modo de decodificación especulativa MTP.
- Generación de código: el autor reporta ~255 tok/s en decodificación con MTP_N=3 y KV en FP8 sobre una RTX 3090.
- Razonamiento matemático: ~250 tok/s en las mismas condiciones.
- Procesamiento de imágenes: la torre de visión está incluida en BF16; probada con una imagen sintética (círculo rojo, cuadrado azul, número 43) descrita correctamente. El vídeo no está probado.
- Soporte de tool calling y function calling a través de la API OpenAI de vLLM.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Contexto largo: hasta 128K tokens con KV en FP8 y recuperación tipo needle 5/5 a ~59K y ~117K tokens.
- Decodificación especulativa configurable: `MTP_N=1` (por defecto) o `MTP_N=3` para cargas de código y agentes.

## Casos de uso

- Asistente de código en estación de trabajo local: con una RTX 3090 y `MTP_N=3`, el modelo genera código a ~255 tok/s, suficiente para autocompletado interactivo y refactorizaciones en un IDE sin depender de la nube.
- Atención al cliente multi-turno: la ventana de 32K por defecto (hasta 128K con KV en FP8) permite mantener historiales largos de conversación y documentos de referencia en el mismo contexto.
- Agentes con tool calling: la API OpenAI de vLLM expone function calling, lo que permite integrar el modelo en pipelines de agentes que consultan APIs externas o ejecutan acciones multi-paso.
- Análisis de documentos largos con recuperación: con KV en FP8 y 128K de contexto, el modelo puede responder preguntas sobre contratos, informes o bases de código extensas; el autor verificó recuperación needle a ~117K tokens.
- Prototipado de investigación en un solo equipo: investigadores que necesitan un MoE de 35B sin clúster pueden reproducir experimentos en una única GPU de 24 GB, con scripts de cuantización incluidos.
- Procesamiento de imágenes en local: con la torre de visión activada y ajustando el presupuesto de KV (por ejemplo, `--max-model-len 16384 --kv-cache-memory 900000000`), se pueden describir o analizar imágenes en un entorno sin conexión.
- Servicio de inferencia de bajo coste: el throughput de prefill (4,4K–7,2K tok/s) y la decodificación superior a 200 tok/s permiten servir cargas moderadas en una sola tarjeta, con la API compatible con OpenAI en el puerto 8017.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Perplexidad (32K tokens de docs + código), referencia W4A16 g32 BF16 attention en 2× 24 GB | 3,4645 |
| Perplexidad, este modelo en 1× 24 GB | 3,5142 (+1,4 %) |
| Perplexidad, mismo layout con round-to-nearest en 1× 24 GB | 3,6172 (+4,4 %) |
| Decodificación MTP=1 (RTX 3090) | ~200 tok/s código, ~168 prosa, ~80 % aceptación de borrador |
| Decodificación MTP_N=3 con KV FP8 | ~255 tok/s código, ~250 matemáticas, ~141 prosa |
| Decodificación sin MTP | ~129 tok/s |
| Prefill | 4,4K–7,2K tok/s (prompts de 2K–28K) |
| Perplexidad con KV FP8 | 3,508 (frente a 3,514 con BF16 KV) |
| Recuperación needle con KV FP8 | 5/5 a ~59K y ~117K tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19,7 GiB de pesos en GPU en modo solo texto; 20,5 GiB con imágenes activadas.
- GPU recomendadas: RTX 3090 (probada), A100, H100, RTX 4090. Arquitectura Ampere o superior obligatoria; Turing (2080 Ti) no funciona porque Marlin MoE requiere FP16 y QSA de Qwen4 requiere BF16.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB. Con `KV=fp8` y `--kv-cache-memory 2670000000` quedan ~120 MiB libres, por lo que si la tarjeta también alimenta una pantalla hay que reducir el presupuesto de KV.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (soporte upstream en vllm-project/vllm#71659, aún no fusionado), Docker con runtime NVIDIA. Requiere el parche `vllm-patch/mtp.py` y la variable `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128`.
- Latencia y throughput: ver tabla de benchmarks. El prefill va de 4,4K a 7,2K tok/s según la longitud del prompt; la decodificación, de ~129 tok/s sin MTP a ~255 tok/s con MTP_N=3 y KV FP8.
- Opción de offload de prefijos en RAM: `KV=fp8 OFFLOAD_GIB=8` mantiene prefijos expulsados en 8 GiB de RAM del host (un prefijo de 59K tokens se recupera en 0,34 s en lugar de 7,9 s); incompatible con `expandable_segments`, por lo que el script lo desactiva y baja el presupuesto de KV a 2,3 GB (pool de 147K tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-AutoRound-24GB (este) | 35B totales / 3B activos | 32K por defecto, 128K con KV FP8 | Apache 2.0 | Hugging Face, vLLM con parche | Cuantización comunitaria para 1× 24 GB |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales / 3B activos | no disponible en la información | Apache 2.0 | Hugging Face | Requiere mucha más VRAM; referencia de calidad |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | no disponible en la información | Apache 2.0 | Hugging Face | FP8, pensado para GPUs con más memoria; fuente de la tabla n-gram |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 introduce una degradación medible: +1,4 % de perplexidad frente a la referencia W4A16 con atención BF16 en dos GPUs, aunque mejor que round-to-nearest (+4,4 %).
- Requiere un parche específico de vLLM (`vllm-patch/mtp.py`) y una imagen day-0 no fusionada en upstream; el soporte puede romperse con actualizaciones de vLLM.
- La configuración por defecto de `launch.sh` deja solo ~120 MiB libres en una RTX 3090 sin pantalla; con display conectado hay que reducir `--kv-cache-memory`.
- El modo de imagen requiere sacrificar contexto o presupuesto de KV; el vídeo no está probado.
- No funciona en GPUs Turing (2080 Ti) por incompatibilidad entre Marlin MoE (FP16) y QSA de Qwen4 (BF16).
- El offload de prefijos en RAM no es compatible con `expandable_segments`.
- Idiomas soportados no disponibles en la información; el comportamiento multilingüe no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo en la model card.
- Aunque la licencia es Apache 2.0, conviene verificar los términos del modelo base Qwen4-35B-A3B antes de uso comercial.
- El repositorio tiene 42,9 GB, por encima de lo que cabe en muchos discos de sistema; la descarga y el almacenamiento deben planificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Pull request de soporte en vLLM: https://github.com/vllm-project/vllm/pull/71659
