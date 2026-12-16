# wimmmm/deepseek-v4.1-flash-1214-iq2xxs-radiance

## Resumen

DeepSeek-V4.1-Flash-1214 en formato radiance IQ2_XXS es una conversión cuantizada del checkpoint oficial deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario wimmmm. Se trata de un contenedor de pesos de tipo Mixture-of-Experts (tronco en FP8 y expertos en MXFP4 en el original) reconvertido a expertos uniformes de aproximadamente 2 bits mediante la herramienta rad-convert (radiance 2.9.0), con una imatrix específica del modelo 1214.

El paquete pesa 250,4 GiB y se distribuye en partes fijas de 50 GB por el límite de LFS de Hugging Face. El objetivo es permitir servir el modelo en configuraciones de 4 GPU AMD Radeon AI PRO R9700 con tensor parallelism tp4, manteniendo el contexto nativo de 1.048.576 tokens (YaRN x16 sobre 64k) con KV cache en fp8.

Es relevante porque muestra el estado del arte en cuantización extrema (~2 bits) de modelos MoE de gran tamaño, con tablas hash de Engram reconstruidas para el tokenizer 1214 y métricas de rendimiento medidas en hardware AMD consumer/prosumer. La conversión es solo texto (visión deshabilitada) y no cuantiza el drafter DSpark, por lo que debe servirse con decodificación especulativa desactivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (tronco FP8, expertos MXFP4 en el original; convertido a expertos IQ2_XXS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (YaRN x16 sobre 64k) |
| Tipos de cuantizacion | IQ2_XXS uniforme en expertos (~2 bits), tronco con reglas UD-IQ1_S; KV cache fp8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Contenedor radiance (.rad) en partes de 50 GB, más SHA256SUMS y tablas Engram en safetensors |

## Arquitectura y entrenamiento

El modelo original es un transformer Mixture-of-Experts de DeepSeek con tronco en FP8 y expertos en MXFP4. Esta conversión aplica las 80 reglas de expertos a iq2_xxs de forma uniforme, usando las mismas reglas de tronco que la receta UD-IQ1_S, y una imatrix específica de la versión 1214 (Xylolabs imatrix-DeepSeek-V4.1-Flash-1214.gguf, fusionada y con broadcast por experto). Las tablas hash de Engram se reconstruyen desde el tokenizer y config de la versión 1214 (engram-tables-1214-2d.safetensors).

La conversión se realizó con rad-convert de la imagen docker.io/stilldeadcode/radiance:2.9.0 (image id 9c63839a7183, compilada el 2026-12-10). La visión está deshabilitada en la conversión y el drafter DSpark no está cuantizado, por lo que se recomienda servir con num-speculative-tokens: 0. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto en modo completions; el modo chat requiere un override de plantilla (ver limitaciones).
- Razonamiento y generación de código (capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214, sin benchmarks publicados en esta conversión).
- Contexto largo de hasta 1.048.576 tokens con YaRN x16, adecuado para documentos extensos y conversaciones multi-turno largas.
- Soporte de tool calling y agentes: no disponible en la información proporcionada; depende de la plantilla de chat y del servidor radiance.
- Capacidades multilingües: no disponible.
- Visión: deshabilitada en esta conversión (text-only).
- Modo thinking: la plantilla raw de prompt usa etiquetas think al final del turno del asistente.

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes legales o bases de código en una sola pasada sin troceado, usando /v1/completions con el prompt raw si no se aplica el override de plantilla.
- Servicio de inferencia en clúster AMD: el contenedor está medido en 4× Radeon AI PRO R9700 con tp4, por lo que encaja en despliegues con hardware AMD y requisitos de memoria de ~200 GB de host-pool más tiering en disco.
- Evaluación de cuantización extrema: sirve como referencia para investigar el impacto de expertos a ~2 bits (IQ2_XXS) frente a IQ1_S en calidad y throughput, con 8/8 probes de smoke test superadas.
- Generación de texto a gran escala con concurrencia: el decode escala de 48,7 tok/s a 1 stream hasta 211,2 tok/s a 8 streams, adecuado para cargas batch con múltiples peticiones simultáneas.
- Prefill de prompts largos: ~1,7k a 2,5k tok/s en prompts de 2k a 32k, útil para pipelines de resumen y extracción sobre entradas medianas.
- Integración en entornos con almacenamiento en disco: la opción weights-disk-tier permite servir el modelo con parte de los pesos en disco, reduciendo la VRAM necesaria a costa de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas proporcionadas son de serving en 4× Radeon AI PRO R9700 (radiance 2.9.0, contexto 1M, KV fp8):

| Metrica | Valor |
|---|---|
| Smoke test (probes conocidos) | 8/8 PASS |
| Decode @1 stream | 48,7 tok/s |
| Decode @4 streams | 198,1 tok/s |
| Decode @8 streams | 211,2 tok/s |
| Prefill @2k prompt | ~1,7k tok/s |
| Prefill @8k prompt | ~2,2k tok/s |
| Prefill @32k prompt | ~2,5k tok/s |

## Requisitos de hardware

- Tamaño del contenedor: 250,4 GiB en disco (partes de 50 GB que deben reensamblarse con cat y verificarse con SHA256SUMS).
- Configuración de referencia: 4× AMD Radeon AI PRO R9700 con tensor parallelism tp4, expert_tiered, host-pool-mib: 200000, weights-disk-tier: true, kv-cache-dtype: fp8, max-model-len: 1048576, num-speculative-tokens: 0.
- VRAM estimada para inferencia: no disponible de forma explícita; el host-pool de 200 GB y el tiering en disco indican que no cabe en una sola GPU consumer.
- GPU recomendadas: Radeon AI PRO R9700 (medido); no hay datos para A100, H100 ni RTX 4090 en esta conversión.
- Cabe en consumer GPU: no en una sola unidad; requiere clúster multi-GPU con tiering en disco.
- Opciones de despliegue: servidor radiance 2.9.0 (docker.io/stilldeadcode/radiance:2.9.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (decode 48,7–211,2 tok/s; prefill 1,7k–2,5k tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (IQ2_XXS radiance) | no disponible | 1.048.576 | decode 48,7–211,2 tok/s en 4× R9700 | no disponible | Hugging Face (wimmmm) |
| DeepSeek-V4.1-Flash-1214 (IQ1_S, hermano) | no disponible | 1.048.576 | más rápido a 1 stream; peor escalado con concurrencia | no disponible | Hugging Face (repositorio hermano) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original FP8/MXFP4) | no disponible | 1.048.576 | no disponible | no disponible | Hugging Face (oficial) |

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; no se puede confirmar el uso comercial sin consultar el repositorio oficial.
- El parser jinja de radiance 2.9.0 rechaza la plantilla chat_template.jinja del release, por lo que /v1/chat/completions devuelve 501 salvo que se configure override-chat-template: /models/chat-template-ds41-1214.jinja; sin override, hay que usar /v1/completions con el prompt raw.
- Visión deshabilitada en la conversión: el modelo es solo texto.
- El drafter DSpark no está cuantizado; debe servirse con num-speculative-tokens: 0, perdiendo la aceleración por decodificación especulativa.
- Cuantización a ~2 bits (IQ2_XXS): riesgo de degradación de calidad frente al checkpoint original FP8/MXFP4, no cuantificada con benchmarks en la información disponible.
- Requiere reensamblado manual de las partes (cat) y verificación SHA256 antes de servir.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Dependencia de una imagen Docker concreta (radiance 2.9.0, id 9c63839a7183) y de hardware AMD R9700 para las métricas publicadas; no hay datos de compatibilidad con otras GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-1214-iq2xxs-radiance
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Imagen de conversión: docker.io/stilldeadcode/radiance:2.9.0 (image id 9c63839a7183)
- Imatrix de referencia: Xylolabs imatrix-DeepSeek-V4.1-Flash-1214.gguf (no se proporciona URL)
