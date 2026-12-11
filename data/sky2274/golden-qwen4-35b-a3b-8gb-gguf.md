# sky2274/Golden-Qwen4-35B-A3B-8GB-GGUF

## Resumen

Golden-Qwen4-35B-A3B-8GB-GGUF es una cuantización GGUF de 4 bits (4,852 bpw) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario sky2274 (bajo el alias Da7em) y distribuida con licencia Apache 2.0. El objetivo declarado es hacer viable la ejecución local de un modelo MoE de 35.896 millones de parámetros totales en una GPU de consumo con solo 8 GB de VRAM, apoyándose en 32 GB de RAM y almacenamiento NVMe. El paquete incluye pesos calibrados, un proyector de visión opcional, un vocabulario de borrador para decodificación especulativa y scripts de arranque para Linux y Windows.

La propuesta técnica se basa en una cuantización por capas con precisión diferenciada: tensores críticos en Q8_0, Q6_K o F32 y los expertos enrutados del bloque MoE en Q4_K, calibrada sobre una Super-Imatrix de 774.144 tokens en diez idiomas y código. Además, incorpora decodificación especulativa nativa mediante MTP (multi-token prediction) con un vocabulario de borrador reducido de 96.726 tokens, y un mecanismo de "parking" de conversaciones en RAM que preserva la caché KV en sesiones de agente largas.

El modelo es relevante porque demuestra una estrategia de empaquetado orientada a hardware modesto: en lugar de ofrecer un GGUF genérico, el autor publica la cadena completa de despliegue (motor SlenderEngine 0.1.57, sidecar Engram externo de 10,73 GiB, launchers y guías para agentes de código). La ficha se basa exclusivamente en la información publicada en el repositorio; los datos no documentados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags: qwen4_moe; incluye tensores SSM y Hyper-Connection según la model card) |
| Parametros totales | 35.896.231.808 (35,9 B) |
| Parametros activos | 3 B (denominación A3B; no se detalla el reparto exacto por token) |
| Longitud de contexto | 262.144 tokens (262K, contexto NVFP4 declarado por el autor) |
| Tipos de cuantizacion | GGUF 4 bits a 4,852 bpw; mezcla interna de Q8_0, Q6_K, Q5_K, Q4_K, F32 y BF16; sidecar Engram en IQ4_NL |
| Idiomas soportados | en, ar, zh, es, fr, de, ja, ko, ru, hi (más código) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal de 20,28 GiB, 911 tensores) + mmproj BF16 + vocabulario de borrador binario |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE de la familia Qwen4 con 35,9 B de parámetros totales y 3 B activos, e incluye referencias a tensores densos de atención, SSM y Hyper-Connection, lo que sugiere una arquitectura híbrida. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización fue calibrada en una NVIDIA A100 de 80 GB con una Super-Imatrix de 774.144 tokens (189 × 4.096) que cubre diez idiomas y código, y el reparto de precisión por capas es explícito: 424 tensores densos/de atención/SSM/Hyper-Connection en Q8_0 (incluido output.weight), token_embd y expertos de borde de capas finales en Q6_K, 12 tensores en Q5_K, 45 tensores MoE enrutados en Q4_K, 335 normas y routers en F32, y 24 tensores de indexer/PLE en BF16.

La innovación destacable es la decodificación especulativa nativa mediante MTP, con un vocabulario de borrador específico de 96.726 tokens (draft_vocab_world_88k.bin) que reduce la cabeza de borrador en un factor de 2,57. También se incluye un sidecar Engram externo en IQ4_NL (11.520.258.240 bytes) que se transmite desde NVMe, y un modo de parking de conversaciones en RAM que mantiene las cachés KV sin consumir VRAM durante llamadas cortas de agente.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 262K tokens.
- Razonamiento y matemáticas: el pipeline declarado es image-text-to-text y el modelo base es de propósito general, aunque no se detallan resultados específicos.
- Generación de código: el vocabulario de borrador incluye tokens de código y los launchers están pensados para agentes de programación (Hermes, Claude Code, Codex, Cursor, Antigravity).
- Visión multimodal nativa mediante el proyector opcional mmproj-BF16.gguf, con 0 MiB de VRAM en reposo.
- Tool calling y function calling: los launchers exponen un endpoint compatible con la API de OpenAI en http://127.0.0.1:8080/v1.
- Soporte de agentes multi-paso con parking de conversaciones en RAM y decodificación especulativa para reducir latencia.
- Multilingüe en diez idiomas (en, ar, zh, es, fr, de, ja, ko, ru, hi).
- Salida JSON estricta mediante gramática GBNF en el motor llama.cpp.
- Modo texto sin visión mediante el flag --no-vision.

## Casos de uso

- Asistencia a programadores en local: el modelo puede conectarse a agentes como Hermes o Cursor mediante el endpoint compatible con OpenAI y mantener sesiones largas gracias al parking en RAM, que evita perder la caché KV entre llamadas cortas de herramientas.
- Procesamiento de documentos extensos: con 262K tokens de contexto se pueden analizar contratos, informes o bases de código completas en una sola pasada, algo inviable en modelos de contexto corto sobre 8 GB de VRAM.
- Análisis de imágenes en entornos con hardware limitado: el proyector de visión opcional permite tareas de image-text-to-text (descripción, extracción de datos de capturas o documentos escaneados) sin cargar VRAM adicional en reposo.
- Atención al cliente multilingüe: los diez idiomas soportados y el formato conversacional permiten desplegar un asistente local que responde en español, árabe, chino o hindi sin depender de APIs externas.
- Extracción estructurada de datos: la salida JSON estricta con GBNF en llama.cpp facilita pipelines de parsing de facturas, tickets o formularios con validación de esquema.
- Prototipado e investigación en una sola GPU de consumo: investigadores con una RTX 4070 o similar pueden reproducir experimentos de decodificación especulativa o cuantización mixta usando la imatrix y los scripts publicados.
- Automatización de tareas de oficina con privacidad: al ejecutarse íntegramente en local, es adecuado para entornos donde los datos no pueden salir de la máquina, como despachos legales o administraciones.

## Benchmarks y rendimiento

La model card solo publica mediciones de velocidad en una RTX 4070 Laptop con 8 GB de VRAM, 32 GB de RAM y NVMe: decodificación sostenida de 60–80+ tok/s. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Métrica | Valor declarado |
|---|---|
| Throughput de decodificación | 60–80+ tok/s (RTX 4070 Laptop, 8 GB VRAM) |
| VRAM total del sistema de prueba | 8.188 MiB (391 MiB reservados por el driver) |
| Pico de RAM medido | 20,7–22,5 GiB PSS + 1,4–2,6 GiB SwapPss |
| bpw del archivo principal | 4,852 |
| Tensores del archivo principal | 911 |

## Requisitos de hardware

- VRAM mínima: 8 GB en GPU NVIDIA RTX 30/40; probado en RTX 4070 Laptop con 8.188 MiB totales.
- RAM: 32 GB mínimo; 16 GB no está soportado según el autor. Pico medido de 20,7–22,5 GiB más swap.
- Almacenamiento: 40 GB libres en SSD NVMe (modelo + Engram + visión + caché generada).
- GPU recomendadas: RTX 4070 Laptop (verificado); RTX 30/40 de 8 GB o más en general. Las RTX 50 (sm_120a) requieren CUDA Toolkit 13.0 o superior y no han sido probadas en vivo.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con el launcher y el sidecar Engram en NVMe.
- Opciones de despliegue: SlenderEngine 0.1.57 (motor principal, con script build_slender_cuda12.sh), llama.cpp b13032+ (64K KV Q4_0, JSON GBNF estricto y visión), y endpoint compatible con OpenAI en el puerto 8080.
- Latencia y throughput: 60–80+ tok/s sostenidos en el hardware de referencia; el flag --vram-reserve-mib 1152 deja aproximadamente 489 MiB libres de VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Golden-Qwen4-35B-A3B-8GB | 35,9 B totales / 3 B activos | 262K | Apache 2.0 | GGUF en Hugging Face | Cuantización específica para 8 GB VRAM con visión y decodificación especulativa |
| Qwen/Qwen4-35B-A3B (base) | 35,9 B totales / 3 B activos | No disponible en esta ficha | Apache 2.0 | Pesos originales en Hugging Face | Modelo de referencia sin cuantizar; requiere hardware muy superior |
| Qwen4-35B-A3B-GGUF (unsloth) | 35,9 B totales / 3 B activos | No disponible en esta ficha | Apache 2.0 | GGUF en Hugging Face | Origen del sidecar Engram IQ4_NL usado por esta release |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio declara 0 descargas y 0 likes, y fue creado el 11 de diciembre de 2026; no hay evidencia de validación comunitaria independiente.
- La release depende de un sidecar externo (Engram IQ4_NL de 10,73 GiB) alojado en otro repositorio y fijado a un commit concreto; si ese archivo desaparece o cambia, el launcher falla.
- El motor principal es SlenderEngine 0.1.57, una pieza de software poco extendida; la model card menciona la corrección de un error HTTP 500 upstream relacionado con max_tokens en peticiones de imagen, lo que indica fragilidad del stack.
- Las pruebas en vivo se limitaron a Linux con una RTX 4070 Laptop; Windows está revisado por código pero no verificado en vivo, y las RTX 50 no han sido probadas.
- 16 GB de RAM no están soportados; por debajo de 32 GB el modelo no es viable.
- No se publican evaluaciones de sesgos, alucinación ni calidad multilingüe; el rendimiento en idiomas distintos del inglés no está cuantificado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del sidecar de terceros antes de un uso comercial.
- El contexto de 262K declarado con cuantización NVFP4 puede degradar la calidad en los extremos de la ventana; no se aportan mediciones de perplejidad por longitud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sky2274/Golden-Qwen4-35B-A3B-8GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sidecar Engram (unsloth, commit fijado): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/9bf175881f7277a5721b020e78d42b0983b07cb1/engram/Qwen4-35B-A3B-engram-IQ4_NL.gguf_file
- Documentación de agente incluida en el repo: AGENT_SETUP.md, SKILL.md, hermes_provider_snippet.yaml, build_slender_cuda12.sh, run_golden_qwen4_8gb_linux.sh, run_golden_qwen4_8gb_windows.ps1
