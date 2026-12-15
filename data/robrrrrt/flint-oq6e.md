# robrrrrt/flint-oQ6e

## Resumen

flint-oQ6e es una cuantización mixta de precisión del modelo RecursiveSI/flint, publicada por el usuario robrrrrt. Se ha generado con la herramienta oQ de oMLX (v0.8.6rc1) mediante su cuantizador afín oQe, ejecutado en Linux con CUDA sobre una NVIDIA H200 y no en un Mac. El resultado es un checkpoint de aproximadamente 39,8 mil millones de parámetros lógicos —de los cuales unos 38,1 mil millones se almacenan en 6 bits afín con grupo 64— con un promedio efectivo de 6,600 bits por peso y un tamaño de archivo de 32,8 GB.

El modelo está etiquetado como beta y no dispone de benchmarks de calidad publicados. Su interés radica en que demuestra un flujo de cuantización MLX ejecutado íntegramente en CUDA (sin hardware Apple durante la conversión) manteniendo compatibilidad de carga con oMLX en Apple silicon, lo que permite reducir un modelo de cerca de 80 GB en bfloat16 a unos 31 GiB de pesos cargados. La model card indica que el checkpoint es solo de texto, no incluye la cabeza MTP y conserva la licencia Apache 2.0 del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RecursiveSI/flint; la model card solo detalla la distribución de cuantización) |
| Parametros totales | 39,785 mil millones (parámetros lógicos del checkpoint cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (límite propio del modelo según la model card) |
| Tipos de cuantizacion | Afín 6 bits grupo 64 (95,134 % de los pesos), afín 8 bits grupo 128 (0,743 %), afín 8 bits grupo 64 (4,060 %), BF16 (0,063 %); promedio efectivo 6,600 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx; repo de 32,8 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base RecursiveSI/flint ni sus datos de entrenamiento; únicamente documenta el proceso de cuantización. El checkpoint se generó a partir de los pesos bfloat16 de RecursiveSI/flint en la revisión `2a247be0c0aec895ccb0ac7ca92229ec6df37288`, usando 128 muestras de calibración de 512 tokens y la matriz de importancia (imatrix) compartida con la build fp32 oQ2h.

El proceso técnico destaca por ejecutarse en Linux x86_64 con CUDA sobre una NVIDIA H200 de 140 GiB (driver 580.196.07), con MLX 0.32.5.dev20261126 y `MLX_ENABLE_TF32=0` para forzar matmuls en fp32 completo. La conversión se hizo con 19 commits sobre el upstream `8460f8d2` en la rama `feat/standalone-cuda-oqh` de robrrrrt/omlx, que no es una release oficial de oMLX. La carga en producción requiere únicamente oMLX estándar. El reparto de almacenamiento muestra que el 93,7 % del espacio corresponde a expertos enrutados (30,753 GB), lo que sugiere una arquitectura con mezcla de expertos, aunque el número de expertos y parámetros activos no se detalla.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: en la prueba de carga en Apple M5 Max, con temperatura 1.0, generó un parser de duraciones ISO-8601 funcional cuyas cinco pruebas pasaron.
- Contexto largo de hasta 256K tokens, sujeto a la memoria disponible en el dispositivo.
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Tool calling, agentes y razonamiento multi-paso: no disponible (no documentado).
- Visión, audio u otras modalidades: no disponible; la model card indica explícitamente que el checkpoint es solo de texto y que se omitieron torres no textuales.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en Apple silicon con memoria alta: en un Mac de 64 GB o más, el checkpoint carga completo (30,74 GB) y permite ventanas de hasta 256K tokens bajo el guard de memoria equilibrado de oMLX; útil para asistentes locales con documentos extensos.
- Procesamiento de documentos largos con contexto de 256K: análisis de contratos, informes o bases de código completas en una sola pasada, siempre que el equipo tenga al menos 64 GB de RAM unificada.
- Generación de código asistida en estación de trabajo: el modelo produjo código funcional con pruebas en la verificación del autor; encaja en flujos de autocompletado y generación de utilidades en local sin depender de la nube.
- Evaluación de pipelines de cuantización: al ser un checkpoint beta generado con un conversor CUDA experimental, sirve como referencia para validar la fidelidad de oQ/oQe frente al modelo bfloat16 original.
- Despliegue con oMLX en macOS: integrable mediante mlx-lm/mlx-vlm en aplicaciones que ya usan el stack MLX, con muestreo recomendado en `generation_config.json`.
- Investigación sobre cuantización mixta: la distribución de bits por componente (6 bits en expertos, 8 bits en capas de atención y compartidas) es un caso de estudio para reproducir esquemas de precisión mixta en modelos MoE.
- Servicio conversacional de un solo lote en hardware Apple: con unos 115 tokens/s de decodificación en M5 Max (batch 1), es adecuado para uso interactivo individual más que para servidores de alto rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. La model card indica explícitamente "No quality benchmarks yet". Los únicos datos medidos son de carga y velocidad en Apple M5 Max (48 GB): tamaño cargado de 30,74 GB y decodificación de aproximadamente 115 tokens/s con batch 1, con `iogpu.wired_limit_mb` elevado a 44694.

## Requisitos de hardware

- VRAM/RAM para inferencia: pesos de 30,57 GiB (32,8 GB en disco); la model card aplica un factor de 1,05× sobre el tamaño de archivo para el presupuesto de memoria. Caché KV de aproximadamente 3,5 GiB por cada 128K tokens en fp16.
- Ajuste en Apple silicon (guard equilibrado de oMLX): no cabe en 24 GB ni en 36 GB; en 48 GB admite unos 17K tokens de contexto; en 64 GB, 96 GB y 128 GB alcanza los 256K completos.
- GPU recomendadas: la cuantización se produjo en NVIDIA H200 (140 GiB); no hay datos de ejecución en CUDA para este checkpoint (la librería declarada es mlx). En Apple silicon, probado en M5 Max de 48 GB.
- ¿Cabe en GPU de consumo? No hay datos para RTX 4090 u otras GPU consumer; por tamaño (32,8 GB) no cabría en una GPU de 24 GB sin cuantización adicional.
- Opciones de despliegue: oMLX (probado, rama `feat/standalone-cuda-oqh` en la prueba y oMLX estándar para carga), mlx-lm 0.32.3.dev8 y mlx-vlm 0.8.1. vLLM, llama.cpp, Ollama y TGI no están documentados para este formato.
- Latencia y throughput: aproximadamente 115 tokens/s de decodificación en M5 Max (48 GB, batch 1); sin datos de latencia de prefill ni de otros equipos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Estado beta: el conversor CUDA independiente usado no es una release de oMLX; solo se ha verificado carga y generación, sin evaluación de calidad.
- Riesgo de repetición: en una ejecución greedy (temperatura 0) el modelo entró en un bucle de repetición; la model card recomienda usar el muestreo de `generation_config.json` (temperatura 1.0).
- Contexto efectivo limitado por memoria: aunque el modelo admite 256K, en Macs de 48 GB solo caben unos 17K tokens bajo el guard por defecto; el contexto es compartido entre peticiones concurrentes.
- Solo texto: se omitieron torres no textuales y la cabeza MTP, por lo que no hay capacidades multimodales ni decodificación especulativa asociada.
- Idiomas no especificados: no hay información sobre cobertura multilingüe ni sesgos lingüísticos.
- Sesgos y alucinaciones: no documentados; al no haber benchmarks ni evaluación de seguridad, deben asumirse los riesgos habituales de un modelo sin verificación de calidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base RecursiveSI/flint y las herramientas oMLX deben verificarse por separado; el checkpoint no es una release oficial de oMLX.
- Reproducibilidad: la conversión no es byte-idéntica a una conversión en Mac, porque los matmuls en CUDA se ejecutaron en fp32 completo mientras que en GPU Apple de clase M5 usan TF32.
- Sin datos de ejecución en CUDA: pese a haberse generado en CUDA, la librería declarada es mlx y no se documenta soporte de inferencia en GPU NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrrrrt/flint-oQ6e
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Commit del conversor CUDA: https://github.com/robrrrrt/omlx/commit/84f847b3d3785837fda26c4b6931ecb78d5dbcba
- Imagen de contenedor de referencia: `jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599`
