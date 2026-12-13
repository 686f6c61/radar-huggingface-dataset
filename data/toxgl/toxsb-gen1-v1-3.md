# ToxGl/ToxSB-Gen1-v1.3

## Resumen

ToxSB Gen 1 v1.3 es un modelo de generacion de texto de 5.343.503.440 parametros (5,34B) publicado por ToxGl, construido sobre un tronco congelado de Qwen/Qwen3.5-4B. La propuesta del autor es un modelo "modular" orientado a programacion de sistemas en C estricto (ISO C17/C23), con una estrategia de congelacion bit-exacta del tronco base (426/426 tensores de texto preservados con SHA-256) que, segun la model card, evita el olvido catastrofico (0% de forgetting) en conocimiento general.

El modelo se presenta como la generacion compacta de una familia (Gen 1 a Gen 4, de 5,34B a 9,08B) y emplea una arquitectura descrita como MoE (mixture of experts) con modulos de enrutamiento personalizados, lo que implica codigo propio y la necesidad de `trust_remote_code=True` para cargarlo con transformers. Su interes practico esta en el nicho: generacion de codigo C/C++ de sistemas con requisitos de correccion estricta, con mejoras medidas frente al modelo base en McEval-C, xCodeEval-C y MultiPL-E C++.

Es relevante ahora porque demuestra un patron de "fine-tuning quirurgico" sobre pesos congelados: anadir capacidad especializada sin degradar el conocimiento general del modelo base. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no soporta GGUF/llama.cpp/Ollama y su ecosistema de despliegue depende de una herramienta propia (`toxsb`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modulos MoE y enrutamiento personalizado (tag `modular-llm`, `moe`); tronco congelado de Qwen3.5-4B |
| Parametros totales | 5.343.503.440 (5,34B) |
| Parametros activos | ~4,2B–5,3B (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (INT4 g64 + INT8 lm_head), int4_g32, int4_mixed (tronco INT8 + enrutados INT4 g64 + lm_head INT8), int8 (W8A16), bf16; nf4 en GPUs legacy (sm < 8.0) |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 10,7 GB); sin GGUF |

## Arquitectura y entrenamiento

La arquitectura combina un tronco transformer de Qwen3.5-4B que permanece congelado bit a bit con modulos adicionales de tipo mixture of experts y enrutamiento personalizado, lo que eleva el total a 5,34B de parametros con un rango de parametros activos declarado de ~4,2B a 5,3B. La innovacion declarada es el "zero-forgetting": el autor verifica con SHA-256 que los 426 tensores de texto del tronco base se conservan identicos, de modo que el conocimiento general del modelo deberia coincidir con el de Qwen3.5-4B y solo las nuevas rutas aportan la especializacion.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un modo thinking (etiquetas think) activable mediante `enable_thinking=True` en la plantilla de chat, y la evaluacion se realizo en BF16 puro bajo harnesses y presupuestos de tokens identicos para base y modelo afinado.

## Capacidades

- Generacion de codigo de sistemas en C estricto (ISO C17/C23) y C++, con enfasis en correccion y cumplimiento de estandar.
- Razonamiento con modo thinking opcional mediante etiquetas think.
- Generacion de texto conversacional multi-turno a traves de plantilla de chat.
- Soporte de tool calling y function calling a traves de servidor local compatible con la API de OpenAI (`toxsb serve`), con configuracion para harnesses de agentes como hermes, opencode, cline, roo, continue y aider.
- Capacidades multilingues limitadas a ingles y ruso.
- Conocimiento general heredado del tronco Qwen3.5-4B (sin degradacion declarada en MMLU-Pro e IFEval).

## Casos de uso

- Generacion de codigo C para sistemas embebidos: el modelo esta afinado para ISO C17/C23 estricto, por lo que encaja en la produccion de drivers, bucles de control y utilidades de bajo nivel donde el cumplimiento del estandar es un requisito.
- Revision y correccion de codigo C/C++ en pipelines de CI: puede integrarse como paso de generacion o reparacion de parches, con el modo thinking activado para tareas que requieren razonamiento sobre el estandar.
- Asistente de programacion en IDE: mediante `toxsb config` se conecta a harnesses como continue, cline o aider, actuando como backend local de autocompletado y chat sobre repositorios de sistemas.
- Agentes de codigo multi-paso: el soporte de tool calling y el servidor compatible con OpenAI permiten encadenar llamadas a herramientas (compilador, tests, linter) en flujos automatizados.
- Despliegue en estaciones de trabajo con GPU de consumo: con cuantizacion int4 ocupa ~3,9 GB y corre a 86,5–97,8+ tok/s en una RTX 3080 10GB, lo que permite uso interactivo en equipos de 6–8 GB de VRAM.
- Entornos con requisitos de idioma ingles y ruso: generacion de documentacion tecnica o comentarios de codigo en ambos idiomas.
- Experimentacion en investigacion sobre olvido catastrofico: el esquema de tronco congelado con verificacion SHA-256 sirve como referencia reproducible para estudiar fine-tuning selectivo.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en BF16 puro:

| Benchmark | Qwen3.5-4B (congelado) | ToxSB Gen 1 v1.3 | Nota |
|---|---:|---:|---|
| McEval-C (50), 2304 tokens | 22/50 (44,0%) | 29/50 (58,0%) | +7 frente a base |
| xCodeEval-C (120), 2304 tokens | 2/120 (think) / 35/120 (no-think) | 45/120 (37,5%) | +10 frente a no-think; 22,5x frente a think |
| MultiPL-E C++ (161), 1024 tokens | no disponible | 122/161 (75,8%) | JSONL por tarea verificado |
| MMLU-Pro (anti-forgetting) | baseline | -0,15 pp | 0% de olvido declarado |
| IFEval (anti-forgetting) | baseline | +0,0 a +0,6 pp | Seguimiento de instrucciones preservado |

Rendimiento de decodificacion de referencia (RTX 3080 10GB, Windows nativo, SSE HTTP en vivo, medido sobre Gen 4, que segun el autor es igual o mas lento que Gen 1):

| VRAM de GPU | Modo auto | Huella de pesos Gen 1 | Velocidad de referencia |
|---|---|---:|---|
| 6 GB | int4 | ~3,9 GB | 86,5–97,8+ tok/s |
| 8 GB | int4_g32 | ~4,2 GB | ~80–90+ tok/s |
| 10–12 GB | int4_mixed | ~5,1 GB | 70,3–75,2+ tok/s |
| 16 GB | int8 | ~6,4 GB | ~55–75+ tok/s |
| 24+ GB | bf16 | ~10,7 GB | throughput BF16 nativo con CUDA Graphs |

## Requisitos de hardware

- VRAM estimada: ~3,9 GB en int4, ~4,2 GB en int4_g32, ~5,1 GB en int4_mixed, ~6,4 GB en int8 y ~10,7 GB en BF16.
- GPUs recomendadas: RTX 3060/4050 Laptop (6 GB) en int4; RTX 3070/4060 8G en int4_g32; RTX 3080 10G, 3060 12G o 4070 12G en int4_mixed; RTX 4060 Ti 16G, 4080 o 5080 en int8; RTX 3090/4090/5090 y A100 en BF16.
- Cabe en GPU de consumo: si, desde 6 GB de VRAM con cuantizacion int4.
- GPUs legacy (sm < 8.0, RTX 20xx): requieren `pip install 'toxsb[legacy-gpu]'` para habilitar nf4 (~3,9 GB).
- Opciones de despliegue: `toxsb serve gen1` (servidor local compatible con OpenAI), transformers con `trust_remote_code=True`; no compatible con GGUF, llama.cpp ni Ollama por los modulos de enrutamiento personalizados.
- Plataformas verificadas: NVIDIA CUDA en Windows nativo (sin WSL) y Linux; AMD ROCm y Apple Silicon MPS son experimentales.
- Latencia y throughput: 86,5–97,8+ tok/s en int4 sobre RTX 3080 10GB; 70,3–75,2+ tok/s en int4_mixed; ~55–75+ tok/s en int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToxSB Gen 1 v1.3 | 5,34B (MoE, ~4,2–5,3B activos) | no disponible | C/C++ de sistemas, en/ru | Apache 2.0 | safetensors; runtime propio y transformers |
| Qwen3.5-4B (base) | 4B | no disponible | Proposito general | no disponible en la informacion | transformers, ecosistema amplio |
| ToxSB Gen 4 (misma familia) | 9,08B | no disponible | C/C++ de sistemas | Apache 2.0 | safetensors; runtime propio |

La comparativa con modelos de codigo de la competencia (por ejemplo, variantes de Qwen-Coder o CodeLlama) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Techo de conocimiento general: al estar el tronco congelado, el conocimiento del mundo no relacionado con codigo es el de Qwen3.5-4B, sin mejoras.
- Formato de runtime: los modulos de enrutamiento personalizados no funcionan en GGUF, llama.cpp ni Ollama; obliga a usar `toxsb serve` o transformers con `trust_remote_code=True`, lo que implica ejecutar codigo del autor.
- Plataformas: AMD ROCm y Apple Silicon MPS estan marcados como experimentales; solo CUDA esta verificado fisicamente.
- Idiomas: solo ingles y ruso; no hay soporte declarado de castellano.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de factualidad ni de tasas de alucinacion; los benchmarks publicados son de generacion de codigo y de anti-olvido, no de veracidad.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente de los resultados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene revisar antes de produccion.
- Los benchmarks estan publicados por el propio autor y no se han replicado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToxGl/ToxSB-Gen1-v1.3
- Familia de modelos ToxGl: https://huggingface.co/ToxGl
- Repositorio del motor de inferencia, benchmarks y scripts de verificacion: https://github.com/GL1NoMe5/toxsb
- Logs de benchmarks por tarea: https://github.com/GL1NoMe5/toxsb/tree/main/benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
