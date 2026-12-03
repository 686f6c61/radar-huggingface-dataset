# scoltzero/Qwen3.6-35B-A3B-MIVFP4e

## Resumen

Qwen3.6-35B-A3B-MIVFP4e es un checkpoint cuantizado del modelo Qwen/Qwen3.6-35B-A3B, publicado por el usuario scoltzero. Se trata de una versión pre-cuantizada y pre-tileada en formato `.miv` v2.1, diseñada específicamente para `ninfer-metal`, un motor de inferencia escrito en C++20 / Objective-C++ / Metal 4 que no depende de Python ni de MLX. El objetivo es ejecutar un modelo MoE de 35B parámetros totales con visión y contexto nativo de 262.144 tokens en hardware Apple Silicon de gama alta (M5 Ultra, familia MTLGPUFamilyApple10+).

El modelo base es un transformer híbrido con 40 capas, de las cuales 30 son Gated DeltaNet y 10 son Full-Attention, con `hidden_size=2048`, `head_dim=256` y `rotary_dim=64`. La capa MoE dispone de 256 expertos enrutados con top-8 más un experto compartido. La cuantización resultante ocupa 19,51 GiB (20,95 GB) con 4,519 bits por peso y un SQNR agregado de 22,012 dB.

La relevancia de esta ficha radica en que documenta una ruta de despliegue muy concreta y poco habitual: inferencia nativa en Metal 4 con decodificación especulativa MTP embebida y preservación lossless de la torre de visión. El autor reporta 208,88 tok/s en un M5 Ultra de 256 GiB, una cifra que conviene interpretar con cautela porque no se ha verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet + 10 Full-Attention), 256 expertos enrutados top-8 + experto compartido |
| Parametros totales | 35B (según nombre del modelo base; no se detalla el desglose exacto) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens nativos; ampliable a 1.048.576 con Dynamic YaRN en el runtime |
| Tipos de cuantizacion | MIVFP4e: 4-bit `mivfp4_gauss_g64_s16_v1` para 321 objetos de pesos, INT8 `oq_affine_q8_g64_bf16_v1` para 203 proyecciones sensibles, Q4 `oq_affine_q4_g64_bf16_v1` para `lm_head`, BF16 directo para 561 tensores (normas, biases, visión) |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.miv` v2.1 (formato propietario de ninfer-metal); incluye `miv_rotation_basis.safetensors` como fichero auxiliar |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura híbrida que combina capas Gated DeltaNet (un tipo de atención lineal con estado recurrente) con capas de atención completa. Esta mezcla busca reducir el coste computacional y de memoria del contexto largo manteniendo la capacidad de recuperación de información de la atención densa. La capa MoE utiliza 256 expertos enrutados con activación top-8 más un experto compartido, lo que da lugar a unos 3B parámetros activos por token. El contexto nativo es de 262.144 tokens.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Lo que sí documenta esta ficha es el proceso de cuantización posterior, que consta de cinco etapas: rotación ortogonal SpinQuant R1 (reduce la curtosis de activaciones de 9,22 a 1,77), suavizado de canales AWQ/DuQuant, pad-on-pack canónico con FWHT-64 a nivel de registro, GPTQ/LDLQ en dominio rotado con simulación INT8, y pre-tileado tri-estado NAX en copia única. El checkpoint incluye además 20 objetos MTP (Multi-Token Prediction) embebidos de 453,4 MiB para decodificación especulativa sin descargar un modelo draft adicional, y preserva los 333 tensores de la torre de visión y merger head en BF16 lossless.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Razonamiento matemático y científico (el autor menciona verificación de QA de matemáticas y física en las pruebas de bringup).
- Capacidades de visión: el checkpoint preserva la torre VLM completa y el merger head, por lo que soporta entrada de imágenes y vídeo (hay `preprocessor_config.json` y `video_preprocessor_config.json`).
- Decodificación especulativa nativa mediante MTP embebido, sin draft model externo.
- Contexto largo con Dynamic YaRN hasta 1.048.576 tokens en el runtime.
- Aceleración de KV cache con dos niveles (UMA/NVMe) mediante `kvmem_actkv` y presupuesto de tokens activos.
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card; probablemente heredado del modelo base, pero no disponible como dato verificado.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac de gama alta: el modelo puede integrarse en flujos de trabajo de edición y revisión de código ejecutándose íntegramente en el dispositivo, sin enviar código a servicios externos, gracias al motor nativo Metal y a los aproximadamente 3B parámetros activos por token.
- Análisis de documentos largos con contexto extendido: con 262.144 tokens nativos y hasta 1.048.576 con Dynamic YaRN, es adecuado para resumir expedientes, contratos o bases de código completas en una sola pasada.
- Procesamiento de imágenes y vídeo en local: la torre de visión preservada permite tareas de descripción de imágenes, extracción de información de capturas o análisis de fotogramas de vídeo sin depender de la nube.
- Atención al cliente automatizada en entornos con requisitos de privacidad: el despliegue en dispositivo evita el envío de conversaciones a terceros, y el contexto largo permite mantener historiales extensos de interacción.
- Investigación en eficiencia de inferencia: el checkpoint sirve como banco de pruebas para estudiar cuantización de 4 bits con rotaciones ortogonales, decodificación especulativa MTP y gestión de KV cache en dos niveles sobre Apple Silicon.
- Generación aumentada por recuperación (RAG) sobre corpus extensos: la ventana de contexto ampliada y el modo de aceleración de KV en NVMe permiten manejar colecciones documentales grandes con recuperación de páginas bajo demanda.
- Prototipado de agentes multimodales en macOS: la combinación de visión, contexto largo y decodificación rápida facilita iterar sobre pipelines que alternan texto e imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento reportado por el autor es de throughput en el bringup verificado:

| Metrica | Resultado reportado |
|---|---|
| Throughput con MTP nativo (`ninfer-metal-serve`) | 208,88 tok/s en Apple M5 Ultra (53 tokens en 0,254 s) |
| Fidelidad de cuantización | 4,5192 bpw, 22,012 dB SQNR agregado |
| Verificación de artefacto | 1.086 objetos `.miv` v2.1 (733 texto + 333 visión + 20 MTP), PASS |
| Tensores no-texto omitidos | 0 |

Estos datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM/UMA estimada: el checkpoint pesa 19,51 GiB (20,95 GB) en disco y se carga como copia única residente; se necesita al menos esa cantidad de memoria unificada más el espacio para KV cache y overhead del runtime.
- Hardware objetivo: Apple Silicon M5 o superior con familia GPU MTLGPUFamilyApple10+ (NAX, Compute ICB, Dual-ANE). El bringup verificado se realizó en un M5 Ultra de 256 GiB.
- No es compatible con GPU NVIDIA, AMD ni con Apple Silicon anterior a M5 según los requisitos declarados.
- Cabe en configuraciones de memoria unificada de 32 GiB o superiores en teoría, aunque el autor solo valida 256 GiB; no hay datos de latencia para configuraciones menores.
- Despliegue: exclusivamente mediante `ninfer-metal` (compilación CMake con `OMLX_M5_BUILD_NAX_METALLIB=ON`) o la app de escritorio `MIV.app` para macOS. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Aceleración de KV cache opcional con `--kv-accel-mode kvmem_actkv`, presupuesto de tokens activos y reserva en disco NVMe (`--kvmem-disk-gb`).
- Throughput reportado: 208,88 tok/s con MTP en M5 Ultra. No hay datos de latencia de prefill ni de throughput en otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-MIVFP4e (este) | 35B totales / ~3B activos | 262.144 nativo (1.048.576 con YaRN) | Apache 2.0 | `.miv` v2.1 / ninfer-metal | Hugging Face, solo Apple M5+ |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | 262.144 nativo | Apache 2.0 | Safetensors BF16 / múltiples runtimes | Hugging Face, amplia compatibilidad |
| Versiones GGUF del modelo base | 35B totales / ~3B activos | Según runtime | Apache 2.0 | GGUF / llama.cpp, Ollama | Amplia, multiplataforma |
| Versiones MLX del modelo base | 35B totales / ~3B activos | Según runtime | Apache 2.0 | MLX / Apple Silicon | macOS con MLX |

La comparativa de rendimiento frente a estas alternativas no está disponible: no hay benchmarks publicados del checkpoint cuantizado ni del modelo base en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime `ninfer-metal` y del formato propietario `.miv` v2.1: no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni MLX.
- Requiere hardware Apple M5 o superior con MTLGPUFamilyApple10+; no funciona en M1, M2, M3, M4 ni en GPU no Apple.
- El único entorno validado es un M5 Ultra de 256 GiB; el comportamiento en configuraciones de memoria menores no está documentado.
- El throughput de 208,88 tok/s procede de una única medición del autor y no ha sido replicado de forma independiente.
- La cuantización de 4,519 bpw introduce una pérdida de fidelidad medible (SQNR de 22,012 dB); aunque el autor la describe como de alta calidad, puede afectar a tareas sensibles como matemáticas complejas o código de precisión.
- No se especifican los idiomas soportados; el comportamiento multilingüe es incierto.
- No se documentan sesgos conocidos ni tasas de alucinación del modelo base ni del cuantizado.
- El soporte de tool calling y de agentes multi-paso no está confirmado en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del runtime `ninfer-metal` por separado.
- El proceso de cuantización depende de scripts del repositorio del autor (`encoder/m5_mivfp4_quantize.py`); la reproducibilidad del checkpoint no está garantizada más allá de los checksums publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scoltzero/Qwen3.6-35B-A3B-MIVFP4e
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio del runtime ninfer-metal: https://github.com/scoltzero/ninfer-metal
- Script de cuantización: https://github.com/scoltzero/ninfer-metal/tree/main/encoder
