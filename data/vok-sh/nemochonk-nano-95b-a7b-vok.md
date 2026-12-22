# vok-sh/NemoChonk-Nano-95B-A7B-Vok

## Resumen

NemoChonk-Nano-95B-A7B-Vok es un paquete de pesos en formato Vok del modelo Mistral NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario vok-sh. Se trata de un modelo de lenguaje de arquitectura híbrida con 95B parámetros totales y 7B activos (MoE), desarrollado originalmente por Mistral AI y redistribuido aquí como conversión lista para el runtime Vok.

El modelo combina capas recurrentes Gated DeltaProduct, atención dispersa Sparse NOPE MQA, capas FFN densas y capas MoE MXFP4 de 512 expertos, además de una capa nativa de Multi-Token Prediction (MTP) para decodificación especulativa. Su relevancia principal radica en que permite ejecutar un modelo de 95B con requisitos de VRAM reducidos gracias al enrutamiento MoE y a la cuantización MXFP4/FP8, con tiering automático entre VRAM y RAM del sistema.

Es un paquete solo de texto (el codificador de visión ha sido omitido) y no es cargable directamente en transformers, vLLM, SGLang ni llama.cpp: requiere el runtime Vok (versión >= 0.4.15).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mistral 5: 72 capas (32 Gated DeltaProduct, 8 Sparse NOPE MQA, 4 FFN densas, 28 MoE) |
| Parametros totales | 95B (54.592.446.175 parámetros en los pesos del Hub) |
| Parametros activos | 7B (10 expertos enrutados + 1 compartido por capa MoE) |
| Longitud de contexto | 32.768 tokens (configurado en los comandos de ejemplo) |
| Tipos de cuantizacion | MXFP4 empaquetado en expertos enrutados; FP8 (E4M3, escalas UE8M0 en bloques de 32) en proyecciones densas, atención, GDP, expertos compartidos y cabeza de salida |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ko (multilingüe) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (runtime Vok: Apache-2.0) |
| Formato de pesos | safetensors con layout Vok (`quant_method: vok`) |

## Arquitectura y entrenamiento

La arquitectura es una variante híbrida de Mistral 5 con 72 capas: 32 capas recurrentes Gated DeltaProduct (GDP) con orden Householder 3, 8 capas de atención Sparse NOPE MQA (SDSA) con indexador FP8, 4 capas FFN densas y 28 capas MoE con 512 expertos enrutados (10 activos más 1 compartido). Incorpora conexiones residuales Wide Residual de 3 flujos y una capa nativa de Multi-Token Prediction (MTP) con profundidad 3, activada por defecto, que actúa como drafter especulativo para acelerar la decodificación.

Los expertos enrutados se cuantizan en MXFP4 nativo conservando los 512 expertos por capa, mientras que las proyecciones densas, de atención, GDP, expertos compartidos y cabeza de salida usan FP8 con escalas UE8M0 en bloques de 32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en 9 idiomas (en, fr, de, es, it, pt, zh, ja, ko).
- Generación de código: los benchmarks incluyen pruebas de código (`solo-code`) y esquemas JSON.
- Salida estructurada: validación de esquemas JSON (`json-schema` como gate de corrección).
- Recuperación de información en contexto largo: prueba `niah` superada con contexto de 32.768 tokens.
- Decodificación especulativa nativa mediante MTP (profundidad 3, activada por defecto).
- Compatibilidad con API de OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y API nativa de Anthropic (`/v1/messages`).
- Soporte de MCP (Model Context Protocol) en el endpoint `/mcp`.
- Capacidad multiusuario con hasta 32 slots compartiendo un pool de KV paginado.
- Solo texto: el codificador de visión ha sido omitido del paquete.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto por petición y soporta 32 slots concurrentes compartiendo un pool de KV, lo que permite atender a múltiples usuarios desde una sola GPU de 32 GB.
- Generación de código en producción: el modelo supera la prueba de corrección de código y esquemas JSON, y expone endpoints compatibles con OpenAI y Anthropic, lo que facilita su integración en pipelines de CI/CD y herramientas tipo Claude Code mediante `vok connect claude`.
- Agentes con tool calling: el soporte de MCP y de la API de respuestas permite conectar el modelo a herramientas externas y flujos de razonamiento multi-paso.
- Extracción de información estructurada: la capacidad de generar JSON válido contra esquema lo hace adecuado para pipelines de extracción de datos y validación automática.
- Procesamiento de documentos largos: la ventana de 32.768 tokens y la prueba NIAH superada permiten resumir, consultar o analizar documentos extensos en una sola petición.
- Despliegue en estaciones de trabajo con GPU de consumo: con tiering automático entre VRAM y RAM fijada, el modelo funciona en una RTX 5090 de 32 GB con 64 GB de RAM, lo que habilita prototipado local de un modelo de 95B.
- Servicio multilingüe: con soporte para 9 idiomas, puede emplearse en aplicaciones de traducción, soporte o generación de contenido en mercados europeos y asiáticos.

## Benchmarks y rendimiento

Resultados autoinformados de VokBench `suite-v1` sobre una RTX 5090 (32 GB) con tiering VRAM + RAM fijada (240/512 expertos calientes por capa en VRAM, 45.696 MiB de RAM fijada), `--slots 32 --context 32768 --kv 8` y MTP activado. Los tres gates de corrección (`arithmetic`, `json-schema`, `niah`) se superaron sin errores.

| Carga de trabajo | Tokens de entrada | Tokens de salida | TTFT (media / p50) | Throughput | Notas |
|---|---:|---:|---:|---:|---|
| `solo-conv` | 68 | 384 | 275 ms | 105,2 tok/s | 3,92 s, 264 W |
| `solo-prose` | 57 | 384 | 221 ms | 127,6 tok/s | 3,22 s, 301 W |
| `solo-code` | 54 | 384 | 218 ms | 123,7 tok/s | 3,31 s, 291 W |
| `solo-json` | 65 | 384 | 253 ms | 133,1 tok/s | 3,13 s, 258 W |
| `prefill-2k` | 2.454 | 64 | 1.506 ms (caliente: 58 ms) | no disponible | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM mínima verificada: 31,0 GiB de pico en una RTX 5090 de 32 GB con 32 slots y tiering automático (240/512 expertos calientes por capa en VRAM).
- RAM del sistema: 64 GB o más (45,7 GiB de RAM fijada para expertos fríos).
- GPU recomendadas: RTX 5090 (32 GB) verificada; encaja completamente en VRAM en GPU de 64 GB o 96 GB, o en 2× 32 GB.
- Configuración multi-GPU: `--device gpu:0,1` mantiene los 512 expertos residentes en VRAM sin streaming por PCIe.
- Opciones de despliegue: exclusivamente el runtime Vok (>= 0.4.15, Apache-2.0). No es compatible con vLLM, SGLang, llama.cpp ni transformers.
- Throughput estimado: entre 105 y 133 tok/s en generación sola sobre RTX 5090 con tiering; TTFT de 218-275 ms en peticiones cortas y 1.506 ms en prefill de 2K tokens (58 ms en caliente).
- Consumo: 258-301 W durante las pruebas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Runtime |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Vok | 95B totales / 7B activos | 32.768 | Mistral 5 Ecosystem Open-Weight | Solo Vok |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | transformers / vLLM / SGLang |
| Modelos MoE comparables de 7B activos | no disponible | no disponible | no disponible | no disponible |

El paquete Vok se diferencia del modelo base en que trae los pesos ya cuantizados en MXFP4/FP8 y listo para el runtime Vok con MTP activado, pero pierde compatibilidad con los runtimes estándar y omite el codificador de visión.

## Limitaciones y advertencias

- No es cargable directamente en transformers, vLLM, SGLang ni llama.cpp; requiere el runtime Vok >= 0.4.15.
- Es un paquete solo de texto: no soporta visión ni entrada de imágenes.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones para uso comercial que deben revisarse en `LICENSE.md` antes de desplegar en producción.
- Los benchmarks publicados son autoinformados por el autor del paquete y se ejecutaron en un hardware concreto (RTX 5090 con tiering); el rendimiento real puede variar según GPU y configuración.
- El tiering a RAM fijada introduce latencia de streaming PCIe cuando los expertos no están en VRAM; el throughput depende del número de slots y del contexto configurado.
- Riesgo de alucinación y sesgos no documentados en la información disponible.
- El repositorio tiene 43 descargas y 0 likes en el momento de la consulta; es un paquete reciente con poca validación comunitaria.
- No se dispone de información sobre datos de entrenamiento, técnicas de alineación ni evaluación de sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vok-sh/NemoChonk-Nano-95B-A7B-Vok
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Documentación del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalación de Vok: https://vok.sh/install
- Paquetes de Vok: https://vok.sh/packages
- Repositorio de Vok en GitHub: https://github.com/vok-sh/vok/releases/latest
- Rama fp4: https://huggingface.co/vok-sh/NemoChonk-Nano-95B-A7B-Vok/tree/fp4
