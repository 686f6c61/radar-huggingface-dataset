# vok-sh/Qwen3.8-Flash-Next-Vok

## Resumen

Qwen3.8-Flash-Next-Vok es una cuantización en formato FP4 del modelo multimodal Qwen3.8-Flash-Next (texto e imagen), publicada por el usuario vok-sh para su motor de inferencia local Vok. Se trata de un modelo de arquitectura MoE con 125.000 millones de parámetros totales, de los que 6.000 millones se activan por token, y viene preparado para ejecutarse en 4 bits con un peso descargable de 103,3 GB. La conversión parte de la versión NVFP4 de NVIDIA (`nvidia/Qwen3.8-Flash-Next-NVFP4`), que a su vez deriva del modelo original de Qwen.

El modelo combina modalidad de imagen y texto con soporte de razonamiento conversacional, MTP (multi-token prediction) integrado para decodificación especulativa y compatibilidad con las interfaces de OpenAI, Anthropic y MCP. Su relevancia radica en que permite servir un modelo de 125B en una única GPU de 96 GB de VRAM, o bien en una GPU consumer de 32 GB con 96-128 GB de RAM del sistema mediante un esquema de partición automática de expertos entre GPU y RAM fijada.

Esta ficha se centra en el artefacto cuantizado y en el motor Vok; el modelo base subyacente (Qwen3.8-Flash-Next) define la arquitectura y la mayor parte de las capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP y vision-language |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | 6.000 millones (6B) por token |
| Longitud de contexto | Configurable en el motor: 65.536 tokens (comando de ejemplo para GPU de 96 GB); 32.768 o 65.536 con 32 GB VRAM + RAM |
| Tipos de cuantizacion | FP4 (expertos enrutados y capas lineales), Q4_0 con n-gramas hasheados, FP4 NVFP4 de base |
| Idiomas soportados | en, zh, ko, ja, multilingue |
| Licencia | NVIDIA Open Model License + Qwen Community License 1.0 (motor Apache-2.0) |
| Formato de pesos | safetensors (disposicion Vok; no cargable directamente por transformers, vLLM, SGLang ni llama.cpp) |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Tamano total del repositorio | 103,3 GB (96,2 GiB) |
| Desglose | 72,09 GB modelo + 28,80 GB n-gramas Q4_0 + 1,51 GB MTP + 898 MB vision |
| Modalidad | Vision + texto (`visual.safetensors` cargado bajo demanda; `--no-vision` para solo texto) |
| Runtime minimo | Vok >= 0.4.6 |
| Descargas | 113 |
| Likes | 0 |
| Fecha de creacion | 2026-12-13 |
| Ultima actualizacion | 2026-12-31 |
| Modelo base | Qwen/Qwen3.8-Flash-Next; nvidia/Qwen3.8-Flash-Next-NVFP4 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3.8-Flash-Next, con 125B de parámetros totales y 6B activos por token, lo que permite un coste computacional por token propio de un modelo mucho menor que un denso de 125B. Incorpora un módulo de vision-language que carga `visual.safetensors` bajo demanda, y utiliza MTP (multi-token prediction) como borrador para decodificación especulativa: el modelo predice varios tokens ahead y luego los verifica. Los pesos enrutados y las capas lineales se almacenan en FP4, junto con n-gramas Q4_0 hasheados.

En cuanto al entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO), la model card de este artefacto cuantizado no lo documenta; sería necesario consultar la model card del modelo base Qwen/Qwen3.8-Flash-Next, que no está en la información proporcionada. Esta versión concreta es una conversión/cuantización de la versión NVFP4 de NVIDIA, no un entrenamiento nuevo, y presenta dos ramas (`fp4`, que es `main`, con pesos idénticos).

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y capacidades conversacionales de chat.
- Comprensión de imágenes junto con texto (pipeline image-text-to-text), con carga opcional del módulo de visión.
- Decodificación especulativa mediante MTP integrado para acelerar la generación.
- Compatibilidad con endpoints de API de OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`).
- Compatibilidad nativa con la API de Anthropic (`/v1/messages`), incluida configuración de Claude Code mediante `vok connect claude`.
- Soporte de MCP (`/mcp`).
- Multilingüe con soporte destacado para inglés, chino, coreano y japonés, además de etiqueta genérica multilingüe.
- Gestión de memoria del propio motor: `/monitor`, liberación de VRAM (`POST /v1/sleep`, `/v1/wake` en Linux CUDA; `/api/models/unload` en cualquier sistema operativo).
- Ejecución en diversos sistemas operativos: Linux (x86-64, ARM64), Windows x64 y macOS (Apple Silicon e Intel).

## Casos de uso

- **Asistente conversacional local con privacidad**: el modelo se ejecuta íntegramente en una GPU de 96 GB o en 32 GB VRAM + 96 GB RAM, con API compatible con OpenAI, ideal para entornos donde los datos no pueden salir de la máquina.
- **Integración con Claude Code y herramientas de desarrollo**: gracias al endpoint nativo `/v1/messages` y a `vok connect claude`, puede servir como backend local para flujos de programación asistida basados en la interfaz de Anthropic.
- **Automatización de agentes con MCP**: el soporte del protocolo MCP (`/mcp`) permite conectar herramientas externas y orquestar tareas de varios pasos desde ese protocolo.
- **Análisis multimodal de documentos e imágenes**: al cargar `visual.safetensors`, puede recibir entrada de imagen y texto, útil para clasificar o describir imágenes y extraer información de capturas o gráficos.
- **Generación de código y razonamiento en pipelines internos**: los 125B de parámetros totales con 6B activos ofrecen capacidad de razonamiento y código con un coste de inferencia reducido por token, desplegable en un servidor único.
- **Servicio multi-cliente de chat**: los comandos de ejemplo con `--slots 32` o `--slots 16` indican soporte para múltiples conversaciones concurrentes, adecuado para un equipo interno o un laboratorio.
- **Procesamiento multilingüe (inglés, chino, coreano, japonés)**: adecuado para atención o documentación en esos idiomas dentro de flujos locales.
- **Ejecución en escritorio con GPU consumer**: con RTX 5090 de 32 GB y 128 GB de RAM, el motor realiza tiering automático de expertos entre GPU y RAM, permitiendo correr el modelo sin hardware de datacenter.

## Benchmarks y rendimiento

La model card aporta datos de velocidad (no de benchmarks académicos como MMLU o HumanEval):

| GPU | Un chat, prosa | Un chat, código | Medido |
| --- | ---: | ---: | --- |
| RTX PRO 6000 Blackwell Server Edition | 237,4 tokens/s | 255,2 tokens/s | 2026-12-13 |
| RTX 5090 | 94,6 tokens/s | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 96 GB de VRAM para tener el modelo 100% residente con MTP; alternativa de 32 GB de VRAM + 96-128 GB de RAM del sistema con tiering automático de expertos.
- **GPU recomendadas**:
  - 1x RTX PRO 6000 (96 GB) con `--draft mtp` y 1,30M posiciones de KV en Q8.
  - 1x RTX 5090 (32 GB) + 128 GB de RAM para contexto de 32K o 65K con `--drafts 0`.
  - H100 medida por el equipo en VokBench.
- **GPU consumer**: sí, cabe en una RTX 5090 (32 GB) acompañada de 96-128 GB de RAM. RTX 4090, 3090, 4080 y 4070 Ti SUPER aparecen como probadas o en uso diario por el equipo (no hay cifras de velocidad públicas para todas ellas).
- **Opciones de despliegue**: únicamente el motor Vok (>= 0.4.6). El formato de pesos Vok safetensors no es cargable directamente por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`.
- **Lanzamiento**: `vok serve vok-sh/Qwen3.8-Flash-Next-Vok`; descarga previa con `vok pull`; chat interactivo con `vok chat`.
- **Latencia y throughput**: 237,4 tokens/s en prosa y 255,2 tokens/s en código en RTX PRO 6000 Blackwell Server Edition; 94,6 tokens/s en prosa en RTX 5090.
- **Sistemas operativos y backends**: Linux (x86-64, ARM64), Windows x64, macOS (Apple Silicon e Intel); kernel CUDA en NVIDIA y ROCm/HIP SDK en AMD. Intel Arc y Windows on ARM no están soportados todavía. Alpine Linux e Intel Mac usan solo CPU.
- **Si falla la memoria**: reducir `--slots`, `--context` o `--kv`, o añadir `--drafts 0 --no-vision`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vok-sh/Qwen3.8-Flash-Next-Vok | 125B totales / 6B activos | 32.768-65.536 (segun configuracion) | 237,4 tokens/s en RTX PRO 6000; 94,6 en RTX 5090 | NVIDIA Open Model License + Qwen Community License 1.0 | HF, runtime Vok |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | modelo base directo de la cuantizacion | no disponible | no disponible | no disponible en esta informacion | HF |
| Qwen/Qwen3.8-Flash-Next | 125B totales / 6B activos (heredado) | no disponible | no disponible | no disponible | HF |

Otras alternativas del mismo segmento no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- **Formato propietario**: no se puede cargar con `transformers`, `vLLM`, `SGLang` ni `llama.cpp`; depende exclusivamente del runtime Vok (>= 0.4.6), lo que ata el despliegue a ese ecosistema.
- **Requisitos de memoria elevados**: 96 GB de VRAM o, alternativamente, 32 GB de VRAM más al menos 96 GB de RAM del sistema. No es un modelo desplegable en portátiles sin esa RAM.
- **Precio de la cuantización**: la cuantización FP4 y los n-gramas Q4_0 hasheados pueden degradar ligeramente la calidad frente al modelo base; no se han publicado benchmarks de calidad que lo cuantifiquen.
- **Licencia**: NVIDIA Open Model License más Qwen Community License 1.0. Al ser "other" con nombre no estándar, hay que revisar `LICENSE` antes de cualquier uso comercial y cumplir las restricciones de ambas licencias.
- **Idiomas**: el listado oficial es en, zh, ko, ja y multilingüe; no hay confirmación explícita de soporte para español y otros idiomas aunque figuren en la etiqueta "multilingual".
- **Alucinación**: no hay datos publicados en la información disponible sobre tasas de alucinación.
- **Sesgos**: no se documentan sesgos conocidos en la información proporcionada.
- **Rendimiento no homogéneo**: RTX 20, GTX 10 y RX 6000 son explicitamente más lentas según la model card.
- **MTP y visión penalizan memoria**: el comando para 32 GB recomienda `--drafts 0 --no-vision`; la tolerancia de contexto y concurrencia (`--slots`, `--context`, `--kv`) debe ajustarse manualmente.
- **Modelo reciente y poco validado**: 113 descargas y 0 likes; hay plataformas sin probar (A100, H200, B200, MI300X, entre otras).

## Enlaces

- Hugging Face: https://huggingface.co/vok-sh/Qwen3.8-Flash-Next-Vok
- Repositorio del runtime Vok: https://github.com/vok-sh/vok
- Documentacion de formatos de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalacion y paquetes: https://vok.sh/install y https://vok.sh/packages
- Releases (SHA256SUMS): https://github.com/vok-sh/vok/releases/latest
- Benchmarks de velocidad VokBench: https://bench.vok.sh/models/qwen3.8-flash-next
- Run RTX PRO 6000 (tokens/s): https://bench.vok.sh/runs/run-01a26fae0624c2e98e29 y https://bench.vok.sh/runs/run-01a26fae0624e144a3fe
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Version NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Issues del runtime (Intel Arc, Windows on ARM): https://github.com/vok-sh/vok/issues/14 y https://github.com/vok-sh/vok/issues/new
