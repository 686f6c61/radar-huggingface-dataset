# vok-sh/DeepSeek-V4.1-Flash-1214-Vok

## Resumen

DeepSeek-V4.1-Flash-1214-Vok es un paquete de pesos cuantizados de precisión mixta publicado por vok-sh sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, una arquitectura MoE (mixture of experts) de DeepSeek. La conversión conserva los 384 expertos enrutados por capa y elimina el codificador de visión, por lo que el resultado es un modelo solo de texto orientado a servir en una única GPU con apoyo de RAM del host (servido en niveles o tiered serving).

El paquete emplea el formato propietario de pesos Vok (etiqueta `quant_method: vok` o la heredada `gizstack` en `config.json`) y no es cargable directamente por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`: requiere el runtime `vok` (versión mínima recomendada 0.4.6). La precisión es mixta: expertos enrutados en 2 bits, tensores seleccionados del backbone en FP4 y cabeza de salida en FP8, con un tamaño de descarga de 356,9 GB (332,4 GiB).

Su relevancia práctica reside en que permite ejecutar un MoE de gran escala en hardware de consumo (verificado en 1× RTX 5090 de 32 GB más 249 GiB de RAM) con endpoints compatibles con OpenAI, Anthropic y MCP, además de decodificación especulativa opcional con pesos borrador de 4,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con 384 expertos enrutados por capa; tipo de transformer exacto no disponible |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar y no se debe inferir el tamaño a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No especificada en la model card; los benchmarks se ejecutaron con `--context 16384` |
| Tipos de cuantizacion | Mixta: expertos enrutados en 2 bits, tensores seleccionados del backbone en FP4, cabeza de salida en FP8; etiqueta `8-bit` en el repo |
| Idiomas soportados | Inglés (`en`), chino (`zh`) y multilingüe (lista exacta no disponible) |
| Licencia | MIT para los pesos; el runtime (`vok` y `@vok/llm`) es Apache-2.0 |
| Formato de pesos | Safetensors con layout Vok (`quant_method: vok` o `gizstack`); dos safetensors principales de 150,1 GB y 202,8 GB más 4,0 GB de pesos borrador opcionales |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base más allá de indicar que es un MoE con 384 expertos enrutados por capa, ni aporta datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). El paquete es una conversión cuantizada del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, no un modelo entrenado desde cero.

La innovación técnica de esta ficha es el formato de pesos Vok, diseñado para servido en niveles entre GPU y RAM del host: los expertos enrutados se mantienen en 2 bits para reducir el espacio de almacenamiento y permitir que el conjunto de pesos resida parcialmente en memoria del sistema. Se incluye además un borrador especulativo opcional de 4,0 GB, aunque el autor recomienda desactivarlo (`--drafts 0`) en modo tiered porque redujo la decodificación de chat de 46,5 a 32,5 tok/s.

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe.
- Razonamiento y generación de código (los benchmarks cubren cargas de chat, prosa, código y JSON).
- Salida estructurada en JSON.
- Endpoints compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`), con Anthropic nativo (`/v1/messages`, integrable con Claude Code mediante `vok connect claude`) y MCP (`/mcp`).
- Servido concurrente por slots (verificado hasta 32 flujos de código simultáneos).
- Liberación y recuperación de VRAM (`POST /v1/sleep` y `/v1/wake` en Linux CUDA; `/api/models/unload` en cualquier sistema).
- Sin capacidades de visión: el codificador visual fue omitido en la conversión (solo texto).
- No se menciona soporte de tool calling ni de modo de razonamiento explícito en la model card; no disponible.

## Casos de uso

- Asistente de programación local con Claude Code: el runtime expone el endpoint nativo de Anthropic (`/v1/messages`) y `vok connect claude`, de modo que el modelo puede actuar como backend local de un agente de código sin depender de APIs externas.
- Servido concurrente de código en un servidor único: con `--slots 32 --rows 2048 --context 16384` el modelo sostiene hasta 32 flujos de código simultáneos con 84,0 tok/s agregados en una RTX 5090 más 249 GiB de RAM, adecuado para equipos pequeños que comparten un backend.
- Generación de JSON y salidas estructuradas: la carga JSON alcanzó 60,8 tok/s de decodificación con TTFT de 948 ms, lo que lo hace apto para extracción de datos y rellenado de formularios en pipelines internos.
- Integración de herramientas mediante MCP: el endpoint `/mcp` permite conectar el modelo a servidores MCP para flujos agénticos con herramientas locales.
- Chat multilingüe inglés-chino: con soporte declarado de `en`, `zh` y multilingüe, es utilizable en atención interna o soporte bilingüe donde el tráfico se concentra en esos idiomas.
- Descarga y liberación de VRAM bajo demanda: los endpoints `/v1/sleep` y `/v1/wake` permiten compartir la GPU entre el modelo y otras cargas, útil en estaciones de trabajo con una sola GPU.
- Evaluación de modelos MoE de gran escala en hardware de consumo: el paquete sirve como referencia reproducible (VokBench) para medir latencia y throughput de un MoE cuantizado en una GPU consumer con RAM del host.

## Benchmarks y rendimiento

Los datos disponibles son de VokBench, autoinformados por el autor, en un servidor en caliente (sin contar el arranque, cero errores de petición), sobre 1× RTX 5090 (32 GB, límite de 400 W, PCIe 5.0 ×16), AMD Ryzen 9 9950X, 249 GiB de RAM, Ubuntu 22.04, Linux 6.8 y driver NVIDIA 615.71.09, con `temperature=0`, razonamiento desactivado, `--context 16384 --kv 8 --no-vision --drafts 0`.

Petición única (`--slots 1 --rows 1024`):

| Carga | Tokens de entrada | Tokens de salida | TTFT | Decodificación (tok/s) | Tiempo total |
|---|---:|---:|---:|---:|---:|
| Chat | 53 | 392 | 753 ms | 46,5 | 9,16 s |
| Prosa | 47 | 512 | 596 ms | 51,1 | 10,60 s |
| Código | 42 | 512 | 686 ms | 53,5 | 10,23 s |
| JSON | 57 | 512 | 948 ms | 60,8 | 9,36 s |

Con un prompt nuevo de 2.407 tokens (0 tokens en caché), el TTFT fue de 4,05 s (594 tok/s de entrada incluyendo sobrecarga).

Programación concurrente (`--slots 32 --rows 2048`, límite de 256 tokens de salida):

| Peticiones | Tokens de salida | Tiempo total | TTFT mediana | tok/s agregados | tok/s medio por petición |
|---:|---:|---:|---:|---:|---:|
| 2 | 512 | 11,60 s | 938 ms | 44,1 | 22,1 |
| 4 | 1.024 | 17,41 s | 989 ms | 58,8 | 14,7 |
| 8 | 2.048 | 31,45 s | 1.314 ms | 65,1 | 8,1 |
| 32 | 8.064 | 96,00 s | 2.146 ms | 84,0 | 2,6 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Descarga: 356,9 GB (332,4 GiB), de los cuales 352,9 GB son los dos safetensors principales y 4,0 GB los pesos borrador opcionales. Se recomienda SSD NVMe rápido.
- Configuración verificada: 1× RTX 5090 (32 GB) más 249 GiB de RAM del sistema en modo tiered (GPU más RAM del host). El mínimo de RAM no está medido.
- VRAM estimada: no disponible; el modelo depende de servido en niveles, por lo que no cabe íntegro en una GPU de consumo.
- GPU recomendadas: RTX 5090 verificada; no hay datos de otras GPU en la información disponible.
- Despliegue: exclusivamente mediante el runtime `vok` (`vok serve vok-sh/DeepSeek-V4.1-Flash-1214-Vok`), versión mínima recomendada 0.4.6 (mínima compatible 0.3.6). No es cargable por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`.
- Latencia y throughput: 46,5–60,8 tok/s en decodificación de petición única; 84,0 tok/s agregados con 32 peticiones concurrentes; TTFT de 596–948 ms con prompts cortos y 4,05 s con un prompt nuevo de 2.407 tokens.
- Decodificación especulativa: desactivar (`--drafts 0`) en modo tiered; activarla con hasta 4 tokens borrador redujo la decodificación de chat de 46,5 a 32,5 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Vok | No disponible (MoE con 384 expertos por capa) | No especificada (benchmarks a 16.384) | 46,5–60,8 tok/s en petición única; 84,0 tok/s agregados en 32 concurrentes (RTX 5090 + 249 GiB RAM) | MIT (pesos), Apache-2.0 (runtime) | Hugging Face, requiere runtime `vok` |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: el codificador de visión fue omitido, por lo que no admite entradas de imagen.
- Compatibilidad restringida: el formato Vok no es cargable por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`; obliga a usar el runtime `vok` (mínimo compatible 0.3.6, recomendado 0.4.6 o superior).
- Huella de almacenamiento muy alta: 356,9 GB de descarga y dependencia de RAM del host (verificado con 249 GiB); el mínimo de RAM no está medido.
- Los benchmarks son autoinformados por el autor (VokBench) y no hay resultados de benchmarks académicos publicados en la información disponible.
- La decodificación especulativa empeora el rendimiento en modo tiered (46,5 frente a 32,5 tok/s en chat), por lo que debe desactivarse.
- Idiomas: soporte declarado de inglés y chino más multilingüe sin lista detallada; el rendimiento en otros idiomas no está medido.
- El recuento de parámetros del repo está sin verificar; no se debe inferir el tamaño del modelo ni la VRAM a partir de él.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible.
- Licencia MIT en los pesos: permite uso comercial, pero el runtime `vok` se distribuye bajo Apache-2.0 y hay que cumplir ambas licencias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vok-sh/DeepSeek-V4.1-Flash-1214-Vok
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Rama FP4: https://huggingface.co/vok-sh/DeepSeek-V4.1-Flash-1214-Vok/tree/fp4
- Documentación del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalación de Vok: https://vok.sh/install
- Paquetes de Vok: https://vok.sh/packages
- Releases de Vok en GitHub: https://github.com/vok-sh/vok/releases/latest
- VokBench del modelo: https://bench.vok.sh/models/deepseek-v4.1-flash-1214
- Ejecución de chat: https://bench.vok.sh/runs/run-01a275195e36d61c80fd
- Ejecución de prosa: https://bench.vok.sh/runs/run-01a275195e38d84024cc
- Ejecución de código: https://bench.vok.sh/runs/run-01a275195e39cc66738a
- Ejecución de JSON: https://bench.vok.sh/runs/run-01a275195e3a4ffee220
- Ejecución de prompt nuevo de 2.407 tokens: https://bench.vok.sh/runs/run-01a275195e3be0e7758d
- Ejecución de decodificación especulativa: https://bench.vok.sh/runs/run-01a275149e1faba9788d
- Concurrente 2 peticiones: https://bench.vok.sh/runs/run-01a27526086f8489816d
- Concurrente 4 peticiones: https://bench.vok.sh/runs/run-01a2752608700fa0459f
- Concurrente 8 peticiones: https://bench.vok.sh/runs/run-01a275260872a0ca98d9
- Concurrente 32 peticiones: https://bench.vok.sh/runs/run-01a2751f351339d91317
