# vok-sh/DeepSeek-V4.1-Flash-1214-Vok

## Resumen

DeepSeek-V4.1-Flash-1214-Vok es una cuantización de precisión mixta del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario vok-sh y empaquetada para el motor de inferencia local Vok. Es un modelo de texto de arquitectura MoE (mixture of experts) de gran tamaño, con todos sus expertos Routed (384 por capa) comprimidos a 2 bits, seleccionadas tensores del backbone en FP4 y una cabeza de salida en FP8. El objetivo del paquete es permitir ejecutar un modelo de esta escala en una sola GPU con apoyo masivo de RAM del sistema, mediante una estrategia de reparto GPU + host-RAM (tiered).

La relevancia de esta ficha radica en que el formato de pesos empleado (layout Vok safetensors) no es directamente compatible con `transformers`, `vLLM`, `SGLang` ni `llama.cpp`: requiere `vok >= 0.4.6` para su carga. El modelo base está disponible en el repositorio de DeepSeek en Hugging Face; esta versión cuantizada pesa 356,9 GB en disco y se verificó en un entorno de 1× RTX 5090 (32 GB) + 249 GiB de RAM.

La licencia de los pesos es MIT y el runtime Vok (vok + @vok/llm) es Apache-2.0. La model card indica que se trata de un modelo solo texto: el codificador de visión fue omitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 384 expertos routed por capa; backbone con tensores FP4 seleccionados y cabeza de salida FP8 |
| Parametros totales | No disponible (la model card indica "very large"; el conteo de parametros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma inherente; los comandos de ejemplo usan `--context 16384` |
| Tipos de cuantizacion | Precisión mixta: expertos routed a 2 bits, backbone en FP4, cabeza de salida en FP8; etiqueta 8-bit en metadatos |
| Idiomas soportados | en, zh, multilingual |
| Licencia | MIT (pesos); runtime Apache-2.0 |
| Formato de pesos | Vok safetensors layout (no compatible con transformers, vLLM, SGLang ni llama.cpp) |
| Tamaño de descarga | 356,9 GB (332,4 GiB): 150,1 GB + 202,8 GB de safetensors + 4,0 GB opcionales de draft |
| Modalidad | Solo texto (encoder de visión omitido) |
| Runtime minimo | vok >= 0.4.6 (compatible minimo 0.3.6) |
| Protocolos compatibles | OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`), Anthropic nativo (`/v1/messages`), MCP (`/mcp`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE, con 384 expertos Routed en cada capa según se indica en la model card. Esta versión Vok no reentrena ni modifica la arquitectura: aplica cuantización de precisión mixta a partir del checkpoint original `deepseek-ai/DeepSeek-V4.1-Flash-1214`, manteniendo todos los expertos (aunque comprimidos a 2 bits) para preservar la capacidad del modelo. Los tensores seleccionados del backbone se almacenan en FP4 y la cabeza de salida en FP8.

El paquete incluye además 4,0 GB de pesos draft opcionales para decodificación especulativa. No obstante, la model card advierte que en modo tiered (GPU + RAM) conviene desactivar el draft (`--drafts 0`), ya que lee más expertos desde RAM y degrada la velocidad en chat. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`).
- Compatibilidad con endpoint OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`).
- Compatibilidad con API nativa de Anthropic (`/v1/messages`), con integración configurable vía `vok connect claude`.
- Soporte de MCP (`/mcp`) para integración con herramientas y agentes.
- Ejecución concurrente por lotes (hasta 32 slots en modo batch con `--slots 32`).
- Capacidad multilingüe en inglés, chino y otros idiomas (etiqueta `multilingual`).
- Modo solo texto: no procesa imágenes (el encoder de visión fue omitido del paquete).
- Gestión de VRAM: endpoints `/v1/sleep` y `/v1/wake` en Linux CUDA, `/api/models/unload` en cualquier sistema.

## Casos de uso

- Despliegue local de un modelo de gran escala en un único equipo con una GPU de 32 GB y mucha RAM (249 GiB verificados): permite servir un MoE masivo sin infraestructura de clúster usando `vok serve`.
- Atención al cliente automatizada multi-turno: el modelo se sirve tras una API compatible con OpenAI o Anthropic, por lo que se puede integrar en backends existentes sin cambios de cliente, con contexto de 16.384 tokens en los ejemplos de la model card.
- Integración con agentes y herramientas: el soporte de MCP y de function calling a través de los endpoints estándar permite conectarlo a pipelines de agentes con herramientas externas.
- Entornos de desarrollo con Claude Code: la API nativa de Anthropic (`/v1/messages`) y el comando `vok connect claude` permiten usar el modelo como backend local de Claude Code.
- Procesamiento por lotes concurrente: con `--slots 32` y `--rows 2048`, el modelo puede atender hasta 32 peticiones simultáneas, útil para generación masiva de texto o tareas de extracción.
- Aplicaciones sensibles a la privacidad: al ejecutarse íntegramente en local (sin llamadas a servicios externos), es adecuado para flujos con datos que no pueden salir del entorno, siempre que se cumpla el requisito de 32 GB de VRAM y ~249 GiB de RAM.
- Experimentación e investigación con cuantización: al estar los pesos en precisión mixta (2-bit/FP4/FP8) y bajo licencia MIT, sirve como base para estudiar calidad de inferencia y rendimiento bajo cuantización agresiva de un MoE grande.

## Benchmarks y rendimiento

| GPU | Un chat, prosa | Un chat, código | Fecha |
|---|---:|---:|---|
| RTX 5090 | 51,1 tok/s | 53,5 tok/s | 2026-12-14 |

Datos de velocidad según VokBench para prosa y código en un RTX 5090. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM verificada: 1× RTX 5090 con 32 GB, más 249 GiB de RAM del sistema (modo tiered: GPU + host-RAM). El mínimo de RAM no está medido; se recomienda SSD NVMe rápido.
- GPU medidas por el proyecto: RTX 5090, RTX 4090, RTX PRO 6000, H100 y Strix Halo (runs en VokBench); RTX 4060 Laptop y M5 Pro sin run público actual.
- Uso diario sin run público: RTX 3090, RTX 4070 Ti SUPER, RTX 4080.
- Reportadas por usuarios: RTX 5080, GTX 1080 Ti, RX 9070 XT, RX 6800 (VokBench); RTX 5060 Ti, RTX 3080 Ti, RTX 3060, A10, DGX Spark y M4 Pro (en otros foros).
- Sin probar (pedir prueba): RTX 5070/5070 Ti, RTX 4060/4070, RTX 3070/3080, RTX 20, GTX 16, otras GTX 10, A100, H200, B200, RX 9070, RX 7000 (RX 7900 XTX), otras RX 6000, Instinct MI300X, Apple M1 a M5 (M3 Max).
- No soportado todavía: Intel Arc (issue abierto), Windows on ARM; Alpine Linux e Intel Mac solo CPU.
- Sistemas operativos: Linux (x86-64, ARM64), Windows x64, macOS (Apple Silicon e Intel con driver reciente; AMD con ROCm en Linux o HIP SDK en Windows).
- Despliegue: motor Vok (`vok serve vok-sh/DeepSeek-V4.1-Flash-1214-Vok`). No carga en vLLM, SGLang, llama.cpp ni transformers.
- Latencia/throughput: 51,1 tok/s en prosa y 53,5 tok/s en código con un chat en RTX 5090 (2026-12-14). Se recomienda `--drafts 0` en modo tiered (el draft resultó más lento).
- Si hay OOM: cerrar programas que usen la GPU, reducir `--slots`, `--context` o `--kv`, y añadir `--drafts 0 --no-vision`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Vok | MoE cuantizado (2-bit/FP4/FP8), solo texto | No disponible (ejemplo 16384) | 51,1 tok/s en RTX 5090 (prosa) | MIT (pesos), Apache-2.0 (runtime) | Hugging Face, requiere Vok >= 0.4.6 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | MoE de DeepSeek | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face (modelo base del que deriva esta cuantización) |

No hay datos suficientes en la información proporcionada para comparar con otros modelos cuantizados de la misma categoría; los datos de calidad y de tamaño de parámetros del modelo base no figuran en la ficha.

## Limitaciones y advertencias

- No es compatible con las librerías habituales (`transformers`, `vLLM`, `SGLang`, `llama.cpp`): el layout Vok safetensors obliga a usar el runtime Vok (>= 0.4.6; mínimo compatible 0.3.6).
- Requisitos de memoria muy altos: 32 GB de VRAM más ~249 GiB de RAM en el único entorno verificado; el mínimo de RAM no está medido.
- Solo texto: el encoder de visión está omitido, no procesa imágenes.
- La cuantización agresiva (expertos a 2 bits) puede degradar la calidad frente al modelo base; no se han publicado benchmarks de calidad en esta información.
- En modo tiered la decodificación especulativa empeora el rendimiento; se recomienda `--drafts 0`.
- Idiomas: la model card solo declara inglés, chino y multilingüe; no hay datos de calidad por idioma ni cobertura del español.
- Riesgo de alucinación inherente a un modelo de lenguaje de gran escala; no hay información sobre mitigaciones específicas en esta ficha.
- Licencia MIT para los pesos: permite uso comercial, pero el runtime Vok es Apache-2.0 y el uso debe cumplir con ambas.
- Hardware AMD/Apple e Intel tienen soporte parcial; Intel Arc y Windows on ARM no están soportados todavía.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vok-sh/DeepSeek-V4.1-Flash-1214-Vok
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Ramas (fp4): https://huggingface.co/vok-sh/DeepSeek-V4.1-Flash-1214-Vok/tree/fp4
- Runtime Vok: https://github.com/vok-sh/vok
- VokBench: https://bench.vok.sh/models/deepseek-v4.1-flash-1214
- Run de referencia (RTX 5090, prosa): https://bench.vok.sh/runs/run-01a275195e38d84024cc
- Run de referencia (código): https://bench.vok.sh/runs/run-01a275195e38d84024cc
- Run de draft desactivado: https://bench.vok.sh/runs/run-01a275149e1faba9788d
- Documentación de formatos: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Paquetes y releases: https://vok.sh/packages
- Releases de GitHub: https://github.com/vok-sh/vok/releases/latest
- Issue de Intel Arc: https://github.com/vok-sh/vok/issues/14
- Issue de bugs: https://github.com/vok-sh/vok/issues/new?template=bug.yml
