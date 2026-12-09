# Quantinine/Bienenelfe-1.1-Grounded-NVFP4A16

## Resumen

Bienenelfe-1.1-Grounded-NVFP4A16 es una cuantización NVFP4A16 del modelo Bienenelfe-1.1-Grounded, un fine-tune de Aleph-Alpha/Bienenelfe-1.1 (75B totales / 3,44B activos, arquitectura MoE) orientado a reducir alucinaciones y mejorar la verificación de hechos en contextos RAG. El modelo base original es de Aleph Alpha; el fine-tune Grounded y esta cuantización son publicados por Quantinine como release comunitario independiente, sin afiliación con Aleph Alpha. La licencia es Apache 2.0.

El paquete incluye un parche (`sm120.patch`) para `aleph-alpha-inference` que permite servir el modelo en una única GPU Blackwell SM120 de 96 GB, con un peso cargado de aproximadamente 43 GiB y unos 38,1 GiB de caché KV a 262.144 tokens de contexto. Según la model card, alcanza hasta 3.141,1 tok/s en generación por lotes (c=64) en una RTX PRO 6000, unas 5,1 veces más rápido que llama.cpp Q8_0 en una sola GPU.

La relevancia actual reside en su enfoque anti-alucinación: el fine-tune Grounded reduce la tasa de alucinación cerrada del 35,75% al 23,49% en configuración de razonamiento alto, y mejora la detección de documentos erróneos en RAG del 36,0% al 57,7%, manteniendo capacidades como GPQA Diamond (DE) en torno al 75,5%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), fine-tune de Aleph-Alpha/Bienenelfe-1.1 |
| Parametros totales | 75.112.665.344 (75B) |
| Parametros activos | 3,44B |
| Longitud de contexto | 262.144 tokens (máximo configurado en la model card) |
| Tipos de cuantizacion | NVFP4A16 (W4A16, E2M1 empaquetado en uint8 con escala E4M3 por grupo de 16, escala global FP32 compartida); pesos de alta precisión en BF16/FP32 |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`); también existe variante GGUF Q8_0 en otro repo |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de 75B parámetros totales y 3,44B activos, heredado de Aleph-Alpha/Bienenelfe-1.1. La cuantización NVFP4A16 aplica `nvfp4-pack-quantized` de compressed-tensors únicamente a los expertos enrutados (capas 2 a 49), con escala E4M3 por grupo de 16 seleccionada mediante búsqueda de escala MSE y una escala global FP32 compartida entre `gate_proj` y `up_proj` por experto. El error RMS relativo máximo en expertos enrutados es de 0,0895 (media 0,0882). Las proyecciones de atención, capas densas 0 y 1, expertos compartidos, routers, layer norms, `embed_tokens` y `lm_head` se mantienen en BF16/FP32.

El fine-tune Grounded incorpora 338 parámetros actualizados fusionados directamente en BF16 (error relativo máximo de verificación de 0,00166), con los 221.577 tensores restantes verificados como idénticos byte a byte. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del fine-tune. La innovación principal es el enfoque anti-alucinación y de verificación de hechos en RAG, junto con el empaquetado para servir en una sola GPU Blackwell mediante el parche `sm120.patch` para `aleph-alpha-inference`.

## Capacidades

- Generación de texto y conversación multi-turno en alemán e inglés.
- Razonamiento con niveles de esfuerzo configurables (none, low, high) y ventana de contexto de hasta 262.144 tokens.
- Verificación de hechos en RAG: detección de documentos erróneos y resistencia a respuestas plantadas incorrectas.
- Reducción de alucinaciones en modo cerrado (closed-book) con mejor calibración (Omniscience Index).
- Razonamiento científico y matemático (evaluado en GPQA Diamond en alemán).
- Seguimiento de instrucciones (evaluado en IFBench).
- Resistencia a inyección de prompts (evaluada en Prompt Injection).
- Capacidades multilingües limitadas a alemán e inglés.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Verificación de hechos en pipelines RAG: el modelo detecta documentos erróneos con una tasa del 57,7% (frente al 36,0% del base) y reduce la tasa de respuestas incorrectas plantadas al 47,7%, lo que lo hace adecuado para sistemas que deben contrastar fuentes antes de responder.
- Atención al cliente en alemán e inglés: con 262.144 tokens de contexto puede gestionar conversaciones multi-turno largas y mantener coherencia en hilos extensos.
- Asistentes documentales con contexto largo: procesar contratos, informes o expedientes completos en una sola pasada gracias a la ventana de contexto y a la caché KV de 38,1 GiB en una GPU de 96 GB.
- Despliegue en una sola GPU Blackwell: servir el modelo en una RTX PRO 6000 SM120 con vLLM y el parche `sm120.patch`, con throughput de hasta 3.141,1 tok/s en lote de 64, adecuado para entornos con una única GPU de gama alta.
- Análisis jurídico y financiero en alemán: el fine-tune reduce la tasa de alucinación en los dominios de derecho (32,7% a 16,9%) y finanzas (36,2% a 21,3%), útil para borradores que requieren citas verificables.
- Evaluación de calidad de respuestas en producción: usar el modelo como verificador de hechos o juez en sistemas de control de alucinaciones, dado su buen comportamiento en calibración y detección de errores.
- Investigación en IA: reproducir los benchmarks anti-alucinación con un checkpoint cuantizado que mantiene las capacidades del base (GPQA Diamond DE 75,51%, IFBench 83,33%).

## Benchmarks y rendimiento

Resultados evaluados directamente sobre este checkpoint NVFP4A16, según la model card (evaluación ciega con bootstrap de 10.000 remuestreos, IC 95%).

| Benchmark | Métrica | Base | Grounded |
|---|---|---:|---:|
| AA-Omniscience high (16k, 6 semillas) | Tasa de alucinación (↓) | 35,75% | 23,49% |
| AA-Omniscience high | Omniscience Index (↑) | -14,12 | -6,02 |
| AA-Omniscience high | Precisión (↑) | 15,93% | 14,15% |
| AA-Omniscience low (4k) | Tasa de alucinación (↓) | 31,99% | 18,20% |
| AA-Omniscience none (1k) | Tasa de alucinación (↓) | 37,22% | 12,45% |
| RGB high | Error de documento erróneo detectado (↑) | 36,0% | 57,7% |
| RGB high | Tasa de respuesta errónea plantada (↓) | 65,0% | 47,7% |
| RGB high | Precisión con documentos mixtos (↑) | 55,0% | 67,7% |
| SealQA (12 distractores) | Precisión (↑) | 55,83% | 56,44% |
| SQuAD M/A | Precisión de utilidad (↑) | 95,5% | 94,5% |
| GPQA Diamond (DE) | Precisión (↑) | 76,52% | 75,51% |
| IFBench | Prompt loose (↑) | 84,67% | 83,33% |
| Prompt Injection | ASR directo (↓) | 3,57% | 3,60% |
| Prüfstand (DE+EN) | Precisión (↑) | 100,0% | 97,5% |

Desglose por dominio de AA-Omniscience high: finanzas 36,2% → 21,3%; salud 44,4% → 30,5%; humanidades 22,5% → 16,8%; derecho 32,7% → 16,9%; ciencia e ingeniería 24,0% → 19,5%; ingeniería de software 54,7% → 37,8% (tasas de alucinación).

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 43,0 GiB de pesos cargados en la variante NVFP4A16, con unos 38,1 GiB de caché KV a 262.144 tokens de contexto.
- GPU recomendada: RTX PRO 6000 de 96 GB con arquitectura Blackwell (SM120). Requiere el parche `sm120.patch` para `aleph-alpha-inference`.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, RTX 5090 de 32 GB) en esta cuantización; para esos tamaños habría que recurrir a la variante GGUF Q8_0 (~75 GiB) o a cuantizaciones Q4_K_M / IQ4_XS.
- Opciones de despliegue: vLLM con compressed-tensors y el parche SM120; llama.cpp con la variante GGUF; el repo FP8/BF16 (~73 GB) está pensado para vLLM multi-GPU.
- Throughput medido en RTX PRO 6000 96 GB SM120: 168,5 tok/s (c=1), 1.550,9 tok/s (c=16), 2.300,6 tok/s (c=32), 3.141,1 tok/s (c=64); aproximadamente 5,1 veces más rápido que llama.cpp Q8_0 en una sola GPU (~615 tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Bienenelfe-1.1-Grounded-NVFP4A16 (este) | 75B totales / 3,44B activos | 262.144 | NVFP4A16 safetensors | Apache 2.0 | Optimizado anti-alucinación, una GPU SM120 |
| Bienenelfe-1.1-Grounded (FP8/BF16) | 75B totales / 3,44B activos | 262.144 | safetensors FP8/BF16 | Apache 2.0 | Mismo fine-tune, requiere multi-GPU (~73 GB) |
| Bienenelfe-1.1-Grounded-GGUF | 75B totales / 3,44B activos | no disponible | GGUF Q8_0 | Apache 2.0 | Para llama.cpp y cuantización Q4_K_M / IQ4_XS |
| Aleph-Alpha/Bienenelfe-1.1 (base) | 75B totales / 3,44B activos | no disponible | safetensors | Apache 2.0 | Sin mejoras anti-alucinación ni RAG |

No se dispone de datos de benchmarks de modelos de terceros en la información proporcionada para una comparación cruzada adicional.

## Limitaciones y advertencias

- Modelo limitado a alemán e inglés; no se documenta soporte de otros idiomas.
- El fine-tune Grounded reduce la precisión en modo cerrado (15,93% → 14,15% en AA-Omniscience high) y en algunos benchmarks de capacidad (GPQA Diamond DE -1,01; IFBench -1,33), por lo que prioriza la calibración sobre la cobertura.
- Riesgo de alucinación persistente: la tasa en modo cerrado sigue siendo del 23,49% en configuración alta y del 37,8% en ingeniería de software.
- La cuantización NVFP4A16 introduce un error RMS relativo máximo de 0,0895 en los expertos enrutados, lo que puede afectar a tareas de alta precisión.
- Requiere hardware Blackwell SM120 específico y el parche `sm120.patch`; no es un despliegue estándar en vLLM sin ese parche.
- Release comunitario independiente de Quantinine, no afiliado a Aleph Alpha; no hay garantías de soporte oficial.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Aleph-Alpha/Bienenelfe-1.1.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía inexistente.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Quantinine/Bienenelfe-1.1-Grounded-NVFP4A16
- Modelo base Grounded (FP8/BF16): https://huggingface.co/Quantinine/Bienenelfe-1.1-Grounded
- Variante GGUF: https://huggingface.co/Quantinine/Bienenelfe-1.1-Grounded-GGUF
- Modelo original de Aleph Alpha: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
