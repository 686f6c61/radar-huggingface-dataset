# Shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-FP8-LMHead-Single-Spark

## Resumen

Este repositorio contiene una derivación experimental del checkpoint híbrido Qwen3.8-Flash-Next en versión NVIDIA, publicada por el usuario Shinrali. La modificación concreta consiste en convertir únicamente la cabeza de salida final (`lm_head`, matriz de 248.320 x 2.560) de BF16 a FP8 E4M3 con bloques de 128x128, manteniendo intactos los expertos enrutados en NVFP4, las 300 capas lineales laterales en FP8 y el estado recurrente en BF16. El objetivo declarado es reducir el coste de ancho de banda de la proyección final sin degradar la calidad de forma medible.

El modelo es multimodal (image-text-to-text, con soporte de vídeo según las etiquetas) y está pensado para ejecutarse en hardware Blackwell, en particular una DGX Spark o una RTX PRO 6000 bajo WSL2. Incluye un esquema de decodificación especulativa MTP (multi-token prediction) con un draft de 65K tokens de vocabulario reducido, también en FP8. La ventana de contexto nativa es de 262.144 tokens, con una caché KV FP8 de 9 GiB en el perfil más reciente.

La relevancia de esta ficha es acotada: se trata de una integración comunitaria, no de un lanzamiento oficial de NVIDIA ni de Qwen, con 42 descargas y sin resultados de benchmarks públicos más allá de las pruebas internas del autor. La licencia es la NVIDIA Open Model License, que impone restricciones adicionales respecto a licencias permisivas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida (transformer con componentes GDN/QSA y estado recurrente tipo Mamba), multimodal vision-language |
| Parámetros totales | 118.434.281.107 (~118,4 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | NVFP4 (W4A4) en expertos enrutados principales; FP8 E4M3 blockwise en 300 lineales laterales, `lm_head` y caché KV; BF16 en estado recurrente; FP8 E4M3 en tabla PLE con mmap sobre NVMe |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (etiquetada como `other`) |
| Formato de pesos | safetensors (repo de 128,9 GB), librería vLLM |

## Arquitectura y entrenamiento

La arquitectura es híbrida: combina capas transformer con líneas GDN/QSA y un estado recurrente que se mantiene en BF16, lo que sugiere un diseño mixto atención-recurrencia orientado a contextos largos. Los expertos enrutados principales usan NVFP4 en formato W4A4, mientras que 300 lineales laterales, la cabeza de salida y la caché KV emplean FP8 E4M3 con cuantización por bloques de 128x128. La tabla PLE/n-gram se sirve en FP8 mediante mmap sobre NVMe en tiempo de ejecución. El modelo incorpora MTP (multi-token prediction) para decodificación especulativa, con un draft de vocabulario reducido a 65.536 filas que verifica cada token propuesto contra el modelo objetivo completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esta ficha describe una cuantización derivada, no un entrenamiento nuevo. La innovación técnica destacable es precisamente el pipeline de cuantización: conversión selectiva de la cabeza final a FP8, cargadores de precisión mixta y un parche de escalas companion para `ParallelLMHead` en vLLM, todo ello reproducible mediante el conversor y los Dockerfiles del repositorio del autor. El checkpoint requiere ese cargador opt-in y el despacho de precisión mixta para funcionar.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con soporte de vídeo según las etiquetas del repo.
- Razonamiento multi-paso, con modo thinking configurable (las pruebas del autor desactivan thinking en algunos casos).
- Decodificación especulativa MTP con aceptación medida del 47,66% al 50,44% según el perfil.
- Ejecución en vLLM y SGLang; soporte de Windows mediante Docker Desktop/WSL2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no confirmado explícitamente en la model card, aunque las pruebas de contexto largo descritas usan herramientas.

## Casos de uso

- Análisis de documentos largos en local: con 262.144 tokens de contexto y caché KV FP8 de 9 GiB, el modelo puede procesar contratos, informes o expedientes completos en una sola pasada sobre una DGX Spark, sin fragmentar el documento.
- Asistente multimodal sobre imágenes y vídeo: el pipeline image-text-to-text permite describir, resumir o extraer información de capturas, diagramas y clips cortos en flujos de trabajo de documentación técnica.
- Inferencia privada en estación de trabajo: al caber en una única DGX Spark o en una RTX PRO 6000, es adecuado para entornos donde los datos no pueden salir de la infraestructura, como sanidad o legal.
- Pruebas de agentes con contexto largo: las pruebas del autor con cadenas de herramientas de cuatro etapas y 258.310 tokens de prompt indican que el modelo puede sostener razonamiento multi-paso con historial extenso, útil para prototipos de agentes autónomos.
- Evaluación de cuantizaciones en producción: sirve como banco de pruebas para comparar FP8 frente a BF16 en la cabeza de salida, con métricas de decode tok/s y TTFT ya documentadas por el autor.
- Desarrollo y validación en Windows: el perfil WSL2 con dos ranuras de 262.144 tokens permite a equipos con Windows y GPU Blackwell reproducir el entorno sin migrar a Linux nativo.
- Servicio de chat de baja concurrencia: con 42,66 tok/s de decode y 2,753 s de TTFT a concurrencia 1 en 8K/512, encaja en asistentes internos de pocos usuarios más que en APIs de alta carga.

## Benchmarks y rendimiento

Los datos provienen de pruebas internas del autor, no de evaluaciones independientes. No hay resultados de MMLU, HumanEval ni GSM8K.

| Perfil | Decode (tok/s) | TTFT | Input efectivo (tok/s) | Aceptación MTP | Contexto / notas |
|---|---|---|---|---|---|
| Nightly FP8 KV, 8K entrada / 512 salida, concurrencia 1 | 42,66 | 2,753 s | 2.974,94 | 50,44% | 14,733 s end-to-end; 3 warmups + 3 medidas |
| RTX PRO 6000 WSL2, 4K single-stream | no disponible | 0,400 s | 10.223,18 (prefill) | 47,66% | 91,66 decode tok/s |
| Perfil 100K, comparación BF16 vs FP8 en `lm_head` | 28,11 vs 25,92 | no disponible | no disponible | no disponible | +8,4% con FP8 |
| Contexto largo sintético, nightly | no disponible | no disponible | no disponible | no disponible | 254.140 tokens, 48/48, thinking off |
| Test incremental de herramientas, 4 etapas (v0.30.0) | 66,35 (media) | no disponible | 2.715,46 (etapa 1) | no disponible | 258.310 tokens de prompt, 32/32 |

El autor indica que tres ejecuciones locales de 162 casos no mostraron regresión direccional de calidad, pero advierte que esa suite acotada no demuestra equivalencia con el modelo base.

## Requisitos de hardware

- VRAM estimada: el repo pesa 128,9 GB en safetensors; la caché KV FP8 ocupa 9 GiB y el estado recurrente se mantiene en BF16. El perfil validado usa una única DGX Spark (128 GB de memoria unificada).
- GPU recomendadas: NVIDIA DGX Spark como host principal; RTX PRO 6000 Blackwell bajo Windows Docker Desktop/WSL2 como perfil alternativo validado.
- GPU de consumo: no hay evidencia de que quepa en RTX 4090 (24 GB) ni en tarjetas de 48 GB; el tamaño del checkpoint lo impide sin offloading agresivo no documentado.
- Despliegue: vLLM (imagen oficial `vllm/vllm-openai:v0.30.0` o nightly fijado `0cbac6cd1305f710e12193596b27488397bcb205`, versión `0.30.1rc1.dev558+g0cbac6cd1`), SGLang, Docker Compose con parches montados; requiere el cargador `ParallelLMHead` FP8 y el despacho de precisión mixta del repositorio del autor.
- Latencia y throughput: 42,66 tok/s de decode, 2,753 s de TTFT y 2.974,94 tok/s de input efectivo en el perfil nightly; 91,66 tok/s de decode y 10.223,18 tok/s de prefill en el perfil RTX PRO 6000 a 4K.
- Contexto concurrente: cuatro secuencias admitidas comparten un pool medido de 542.103 tokens (2,07 ranuras de longitud completa), no cuatro contextos completos simultáneos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Shinrali, FP8 LM head) | ~118,4 B | 262.144 | NVFP4 + FP8 + BF16 mixto | NVIDIA Open Model License | Hugging Face, 42 descargas |
| Shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-Single-Spark (padre, BF16 `lm_head`) | ~118,4 B | 262.144 | NVFP4 + BF16 en cabeza | NVIDIA Open Model License | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 (base) | no disponible | no disponible | NVFP4 | NVIDIA Open Model License | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de la diferencia de decode tok/s (28,11 frente a 25,92) reportada por el autor en el perfil de 100K.

## Limitaciones y advertencias

- Integración comunitaria: no es un lanzamiento oficial de NVIDIA ni de Qwen; el autor lo declara explícitamente.
- Requiere parches y cargadores personalizados de vLLM; no funciona con una instalación estándar sin ellos.
- Los benchmarks son del autor, de una sola ejecución en varios casos, y no han sido replicados de forma independiente.
- La suite de regresión de 162 casos no demuestra equivalencia con el modelo base; el propio autor lo advierte.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- La licencia NVIDIA Open Model License no es permisiva: revisar condiciones antes de uso comercial.
- El estado recurrente en BF16 y la tabla PLE con mmap sobre NVMe añaden dependencia de disco y de un runtime concreto.
- El perfil de cuatro secuencias no equivale a cuatro contextos completos: el pool compartido limita la concurrencia real.
- Los resultados de contexto largo provienen de pruebas sintéticas y de una única ejecución; no prueban ausencia de errores en contextos extensos.

## Enlaces

- Hugging Face: https://huggingface.co/Shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-FP8-LMHead-Single-Spark
- Modelo padre BF16: https://huggingface.co/Shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-Single-Spark
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Código y runtime DGX Spark: https://github.com/shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-Single-Spark
- Colección de releases: https://huggingface.co/collections/Shinrali/qwen38-flash-next-nvidia-hybrid-for-dgx-spark-6aa603b1e29d415b0d8d8ebd
- Informe de benchmark nightly FP8 KV: https://github.com/shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-Single-Spark/blob/main/docs/NIGHTLY-FP8-KV-2026-10-05.md
- Receta Compose con parches: https://github.com/shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-Single-Spark/blob/main/recipes/vllm-nightly-fp8-mmap/README.md
- Export numérico de benchmarks: https://github.com/shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-Single-Spark/blob/main/benchmarks/nightly-fp8-kv-speed-2026-10-05.json
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
