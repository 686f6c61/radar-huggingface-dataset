# timbuksu/Hy4.1-flash-NVFP4-FLARE

## Resumen

Hy4.1-flash-NVFP4-FLARE es un paquete de inferencia cuantizado y firmado ("Flare native runtime core") derivado de `tencent/Hy4.1-flash` (revision `0db369642c550cab91645d0c4a6bc1739da2ac0c`), publicado por el usuario `timbuksu`. No es un modelo entrenado desde cero, sino una exportación cuantizada del checkpoint original empaquetada para el runtime Hyperflare/Flare, con el objetivo de ejecutar un modelo MoE multimodal de contexto largo en una única GPU NVIDIA Blackwell de 96 GiB (`SM120` / `gb202`) con TP=1.

El interés de esta variante reside en su política de cuantización híbrida: proyecciones sensibles en BF16 exacto, proyecciones densas en MXFP8 con `W8A8` solo en prefill de formas grandes, expertos enrutados en NVFP4 con compresión de escalas CSF, `lm_head` en BF12 con empaquetado residual disperso CSR (bit-exacto frente a BF16) y tablas Engram de n-gramas en NVFP4 alojadas en RAM o disco. Además incorpora decodificación especulativa de 7 tokens (DFly2.1) y un codificador de visión SigLIP2 en BF16.

La relevancia práctica es acotada pero clara: permite servir el modelo con aproximadamente 10K tokens/s de prefill, KV en VRAM de unos 1,14M y decodificación especulativa, siempre que se cumplan requisitos muy estrictos de hardware y de runtime. La licencia Tencent HY y la dependencia de una compilación concreta del runtime son restricciones relevantes para su adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con atención de ventana deslizante de 512 en 30 capas, LatentMoE enrutado, tablas Engram de n-gramas y codificador de visión SigLIP2; decoder basado en transformer con módulos de atención latente |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE confirmada, sin cifra publicada) |
| Longitud de contexto | no disponible de forma explícita; la variante se describe como long-context y el prefill se trocea en fragmentos de 4096 tokens con política de cuantización `compact-1m`; el tag de contexto se asocia a 1M tokens (ventana deslizante de 512 en 30 capas) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y tablas Engram), MXFP8 (proyecciones densas y `kv_b`), BF16 (proyecciones de alta sensibilidad), BF12 + CSR (`lm_head`), W8A8 en prefill selectivo, W4A16 en decode y verificación, W8A16 en formas pequeñas |
| Idiomas soportados | no disponible (la calibración menciona seis lenguas en dominios de código, chat en inglés, razonamiento STEM, uso de herramientas, prosa legal de contexto largo y chino) |
| Licencia | tencent-hy-license (`other`), enlace: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE |
| Formato de pesos | Core nativo del runtime Flare/Hyperflare (no safetensors ni GGUF); requiere build específico del runtime |

## Arquitectura y entrenamiento

El checkpoint base emplea una arquitectura MoE con atención de ventana deslizante de 512 en 30 capas, módulos LatentMoE con expertos enrutados y tablas Engram de n-gramas como memoria léxica externa. La variante FLARE reestructura los pesos: mantiene en BF16 exacto las proyecciones `q_a_proj`, `kv_a_proj_with_mqa`, 12 proyecciones `kv_b_proj` y `o_proj` indexadas de forma dispersa, y las `routed_expert_{down,up}_proj`; aplica MXFP8 al resto de proyecciones densas, con `W8A8` restringido a prefill sobre formas de al menos 14.000.000 de pesos; y cuantiza los expertos enrutados en NVFP4 con compresión de escalas CSF y prefill NVFP4 calibrado en un único término. El `lm_head` usa BF12 con empaquetado residual CSR, declarado bit-exacto frente a BF16, con un ahorro de 176,31 MiB de VRAM. Las tablas Engram ocupan 33,2 GiB de RAM en modo residente o pueden servirse desde disco con `io_uring`.

La política de cuantización `compact-1m` se calibró sobre 528.759 tokens decontaminados repartidos en código en seis lenguas, chat en inglés, razonamiento STEM, uso de herramientas, prosa legal de contexto largo y chino. La decodificación especulativa emplea DFly2.1 con capacidad de 64 tokens de borrador (7 tokens por paso), un cuerpo de borrador en MXFP8 y corrección de logits hoisteada, con verificación especulativa declarada como preservadora exacta de la distribución objetivo. Respecto a la atención, el prefill usa `b12x.attention.varlen` sin absorber con ventana `(511, 0)` y sink FP32 fusionado; el decode y la verificación usan un kernel Triton de anillo directo agrupado por `(query, head)` con split-K adaptativo y softmax online FP32 con sink aprendible. En visión se utiliza un codificador SigLIP2 en BF16 con diseño de imagen `RowNewline` y concurrencia de imagen 2. No se detallan datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que no están disponibles.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text`, con codificador SigLIP2 en BF16 para entrada de imagen.
- Razonamiento y modo de pensamiento configurable: soporte de etiquetas think con `reasoning_effort` en `none`, `low`, `medium` y `high`, además de `enable_thinking: false` y el mapeo desde la configuración Anthropic `thinking: {"type": "disabled"}`.
- Uso de herramientas: parsing de llamadas a herramientas mediante `HY_ARGUMENT_TAGS`.
- Contexto largo: la variante se presenta como long-context, con prefill troceado en fragmentos de 4096 tokens y atención con ventana deslizante de 512 en 30 capas.
- Decodificación especulativa: DFly2.1 con 7 tokens por paso y capacidad de borrador de 64 tokens, con verificación exacta.
- Capacidades de código y razonamiento STEM: declaradas en la política de calibración (código en seis lenguas, razonamiento STEM).
- Multilingüe parcial: la calibración cubre seis lenguas de programación, inglés y chino; no hay lista oficial de idiomas soportados.
- Memoria de n-gramas: tablas Engram de hashing de orden 3 con cuantización NVFP4 en RAM o disco.
- No se documentan capacidades de audio.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta texto e imagen y mantiene contexto largo, por lo que puede gestionar conversaciones multi-turno con adjuntos de capturas o documentos, aunque el despliegue exige una GPU Blackwell de 96 GiB.
- Extracción sobre documentación legal extensa: la calibración incluye prosa legal de contexto largo y el modelo admite ventanas de un millón de tokens (con atención de ventana deslizante de 512), adecuado para resumen y QA sobre contratos.
- Asistente de código en producción: combina soporte de tool calling vía `HY_ARGUMENT_TAGS` con contexto largo, útil para agentes de edición de repositorios integrados en pipelines de CI/CD.
- Agente con razonamiento controlable: el ajuste de `reasoning_effort` permite desactivar el razonamiento en tareas de latencia crítica y activarlo en tareas de planificación multi-paso.
- Servicio de inferencia de alto rendimiento en un solo nodo: con TP=1, prefill de aproximadamente 10K tokens/s y decodificación especulativa, encaja en despliegues on-premise con GPU única.
- Procesamiento de documentos escaneados: el pipeline image-text-to-text con SigLIP2 permite extraer información de formularios o páginas de PDF con concurrencia de imagen 2.
- Evaluación comparativa de técnicas de cuantización: el paquete documenta combinaciones de NVFP4, MXFP8 y BF12+CSR con verificación de que la distribución especulativa se preserva, útil como referencia para investigación en cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos indicadores de rendimiento presentes son de sistema: prefill de aproximadamente 10K tokens/s, KV en VRAM de aproximadamente 1,14M con `--swa-kv-quantization mxfp8` (recuperación de unos 413 MiB de VRAM residente) y reducción de 176,31 MiB de VRAM por el `lm_head` en BF12+CSR. No se reportan MMLU, HumanEval, GSM8K ni datos equivalentes.

## Requisitos de hardware

- GPU obligatoria: una única NVIDIA Blackwell (`SM120` / `gb202`) con 96 GiB de VRAM; no está soportado en GPU consumer como RTX 4090 ni en arquitecturas Ampere o Hopper según la documentación del paquete.
- VRAM: la ficha indica que el KV residente ocupa aproximadamente 1,14M (pure-VRAM) y que el repo pesa 221,1 GB; no se detalla el desglose exacto de VRAM pico.
- RAM de sistema: 64 GiB o más para tablas Engram residentes en RAM (33,2 GiB de tablas); por debajo de 64 GiB se pueden servir desde disco NVMe.
- Disco: almacenamiento NVMe si se usa el modo `--embedding-table-storage disk`, que requiere `io_uring` y por tanto `--security-opt seccomp=unconfined` o un perfil seccomp que permita `io_uring_setup`, `io_uring_enter` y `io_uring_register`.
- Despliegue: contenedor `ghcr.io/timothysu/hyperflare-inference:hy4-flash` (Linux `amd64`, construido desde la rama `optimize-hy4-flash-prefill-decode`, commit `6028752d`), con NVIDIA Container Toolkit. UID/GID 10001:10001 y directorio de estado con persistencia de cores y `trust.toml`. También requiere `--ulimit memlock=-1:-1` y `--gpus 'device=0,capabilities=compute'`.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el paquete depende exclusivamente del runtime Flare/Hyperflare.
- Latencia y throughput: prefill de aproximadamente 10K tokens/s; no se publican cifras de tokens/s en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-NVFP4-FLARE (`timbuksu`) | no disponible (MoE) | contexto largo (hasta 1M según el tag) | no disponible (sin benchmarks publicados) | tencent-hy-license | Paquete de runtime Flare firmado, 221,1 GB |
| `tencent/Hy4.1-flash` | no disponible | no disponible | no disponible | tencent-hy-license | Modelo base oficial en Hugging Face |
| `timbuksu/Hy4.1-flash-NVFP4-FLARE-src` | no disponible | no disponible | no disponible | tencent-hy-license | Fuente de cuantización desde la que se exporta el core |

No se han identificado en la información disponible otras alternativas de la misma categoría (MoE multimodal de contexto largo en GPU Blackwell); la comparación se limita a las variantes del mismo modelo base. Los datos de parámetros y contexto de las variantes de origen no están publicados en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware exclusiva: requiere una GPU NVIDIA Blackwell `SM120`/`gb202` de 96 GiB; no se puede ejecutar en RTX 4090, A100, H100 ni en GPU con menos VRAM. No hay conversión a GGUF ni a formatos de otros runtimes.
- Dependencia de runtime: solo funciona con un build concreto de Flare/Hyperflare (con `RowNewline` para visión, `HyArgumentTags` y hashing de Engram de orden 3). El contenedor está ligado a un commit concreto (`6028752d`), lo que dificulta la reproducibilidad a largo plazo.
- Licencia Tencent HY: licencia propietaria `other`; hay que leer el texto completo para determinar si el uso comercial está permitido o sujeto a condiciones. Además, el runtime exige aceptar manualmente la licencia escribiendo `timbuksu` en la primera ejecución interactiva.
- Origen no verificado: el paquete lo publica un usuario individual (`timbuksu`) a partir de un modelo de Tencent; la cuantización NVFP4/MXFP8 y la "exactitud bit a bit" declarada del `lm_head` en BF12+CSR son afirmaciones del autor no verificadas por terceros.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks, por lo que no hay evidencia cuantitativa sobre el impacto de la cuantización NVFP4/MXFP8 en la calidad final.
- Idiomas: no se publica lista oficial de idiomas soportados; el castellano no aparece en la descripción de la calibración, lo que puede suponer degradación de calidad en español.
- Memoria Engram: las tablas ocupan 33,2 GiB en RAM; por debajo de 64 GiB de RAM se depende de disco NVMe con `io_uring`, lo que impone requisitos de seguridad del contenedor y puede aumentar la latencia.
- Cero descargas y cero likes en Hugging Face en la fecha de creación (24 de diciembre de 2026), lo que implica ausencia de validación comunitaria.
- Sin datos de benchmarks comparativos: no es posible contrastar el rendimiento frente a otros modelos con evidencia propia.

## Enlaces

- Hugging Face: https://huggingface.co/timbuksu/Hy4.1-flash-NVFP4-FLARE
- Repositorio fuente de cuantización: https://huggingface.co/timbuksu/Hy4.1-flash-NVFP4-FLARE-src
- Modelo base oficial: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Repositorio del runtime Hyperflare: https://github.com/timothysu/hyperflare-inference (rama `optimize-hy4-flash-prefill-decode`, commit `6028752d`)
- Imagen de contenedor: ghcr.io/timothysu/hyperflare-inference:hy4-flash
- Guía de configuración del NVIDIA Container Toolkit: https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html#configuring-docker
- Perfil seccomp de ejemplo para `io_uring`: `selene-manager/deploy/seccomp-io-uring.json` (referencia citada en la model card)
