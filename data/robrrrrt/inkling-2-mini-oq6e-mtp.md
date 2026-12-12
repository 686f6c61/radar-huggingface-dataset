# robrrrrt/Inkling-2-Mini-oQ6e-mtp

## Resumen

Inkling-2-Mini-oQ6e-mtp es una cuantización mixta del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario robrrrrt. El checkpoint se ha generado con oQ, el cuantizador de precisión mixta de oMLX v0.8.6rc1, ejecutado sobre Linux con backend CUDA de MLX en una NVIDIA H200. El resultado es un checkpoint de 26.388B parámetros lógicos almacenados en 17,23 GB (16,05 GiB), con un promedio efectivo de 5,224 bits por peso, pensado para ejecutarse con MLX en Apple silicon.

El modelo conserva la arquitectura del base (inkling2_loop), que combina rutas de expertos enrutados y un cabezal MTP (DSpark) para decodificación especulativa. La cuantización mantiene los expertos enrutados en NVFP4 (grupo 16) y aplica cuantización afín de 6 y 8 bits a otras capas, dejando en BF16 y FP32 los componentes sensibles. Se elimina la torre de visión, por lo que el resultado es un modelo exclusivamente de texto.

Su relevancia práctica es que permite ejecutar un modelo de 26B parámetros en Macs de 48 GB o más con velocidades de decodificación de 110-115 tokens/s y contextos de hasta 1024K tokens en máquinas de 96 GB o más. Es un checkpoint en estado beta, sin benchmarks de calidad publicados, orientado a experimentación y despliegue local en hardware Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | inkling2_loop (transformer con expertos enrutados y cabezal MTP DSpark) |
| Parámetros totales | 26.388B lógicos (26.070.390.272 según safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1024K (límite del modelo); contexto efectivo según RAM del Mac |
| Tipos de cuantización | Mixta: NVFP4 grupo 16, afín 6-bit grupo 64, afín 8-bit grupo 64, BF16 y FP32; promedio 5,224 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con mtp.safetensors para el cabezal DSpark |

## Arquitectura y entrenamiento

El checkpoint deriva de thinkingmachines/Inkling-2-Mini en bfloat16 (revisión 5703cc202c340ac1bfcaa761345d5fd4cfc1d21c). La arquitectura inkling2_loop incluye expertos enrutados que, en el modelo fuente, están almacenados en NVFP4 vía modelopt; la cuantización oQ6e los mantiene en NVFP4, tal como hace oMLX en Mac. El resto de pesos se distribuye en cuantización afín de 6 bits (4.077B parámetros, 3,085 GiB), afín de 8 bits (1.572B, 1,556 GiB), BF16 (0.319B, 0,594 GiB) y FP32 (0.036B, 0,133 GiB).

El proceso de cuantización se ejecutó con oMLX v0.8.6rc1 (commit 84f847b3, rama feat/standalone-cuda-oqh) sobre 19 parches que adaptan el cuantizador a CUDA, incluyendo correcciones para Grams de expertos que desbordaban segmented_mm, factorización triangular de la inversa y reanudación de rangos de expertos tras interrupciones. La calibración usó 128 muestras de 512 tokens con MLX_ENABLE_TF32=0, por lo que las matmuls en float32 se ejecutaron a precisión completa, no idénticas a una conversión en Mac (que usa TF32 en GPUs M5). No se aplicó refinamiento oQe porque oMLX no lo soporta para inkling2_loop. El cabezal MTP DSpark se copia sin cambios junto con su mtp_config. No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generación de código: en la prueba de carga generó un parser de duraciones ISO-8601 funcional con cinco tests superados.
- Decodificación especulativa mediante el cabezal MTP DSpark incluido, con una tasa de aceptación de aproximadamente el 76% de tokens redactados.
- Contexto largo de hasta 1024K tokens (sujeto a la memoria disponible en el hardware).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión: no soportada; la torre de visión del modelo base se excluyó deliberadamente.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo genera código funcional (verificado con un parser ISO-8601) y se ejecuta a 110-115 tokens/s en un M5 Max de 48 GB, suficiente para autocompletado interactivo y generación de tests.
- Análisis de documentos largos: con contextos de hasta 499K tokens en 48 GB y 1024K en 96 GB, permite resumir o consultar corpus extensos (informes, bases de código, expedientes) sin trocear.
- Procesamiento por lotes de texto en estaciones de trabajo Apple: el checkpoint de 17,2 GB cabe en Macs de 48 GB o más, lo que facilita pipelines de generación y clasificación sin GPU dedicada.
- Prototipado de agentes conversacionales: la ventana de contexto amplia y la decodificación especulativa reducen la latencia en diálogos multi-turno con historial largo.
- Evaluación de cuantizaciones mixtas: útil para investigadores que comparan el comportamiento de NVFP4 frente a afín 6/8 bits en un mismo modelo, dado el desglose detallado por formato.
- Inferencia en el borde con MLX: al ser un formato MLX nativo con licencia Apache 2.0, se puede integrar en aplicaciones macOS/iOS que usen mlx-lm sin dependencias de CUDA.
- Experimentación con decodificación especulativa: el cabezal MTP incluido permite medir la tasa de aceptación y el speedup en distintos prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El autor indica explícitamente "No quality benchmarks yet". Los únicos datos medidos son de carga y generación:

| Métrica | Valor | Hardware |
|---|---|---|
| Tamaño cargado | 16,94 GB | Apple M5 Max 48 GB |
| Velocidad de decodificación | 110-115 tokens/s | Apple M5 Max 48 GB |
| Aceptación del drafter MTP | ~76% | Apple M5 Max 48 GB |
| KV cache | ~4,0 GiB por 128K tokens (fp16) | — |

## Requisitos de hardware

- VRAM/RAM estimada: 17,2 GB de archivo; el modelo cargado ocupa 16,94 GB. El KV cache consume aproximadamente 4,0 GiB por cada 128K tokens en fp16.
- Memoria mínima en Apple silicon: 36 GB permite 146K tokens de contexto (límite 2/3) o 234K (límite 75%); 48 GB permite 499K; 64 GB permite 852K; 96 GB y 128 GB alcanzan los 1024K completos. Con 24 GB no cabe.
- GPU recomendadas: Apple M5 Max (probado); cualquier Apple silicon con memoria unificada suficiente. En el lado CUDA solo se usó una NVIDIA H200 para la conversión, no para inferencia.
- ¿Cabe en GPU de consumo? En el ecosistema Apple sí (Macs de 48 GB o más). Para GPUs NVIDIA de consumo no hay datos de despliegue.
- Opciones de despliegue: oMLX (probado con la versión upstream 5872dbca, mlx 0.32.5, mlx-lm 0.32.3.dev8, mlx-vlm 0.8.1, guard de memoria balanced, batch 1). Al ser formato MLX, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversión.
- Latencia y throughput: 110-115 tokens/s de decodificación en M5 Max de 48 GB con batch 1. No hay datos de throughput con lotes mayores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ6e-mtp | 26,388B lógicos | 1024K | Apache 2.0 | MLX safetensors | Cuantización mixta 5,224 bits/peso; solo texto; beta |
| thinkingmachines/Inkling-2-Mini (base) | 26,388B (bfloat16) | 1024K | no disponible en la información | safetensors | Modelo fuente, incluye torre de visión; requiere ~52 GB en bf16 |
| Otras cuantizaciones del mismo base (oQ en Mac) | 26,388B | 1024K | Apache 2.0 | MLX safetensors | Producidas en Mac con TF32; no byte-idénticas a esta |

No se dispone de información sobre modelos comparables de otros autores con el mismo tamaño y contexto en la documentación proporcionada.

## Limitaciones y advertencias

- Estado beta: el conversor CUDA independiente de oMLX no es una release oficial; solo se ha verificado carga y generación, sin benchmarks de calidad.
- Sin datos de benchmarks: no se puede afirmar paridad de calidad con el modelo base en bf16.
- Solo texto: la torre de visión se excluyó, por lo que no admite entradas de imagen.
- Idiomas no documentados: no hay información sobre cobertura multilingüe.
- Diferencias numéricas frente a conversiones en Mac: las matmuls en float32 a precisión completa (MLX_ENABLE_TF32=0) hacen que el checkpoint no sea byte-idéntico a una conversión con TF32 en GPUs M5.
- Sin refinamiento oQe: oMLX no soporta refinamiento oQe para inkling2_loop, por lo que no se aplicó ninguna pasada de refinamiento.
- Dependencia de MLX: no es desplegable directamente en vLLM, llama.cpp, Ollama o TGI sin conversión adicional.
- Contexto limitado por RAM: aunque el modelo soporta 1024K, en Macs de 36-64 GB el contexto efectivo es menor (146K a 852K).
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base, no evaluados aquí.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint derivado conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/robrrrrt/Inkling-2-Mini-oQ6e-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio oMLX: https://github.com/jundot/omlx
- Commit de oMLX usado: https://github.com/robrrrrt/omlx/commit/84f847b3d3785837fda26c4b6931ecb78d5dbcba
- Contenedor CUDA helper: jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599
- Revisión del modelo base: 5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
