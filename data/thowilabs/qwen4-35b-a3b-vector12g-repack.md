# ThowiLabs/Qwen4-35B-A3B-Vector12G-repack

## Resumen

Qwen4-35B-A3B-Vector12G-repack es un empaquetado listo para ejecutar del modelo base Qwen/Qwen4-35B-A3B (Alibaba, licencia Apache 2.0), publicado por ThowiLabs. Se trata de un modelo MoE híbrido de 35B de parámetros totales con 3B activos por token, cuantizado en GGUF con el formato UD-IQ3_XXS y sometido a una ablación quirúrgica ("abliterated") que reduce los rechazos en prompts técnicos de seguridad. El repositorio incluye dos shards del modelo, un proyector de visión en F16, un runtime de llama.cpp compilado para CUDA 12.8 y un script `serve.sh` que detecta el hardware y ajusta el contexto y el offload automáticamente.

La relevancia de este repack radica en que integra en un solo paquete todo lo necesario para servir el modelo con llama.cpp estándar (versión b13077 o superior), sin paso de compilación. La arquitectura `qwen4exp` combina capas de atención completa cada cuatro capas con capas SSM recurrentes, incorpora un bloque MTP (multi-token prediction) para decodificación especulativa y cuenta con una tabla PLE de n-gramas de 20,5B en el segundo shard. El contexto nativo es de 1.048.576 tokens, aunque el script de arranque lo limita a 262.144.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp: MoE híbrido, 40 capas + 1 bloque MTP, 256 expertos top-8, atención completa cada 4 capas, SSM recurrente en el resto |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales en el nombre del modelo |
| Parametros activos | 3B (según nombre del modelo y model card) |
| Longitud de contexto | 1.048.576 nativo; limitado a 262.144 por `serve.sh` |
| Tipos de cuantizacion | UD-IQ3_XXS (modelo), F16 (proyector de visión); KV cache configurable en f16, q8_0 o q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards) + mmproj-F16.gguf |

## Arquitectura y entrenamiento

La arquitectura `qwen4exp` es un transformer MoE híbrido con 40 capas más un bloque MTP integrado. Cada cuarta capa utiliza atención completa y el resto emplea SSM recurrente, lo que reduce el coste de memoria del KV cache: solo 10 capas mantienen estado de atención completo. El modelo dispone de 256 expertos con enrutamiento top-8 y una tabla PLE (n-gram) de 20,5B parámetros almacenada en el segundo shard, que llama.cpp carga automáticamente desde el mismo directorio. El bloque MTP permite decodificación especulativa integrada, que llama.cpp aprovecha directamente sin necesidad de un archivo sidecar separado.

La cuantización UD-IQ3_XXS proviene de Unsloth y fue sometida a una ablación Heretic-v3 sobre 44 tensores densos en Q8_0, dejando el resto de tensores bit-idénticos a la cuantización original. El proyector de visión `mmproj-F16.gguf` proviene de unsloth/Qwen4-35B-A3B-GGUF, ya que el repositorio abliterated upstream no lo incluye; la ablación no afecta al tower de visión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Razonamiento controlable por petición mediante `chat_template_kwargs: {"enable_thinking": false}` o `reasoning_effort: off|low|high|xhigh` (etiquetas think).
- Capacidades multimodales de visión gracias al proyector `mmproj-F16.gguf`.
- Decodificación especulativa mediante el bloque MTP integrado.
- Soporte de contexto largo: hasta 262.144 tokens con el script de arranque y 1.048.576 nativos.
- Reducción intencionada de rechazos en prompts técnicos de seguridad (abliterated), orientado a investigación autorizada en ciberseguridad.
- Compatibilidad con la API OpenAI de llama-server (`/v1`) y con la interfaz web integrada.
- Soporte de cuantización de KV cache (f16, q8_0, q4_0) para ajustar el consumo de VRAM.

## Casos de uso

- Investigación en ciberseguridad autorizada: análisis de vulnerabilidades, ingeniería de red team y resolución de CTFs, aprovechando la reducción de rechazos en prompts técnicos de seguridad.
- Análisis de documentos extensos: con 262.144 tokens de contexto efectivo, el modelo puede procesar informes técnicos, bases de código o expedientes completos en una sola pasada sin fragmentación.
- Atención al cliente técnica especializada: conversaciones multi-turno con contexto largo y razonamiento controlable por petición para ajustar el coste computacional según la complejidad de la consulta.
- Asistente multimodal de inspección: el proyector de visión permite analizar capturas de pantalla, diagramas de red o fotografías de infraestructura junto con texto.
- Generación de código en pipelines locales: la API compatible con OpenAI de llama-server permite integrarlo en herramientas de desarrollo sin depender de servicios en la nube.
- Despliegue en hardware modesto: el tier B permite ejecutar el modelo en una GPU de 11-16 GiB (por ejemplo, RTX 3060 12 GB o T4) con expertos MoE en CPU y caché de 6-8 GiB en GPU.
- Investigación académica sobre modelos abliterated: el repack permite reproducir experimentos de ablación con hashes SHA-256 verificables y cuantización determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo cuantizado ocupa aproximadamente 26,76 GiB en disco (16,03 GiB shard 1 + 10,73 GiB shard 2) más 0,84 GiB del proyector. El tier A requiere 20 GiB o más de VRAM total; el tier B funciona con GPU de 11-16 GiB.
- GPU recomendadas: tier A con 2x T4, L4 o A100 (20 GiB o más de VRAM total); tier B con RTX 3060 12 GB o T4.
- Consumer GPU: sí, en GPUs de 12 GB o más mediante el tier B, con expertos MoE en CPU y caché de expertos en GPU (`-ncmoe 40 --moe-cache-mib ...`).
- RAM: 24 GiB recomendados; el shard PLE de 11,52 GB se mapea en memoria y puede paginar desde disco con menos RAM.
- Opciones de despliegue: llama.cpp b13077 o superior (obligatorio; versiones anteriores fallan con `unknown pre-tokenizer type: 'qwen4'`), llama-server con API OpenAI en `/v1`, runtime incluido `llama-b13267-bin-ubuntu-cuda-12.8-x64.tar.gz`, notebook `Qwen4-35B-A3B-Vector12G.ipynb` para entornos de notebook.
- Requisitos del sistema: Linux x86_64, glibc 2.38+ (por ejemplo, Ubuntu 24.04), driver NVIDIA con `libcuda.so.1`.
- Contexto por tier: tier A calcula el contexto desde la VRAM con tope de 262.144 tokens; tier B fija 262.144 (131.072 con `CTK=f16`); tier C (solo CPU) fija 32.768 tokens con rendimiento muy lento.
- KV cache por token: 30.720 bytes con f16, 16.320 con q8_0, 8.640 con q4_0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThowiLabs/Qwen4-35B-A3B-Vector12G-repack | 35B MoE (3B activos) | 1.048.576 nativo / 262.144 en serve.sh | Apache 2.0 | GGUF (2 shards) + mmproj | Abliterated, incluye runtime y script de arranque |
| PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF | 35B MoE (3B activos) | 262.144 | Apache 2.0 | GGUF | Fuente de la cuantización abliterated; sin runtime ni script |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE (3B activos) | no disponible | Apache 2.0 | GGUF | Cuantizaciones UD sin ablación; fuente del mmproj |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos) | 1.048.576 | Apache 2.0 | safetensors | Modelo base original de Alibaba |

## Limitaciones y advertencias

- La ablación reduce intencionadamente los rechazos en prompts técnicos de seguridad; no debe desplegarse sin filtros ante usuarios finales no confiables.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de benchmarks que permitan cuantificarlo.
- Los idiomas soportados no están documentados en la información disponible.
- Requiere llama.cpp b13077 o superior; versiones anteriores fallan al cargar el tokenizador.
- El contexto efectivo está limitado a 262.144 tokens por el script de arranque, aunque el modelo soporta 1.048.576 nativos.
- El tier C (solo CPU) con 32.768 tokens de contexto presenta un rendimiento muy lento.
- El segundo shard (tabla PLE, 11,52 GB) se mapea en memoria; con menos de 24 GiB de RAM puede paginar desde disco y degradar el rendimiento.
- La cuantización UD-IQ3_XXS introduce pérdida de precisión respecto al modelo base en safetensors.
- El perfil de muestreo por defecto es determinista (temperature 0.0, top_p 1.0) para maximizar la aceptación del drafter MTP; puede requerir ajuste para tareas creativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThowiLabs/Qwen4-35B-A3B-Vector12G-repack
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización abliterated fuente: https://huggingface.co/PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF
- Cuantizaciones Unsloth (fuente del mmproj): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
