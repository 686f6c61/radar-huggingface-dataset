# vok-sh/DeepSeek-V4.1-Flash-1214-GizStack

## Resumen

DeepSeek-V4.1-Flash-1214-GizStack es una cuantización de precisión mixta del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario vok-sh bajo el formato de pesos propietario de Vok, un motor de inferencia local orientado a ejecutar modelos grandes en una sola GPU con apoyo de memoria RAM del sistema. El modelo es de arquitectura MoE con todos sus expertos enrutados a 2 bits, tensores selectos del backbone en FP4 y una cabeza de salida en FP8, lo que reduce el requisito a un GPU de 32 GB (RTX 5090 medido) y 249 GiB de RAM. Resuelve el problema de servir modelos de gran tamaño en hardware de consumo mediante offloading por capas entre VRAM y RAM.

La relevancia inmediata es que el modelo base conserva arquitectura y capacidades conversacionales pero se distribuye empaquetado para el motor `vok` (runtime Apache-2.0, pesos MIT), con soporte para endpoints OpenAI y Anthropic nativos, MCP y gestión de memoria VRAM mediante `/v1/sleep` y `/v1/wake`. Los pesos no son directamente cargables por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`. El modelo es solo texto: el encoder de visión del modelo base fue omitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v41); expertos enrutados a 2 bits, backbone con tensores FP4, cabeza de salida FP8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en los comandos de ejemplo; contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | 2 bits (expertos enrutados), FP4 (tensores selectos), FP8 (cabeza de salida); mezcla por tensor |
| Idiomas soportados | en, zh, multilingual (según model card); no detallados |
| Licencia | MIT (pesos); runtime vok y @vok/llm: Apache-2.0 |
| Formato de pesos | Safetensors en layout propietario Vok (rama `fp4`, `main` con pesos idénticos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE `deepseek_v41` del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, con 384 expertos por capa, todos cuantizados a 2 bits. Sobre el backbone se aplica cuantización FP4 en tensores seleccionados y la cabeza de salida queda en FP8, configurando una estrategia de precisión mixta orientada a minimizar huella de memoria manteniendo la fidelidad en las capas más sensibles. El paquete incluye pesos de drafter opcionales (4,0 GB) para decodificación especulativa, aunque en el modo por capas (tiered) se recomienda desactivar (`--drafts 0`) porque aumenta la lectura de expertos desde RAM y reduce el rendimiento.

No se dispone de datos de entrenamiento del modelo base: número de tokens, composición del dataset ni fases de RLHF o DPO. Tampoco se documentan innovaciones propias de esta cuantización aparte del layout de pesos y la gestión tiered VRAM/RAM del motor Vok, que incluye endpoints de liberación de VRAM (`/v1/sleep`, `/v1/wake`) y soporte MCP.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y otros idiomas (etiqueta multilingual).
- Razonamiento y generación de código (benchmarks de VokBench miden "prose" y "code").
- Compatibilidad de API con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y con Anthropic nativo (`/v1/messages`), con integración de Claude Code vía `vok connect claude`.
- Soporte de MCP (Model Context Protocol) en `/mcp` para herramientas y agentes.
- Servicio concurrente con hasta 32 peticiones simultáneas (`--slots 32`).
- Gestión de VRAM en caliente (`/v1/sleep`, `/v1/wake` en Linux CUDA; `/api/models/unload` en cualquier OS).
- Modo texto puro: la visión del modelo base está omitida (`--no-vision`).

## Casos de uso

- Asistentes conversacionales locales: con 16.384 tokens de contexto y endpoints OpenAI/Anthropic, se puede sustituir la API de un proveedor cloud por un servicio local para desarrollo de aplicaciones de chat multi-turno.
- Integración con agentes y herramientas: el soporte MCP y el formato de tool calling compatible con OpenAI permiten conectar el modelo a herramientas externas dentro de flujos de agente multi-paso.
- Generación y revisión de código offline: la rama de VokBench "One chat, code" reporta 53,5 tok/s en RTX 5090; adecuado para completado, refactorización y explicación de código en entornos sin acceso a API externa.
- CI/CD con Claude Code: `vok connect claude` permite apuntar Claude Code al endpoint Anthropic local para revisiones de código automatizadas y tareas de mantenimiento de repositorios sin coste de tokens externo.
- Servicios de inferencia concurrente: con `--slots 32` el motor gestiona hasta 32 solicitudes simultáneas, apto para backends de prueba o entornos de laboratorio con pocos usuarios.
- Investigación con modelos de gran tamaño en hardware de consumo: al separar VRAM (32 GB) y RAM (249 GiB), permite experimentar con un modelo MoE grande en una RTX 5090 sin clúster.
- Despliegue efímero con liberación de memoria: `POST /v1/sleep` y `/v1/wake` permiten liberar VRAM entre tareas y reutilizar el mismo GPU para otros modelos o procesos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a VokBench (velocidad de inferencia, un chat en RTX 5090):

| GPU | Un chat, prosa (tok/s) | Un chat, código (tok/s) | Fecha |
|---|---|---|---|
| RTX 5090 | 51,1 | 53,5 | 2026-12-14 |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM + RAM medidos: 1× RTX 5090 (32 GB VRAM) + 249 GiB de RAM en modo tiered (GPU + host-RAM). Se recomienda NVMe rápido; el piso mínimo de RAM no está medido.
- Tamaño de descarga: 356,9 GB (332,4 GiB): dos safetensors superiores (150,1 GB + 202,8 GB) más 4,0 GB de drafter opcional y tokenizer/configs.
- GPU con ejecución pública en VokBench (motor, no este modelo específico): RTX 5090, RTX 4090, RTX PRO 6000, H100 y Strix Halo; reportadas por usuarios: RTX 5080, GTX 1080 Ti, RX 9070 XT, RX 6800.
- No cabe en una GPU de consumo de 24 GB sin tiered; con 32 GB (RTX 5090) funciona en el setup medido. A100, H200 y B200 están sin probar.
- Opciones de despliegue: exclusivamente `vok serve` (runtime `vok >= 0.4.6`, mínimo 0.3.6). No es cargable directamente por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`.
- Latencia/throughput estimados: 51,1 tok/s (prosa) y 53,5 tok/s (código) por chat en RTX 5090; la decodificación especulativa está desaconsejada en modo tiered.
- Reducción de memoria ante OOM: bajar `--slots`, `--context` o `--kv`, o añadir `--drafts 0 --no-vision`.
- Plataformas: Linux x86-64/ARM64, Windows x64, macOS (Apple Silicon/Intel). Intel Arc no soportado aún; Windows on ARM no soportado; Alpine Linux e Intel Mac solo CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión | Licencia | Runtime |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GizStack | no disponible | 16.384 (ejemplo) | 2 bits / FP4 / FP8 | MIT | Vok (layout propietario) |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | según repo del base |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de rendimiento de precisión que permitan comparar este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo texto: el encoder de visión del modelo base está omitido; no procesa imágenes.
- No es cargable por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`: requiere el runtime Vok y su layout de pesos propietario.
- Contexto de ejemplo limitado a 16.384 tokens; el contexto máximo del modelo base no está documentado en la información disponible.
- Con decodificación especulativa activada, el rendimiento empeora en modo tiered al aumentar la lectura de expertos desde RAM.
- El modelo base y la cuantización no documentan composición de datos, sesgos, tasas de alucinación ni resultados de precisión; estos riesgos no están cuantificados.
- La cuantización a 2 bits en todos los expertos puede degradar calidad respecto al base; no hay datos de evaluación que lo midan.
- Licencia MIT en los pesos, pero el runtime Vok es Apache-2.0 y el formato es propietario; verificar compatibilidad antes de uso comercial.
- Intel Arc y Windows on ARM no están soportados; Alpine Linux e Intel Mac solo CPU.

## Enlaces

- Hugging Face: https://huggingface.co/vok-sh/DeepSeek-V4.1-Flash-1214-GizStack
- Repositorio Vok: https://github.com/vok-sh/vok
- Documentación de formato de pesos: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- VokBench del modelo: https://bench.vok.sh/models/deepseek-v4.1-flash-1214
- VokBench general: https://bench.vok.sh/llm
- Paquetes y sumas SHA-256: https://vok.sh/packages
- Releases de GitHub: https://github.com/vok-sh/vok/releases/latest
- Issue de Intel Arc: https://github.com/vok-sh/vok/issues/14
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
