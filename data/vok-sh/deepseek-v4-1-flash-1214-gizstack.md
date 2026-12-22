# vok-sh/DeepSeek-V4.1-Flash-1214-GizStack

## Resumen

DeepSeek-V4.1-Flash-1214-GizStack es un paquete cuantizado de tipo mixto del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario vok-sh en Hugging Face. Se trata de una conversión de solo texto (sin codificador de visión) orientada a servir el modelo en configuraciones de un solo GPU combinadas con gran cantidad de RAM de sistema, mediante el formato propietario Vok (anteriormente denominado GizStack). El modelo base es un transformer de tipo Mixture of Experts (MoE) de DeepSeek, y esta versión conserva los 384 expertos enrutados por capa.

La relevancia de esta ficha radica en que muestra el patrón emergente de servir modelos MoE de gran escala mediante cuantización agresiva por tensor y descarga a RAM del host, lo que permite ejecutar modelos que de otro modo requerirían múltiples aceleradores. El repositorio ocupa 356,9 GB e incluye pesos en safetensors con precisión mixta: expertos enrutados en 2 bits, tensores seleccionados del backbone en FP4 y la cabeza de salida en FP8.

El modelo se distribuye con licencia MIT para los pesos y runtime Apache-2.0 para la herramienta de servicio Vok. No es directamente cargable por transformers, vLLM, SGLang ni llama.cpp, lo que restringe su uso al ecosistema Vok.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), 384 expertos enrutados por capa |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los benchmarks se ejecutaron con 16.384 tokens |
| Tipos de cuantización | Mixta: expertos enrutados en 2 bits, backbone seleccionado en FP4, cabeza de salida en FP8; etiquetado como "8-bit" en los tags |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | MIT (pesos); Apache-2.0 (runtime Vok y @vok/llm) |
| Formato de pesos | safetensors con layout Vok (`quant_method: vok` o `gizstack` en config.json) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un transformer de tipo Mixture of Experts de DeepSeek. Esta versión cuantizada conserva la totalidad de los 384 expertos enrutados por capa, lo que la distingue de otras cuantizaciones que podan expertos para reducir tamaño. La precisión es mixta y varía por tensor: los expertos enrutados se almacenan en 2 bits, ciertos tensores del backbone en FP4 y la cabeza de salida en FP8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base en la información proporcionada. El paquete incluye pesos opcionales de un borrador (drafter) de decodificación especulativa de 4,0 GB, aunque la model card recomienda desactivarlo en modo tiered porque reduce el rendimiento de decodificación de chat de 46,5 a 32,5 tok/s.

## Capacidades

- Generación de texto conversacional y de prosa en inglés, chino y otros idiomas.
- Generación de código, con benchmarks propios sobre cargas de trabajo de programación.
- Salida estructurada en JSON.
- Compatibilidad con la API de OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`).
- Compatibilidad con la API nativa de Anthropic (`/v1/messages`), con configuración para Claude Code mediante `vok connect claude`.
- Soporte de MCP (Model Context Protocol) en el endpoint `/mcp`.
- Servicio concurrente por slots (hasta 32 streams de codificación verificados).
- Modo de razonamiento con etiquetas think (los benchmarks se ejecutaron con el pensamiento desactivado).
- Sin capacidades de visión: el codificador visual fue omitido en esta conversión.

## Casos de uso

- Servicio de chat interactivo en una sola GPU: con una RTX 5090 de 32 GB y 249 GiB de RAM de sistema, el modelo responde a peticiones de chat a 46,5 tok/s con TTFT de 753 ms, adecuado para asistentes de un solo usuario con contexto de 16.384 tokens.
- Generación de código en producción: el modelo alcanza 53,5 tok/s en cargas de código y soporta la API de Anthropic, lo que permite conectarlo a herramientas como Claude Code para asistencia de programación en local.
- Procesamiento por lotes concurrente: con 32 slots configurados, el modelo sostiene hasta 32 streams de codificación simultáneos con un rendimiento agregado de 84,0 tok/s, útil para pipelines de generación de código o documentación en paralelo.
- Salida estructurada para integración con sistemas: la carga de trabajo JSON alcanza 60,8 tok/s, lo que lo hace apto para extracción de datos y generación de respuestas con esquema fijo en flujos de automatización.
- Agentes con herramientas mediante MCP: el endpoint `/mcp` y la compatibilidad con OpenAI y Anthropic permiten integrar el modelo en arquitecturas de agentes que invocan herramientas externas.
- Despliegue en entornos con RAM abundante y GPU única: el modo tiered permite ejecutar un MoE de gran escala sin un clúster multi-GPU, a costa de requerir NVMe rápido y un mínimo de RAM aún no medido.
- Liberación de VRAM bajo demanda: los endpoints `/v1/sleep` y `/v1/wake` (Linux CUDA) o `/api/models/unload` permiten descargar el modelo de la GPU para compartir el acelerador con otras cargas.

## Benchmarks y rendimiento

Los datos provienen de VokBench, autoevaluados por el autor en un servidor en caliente (sin contar el arranque, con cero errores de petición), sobre 1× RTX 5090 (32 GB, límite de 400 W, PCIe 5.0 ×16), AMD Ryzen 9 9950X, 249 GiB de RAM, Ubuntu 22.04, Linux 6.8 y driver NVIDIA 615.71.09, con `temperature=0`, pensamiento desactivado, `--context 16384 --kv 8 --no-vision --drafts 0`.

Petición única (`--slots 1 --rows 1024`):

| Carga | Tokens de entrada | Tokens de salida | TTFT | Decodificación (tok/s) | Tiempo total |
|---|---:|---:|---:|---:|---:|
| Chat | 53 | 392 | 753 ms | 46,5 | 9,16 s |
| Prosa | 47 | 512 | 596 ms | 51,1 | 10,60 s |
| Código | 42 | 512 | 686 ms | 53,5 | 10,23 s |
| JSON | 57 | 512 | 948 ms | 60,8 | 9,36 s |

Con un prompt nuevo de 2.407 tokens (0 tokens en caché), el TTFT fue de 4,05 s (594 tok/s de entrada incluyendo sobrecarga de petición).

Codificación concurrente (`--slots 32 --rows 2048`, tope de 256 tokens de salida):

| Peticiones | Tokens de salida | Tiempo total | TTFT mediana | tok/s agregado | tok/s medio por petición |
|---:|---:|---:|---:|---:|---:|
| 2 | 512 | 11,60 s | 938 ms | 44,1 | 22,1 |
| 4 | 1.024 | 17,41 s | 989 ms | 58,8 | 14,7 |
| 8 | 2.048 | 31,45 s | 1.314 ms | 65,1 | 8,1 |
| 32 | 8.064 | 96,00 s | 2.146 ms | 84,0 | 2,6 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño de descarga: 356,9 GB (332,4 GiB), con dos safetensors principales de 150,1 GB y 202,8 GB más 4,0 GB de pesos de borrador opcionales.
- Configuración verificada: 1× RTX 5090 de 32 GB con 249 GiB de RAM de sistema en modo tiered (GPU + RAM del host). El mínimo de RAM no está medido; se recomienda NVMe rápido.
- No cabe en una GPU de consumo por sí solo: requiere el esquema de descarga a RAM del host que implementa Vok.
- Despliegue: exclusivamente mediante `vok serve` (runtime Vok >= 0.4.6, mínimo compatible 0.3.6). No es cargable por transformers, vLLM, SGLang ni llama.cpp.
- Latencia y rendimiento: TTFT de 596 a 948 ms en peticiones cortas y 4,05 s en un prompt de 2.407 tokens; decodificación de 46,5 a 60,8 tok/s en petición única y 84,0 tok/s agregados con 32 slots.
- Decodificación especulativa: desactivada por recomendación en modo tiered; activarla reduce la decodificación de chat de 46,5 a 32,5 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GizStack | no disponible (MoE, 384 expertos/capa) | no disponible (benchmarks a 16.384) | 46,5–60,8 tok/s en petición única (RTX 5090 + 249 GiB RAM) | MIT (pesos) | Solo runtime Vok |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de calidad ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a disponibilidad y licencia.

## Limitaciones y advertencias

- El modelo es de solo texto: el codificador de visión fue omitido, por lo que no admite entradas de imagen.
- No es directamente cargable por el ecosistema estándar (transformers, vLLM, SGLang, llama.cpp); depende del runtime Vok, lo que introduce dependencia de un proveedor de herramienta.
- El modo tiered exige gran cantidad de RAM de sistema (verificado con 249 GiB) y NVMe rápido; el mínimo de RAM no está medido.
- La decodificación especulativa reduce el rendimiento en modo tiered, por lo que debe desactivarse.
- Los benchmarks son autoevaluados por el autor y no incluyen métricas de calidad del modelo (MMLU, HumanEval, GSM8K).
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La licencia MIT de los pesos permite uso comercial, pero el runtime Vok está bajo Apache-2.0 y su disponibilidad futura no está garantizada.
- El paquete se etiqueta como "8-bit" en los tags, aunque la precisión real es mixta (2 bits, FP4 y FP8 según el tensor), lo que puede inducir a error.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vok-sh/DeepSeek-V4.1-Flash-1214-GizStack
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Rama fp4: https://huggingface.co/vok-sh/DeepSeek-V4.1-Flash-1214-Vok/tree/fp4
- Documentación del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalación de Vok: https://vok.sh/install
- Paquetes de Vok: https://vok.sh/packages
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- VokBench del modelo: https://bench.vok.sh/models/deepseek-v4.1-flash-1214
- Ejecución de referencia (chat): https://bench.vok.sh/runs/run-01a275195e36d61c80fd
- Ejecución de referencia (prosa): https://bench.vok.sh/runs/run-01a275195e38d84024cc
- Ejecución de referencia (código): https://bench.vok.sh/runs/run-01a275195e39cc66738a
- Ejecución de referencia (JSON): https://bench.vok.sh/runs/run-01a275195e3a4ffee220
- Ejecución de referencia (prompt de 2.407 tokens): https://bench.vok.sh/runs/run-01a275195e3be0e7758d
- Ejecución de referencia (decodificación especulativa): https://bench.vok.sh/runs/run-01a275149e1faba9788d
- Ejecución de referencia (2 peticiones concurrentes): https://bench.vok.sh/runs/run-01a27526086f8489816d
- Ejecución de referencia (4 peticiones concurrentes): https://bench.vok.sh/runs/run-01a2752608700fa0459f
- Ejecución de referencia (8 peticiones concurrentes): https://bench.vok.sh/runs/run-01a275260872a0ca98d9
- Ejecución de referencia (32 peticiones concurrentes): https://bench.vok.sh/runs/run-01a2751f351339d91317
