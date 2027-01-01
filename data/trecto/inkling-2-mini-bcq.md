# Trecto/Inkling-2-Mini-BCQ

## Resumen

Inkling-2-Mini-BCQ es una cuantización en formato BCQ (Q4-Q6) del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario Trecto. Se distribuye como un pack nativo BCQ v1.0 —no GGUF— que incluye además el sidecar Adaptive-Harmonic Period-3 Orbit-2 de rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini para escalado adaptativo de profundidad (de T=3 a T=6). El modelo base es un transformer MoE con arquitectura denominada `inkling2_loop`, con 24 capas y 128 expertos enrutados por capa.

El pack está pensado específicamente para ejecutarse en el runtime PreonStar (`p36`) sobre GPUs AMD BC-250 (16 GB) mediante Vulkan, con un consumo residente de 11,63 GiB en VRAM. Ofrece una alternativa de mayor fidelidad que los packs GGUF Q3/IQ3/Q4 de la misma familia, con una KLD de 0,02832 frente al teacher y un 95,92 % de acuerdo top-1 en tokens.

La relevancia actual reside en que demuestra una vía de despliegue cuantizado de alta fidelidad (Q4-Q6 con rotación WHT-32 y GPTQ en bucle de 3 pasadas) fuera del ecosistema habitual llama.cpp/GGUF, orientada a hardware de consumo como la BC-250, con más de 64K de contexto seguro y soporte opcional de visión mediante sidecar externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (`inkling2_loop`), 24 capas y 128 expertos enrutados por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 64K+ (contexto seguro en BC-250 de 16 GB con KV `Q4_1` por defecto); ejemplo de ejecución con `-c 32768` |
| Tipos de cuantizacion | BCQ Q4-Q6 con codecs mixtos `q6r`, `nf4b`, `pv3`, rotación WHT-32, `eff_bpw = 3.82` |
| Idiomas soportados | inglés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | BCQ v1.0 (safetensors por capa, no GGUF; solo compatible con PreonStar `p36`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con bucle de capas (`inkling2_loop`): 24 capas con 128 expertos enrutados por capa, más proyecciones de atención densa en 144 matrices (L00-L23). El pack BCQ añade un sidecar Adaptive-Harmonic Period-3 Orbit-2 que permite escalar la profundidad efectiva de 48 a 84 capas efectivas (T=3 → T=6). El trunk mantiene en F32 las normas, ShortConvs, routers y controladores de bucle, y en `q6r` rotado WHT-32 las 144 proyecciones de atención. La `lm_head` está particionada en buckets por frecuencia: 65.536 tokens calientes en `q8r` y 135.488 fríos en `nf4b`, con `embed_tokens` BF16 mapeado en host (1,16 GiB).

La cuantización se construyó con bcq-quant (`bcq_inkling2.py`) en un pipeline de varias fases: referencia teacher con logits top-64 y estadísticas de activación/routing P1 → asignación de presupuesto P3 (`eff_bpw = 3.82`, priorizando el núcleo en bucle L06-L17) → GPTQ en bucle de 3 pasadas sobre L00-L23 → empaquetado XCOAL P6 (atención densa `q6r`, `lm_head` particionada por frecuencia, sidecar Adaptive-Harmonic). El sidecar Orbit-2 proviene de rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini y pesa 3,95 MiB. No consta en la documentación disponible información sobre el dataset de entrenamiento del modelo base, número de tokens ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento en bucle con profundidad adaptativa: modo `stock_t3` (T=3, 48 capas efectivas) y `fixed_t6` (T=6, 84 capas efectivas) seleccionables en tiempo de ejecución.
- Modos Adaptive-Harmonic: `off`, `phase_latch`, `adaptive_bal`, `fixed_t6`, cargando automáticamente el sidecar Orbit-2 incluido.
- Soporte multilingüe (etiquetas `en` y `multilingual` en el modelo base).
- Capacidad de visión opcional, no incluida en el pack: requiere pasar un sidecar `mmproj-*.gguf` de Inkling-2-Mini con `--vision FILE`.
- Compatibilidad con servidor HTTP OpenAI-like de PreonStar (`p36-server` en `127.0.0.1:8080`).
- No consta soporte explícito de tool calling, function calling ni agentes en la documentación disponible.

## Casos de uso

- Asistente conversacional local en estación de trabajo con BC-250: el pack cabe en 11,63 GiB residentes y mantiene 64K+ de contexto seguro, adecuado para chat de larga duración sin salir del hardware de consumo.
- Inferencia con presupuesto de memoria ajustado en 16 GB: los modos `stock_t3` y `fixed_t6` permiten elegir entre velocidad (77,3 t/s de decodificación) y profundidad efectiva (84 capas efectivas a 43,8 t/s) según la carga.
- Procesamiento de documentos largos: los 64K+ de contexto seguros con KV `Q4_1` permiten resumir informes o analizar código extenso en una sola ventana.
- Servicio HTTP local (`p36-server`): se puede exponer como endpoint compatible con clientes que hablen HTTP contra `127.0.0.1:8080` para prototipado y pruebas offline.
- Evaluación comparativa de cuantizaciones: la KLD de 0,02832 frente al teacher y el 95,92 % de acuerdo top-1 lo hacen útil como referencia para medir pérdida de fidelidad en cuantizaciones alternativas.
- Pipelines multimodales mediante sidecar: añadiendo un `mmproj-*.gguf` de Inkling-2-Mini con `--vision` se habilita descripción de imagen local sin cambiar de runtime.
- Reproducción de experimentos de cuantización: con bcq-quant disponible, el pack sirve como punto de partida para re-cuantizar con otros presupuestos (`eff_bpw`) o combinaciones de codecs.
- Investigación sobre escalado adaptativo de profundidad: el sidecar Orbit-2 y los cuatro modos harmonic permiten estudiar el compromiso calidad/velocidad en un transformer con bucle.

## Benchmarks y rendimiento

Evaluación de calidad frente al teacher oficial (`thinkingmachines/Inkling-2-Mini`), sobre 24.576 tokens held-out, tras GPTQ en bucle de 3 pasadas:

| Métrica | Resultado |
|---|---:|
| KLD held-out (top-64, 24.576 tokens, trunk `q8r`) | 0,02832 |
| Acuerdo top-1 de tokens | 95,92 % |
| RMSE relativo de atención densa `q6r` (144 matrices vs BF16) | 0,0299 media (0,0447 máx.) |

Velocidad en AMD BC-250 (`p36-bench`, ctx=2048, 128 tokens generados):

| Modo | Prefill (t/s) | Decode (t/s) | Capas efectivas |
|---|---:|---:|---:|
| Por defecto (`stock_t3`, T=3) | 863,8 | 77,3 (81,1 en contexto corto) | 48 |
| Harmonic `fixed_t6` (T=6) | 398,7 | 43,8 | 84 |
| Referencia GGUF NanoPlus (Q3/IQ3/Q4, 9,8 GiB) | 806,2 | 82,6 | 48 |

El prefill es un 7,1 % más rápido que el pack GGUF Q3/IQ3 NanoPlus gracias a GEMM de MoE con expertos agrupados y tiling LDS BM=64, aunque el decode emite un 26,5 % más de bytes de peso por token para mantener la fidelidad Q4-Q6.

## Requisitos de hardware

- VRAM estimada: 11,63 GiB residentes en el pack BCQ (más overhead del runtime y del KV `Q4_1` por defecto; 1,16 GiB de `embed_tokens` mapeados en host).
- GPU objetivo: AMD BC-250 (16 GB) mediante Vulkan, plataforma para la que el pack está optimizado y validado.
- Hardware mínimo documentado: el pack BCQ v1.0 solo se ejecuta en PreonStar (`p36`) con commit mínimo `022569d`, por lo que no cabe esperar compatibilidad directa con llama.cpp, Ollama o vLLM.
- Opciones de despliegue: binario `p36-server` del repositorio PreonStar compilado con `make`, con bandera `--vulkan`.
- Contexto seguro: 64K+ en BC-250 de 16 GB con KV `Q4_1` por defecto, incluso con `fixed_t6` desplegado.
- Ajuste de calidad/velocidad: `--harmonic-mode` con `off`, `phase_latch`, `adaptive_bal` o `fixed_t6`.
- Latencia y throughput: prefill de 863,8 t/s y decode de 77,3 t/s en modo `stock_t3`, y prefill de 398,7 t/s y decode de 43,8 t/s en `fixed_t6` (ctx=2048, 128 tokens).
- Visión: requiere un `mmproj-*.gguf` de Inkling-2-Mini pasado con `--vision FILE`, no incluido en el pack.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño / VRAM | Contexto | Calidad (KLD vs teacher) | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-BCQ (este) | BCQ v1.0 | 11,63 GiB residentes | 64K+ en BC-250 | 0,02832 | Apache-2.0 | PreonStar (`p36`) |
| GGUF NanoPlus Q3/IQ3/Q4 de Inkling-2-Mini | GGUF | 9,8 GiB | no disponible | no disponible | Apache-2.0 | llama.cpp y compatibles |
| thinkingmachines/Inkling-2-Mini (teacher) | NVFP4/MXFP8/BF16 | no disponible | no disponible | referencia (0) | Apache-2.0 | no disponible |
| rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini | sidecar sobre Inkling-2-Mini | 3,95 MiB el sidecar | no disponible | no disponible | Apache-2.0 | PreonStar |

En velocidad de prefill el pack BCQ es un 7,1 % más rápido que el GGUF NanoPlus; en decode es un 6,4 % más lento (77,3 vs 82,6 t/s) a cambio de Q4-Q6 frente a Q3/IQ3.

## Limitaciones y advertencias

- Formato propietario y acoplado: BCQ v1.0 solo funciona en PreonStar (`p36`, commit `022569d` o superior). No hay soporte para llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Plataforma validada única: AMD BC-250 con Vulkan. No hay datos de rendimiento en NVIDIA u otras GPU.
- Sin visión incluida: el pack no trae `mmproj`; hay que conseguir uno de Inkling-2-Mini por separado.
- Parámetros totales y activos no publicados en la ficha del pack; no se puede dimensionar el modelo base directamente desde aquí.
- Riesgo de alucinación inherente a un modelo generativo; no se documentan mitigaciones específicas.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene verificar términos del modelo base y del sidecar en sus respectivas fichas.
- El modelo base está etiquetado como `en` y `multilingual` sin lista explícita de idiomas; no se documenta cobertura del español.
- El modo `fixed_t6` reduce aproximadamente a la mitad el throughput (43,8 t/s frente a 77,3 t/s) y duplica las capas efectivas; hay que planificar la capacidad en producción.
- No consta soporte de tool calling ni agentes en la documentación disponible.

## Enlaces

- Pack BCQ en Hugging Face: https://huggingface.co/Trecto/Inkling-2-Mini-BCQ
- Modelo base (thinkingmachines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base (rapid-mlx): https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Herramienta de cuantización bcq-quant: https://github.com/Trecto34/bcq-quant
- Issues de bcq-quant: https://github.com/Trecto34/bcq-quant/issues
- Colección BCQ: https://huggingface.co/collections/Trecto/preonstar-bcq-quants-6b29915bd1307a000a8d34fe
- Actualizaciones del autor en X: https://x.com/Trecto34
